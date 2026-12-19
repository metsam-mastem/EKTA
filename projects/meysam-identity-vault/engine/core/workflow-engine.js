/**
 * Small deterministic workflow runner.
 * Progress is stage-based. This in-memory adapter is intentionally replaceable
 * by a durable journal adapter; it never claims persistence across reloads.
 */

export class WorkflowCancelledError extends Error {
  constructor() {
    super("Workflow cancelled.");
    this.name = "WorkflowCancelledError";
  }
}

export function createWorkflowEngine({ onEvent = () => {} } = {}) {
  const active = new Map();

  function emit(job, type, details = {}) {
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
    onEvent(event);
    return event;
  }

  async function run({ id = globalThis.crypto?.randomUUID?.(), name, steps, input = {} }) {
    if (!id) throw new Error("A job id is required when crypto.randomUUID is unavailable.");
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
      state: "RUNNING",
      progress: 0,
      stepIndex: -1,
      startedAt: new Date().toISOString(),
      controller
    };
    active.set(id, job);
    let value = input;
    emit(job, "job.started");

    try {
      for (let index = 0; index < steps.length; index += 1) {
        if (controller.signal.aborted) throw new WorkflowCancelledError();
        const step = steps[index];
        job.stepIndex = index;
        emit(job, "step.started", { stepId: step.id, label: step.label || step.id });

        value = await step.run(value, {
          signal: controller.signal,
          jobId: id,
          stepIndex: index
        });

        if (controller.signal.aborted) throw new WorkflowCancelledError();
        job.progress = Math.round(((index + 1) / steps.length) * 100);
        emit(job, "step.completed", { stepId: step.id, label: step.label || step.id });
      }

      job.state = "SUCCEEDED";
      job.completedAt = new Date().toISOString();
      emit(job, "job.completed", { result: value });
      return { jobId: id, state: job.state, progress: 100, result: value };
    } catch (error) {
      const cancelled = error instanceof WorkflowCancelledError || controller.signal.aborted;
      job.state = cancelled ? "CANCELLED" : "FAILED";
      job.error = error instanceof Error ? error.message : String(error);
      emit(job, cancelled ? "job.cancelled" : "job.failed", { error: job.error });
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
