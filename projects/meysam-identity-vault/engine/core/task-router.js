/**
 * ELPE task router.
 * Deterministic-first policy. No network access and no provider secrets here.
 */

export const LANE = Object.freeze({
  DETERMINISTIC: "deterministic",
  LOCAL_MODEL: "local-model",
  REMOTE_MODEL: "remote-model",
  HUMAN: "human-review"
});

const TASK_POLICIES = Object.freeze({
  "text.stats": { lane: LANE.DETERMINISTIC, sensitiveSafe: true },
  "text.normalize": { lane: LANE.DETERMINISTIC, sensitiveSafe: true },
  "json.validate": { lane: LANE.DETERMINISTIC, sensitiveSafe: true },
  "resume.render": { lane: LANE.DETERMINISTIC, sensitiveSafe: true },
  "document.extract": { lane: LANE.LOCAL_MODEL, sensitiveSafe: true },
  "semantic.classify": { lane: LANE.LOCAL_MODEL, sensitiveSafe: true },
  "creative.storyboard": { lane: LANE.LOCAL_MODEL, sensitiveSafe: true },
  "external.research": { lane: LANE.REMOTE_MODEL, sensitiveSafe: false },
  "publish.profile": { lane: LANE.HUMAN, sensitiveSafe: false }
});

export function classifyTask(task) {
  if (!task || typeof task.type !== "string") {
    throw new TypeError("Task must include a string type.");
  }
  const policy = TASK_POLICIES[task.type];
  if (!policy) {
    return {
      taskType: task.type,
      lane: LANE.HUMAN,
      reason: "Unknown task type: require explicit review or a registered policy.",
      requiresApproval: true
    };
  }
  return {
    taskType: task.type,
    lane: policy.lane,
    reason: policy.lane === LANE.DETERMINISTIC
      ? "A deterministic operation can solve this without model inference."
      : "Selected by task policy; verify capability and privacy before execution.",
    requiresApproval: policy.lane === LANE.HUMAN,
    sensitiveDataAllowed: policy.sensitiveSafe
  };
}

export function chooseExecutionLane(task, capabilities = {}) {
  const decision = classifyTask(task);
  if (decision.lane === LANE.DETERMINISTIC || decision.lane === LANE.HUMAN) {
    return decision;
  }

  if (task.sensitive === true && decision.lane === LANE.REMOTE_MODEL) {
    return {
      ...decision,
      lane: capabilities.localModel ? LANE.LOCAL_MODEL : LANE.HUMAN,
      reason: "Sensitive input cannot be sent remotely by default."
    };
  }

  if (decision.lane === LANE.LOCAL_MODEL && !capabilities.localModel) {
    return {
      ...decision,
      lane: capabilities.remoteModel && task.allowRemote === true
        ? LANE.REMOTE_MODEL
        : LANE.HUMAN,
      reason: "Local model unavailable; remote use requires explicit opt-in."
    };
  }

  if (decision.lane === LANE.REMOTE_MODEL && task.allowRemote !== true) {
    return {
      ...decision,
      lane: capabilities.localModel ? LANE.LOCAL_MODEL : LANE.HUMAN,
      reason: "Remote inference was not explicitly enabled."
    };
  }

  return decision;
}
