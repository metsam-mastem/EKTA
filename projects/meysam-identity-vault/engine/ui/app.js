import { createWorkflowEngine } from "../core/workflow-engine.js";
import { chooseExecutionLane } from "../core/task-router.js";
import { createIndexedDbJournal } from "../adapters/indexeddb-journal.js";
import { detectRuntimeCapabilities } from "../adapters/runtime-capabilities.js";
import { getExecutionBudget } from "../core/device-policy.js";

const $ = (id) => document.getElementById(id);
const runButton = $("runBtn");
const clearButton = $("clearBtn");
const copyButton = $("copyBtn");
const log = $("eventLog");
const bar = $("bar");
const progress = $("progress");
const stateChip = $("stateChip");
let latestResult = null;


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
  if (event.type === "job.started") {
    $("jobId").textContent = event.jobId.slice(0, 12);
    appendEvent("JOB    ·  " + event.jobId);
  } else if (event.type === "step.started") {
    $("stageLabel").textContent = event.label;
    appendEvent("START  ·  " + event.label);
  } else if (event.type === "step.completed") {
    appendEvent("DONE   ·  " + event.label);
  } else if (event.type === "job.completed") {
    appendEvent("FINISH ·  workflow completed");
  } else if (event.type === "job.cancelled") {
    appendEvent("CANCEL ·  workflow cancelled");
  } else if (event.type === "job.failed") {
    appendEvent("ERROR  ·  " + event.error);
  }
}

const runtime = await detectRuntimeCapabilities();
const budget = getExecutionBudget(runtime);
const memoryLabel = Number.isFinite(runtime.memoryGiB) ? `${runtime.memoryGiB} GiB browser hint` : "memory unknown";
$("deviceStatus").textContent = `DEVICE · ${budget.tier.toUpperCase()} · ${memoryLabel} · batch ${budget.maxBatchItems} · local LLM ${budget.allowLocalModel ? "eligible after opt-in" : "disabled"}`;

let journal = null;
try {
  journal = createIndexedDbJournal();
  const recovered = await journal.recoverInterrupted();
  const previous = await journal.listJobs({ limit: 5 });
  $("journalStatus").textContent = `LOCAL JOURNAL · READY · ${previous.length} recent jobs · ${recovered} interrupted jobs marked`;
  if (previous.length) appendEvent(`HISTORY · ${previous.length} saved workflow records restored`);
} catch (error) {
  $("journalStatus").textContent = `LOCAL JOURNAL · UNAVAILABLE · ${error.message}`;
}
const engine = createWorkflowEngine({ onEvent: handleEvent, journal });
\nfunction normalizeText(value) {
  return value.replace(/\r\n?/g, "\n").replace(/[\t ]+/g, " ").trim();
}

function analyzeText(value) {
  const normalized = normalizeText(value);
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

function buildProfileDraft(value, analysis) {
  const lines = normalizeText(value).split("\n").filter(Boolean);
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
    { id: "normalize", label: "Normalize source text", run: (value) => normalizeText(value) },
    { id: "analyze", label: "Calculate deterministic metrics", run: (value) => ({ text: value, metrics: analyzeText(value) }) },
    { id: "draft", label: "Create a structured profile draft", run: (value) => ({ ...value, profileDraft: buildProfileDraft(value.text, value.metrics) }) },
    { id: "report", label: "Assemble provenance report", run: (value) => ({
      engine: "ELPE",
      version: "0.1.1",
      executionLane: route.lane,
      routingReason: route.reason,
      privacy: "local-only",
      ...value
    }) }
  ];

  try {
    const result = await engine.run({ name: "Local profile intake", steps, input: source });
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
  } catch {
    copyButton.textContent = "Clipboard unavailable";
  }
});
$("jobId").textContent = "Created on run";
