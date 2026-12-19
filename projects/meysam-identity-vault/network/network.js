import { openLocalNetworkStore } from "../engine/social/indexeddb-network-store.js";
import { buildPublicDirectoryRecord, searchProfiles } from "../engine/social/directory.js";

const $ = (selector) => document.querySelector(selector);
const form = $("#profileForm");
const status = $("#saveState");
const results = $("#results");
let store;
let ownId = null;
let cachedProfiles = [];

function stableId() {
  return "miv:" + (globalThis.crypto?.randomUUID?.() || Math.random().toString(36).slice(2) + Date.now().toString(36));
}
function normalizeProfileInput() {
  const handle = $("#handle").value.trim().replace(/^@/, "").toLowerCase();
  const skills = $("#skills").value.split(",").map(value => value.trim()).filter(Boolean).slice(0, 30);
  return {
    id: ownId || stableId(),
    handle,
    displayName: $("#displayName").value.trim(),
    headline: $("#headline").value.trim(),
    summary: $("#summary").value.trim(),
    skills,
    visibility: $("#isPublic").checked ? "public" : "private",
    updatedAt: new Date().toISOString(),
    isOwnProfile: true
  };
}
function renderProfiles(items) {
  $("#resultCount").textContent = items.length.toLocaleString("fa-IR") + " نتیجه";
  if (!items.length) {
    results.innerHTML = '<div class="empty">نتیجه‌ای در فهرست محلی پیدا نشد.</div>';
    return;
  }
  results.replaceChildren(...items.map(profile => {
    const card = document.createElement("article");
    card.className = "person";
    const name = document.createElement("strong");
    name.textContent = profile.displayName;
    const handle = document.createElement("span");
    handle.className = "handle";
    handle.textContent = "@" + profile.handle + " · " + profile.id;
    const headline = document.createElement("p");
    headline.textContent = profile.headline || "بدون عنوان حرفه‌ای";
    const skills = document.createElement("div");
    skills.className = "tags";
    for (const skill of profile.skills || []) {
      const tag = document.createElement("span");
      tag.className = "tag";
      tag.textContent = skill;
      skills.append(tag);
    }
    card.append(name, handle, headline, skills);
    return card;
  }));
}
async function refresh() {
  const all = await store.list("profiles", { limit: 500 });
  cachedProfiles = all.filter(profile => profile.visibility === "public" && profile.isOwnProfile !== true);
}
function runSearch() {
  const found = searchProfiles(cachedProfiles, $("#searchInput").value, { limit: 50 });
  renderProfiles(found);
}
async function saveProfile(event) {
  event.preventDefault();
  try {
    const profile = normalizeProfileInput();
    if (!profile.displayName) throw new Error("نام نمایشی را وارد کن.");
    if (!/^[a-z0-9][a-z0-9._-]{1,28}[a-z0-9]$/.test(profile.handle)) throw new Error("شناسه باید ۳ تا ۳۰ نویسه و شامل حروف لاتین، عدد، نقطه، خط تیره یا زیرخط باشد.");
    await store.put("profiles", profile);
    ownId = profile.id;
    status.textContent = "ذخیره شد · " + new Date().toLocaleTimeString("fa-IR");
    status.dataset.state = "ok";
  } catch (error) {
    status.textContent = error?.name === "ConstraintError" ? "این شناسه در همین دستگاه استفاده شده است." : (error.message || "ذخیره ناموفق بود");
    status.dataset.state = "error";
  }
}
async function exportProfile() {
  if (!ownId) { status.textContent = "ابتدا نمایه را ذخیره کن."; return; }
  const profile = await store.get("profiles", ownId);
  const payload = JSON.stringify({ format: "miv-public-profile", version: 1, profile }, null, 2);
  const url = URL.createObjectURL(new Blob([payload], { type: "application/json" }));
  const anchor = document.createElement("a");
  anchor.href = url;
  anchor.download = "miv-profile-" + profile.handle + ".json";
  anchor.click();
  URL.revokeObjectURL(url);
}
async function importProfiles(file) {
  const parsed = JSON.parse(await file.text());
  const incoming = parsed.format === "miv-public-profile" ? [parsed.profile] : parsed.format === "miv-directory" && Array.isArray(parsed.profiles) ? parsed.profiles : [];
  if (!incoming.length) throw new Error("ساختار فایل MIV شناخته نشد.");
  let imported = 0;
  for (const item of incoming) {
    if (item.visibility !== "public") continue;
    const publicRecord = buildPublicDirectoryRecord(item);
    await store.put("profiles", publicRecord);
    imported += 1;
  }
  await refresh();
  status.textContent = imported + " نمایهٔ عمومی وارد شد.";
}
async function init() {
  try {
    store = await openLocalNetworkStore();
    await refresh();
    form.addEventListener("submit", saveProfile);
    $("#searchBtn").addEventListener("click", runSearch);
    $("#searchInput").addEventListener("keydown", event => { if (event.key === "Enter") runSearch(); });
    $("#exportBtn").addEventListener("click", exportProfile);
    $("#importFile").addEventListener("change", async event => {
      const file = event.target.files?.[0];
      if (!file) return;
      try { await importProfiles(file); } catch (error) { status.textContent = error.message || "ورود فایل ناموفق بود."; }
      event.target.value = "";
    });
    if (cachedProfiles.length) renderProfiles(cachedProfiles);
  } catch (error) {
    status.textContent = error.message || "پایگاه دادهٔ محلی در دسترس نیست.";
    $("#searchBtn").disabled = true;
    form.querySelectorAll("input,textarea,button").forEach(control => { control.disabled = true; });
  }
}
init();
