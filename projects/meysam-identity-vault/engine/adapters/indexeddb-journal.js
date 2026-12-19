/**
 * Native IndexedDB journal adapter for ELPE.
 * No third-party dependency. Stores metadata/events/artifacts locally.
 * This is persistence, not encryption: sensitive records need an encrypted
 * platform adapter before production multi-user use.
 */

const DB_NAME = "miv-elpe";
const DB_VERSION = 1;

function requestResult(request) {
  return new Promise((resolve, reject) => {
    request.onsuccess = () => resolve(request.result);
    request.onerror = () => reject(request.error || new Error("IndexedDB request failed."));
  });
}

function transactionDone(transaction) {
  return new Promise((resolve, reject) => {
    transaction.oncomplete = () => resolve();
    transaction.onabort = () => reject(transaction.error || new Error("IndexedDB transaction aborted."));
    transaction.onerror = () => reject(transaction.error || new Error("IndexedDB transaction failed."));
  });
}

export function createIndexedDbJournal({ indexedDB = globalThis.indexedDB, databaseName = DB_NAME } = {}) {
  if (!indexedDB) throw new Error("IndexedDB is unavailable in this runtime.");
  let databasePromise;

  function open() {
    if (!databasePromise) {
      databasePromise = new Promise((resolve, reject) => {
        const request = indexedDB.open(databaseName, DB_VERSION);
        request.onupgradeneeded = () => {
          const db = request.result;
          if (!db.objectStoreNames.contains("jobs")) {
            const jobs = db.createObjectStore("jobs", { keyPath: "id" });
            jobs.createIndex("updatedAt", "updatedAt");
            jobs.createIndex("state", "state");
          }
          if (!db.objectStoreNames.contains("events")) {
            const events = db.createObjectStore("events", { keyPath: "id" });
            events.createIndex("jobId", "jobId");
            events.createIndex("timestamp", "timestamp");
          }
          if (!db.objectStoreNames.contains("artifacts")) {
            const artifacts = db.createObjectStore("artifacts", { keyPath: "id" });
            artifacts.createIndex("jobId", "jobId");
          }
        };
        request.onsuccess = () => {
          const db = request.result;
          db.onversionchange = () => db.close();
          resolve(db);
        };
        request.onerror = () => reject(request.error || new Error("Could not open ELPE journal."));
        request.onblocked = () => reject(new Error("ELPE journal upgrade is blocked by another open tab."));
      }).catch((error) => {
        databasePromise = null;
        throw error;
      });
    }
    return databasePromise;
  }

  async function write(storeNames, operation) {
    const db = await open();
    const tx = db.transaction(storeNames, "readwrite");
    const done = transactionDone(tx);
    try {
      const result = operation(tx);
      await done;
      return result;
    } catch (error) {
      try { tx.abort(); } catch {}
      throw error;
    }
  }

  return Object.freeze({
    async createJob(job) {
      return write(["jobs"], (tx) => tx.objectStore("jobs").put({
        ...job,
        createdAt: job.createdAt || new Date().toISOString(),
        updatedAt: new Date().toISOString()
      }));
    },
    async updateJob(id, patch) {
      return write(["jobs"], (tx) => {
        const store = tx.objectStore("jobs");
        const request = store.get(id);
        request.onsuccess = () => {
          if (!request.result) {
            tx.abort();
            return;
          }
          store.put({ ...request.result, ...patch, updatedAt: new Date().toISOString() });
        };
      });
    },
    async appendEvent(event) {
      const id = event.jobId + ":" + event.timestamp + ":" + event.type + ":" + event.stepIndex;
      return write(["events"], (tx) => tx.objectStore("events").put({ ...event, id }));
    },
    async putArtifact(artifact) {
      if (!artifact || typeof artifact.id !== "string" || typeof artifact.jobId !== "string") {
        throw new TypeError("Artifact requires string id and jobId.");
      }
      return write(["artifacts"], (tx) => tx.objectStore("artifacts").put({
        ...artifact,
        updatedAt: new Date().toISOString()
      }));
    },
    async getJob(id) {
      const db = await open();
      const tx = db.transaction(["jobs"], "readonly");
      return requestResult(tx.objectStore("jobs").get(id));
    },
    async recoverInterrupted({ staleAfterMs = 24 * 60 * 60 * 1000 } = {}) {
      const rows = await this.listJobs({ limit: 500 });
      const cutoff = Date.now() - Math.max(60_000, staleAfterMs);
      const interrupted = rows.filter((job) =>
        job.state === "RUNNING" &&
        Number.isFinite(Date.parse(job.updatedAt)) &&
        Date.parse(job.updatedAt) < cutoff
      );
      for (const job of interrupted) await this.updateJob(job.id, {
        state: "INTERRUPTED",
        interruptedAt: new Date().toISOString(),
        recoveryReason: "No persisted progress update within the stale-job threshold."
      });
      return interrupted.length;
    },
    async listJobs({ limit = 50 } = {}) {
      const db = await open();
      const tx = db.transaction(["jobs"], "readonly");
      const rows = await requestResult(tx.objectStore("jobs").getAll());
      return rows.sort((a, b) => b.updatedAt.localeCompare(a.updatedAt)).slice(0, Math.max(1, limit));
    },
    async listEvents(jobId) {
      const db = await open();
      const tx = db.transaction(["events"], "readonly");
      const index = tx.objectStore("events").index("jobId");
      return requestResult(index.getAll(jobId));
    },
    async close() {
      if (!databasePromise) return;
      const db = await databasePromise;
      db.close();
      databasePromise = null;
    }
  });
}
