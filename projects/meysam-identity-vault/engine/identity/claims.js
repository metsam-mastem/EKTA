const CLAIM_ID = /^MIV-CLM-[0-9]{4,}$/;
const SHA40 = /^[a-f0-9]{40}$/;
const STATUSES = new Set(["DRAFT", "ASSERTED", "EVIDENCE_ATTACHED", "REVIEWED", "VERIFIED", "EXPIRED", "REVOKED"]);
const VISIBILITIES = new Set(["PUBLIC", "SHARED", "OWNER"]);
const TRANSITIONS = {
  DRAFT: new Set(["ASSERTED", "REVOKED"]),
  ASSERTED: new Set(["EVIDENCE_ATTACHED", "REVOKED"]),
  EVIDENCE_ATTACHED: new Set(["REVIEWED", "REVOKED"]),
  REVIEWED: new Set(["VERIFIED", "REVOKED"]),
  VERIFIED: new Set(["EXPIRED", "REVOKED"]),
  EXPIRED: new Set(["ASSERTED", "REVOKED"]),
  REVOKED: new Set()
};

const asArray = value => Array.isArray(value) ? value : [];
const normalizedValue = value => String(value ?? "").normalize("NFKC").trim().toLocaleLowerCase();

export function validateMivClaim(claim) {
  const errors = [];
  if (!claim || typeof claim !== "object" || Array.isArray(claim)) return { valid: false, errors: ["claim must be an object"] };
  if (!CLAIM_ID.test(claim.id ?? "")) errors.push("id must use the governed MIV-CLM namespace");
  if (typeof claim.text !== "string" || !claim.text.trim()) errors.push("text is required");
  if (!STATUSES.has(claim.status)) errors.push("unsupported claim status");
  if (!VISIBILITIES.has(claim.visibility)) errors.push("unsupported visibility");
  if (!Array.isArray(claim.provenance) || claim.provenance.some(item => typeof item !== "string" || !item.trim())) errors.push("provenance must be an array of non-empty strings");
  if (claim.evidence_ids !== undefined && (!Array.isArray(claim.evidence_ids) || claim.evidence_ids.some(id => typeof id !== "string" || !id.trim()))) errors.push("evidence_ids must be an array of non-empty IDs");
  return { valid: errors.length === 0, errors };
}

export function assessClaimEvidence(claim, evidenceRecords, { trustedReviewers = [] } = {}) {
  const validation = validateMivClaim(claim);
  if (!validation.valid) return { eligibleForVerification: false, reason: "INVALID_CLAIM", errors: validation.errors, linked: [], missing: asArray(claim?.evidence_ids) };
  const records = asArray(evidenceRecords);
  const byId = new Map(records.filter(item => item && typeof item.id === "string").map(item => [item.id, item]));
  const linked = asArray(claim.evidence_ids).map(id => byId.get(id)).filter(Boolean);
  const missing = asArray(claim.evidence_ids).filter(id => !byId.has(id));
  const usable = linked.filter(item =>
    item.status === "PASS" &&
    Array.isArray(item.subject_ids) && item.subject_ids.includes(claim.id) &&
    SHA40.test(item.source_revision ?? "") &&
    typeof item.method === "string" && item.method.trim() &&
    typeof item.environment === "string" && item.environment.trim() &&
    typeof item.observed_at === "string" && !Number.isNaN(Date.parse(item.observed_at))
  );
  const trustedReview = usable.some(item =>
    item.evidence_type === "review" &&
    typeof item.reviewer === "string" &&
    trustedReviewers.includes(item.reviewer)
  );
  const eligible = usable.length > 0 && trustedReview;
  return {
    eligibleForVerification: eligible,
    reason: eligible ? "TRUSTED_REVIEW_EVIDENCE_PRESENT" : missing.length ? "EVIDENCE_REFERENCE_MISSING" : usable.length ? "TRUSTED_HUMAN_REVIEW_REQUIRED" : "PASS_EVIDENCE_REQUIRED",
    linkedEvidenceCount: linked.length,
    usableEvidenceCount: usable.length,
    missing,
    failedOrInsufficient: linked.filter(item => !usable.includes(item)).map(item => item.id)
  };
}

export function transitionClaimStatus(claim, nextStatus, evidenceRecords, options = {}) {
  const validation = validateMivClaim(claim);
  if (!validation.valid) throw new TypeError("Invalid MIV claim: " + validation.errors.join("; "));
  if (!STATUSES.has(nextStatus)) throw new TypeError("Unsupported target status");
  if (!TRANSITIONS[claim.status]?.has(nextStatus)) throw new Error(`Transition ${claim.status} -> ${nextStatus} is not allowed`);
  if (nextStatus === "EVIDENCE_ATTACHED" && !asArray(claim.evidence_ids).length) throw new Error("At least one evidence reference is required");
  if (nextStatus === "REVIEWED" || nextStatus === "VERIFIED") {
    const assessment = assessClaimEvidence(claim, evidenceRecords, options);
    if (!assessment.eligibleForVerification) throw new Error("Claim review gate failed: " + assessment.reason);
  }
  return { ...claim, status: nextStatus, reviewed_at: nextStatus === "REVIEWED" || nextStatus === "VERIFIED" ? (options.reviewedAt ?? new Date().toISOString()) : claim.reviewed_at ?? null };
}

export function findClaimConflicts(claims) {
  const groups = new Map();
  for (const claim of asArray(claims)) {
    if (!claim || typeof claim.subjectId !== "string" || typeof claim.predicate !== "string") continue;
    const key = claim.subjectId + "::" + claim.predicate;
    if (!groups.has(key)) groups.set(key, []);
    groups.get(key).push(claim);
  }
  return [...groups.entries()].flatMap(([key, records]) => {
    const values = new Set(records.map(record => normalizedValue(record.value)));
    if (values.size < 2) return [];
    return [{ key, subjectId: records[0].subjectId, predicate: records[0].predicate, claimIds: records.map(record => record.id), values: [...values], resolution: "HUMAN_DECISION_REQUIRED" }];
  });
}

export function projectClaimForAudience(claim, audience = "public") {
  if (!validateMivClaim(claim).valid) return null;
  const allowed = claim.visibility === "PUBLIC" ||
    (claim.visibility === "SHARED" && ["shared", "owner"].includes(audience)) ||
    (claim.visibility === "OWNER" && audience === "owner");
  if (!allowed) return null;
  return {
    id: claim.id,
    text: claim.text,
    status: claim.status,
    visibility: claim.visibility,
    evidenceCount: asArray(claim.evidence_ids).length,
    ...(audience === "owner" ? { provenance: [...asArray(claim.provenance)], evidence_ids: [...asArray(claim.evidence_ids)] } : {})
  };
}
