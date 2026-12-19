import assert from "node:assert/strict";
import { assessClaimEvidence, findClaimConflicts, projectClaimForAudience, transitionClaimStatus, validateMivClaim, validateClaimsBackup } from "../engine/identity/claims.js";

const claim = {
  id: "MIV-CLM-0001", text: "Completed embedded systems project", status: "EVIDENCE_ATTACHED",
  visibility: "PUBLIC", provenance: ["github:repo/commit"], evidence_ids: ["EKTA-EVT-000001"]
};
const review = {
  id: "EKTA-EVT-000001", evidence_type: "review", status: "PASS", subject_ids: [claim.id],
  source_revision: "a".repeat(40), environment: "Node 20 CI", method: "independent human review",
  observed_at: "2026-12-19T00:00:00.000Z", summary: "Reviewed exact source revision", reviewer: "reviewer:trusted"
};
assert.equal(validateMivClaim(claim).valid, true);
assert.equal(assessClaimEvidence(claim, []).eligibleForVerification, false);
assert.equal(assessClaimEvidence(claim, [review]).eligibleForVerification, false);
assert.equal(assessClaimEvidence(claim, [review], { trustedReviewers: ["reviewer:trusted"] }).eligibleForVerification, true);
assert.throws(() => transitionClaimStatus(claim, "VERIFIED", [review]), /review gate failed/);
const reviewed = transitionClaimStatus(claim, "REVIEWED", [review], { trustedReviewers: ["reviewer:trusted"], reviewedAt: "2026-12-19T01:00:00.000Z" });
assert.equal(reviewed.status, "REVIEWED");
assert.equal(transitionClaimStatus(reviewed, "VERIFIED", [review], { trustedReviewers: ["reviewer:trusted"] }).status, "VERIFIED");
assert.throws(() => transitionClaimStatus(claim, "VERIFIED", [review], { trustedReviewers: ["reviewer:trusted"] }), /not allowed/);

const conflicts = findClaimConflicts([
  { id: "a", subjectId: "person:1", predicate: "skillLevel", value: "beginner" },
  { id: "b", subjectId: "person:1", predicate: "skillLevel", value: "expert" },
  { id: "c", subjectId: "person:2", predicate: "skillLevel", value: "expert" }
]);
assert.equal(conflicts.length, 1);
assert.equal(conflicts[0].resolution, "HUMAN_DECISION_REQUIRED");
assert.equal(projectClaimForAudience({ ...claim, visibility: "OWNER" }, "public"), null);
assert.equal(projectClaimForAudience({ ...claim, visibility: "OWNER" }, "owner").provenance.length, 1);
assert.equal(projectClaimForAudience(claim, "public").provenance, undefined);
assert.equal(projectClaimForAudience({ ...claim, visibility: "SHARED" }, "shared").id, claim.id);

const backup = { schema: "miv-claims-export-v1", claims: [claim], evidence: [review] };
assert.equal(validateClaimsBackup(backup).valid, true);
assert.equal(validateClaimsBackup({ ...backup, evidence: [{ ...review, subject_ids: ["MIV-CLM-9999"] }] }).valid, false);
assert.equal(validateClaimsBackup({ ...backup, evidence: [review, review] }).valid, false);
assert.equal(validateClaimsBackup({ ...backup, claims: [{ ...claim, evidence_ids: ["missing"] }] }).valid, false);
assert.equal(validateClaimsBackup({ ...backup, claims: [{ ...claim, subjectId: "owner" }] }).valid, false);
assert.equal(validateClaimsBackup({ ...backup, claims: [null] }).valid, false);
assert.equal(validateClaimsBackup({ ...backup, evidence: [] }).valid, false);
console.log("MIV claim/evidence adapter PASS: schema boundary, evidence references, trusted review gate, lifecycle, conflict detection, audience projection and backup integrity");
