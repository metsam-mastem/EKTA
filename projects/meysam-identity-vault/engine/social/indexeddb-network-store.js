const DB_VERSION = 1;
const STORES = ["profiles", "connections", "follows", "blocks", "posts", "events"];

function requestResult(request) {
  return new Promise((resolve, reject) => {
    request.onsuccess = () => resolve(request.result);
    request.onerror = () => reject(request.error || new Error("IndexedDB request failed"));
  });
}
function transactionDone(transaction) {
  return new Promise((resolve, reject) => {
    transaction.oncomplete = () => resolve();
    transaction.onabort = () => reject(transaction.error || new Error("IndexedDB transaction aborted"));
    transaction.onerror = () => reject(transaction.error || new Error("IndexedDB transaction failed"));
  });
}

/**
 * Small IndexedDB repository for local network data.
 * It stores only caller-provided records; callers must apply visibility and
 * authorization rules before reading or exporting records. IndexedDB is not encrypted.
 */
export function openLocalNetworkStore({ indexedDB = globalThis.indexedDB, name = "miv-network", version = DB_VERSION } = {}) {
  if (!indexedDB) return Promise.reject(new Error("IndexedDB is unavailable in this runtime"));
  return new Promise((resolve, reject) => {
    const request = indexedDB.open(name, version);
    request.onupgradeneeded = () => {
      const db = request.result;
      for (const store of STORES) {
        if (!db.objectStoreNames.contains(store)) {
          const objectStore = db.createObjectStore(store, { keyPath: "id" });
          if (store === "profiles") objectStore.createIndex("handle", "handle", { unique: true });
          if (store === "connections") {
            objectStore.createIndex("from", "from", { unique: false });
            objectStore.createIndex("to", "to", { unique: false });
          }
          if (store === "posts") objectStore.createIndex("authorId", "authorId", { unique: false });
        }
      }
    };
    request.onerror = () => reject(request.error || new Error("Unable to open MIV network database"));
    request.onsuccess = () => resolve(createStoreApi(request.result));
    request.onblocked = () => reject(new Error("MIV network database upgrade is blocked by another open tab"));
  });
}

function createStoreApi(db) {
  function assertStore(store) {
    if (!STORES.includes(store)) throw new TypeError("Unknown MIV store: " + store);
  }
  async function put(store, record) {
    assertStore(store);
    if (!record || typeof record.id !== "string" || !record.id) throw new TypeError("Record requires a stable id");
    const tx = db.transaction(store, "readwrite");
    const done = transactionDone(tx);
    tx.objectStore(store).put(structuredClone(record));
    await done;
    return record;
  }
  async function get(store, id) {
    assertStore(store);
    const tx = db.transaction(store, "readonly");
    return requestResult(tx.objectStore(store).get(id));
  }
  async function list(store, { limit = 100, afterId } = {}) {
    assertStore(store);
    const cap = Math.max(1, Math.min(Number(limit) || 100, 500));
    const tx = db.transaction(store, "readonly");
    const source = tx.objectStore(store);
    const output = [];
    await new Promise((resolve, reject) => {
      const request = source.openCursor();
      request.onerror = () => reject(request.error || new Error("Cursor failed"));
      request.onsuccess = () => {
        const cursor = request.result;
        if (!cursor || output.length >= cap) return resolve();
        if (!afterId || String(cursor.key) > String(afterId)) output.push(cursor.value);
        cursor.continue();
      };
    });
    return output;
  }
  async function putMany(recordsByStore) {
    const entries = Object.entries(recordsByStore || {});
    for (const [store, records] of entries) {
      assertStore(store);
      if (!Array.isArray(records)) throw new TypeError("Batch records must be arrays");
      for (const record of records) {
        if (!record || typeof record.id !== "string" || !record.id) throw new TypeError("Every record requires a stable id");
      }
    }
    const names = entries.map(([store]) => store);
    if (!names.length) return {};
    const tx = db.transaction(names, "readwrite");
    const done = transactionDone(tx);
    const counts = {};
    for (const [store, records] of entries) {
      const objectStore = tx.objectStore(store);
      for (const record of records) objectStore.put(structuredClone(record));
      counts[store] = records.length;
    }
    await done;
    return counts;
  }
  async function remove(store, id) {
    assertStore(store);
    const tx = db.transaction(store, "readwrite");
    const done = transactionDone(tx);
    tx.objectStore(store).delete(id);
    await done;
    return true;
  }
  async function close() { db.close(); }
  return Object.freeze({ put, putMany, get, list, remove, close });
}
