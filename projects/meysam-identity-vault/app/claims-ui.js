import { assessClaimEvidence, findClaimConflicts, transitionClaimStatus, validateMivClaim } from "../engine/identity/claims.js";

const DB_NAME = "miv-claims-v1";
const STORE = "records";
const $ = selector => document.querySelector(selector);
const state = { claims: [], evidence: [] };
const message = text => { $("#message").textContent = text; };
function openDb() {
  return new Promise((resolve, reject) => {
    const request = indexedDB.open(DB_NAME, 1);
    request.onupgradeneeded = () => {
      const db = request.result;
      if (!db.objectStoreNames.contains(STORE)) db.createObjectStore(STORE, { keyPath: "key" });
    };
    request.onsuccess = () => resolve(request.result);
    request.onerror = () => reject(request.error);
  });
}
async function readAll() {
  const db = await openDb();
  return new Promise((resolve, reject) => {
    const request = db.transaction(STORE).objectStore(STORE).getAll();
    request.onsuccess = () => { db.close(); resolve(request.result || []); };
    request.onerror = () => { db.close(); reject(request.error); };
  });
}
async function writeRecord(record) {
  const db = await openDb();
  return new Promise((resolve, reject) => {
    const tx = db.transaction(STORE, "readwrite");
    tx.objectStore(STORE).put(record);
    tx.oncomplete = () => { db.close(); resolve(); };
    tx.onerror = () => { db.close(); reject(tx.error); };
  });
}
async function persist() {
  for (const claim of state.claims) await writeRecord({ key: "claim:" + claim.id, kind: "claim", value: claim });
  for (const evidence of state.evidence) await writeRecord({ key: "evidence:" + evidence.id, kind: "evidence", value: evidence });
}
async function load() {
  const rows = await readAll();
  state.claims = rows.filter(row => row.kind === "claim").map(row => row.value);
  state.evidence = rows.filter(row => row.kind === "evidence").map(row => row.value);
  render();
}
function render() {
  const select = $("#evidence-claim");
  select.replaceChildren();
  for (const claim of state.claims) {
    const option = document.createElement("option");
    option.value = claim.id; option.textContent = claim.id + " · " + claim.text.slice(0, 42);
    select.append(option);
  }
  const host = $("#claims"); host.replaceChildren();
  for (const claim of [...state.claims].reverse()) {
    const card = document.createElement("article"); card.className = "claim";
    const head = document.createElement("header");
    const id = document.createElement("span"); id.className = "meta"; id.textContent = claim.id + " / " + claim.visibility;
    const status = document.createElement("span"); status.className = "meta"; status.textContent = claim.status;
    head.append(id, status);
    const title = document.createElement("h3"); title.textContent = claim.text;
    const evidence = state.evidence.filter(item => claim.evidence_ids.includes(item.id));
    const detail = document.createElement("p"); detail.textContent = evidence.length + " شاهد متصل · " + (assessClaimEvidence(claim, evidence).reason);
    const actions = document.createElement("div"); actions.className = "claim-actions";
    const advance = document.createElement("button");
    advance.textContent = claim.status === "DRAFT" ? "ثبت ادعا" : claim.status === "ASSERTED" && claim.evidence_ids.length ? "ثبت اتصال شواهد" : "نیازمند بازبینی";
    advance.disabled = !((claim.status === "DRAFT") || (claim.status === "ASSERTED" && claim.evidence_ids.length));
    advance.addEventListener("click", async () => {
      try {
        const next = claim.status === "DRAFT" ? "ASSERTED" : "EVIDENCE_ATTACHED";
        const updated = transitionClaimStatus(claim, next, state.evidence);
        state.claims = state.claims.map(item => item.id === claim.id ? updated : item);
        await persist(); render(); message("وضعیت ادعا به‌روزرسانی شد.");
      } catch (error) { message(error.message); }
    });
    actions.append(advance); card.append(head, title, detail, actions); host.append(card);
  }
  const conflicts = findClaimConflicts(state.claims);
  $("#conflicts").textContent = conflicts.length ? conflicts.map(item => item.subjectId + " / " + item.predicate + " — " + item.claimIds.join(", ") + " — تصمیم انسانی لازم است").join("\n") : "تعارض ثبت‌شده‌ای وجود ندارد.";
  if (!state.claims.length) host.textContent = "هنوز ادعایی ثبت نشده است.";
}
$("#claim-form").addEventListener("submit", async event => {
  event.preventDefault();
  const id = "MIV-CLM-" + String(Math.max(0, ...state.claims.map(item => Number(item.id.slice(8)) || 0)) + 1).padStart(4, "0");
  const claim = { id, text: $("#claim-text").value.trim(), status: "DRAFT", visibility: $("#claim-visibility").value, provenance: [], evidence_ids: [], subjectId: "owner", predicate: "claim:" + id, value: $("#claim-text").value.trim() };
  const validation = validateMivClaim(claim);
  if (!validation.valid) return message(validation.errors.join("؛ "));
  state.claims.push(claim); await persist(); event.target.reset(); render(); message("پیش‌نویس ادعا در IndexedDB همین مرورگر ذخیره شد.");
});
$("#evidence-form").addEventListener("submit", async event => {
  event.preventDefault();
  const claim = state.claims.find(item => item.id === $("#evidence-claim").value);
  if (!claim) return message("ابتدا یک ادعا ثبت کن.");
  const evidence = { id: "MIV-EVD-" + crypto.randomUUID(), evidence_type: $("#evidence-type").value, status: $("#evidence-status").value, subject_ids: [claim.id], source_revision: $("#evidence-revision").value.toLowerCase(), method: $("#evidence-method").value.trim(), environment: $("#evidence-environment").value.trim(), observed_at: new Date().toISOString(), ...( $("#evidence-reviewer").value.trim() ? { reviewer: $("#evidence-reviewer").value.trim() } : {}) };
  state.evidence.push(evidence); claim.evidence_ids.push(evidence.id);
  await persist(); event.target.reset(); render(); message("شاهد متصل شد. بازبینی و تأیید نهایی همچنان به بازبین مورداعتماد نیاز دارد.");
});
$("#export").addEventListener("click", () => {
  const blob = new Blob([JSON.stringify({ schema: "miv-claims-export-v1", exported_at: new Date().toISOString(), claims: state.claims, evidence: state.evidence }, null, 2)], { type: "application/json" });
  const url = URL.createObjectURL(blob); const link = document.createElement("a"); link.href = url; link.download = "miv-claims-backup.json"; link.click(); URL.revokeObjectURL(url);
});
$("#import").addEventListener("change", async event => {
  const file = event.target.files?.[0]; if (!file) return;
  try {
    const data = JSON.parse(await file.text());
    if (data.schema !== "miv-claims-export-v1" || !Array.isArray(data.claims) || !Array.isArray(data.evidence)) throw new Error("ساختار فایل پشتیبان معتبر نیست.");
    if (!data.claims.every(item => validateMivClaim(item).valid)) throw new Error("حداقل یک ادعا نامعتبر است.");
    state.claims = data.claims; state.evidence = data.evidence; await persist(); render(); message("پشتیبان وارد شد؛ داده‌های قبلی با شناسه‌های یکسان جایگزین شدند.");
  } catch (error) { message("خطا در ورود: " + error.message); }
  event.target.value = "";
});
load().catch(error => message("ذخیره‌ساز محلی در دسترس نیست: " + error.message));
