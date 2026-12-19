import { openLocalNetworkStore } from "../engine/social/indexeddb-network-store.js";
import { buildPublicDirectoryRecord, searchProfiles } from "../engine/social/directory.js";
import { exportNetworkBackup, restoreNetworkBackup } from "../engine/social/backup.js";

const $ = (selector) => document.querySelector(selector);
const form = $("#profileForm");
const status = $("#saveState");
const results = $("#results");
let store;
let ownId = null;
let cachedProfiles = [];

function stableId() {
  if (globalThis.crypto?.randomUUID) return "miv:" + globalThis.crypto.randomUUID();
  if (globalThis.crypto?.getRandomValues) {
    const bytes = new Uint8Array(16);
    globalThis.crypto.getRandomValues(bytes);
    return "miv:" + Array.from(bytes, value => value.toString(16).padStart(2, "0")).join("");
  }
  throw new Error("این مرورگر مولد شناسهٔ امن ندارد.");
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
  const own = all.find(profile => profile.isOwnProfile === true);
  if (own) {
    ownId = own.id;
    $("#displayName").value = own.displayName || "";
    $("#handle").value = own.handle || "";
    $("#headline").value = own.headline || "";
    $("#summary").value = own.summary || "";
    $("#skills").value = (own.skills || []).join(", ");
    $("#isPublic").checked = own.visibility === "public";
    status.textContent = "نمایهٔ ذخیره‌شده بارگذاری شد.";
  }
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
  if (!profile) throw new Error("نمایهٔ ذخیره‌شده پیدا نشد.");
  const isPublic = profile.visibility === "public";
  const exportedProfile = isPublic ? buildPublicDirectoryRecord(profile) : profile;
  const format = isPublic ? "miv-public-profile" : "miv-profile-bundle";
  const payload = JSON.stringify({ format, version: 1, profile: exportedProfile }, null, 2);
  const url = URL.createObjectURL(new Blob([payload], { type: "application/json" }));
  const anchor = document.createElement("a");
  anchor.href = url;
  anchor.download = "miv-profile-" + profile.handle + ".json";
  anchor.click();
  URL.revokeObjectURL(url);
  status.textContent = isPublic ? "نسخهٔ عمومیِ پالایش‌شده صادر شد." : "نسخهٔ خصوصی صادر شد؛ فایل را در محل امن نگه‌دار.";
}
async function exportBackup() {
  const backup = await exportNetworkBackup(store);
  const url = URL.createObjectURL(new Blob([JSON.stringify(backup, null, 2)], { type: "application/json" }));
  const anchor = document.createElement("a");
  anchor.href = url;
  anchor.download = "miv-network-backup-" + new Date().toISOString().slice(0, 10) + ".json";
  anchor.click();
  URL.revokeObjectURL(url);
  status.textContent = "پشتیبان کامل ساخته شد؛ آن را در محل امن نگه‌دار.";
}
async function importBackup(file) {
  const backup = JSON.parse(await file.text());
  const counts = await restoreNetworkBackup(store, backup);
  await refresh();
  status.textContent = "بازیابی کامل شد: " + Object.values(counts).reduce((sum, count) => sum + count, 0) + " رکورد ادغام شد.";
}
async function importProfiles(file) {
  const parsed = JSON.parse(await file.text());
  const incoming = ["miv-profile-bundle", "miv-public-profile"].includes(parsed.format)
    ? [parsed.profile]
    : parsed.format === "miv-directory" && Array.isArray(parsed.profiles)
      ? parsed.profiles
      : [];
  if (!incoming.length) throw new Error("ساختار فایل MIV شناخته نشد.");
  let imported = 0;
  for (const item of incoming) {
    if (!item || typeof item !== "object" || Array.isArray(item)) continue;
    if (parsed.format === "miv-profile-bundle") {
      if (!/^miv:[a-z0-9][a-z0-9._:-]{2,127}$/i.test(String(item.id || ""))) {
        throw new Error("شناسهٔ پایدار نمایه نامعتبر است.");
      }
      if (!/^[a-z0-9][a-z0-9._-]{1,28}[a-z0-9]$/.test(String(item.handle || "").toLowerCase())) {
        throw new Error("شناسهٔ کاربری نمایه نامعتبر است.");
      }
      if (typeof item.displayName !== "string" || !item.displayName.trim()) {
        throw new Error("نام نمایشی نمایه الزامی است.");
      }
      if (item.visibility === "public") {
        await store.put("profiles", { ...buildPublicDirectoryRecord(item), isOwnProfile: true });
      } else if (item.visibility === "private") {
        await store.put("profiles", { ...item, isOwnProfile: true });
      } else {
        throw new Error("سطح دسترسی نمایه نامعتبر است.");
      }
      ownId = item.id;
      imported += 1;
      continue;
    }
    if (item.visibility !== "public") continue;
    const publicRecord = buildPublicDirectoryRecord(item);
    await store.put("profiles", publicRecord);
    imported += 1;
  }
  await refresh();
  status.textContent = imported + " نمایه وارد شد.";
}
async function init() {
  try {
    store = await openLocalNetworkStore();
    await refresh();
    form.addEventListener("submit", saveProfile);
    $("#searchBtn").addEventListener("click", runSearch);
    $("#searchInput").addEventListener("keydown", event => { if (event.key === "Enter") runSearch(); });
    $("#exportBtn").addEventListener("click", exportProfile);
    $("#backupBtn").addEventListener("click", async () => {
      try { await exportBackup(); } catch (error) { status.textContent = error.message || "ساخت پشتیبان ناموفق بود."; }
    });
    $("#backupFile").addEventListener("change", async event => {
      const file = event.target.files?.[0];
      if (!file) return;
      try { await importBackup(file); } catch (error) { status.textContent = error.message || "بازیابی پشتیبان ناموفق بود."; }
      event.target.value = "";
    });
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
if ("serviceWorker" in navigator && location.protocol !== "file:") {
  addEventListener("load", () => navigator.serviceWorker.register("../miv-sw.js", { scope: "../" }).catch(() => {}));
}
init();
