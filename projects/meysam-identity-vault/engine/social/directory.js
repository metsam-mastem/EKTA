const HANDLE_RE = /^[a-z0-9][a-z0-9._-]{1,28}[a-z0-9]$/;
const ID_RE = /^miv:[a-z0-9][a-z0-9._:-]{2,127}$/i;

export function normalizeSearchText(value = "") {
  return String(value)
    .normalize("NFKC")
    .replace(/[\u064A\u0649]/g, "\u06CC")
    .replace(/[\u0643]/g, "\u06A9")
    .toLocaleLowerCase()
    .normalize("NFD")
    .replace(/[\u0300-\u036f]/g, "")
    .replace(/[\u064B-\u065F\u0670]/g, "")
    .replace(/[ـ\u200c\u200d]/g, " ")
    .replace(/[^\p{L}\p{N}@._+-]+/gu, " ")
    .trim()
    .replace(/\s+/g, " ");
}

export function normalizeHandle(value = "") {
  let handle = String(value).trim().replace(/^@/, "");
  if (handle.includes("@")) handle = handle.slice(0, handle.indexOf("@"));
  return handle.normalize("NFKC").toLowerCase();
}

export function validatePublicProfile(profile) {
  if (!profile || typeof profile !== "object") return { valid: false, reason: "profile must be an object" };
  if (!ID_RE.test(profile.id || "")) return { valid: false, reason: "invalid stable MIV id" };
  const handle = normalizeHandle(profile.handle);
  if (!HANDLE_RE.test(handle)) return { valid: false, reason: "invalid handle" };
  if (profile.visibility !== "public") return { valid: false, reason: "directory accepts public profiles only" };
  if (typeof profile.displayName !== "string" || !profile.displayName.trim()) return { valid: false, reason: "displayName is required" };
  return { valid: true, handle };
}

function searchableText(profile) {
  return normalizeSearchText([
    profile.handle, profile.displayName, profile.headline, profile.summary,
    profile.location?.label, profile.organization, profile.skills?.join(" "),
    profile.projects?.map(item => typeof item === "string" ? item : item.title).join(" ")
  ].filter(Boolean).join(" "));
}

function scoreProfile(profile, query, normalizedQuery) {
  const handle = normalizeSearchText(profile.handle);
  const queryHandle = normalizeHandle(query);
  const name = normalizeSearchText(profile.displayName);
  const id = String(profile.id).toLowerCase();
  if (id === query.toLowerCase()) return 1000;
  if (handle === queryHandle) return 950;
  if (handle.startsWith(queryHandle) && queryHandle) return 850;
  if (name === normalizedQuery) return 800;
  if (name.startsWith(normalizedQuery)) return 700;
  const haystack = searchableText(profile);
  if (haystack.includes(normalizedQuery)) return 500;
  const terms = normalizedQuery.split(" ").filter(Boolean);
  if (terms.length && terms.every(term => haystack.includes(term))) return 350;
  return 0;
}

/**
 * Searches only an already-authorized local directory snapshot.
 * It never performs network discovery and never indexes contact secrets.
 */
export function searchProfiles(profiles, query, options = {}) {
  const raw = String(query ?? "").trim();
  if (!raw) return [];
  const normalized = normalizeSearchText(raw);
  if (!normalized) return [];
  const limit = Math.max(1, Math.min(Number(options.limit) || 20, 100));
  const results = [];
  const seen = new Set();

  for (const profile of profiles || []) {
    if (!profile || profile.visibility !== "public") continue;
    const validation = validatePublicProfile(profile);
    if (!validation.valid) continue;
    const safeProfile = buildPublicDirectoryRecord(profile);
    if (seen.has(safeProfile.id)) continue;
    seen.add(safeProfile.id);
    const score = scoreProfile(safeProfile, raw, normalized);
    if (score > 0) results.push({ profile: safeProfile, score });
  }

  return results
    .sort((a, b) => b.score - a.score ||
      normalizeSearchText(a.profile.displayName).localeCompare(normalizeSearchText(b.profile.displayName)) ||
      String(a.profile.id).localeCompare(String(b.profile.id)))
    .slice(0, limit)
    .map(({ profile, score }) => ({ ...profile, matchScore: score }));
}

function safePublicUrl(value) {
  if (typeof value !== "string" || !value.trim()) return undefined;
  try {
    const url = new URL(value);
    return url.protocol === "https:" || url.protocol === "http:" ? url.href : undefined;
  } catch {
    return undefined;
  }
}

export function buildPublicDirectoryRecord(profile) {
  const check = validatePublicProfile(profile);
  if (!check.valid) throw new TypeError(check.reason);
  return Object.freeze({
    id: profile.id,
    handle: check.handle,
    displayName: profile.displayName.trim(),
    headline: String(profile.headline || "").slice(0, 180),
    summary: String(profile.summary || "").slice(0, 600),
    location: profile.location?.visibility === "public" ? { label: String(profile.location.label || "").slice(0, 100) } : undefined,
    organization: String(profile.organization || "").slice(0, 120),
    skills: Array.isArray(profile.skills) ? [...new Set(profile.skills.map(x => String(x).trim()).filter(Boolean))].slice(0, 30) : [],
    projects: Array.isArray(profile.projects) ? profile.projects.slice(0, 20).map(item => typeof item === "string" ? { title: item.slice(0, 120) } : ({ title: String(item.title || "").slice(0, 120), url: item.visibility === "public" ? safePublicUrl(item.url) : undefined })) : [],
    visibility: "public",
    updatedAt: profile.updatedAt || null
  });
}
