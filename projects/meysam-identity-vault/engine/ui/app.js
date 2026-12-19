import { createWorkflowEngine } from "../core/workflow-engine.js";
import { chooseExecutionLane } from "../core/task-router.js";

const $ = (id) => document.getElementById(id);
const runButton = $("runBtn");
const clearButton = $("clearBtn");
const copyButton = $("copyBtn");
const log = $("eventLog");
const bar = $("bar");
const progress = $("progress");
const stateChip = $("stateChip");
let latestResult = null;
let activeJobId = null;

const engine = createWorkflowEngine({ onEvent: handleEvent });

function appendEvent(message) {
  if (log.querySelector(".muted")) log.replaceChildren();
  const item = document.createElement("li");
  item.textContent = message;
  log.prepend(item);
}

function handleEvent(event) {
  $("percent").textContent = event.progress + "%";
  bar.style.width = event.progress + "%";
  progress.setAttribute("aria-valuenow", String(event.progress));
  $("stepCount").textContent = Math.max(0, event.stepIndex + 1) + " / " + event.totalSteps;
  stateChip.textContent = event.state;
  if (event.type === "job.started") {\n    $("jobId").textContent = event.jobId.slice(0, 12);\n    appendEvent("JOB    ·  " + event.jobId);\n  } else if (event.type === "step.started") {
    $("stageLabel").textContent = event.label;
    appendEvent("START  ·  " + event.label);
  } else if (event.type === "step.completed") {
    appendEvent("DONE   ·  " + event.label);
  } else if (event.type === "job.started") {
    appendEvent("JOB    ·  " + event.jobId);
  } else if (event.type === "job.completed") {
    appendEvent("FINISH ·  workflow completed");
  } else if (event.type === "job.failed") {
    appendEvent("ERROR  ·  " + event.error);
  }
}

const pause = (ms) => new Promise((resolve) => setTimeout(resolve, ms));

function normalizeText(text) {
  return text.replace(/\r\n?/g, "\n").replace(/[\t ]+/g, " ").trim();
}

function analyzeText(text) {
  const normalized = normalizeText(text);
  const words = normalized.match(/[\p{L}\p{N}_-]+/gu) || [];
  const lines = normalized.split("\n").filter(Boolean);
  const emails = normalized.match(/[A-Z0-9._%+-]+@[A-Z0-9.-]+\.[A-Z]{2,}/gi) || [];
  const urls = normalized.match(/https?:\/\/[^\s]+/gi) || [];
  const uniqueWords = new Set(words.map((word) => word.toLocaleLowerCase()));
  return {
    characters: normalized.length,
    words: words.length,
    lines: lines.length,
    uniqueWords: uniqueWords.size,
    emails,
    urls,
    duplicateWordRatio: words.length ? Number((1 - uniqueWords.size / words.length).toFixed(3)) : 0
  };
}

function buildProfileDraft(text, analysis) {
  const lines = normalizeText(text).split("\n").filter(Boolean);
  return {
    schemaVersion: "miv.profile-draft.v1",
    generatedAt: new Date().toISOString(),
    source: "local-text-input",
    suggestedName: lines[0] || "",
    sourceLines: lines.length,
    contactCandidates: { emails: analysis.emails, urls: analysis.urls },
    reviewRequired: true,
    note: "This is an extraction draft, not a verified identity claim."
  };
}

runButton.addEventListener("click", async () => {
  const source = $("sourceText").value;
  if (!source.trim()) {
    $("stageLabel").textContent = "Enter text before running.";
    return;
  }
  runButton.disabled = true;
  latestResult = null;
  copyButton.disabled = true;
  $("result").textContent = '{ "status": "running" }';
  const route = chooseExecutionLane({ type: "text.stats", sensitive: true });
  const steps = [
    { id: "normalize", label: "Normalize source text", run: async (value) => { await pause(180); return normalizeText(value); } },
    { id: "analyze", label: "Calculate deterministic metrics", run: async (value) => { await pause(220); return { text: value, metrics: analyzeText(value) }; } },
    { id: "draft", label: "Create a structured profile draft", run: async (value) => { await pause(180); return { ...value, profileDraft: buildProfileDraft(value.text, value.metrics) }; } },
    { id: "report", label: "Assemble provenance report", run: async (value) => { await pause(160); return { engine: "ELPE", version: "0.1.0", executionLane: route.lane, routingReason: route.reason, privacy: "local-only", ...value }; } }
  ];
  try {
    const result = await engine.run({ name: "Local profile intake", steps, input: source });
    activeJobId = result.jobId;
    latestResult = result.result;
    $("result").textContent = JSON.stringify(latestResult, null, 2);
    copyButton.disabled = false;
    $("stageLabel").textContent = "Workflow completed";
  } catch (error) {
    $("result").textContent = JSON.stringify({ error: error.message }, null, 2);
    $("stageLabel").textContent = "Workflow failed";
  } finally {
    runButton.disabled = false;
  }
});

clearButton.addEventListener("click", () => {
  $("sourceText").value = "";
  $("sourceText").focus();
});
copyButton.addEventListener("click", async () => {
  if (!latestResult) return;
  try {
    await navigator.clipboard.writeText(JSON.stringify(latestResult, null, 2));
    copyButton.textContent = "Copied";
    setTimeout(() => { copyButton.textContent = "Copy JSON"; }, 1200);
  } catch {
    copyButton.textContent = "Clipboard unavailable";
  }
});

$("jobId").textContent = "Created on run";
