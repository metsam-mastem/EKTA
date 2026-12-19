import assert from "node:assert/strict";
import { webcrypto } from "node:crypto";
import { exportNetworkBackup, restoreNetworkBackup, NETWORK_STORES } from "./backup.js";

function memoryStore(seed = {}) {
  const data = Object.fromEntries(NETWORK_STORES.map(name => [name, [...(seed[name] || [])]]));
  return {
    data,
    async list(name, { limit = 100, afterId } = {}) {
      return data[name].filter(item => !afterId || item.id > afterId).sort((a,b)=>a.id.localeCompare(b.id)).slice(0, limit);
    },
    async putMany(records) {
      const next = Object.fromEntries(NETWORK_STORES.map(name => [name, [...data[name]]]));
      for (const [name, items] of Object.entries(records)) {
        const byId = new Map(next[name].map(item => [item.id, item]));
        for (const item of items) byId.set(item.id, structuredClone(item));
        next[name] = [...byId.values()];
        if (name === "profiles") {
          const handles = next[name].map(item => item.handle).filter(Boolean);
          assert.equal(new Set(handles).size, handles.length, "unique profile handles");
        }
      }
      for (const name of NETWORK_STORES) data[name] = next[name];
      return Object.fromEntries(NETWORK_STORES.map(name => [name, records[name]?.length || 0]));
    }
  };
}

const source = memoryStore({
  profiles: [{ id: "miv:person-001", handle: "meysam.dev", displayName: "Meysam", visibility: "private" }],
  posts: [{ id: "post-1", authorId: "miv:person-001", body: "Offline note", visibility: "private" }]
});
const backup = await exportNetworkBackup(source, { cryptoImpl: webcrypto, createdAt: "2026-12-19T00:00:00.000Z", maximumPerStore: 1 });
assert.equal(backup.records.profiles.length, 1);
await assert.rejects(() => exportNetworkBackup(memoryStore({ profiles: [{ id: "miv:one" }, { id: "miv:two" }] }), { cryptoImpl: webcrypto, maximumPerStore: 1 }), /limit exceeded/);
assert.equal(backup.records.profiles.length, 1);
assert.equal(backup.records.posts.length, 1);
const target = memoryStore();
const restored = await restoreNetworkBackup(target, backup, { cryptoImpl: webcrypto });
assert.equal(restored.profiles, 1);
assert.equal(target.data.profiles[0].handle, "meysam.dev");
assert.equal(target.data.posts[0].visibility, "private");

const timestampTampered = structuredClone(backup);
timestampTampered.createdAt = "2026-12-20T00:00:00.000Z";
await assert.rejects(() => restoreNetworkBackup(memoryStore(), timestampTampered, { cryptoImpl: webcrypto }), /integrity/);

const tampered = structuredClone(backup);
tampered.records.profiles[0].displayName = "Changed";
await assert.rejects(() => restoreNetworkBackup(memoryStore(), tampered, { cryptoImpl: webcrypto }), /integrity/);

const badProfile = structuredClone(backup);
badProfile.records.profiles[0].handle = "Meysam.Dev";
await assert.rejects(() => restoreNetworkBackup(memoryStore(), badProfile, { cryptoImpl: webcrypto }), /Invalid or non-normalized profile handle/);

const badDuplicate = structuredClone(backup);
badDuplicate.records.profiles.push({ ...badDuplicate.records.profiles[0], id: "miv:person-002" });
await assert.rejects(() => restoreNetworkBackup(memoryStore(), badDuplicate, { cryptoImpl: webcrypto }), /Duplicate profile handle/);

console.log("MIV backup PASS: export, atomic restore contract, checksum tamper detection and duplicate-handle rejection");
