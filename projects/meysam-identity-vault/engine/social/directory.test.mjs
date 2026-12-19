import assert from "node:assert/strict";
import { buildPublicDirectoryRecord, normalizeHandle, normalizeSearchText, searchProfiles, validatePublicProfile } from "./directory.js";

const profiles = [
  { id: "miv:person-001", handle: "meysam.dev", displayName: "Meysam", headline: "Systems Engineer", summary: "Local-first systems", organization: "EKTA", skills: ["Embedded", "AI"], visibility: "public" },
  { id: "miv:person-002", handle: "sara.design", displayName: "Sara Design", headline: "Product Designer", skills: ["UX", "Typography"], visibility: "public" },
  { id: "miv:person-003", handle: "private.user", displayName: "Private User", headline: "Hidden", visibility: "private" },
  { id: "miv:person-004", handle: "ali.embedded", displayName: "Ali", headline: "Embedded Engineer", skills: ["AVR", "PCB"], visibility: "public" }
];

assert.equal(normalizeHandle("@Meysam.Dev@local.example"), "meysam.dev");
assert.equal(normalizeSearchText("ي ك"), "ی ک");
assert.equal(validatePublicProfile(profiles[0]).valid, true);
assert.equal(validatePublicProfile(profiles[2]).valid, false);
assert.equal(searchProfiles(profiles, "miv:person-001")[0].handle, "meysam.dev");
assert.equal(searchProfiles(profiles, "@sara")[0].id, "miv:person-002");
assert.equal(searchProfiles(profiles, "@sara.design@community.example")[0].id, "miv:person-002");
assert.equal(searchProfiles(profiles, "embedded").length, 2);
assert.equal(searchProfiles(profiles, "embedded")[0].id, "miv:person-004");
assert.equal(searchProfiles(profiles, "private.user").length, 0);
assert.equal(searchProfiles([{ ...profiles[2], isOwnProfile: true }], "private.user", { viewerRole: "owner" }).length, 0);
assert.equal(searchProfiles(profiles, "ali.embedded")[0].id, "miv:person-004");
assert.equal(searchProfiles(profiles, "").length, 0);
assert.equal(searchProfiles(profiles, "engineer", { limit: 1 }).length, 1);

const publicRecord = buildPublicDirectoryRecord({
  ...profiles[0], email: "private@example.invalid", phone: "+000000000",
  location: { label: "Private exact address", visibility: "private" },
  projects: [{ title: "Secret project", visibility: "private", url: "https://private.invalid" }]
});
assert.equal("email" in publicRecord, false);
assert.equal("phone" in publicRecord, false);
const unsafeUrlRecord = buildPublicDirectoryRecord({ ...profiles[0], projects: [{ title: "unsafe", url: "javascript:alert(1)", visibility: "public" }] });
assert.equal(unsafeUrlRecord.projects[0].url, undefined);
const searchProjection = searchProfiles([{ ...profiles[0], email: "private@example.invalid", phone: "+000000000" }], "meysam")[0];
assert.equal("email" in searchProjection, false);
assert.equal("phone" in searchProjection, false);
assert.equal(publicRecord.location, undefined);
assert.equal(publicRecord.projects[0].url, undefined);

console.log("MIV social directory PASS: stable ID, handle, Persian normalization, skill search, privacy filtering and public projection");
