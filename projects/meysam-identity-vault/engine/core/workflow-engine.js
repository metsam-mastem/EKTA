/**
 * Deterministic workflow runner with optional persistence adapter.
 * Durable job metadata/events are stored; raw input/output are NOT persisted
 * unless the caller explicitly writes an artifact through a separate adapter.
 */

export class WorkflowCancelledError extends Error {
  constructor() {
    super("Workflow cancelled.");
    this.name = "WorkflowCancelledError";
  }
}

function createId() {
  return globalThis.crypto?.randomUUID?.() ||
    "job-" + Date.now().toString(36) + "-" + Math.random().toString(36).slice(2, 10);
}

export function createWorkflowEngine({ onEvent = () => {}, journal = null } = {}) {
  const active = new Map();

  async function emit(job, type, details = {}) {
    const event = {
      jobId: job.id,
      type,
      state: job.state,
      progress: job.progress,
      stepIndex: job.stepIndex,
      totalSteps: job.steps.length,
      timestamp: new Date().toISOString(),
      ...details
    };
    if (journal?.appendEvent) await journal.appendEvent(event);
    onEvent(event);
    return event;
  }

  async function run({ id = createId(), name, steps, input = {} }) {
    if (!id) throw new Error("A job id is required.");
    if (!Array.isArray(steps) || steps.length === 0) {
      throw new TypeError("Workflow requires at least one step.");
    }
    for (const step of steps) {
      if (!step || typeof step.id !== "string" || typeof step.run !== "function") {
        throw new TypeError("Every workflow step requires a string id and a run function.");
      }
    }
    if (active.has(id)) throw new Error(`Job already active: ${id}`);

    const controller = new AbortController();
    const job = {
      id,
      name: name || "Untitled workflow",
      steps,
      stepIds: steps.map((step) => step.id),
      state: "RUNNING",
      progress: 0,
      stepIndex: -1,
      startedAt: new Date().toISOString(),
      controller
    };
    active.set(id, job);
    let value = input;

    try {
      if (journal?.createJob) {
        await journal.createJob({
          id,
          name: job.name,
          stepIds: job.stepIds,
          state: job.state,
          progress: job.progress,
          stepIndex: job.stepIndex,
          startedAt: job.startedAt
        });
      }
      await emit(job, "job.started");

      for (let index = 0; index < steps.length; index += 1) {
        if (controller.signal.aborted) throw new WorkflowCancelledError();
        const step = steps[index];
        job.stepIndex = index;
        await emit(job, "step.started", { stepId: step.id, label: step.label || step.id });

        value = await step.run(value, {
          signal: controller.signal,
          jobId: id,
          stepIndex: index
        });

        if (controller.signal.aborted) throw new WorkflowCancelledError();
        job.progress = Math.round(((index + 1) / steps.length) * 100);
        if (journal?.updateJob) await journal.updateJob(id, {
          progress: job.progress,
          stepIndex: index
        });
        await emit(job, "step.completed", { stepId: step.id, label: step.label || step.id });
      }

      job.state = "SUCCEEDED";
      job.completedAt = new Date().toISOString();
      if (journal?.updateJob) await journal.updateJob(id, {
        state: job.state,
        progress: 100,
        completedAt: job.completedAt
      });
      await emit(job, "job.completed");
      return { jobId: id, state: job.state, progress: 100, result: value };
    } catch (error) {
      const cancelled = error instanceof WorkflowCancelledError || controller.signal.aborted;
      job.state = cancelled ? "CANCELLED" : "FAILED";
      job.error = error instanceof Error ? error.message : String(error);
      if (journal?.updateJob && await journal.getJob?.(id)) {
        await journal.updateJob(id, {
          state: job.state,
          error: job.error,
          failedAt: new Date().toISOString()
        }).catch(() => {});
      }
      await emit(job, cancelled ? "job.cancelled" : "job.failed", { error: job.error }).catch(() => {});
      throw error;
    } finally {
      active.delete(id);
    }
  }

  function cancel(id) {
    const job = active.get(id);
    if (!job) return false;
    job.controller.abort();
    return true;
  }

  function listActive() {
    return [...active.values()].map(({ controller, steps, ...job }) => ({
      ...job,
      totalSteps: steps.length
    }));
  }

  return { run, cancel, listActive };
}
