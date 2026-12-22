/**
 * Runtime capability hints. Never transmit these values or use them as a fingerprint.
 * Browser memory is coarse and may be absent; unknown values are kept unknown.
 */
export async function detectRuntimeCapabilities({
  navigatorRef = globalThis.navigator,
  storageRef = globalThis.navigator?.storage
} = {}) {
  const memoryGiB = Number.isFinite(navigatorRef?.deviceMemory)
    ? navigatorRef.deviceMemory
    : undefined;
  const logicalCores = Number.isFinite(navigatorRef?.hardwareConcurrency)
    ? navigatorRef.hardwareConcurrency
    : undefined;
  let storage = null;
  try {
    if (storageRef?.estimate) {
      const estimate = await storageRef.estimate();
      storage = {
        quotaBytes: Number.isFinite(estimate.quota) ? estimate.quota : null,
        usageBytes: Number.isFinite(estimate.usage) ? estimate.usage : null
      };
    }
  } catch {
    storage = null;
  }
  return Object.freeze({
    memoryGiB,
    logicalCores,
    platform: typeof navigatorRef?.userAgent === "string" && /android/i.test(navigatorRef.userAgent)
      ? "android"
      : "web",
    online: navigatorRef?.onLine === true,
    storage,
    modelPolicy: "disabled-until-explicit-install-and-runtime-check"
  });
}
