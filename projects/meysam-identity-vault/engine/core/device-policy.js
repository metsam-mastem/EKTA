/**
 * Conservative, pure device policy.
 * Inputs are hints, not a device fingerprint. Missing values never imply high capability.
 */

export const DEVICE_TIER = Object.freeze({
  CONSTRAINED: "tier-0",
  MOBILE_BASELINE: "tier-1",
  CAPABLE_MOBILE: "tier-2",
  WORKSTATION: "tier-3",
  ACCELERATED: "tier-4"
});

export function classifyDevice({ memoryGiB, logicalCores, platform = "unknown" } = {}) {
  const memory = Number.isFinite(memoryGiB) && memoryGiB > 0 ? memoryGiB : 0;
  const cores = Number.isFinite(logicalCores) && logicalCores > 0 ? logicalCores : 0;
  if (memory >= 32 && cores >= 12) return DEVICE_TIER.ACCELERATED;
  if (memory >= 16 && cores >= 8) return DEVICE_TIER.WORKSTATION;
  if (memory >= 8 && cores >= 6) return DEVICE_TIER.CAPABLE_MOBILE;
  if (memory >= 4 && cores >= 4) return DEVICE_TIER.MOBILE_BASELINE;
  return DEVICE_TIER.CONSTRAINED;
}

const BUDGETS = Object.freeze({
  [DEVICE_TIER.CONSTRAINED]: Object.freeze({ maxBatchItems: 25, maxInputBytes: 256_000, allowLocalModel: false }),
  [DEVICE_TIER.MOBILE_BASELINE]: Object.freeze({ maxBatchItems: 100, maxInputBytes: 1_000_000, allowLocalModel: false }),
  [DEVICE_TIER.CAPABLE_MOBILE]: Object.freeze({ maxBatchItems: 250, maxInputBytes: 4_000_000, allowLocalModel: false }),
  [DEVICE_TIER.WORKSTATION]: Object.freeze({ maxBatchItems: 1000, maxInputBytes: 16_000_000, allowLocalModel: true }),
  [DEVICE_TIER.ACCELERATED]: Object.freeze({ maxBatchItems: 5000, maxInputBytes: 64_000_000, allowLocalModel: true })
});

export function getExecutionBudget(device = {}) {
  const tier = classifyDevice(device);
  return Object.freeze({
    tier,
    ...BUDGETS[tier],
    platform: typeof device.platform === "string" ? device.platform : "unknown",
    modelPolicy: "disabled-until-explicit-install-and-runtime-check"
  });
}

export function canRunLocalModel({ budget, modelInstalled = false, userOptIn = false, estimatedPeakMemoryGiB = Infinity } = {}) {
  if (!budget || budget.allowLocalModel !== true) return false;
  if (modelInstalled !== true || userOptIn !== true) return false;
  if (!Number.isFinite(estimatedPeakMemoryGiB) || estimatedPeakMemoryGiB <= 0) return false;
  return estimatedPeakMemoryGiB <= 2;
}
