const FORMAT = "miv-network-backup";
const VERSION = 1;
export const NETWORK_STORES = Object.freeze(["profiles", "connections", "follows", "blocks", "posts", "events"]);

function stablePayload(records, createdAt) {
  const ordered = {};
  for (const store of NETWORK_STORES) {
    ordered[store] = [...(records[store] || [])].sort((a, b) => String(a.id).localeCompare(String(b.id)));
  }
  return { format: FORMAT, version: VERSION, createdAt, records: ordered };
}
async function sha256(value, cryptoImpl) {
  if (!cryptoImpl?.subtle?.digest) throw new Error("WebCrypto is required for backup integrity checks");
  const bytes = new TextEncoder().encode(value);
  const digest = await cryptoImpl.subtle.digest("SHA-256", bytes);
  return Array.from(new Uint8Array(digest), byte => byte.toString(16).padStart(2, "0")).join("");
}
async function readAll(store, name, maximum) {
  const output = [];
  let afterId;
  while (output.length < maximum) {
    const page = await store.list(name, { limit: Math.min(500, maximum - output.length), afterId });
    output.push(...page);
    if (page.length < 500) break;
    afterId = page.at(-1)?.id;
    if (!afterId) break;
  }
  if (output.length >= maximum) {
    const extra = await store.list(name, { limit: 1, afterId: output.at(-1)?.id });
    if (extra.length) throw new Error("Backup record limit exceeded for " + name);
  }
  return output;
}

export async function exportNetworkBackup(store, { cryptoImpl = globalThis.crypto, createdAt = new Date().toISOString(), maximumPerStore = 5000 } = {}) {
  const records = {};
  for (const name of NETWORK_STORES) records[name] = await readAll(store, name, maximumPerStore);
  const payload = stablePayload(records, createdAt);
  const checksum = await sha256(JSON.stringify(payload), cryptoImpl);
  return { ...payload, createdAt, checksum, checksumAlgorithm: "SHA-256" };
}

export async function restoreNetworkBackup(store, backup, { cryptoImpl = globalThis.crypto, maximumPerStore = 5000 } = {}) {
  if (!backup || backup.format !== FORMAT || backup.version !== VERSION) throw new TypeError("Unsupported MIV network backup format or version");
  if (backup.checksumAlgorithm !== "SHA-256" || typeof backup.checksum !== "string") throw new TypeError("Backup checksum metadata is missing");
  if (typeof backup.createdAt !== "string" || !Number.isFinite(Date.parse(backup.createdAt))) throw new TypeError("Backup creation timestamp is invalid");
  const records = backup.records;
  if (!records || typeof records !== "object" || Array.isArray(records)) throw new TypeError("Backup records are invalid");
  const extraStores = Object.keys(records).filter(name => !NETWORK_STORES.includes(name));
  if (extraStores.length) throw new TypeError("Unknown backup stores: " + extraStores.join(", "));
  const normalized = {};
  for (const name of NETWORK_STORES) {
    const items = records[name];
    if (!Array.isArray(items) || items.length > maximumPerStore) throw new TypeError("Invalid or oversized backup store: " + name);
    const ids = new Set();
    const handles = new Set();
    for (const item of items) {
      if (!item || typeof item.id !== "string" || !item.id || ids.has(item.id)) throw new TypeError("Missing or duplicate record id in " + name);
      ids.add(item.id);
      if (name === "profiles") {
        if (!/^miv:[a-z0-9][a-z0-9._:-]{2,127}$/i.test(item.id)) throw new TypeError("Invalid MIV profile id in backup");
        if (typeof item.handle !== "string" || !/^[a-z0-9][a-z0-9._-]{1,28}[a-z0-9]$/.test(item.handle)) throw new TypeError("Invalid or non-normalized profile handle in backup");
        if (typeof item.displayName !== "string" || !item.displayName.trim()) throw new TypeError("Profile display name is required in backup");
        if (!["public", "private"].includes(item.visibility)) throw new TypeError("Invalid profile visibility in backup");
        const handle = item.handle;
        if (handles.has(handle)) throw new TypeError("Duplicate profile handle in backup: " + handle);
        handles.add(handle);
      }
    }
    normalized[name] = items;
  }
  const payload = stablePayload(normalized, backup.createdAt);
  const expected = await sha256(JSON.stringify(payload), cryptoImpl);
  if (expected !== backup.checksum) throw new Error("Backup integrity check failed; no data was restored");
  if (typeof store.putMany !== "function") throw new Error("Storage adapter does not support atomic restore");
  // One multi-store IndexedDB transaction: a uniqueness/storage error aborts the whole restore.
  return store.putMany(normalized);
}
