import assert from "node:assert/strict";
import {
  canDiscoverProfile, canViewConnectionDetails, canViewPost, createBlock,
  createConnectionRequest, createFollow, createProfessionalPost, isBlockedBetween,
  transitionConnection
} from "./relationships.js";

const a = "miv:person-001";
const b = "miv:person-002";
const c = "miv:person-003";
const request = createConnectionRequest({ id: "connection-1", from: a, to: b, createdAt: "2026-01-01T00:00:00.000Z" });
assert.equal(request.state, "PENDING");
assert.throws(() => createConnectionRequest({ id: "x", from: a, to: a }), /yourself/);
assert.throws(() => transitionConnection(request, a, "accept"), /recipient/);
const accepted = transitionConnection(request, b, "accept", "2026-01-02T00:00:00.000Z");
assert.equal(accepted.state, "ACCEPTED");
assert.equal(canViewConnectionDetails(a, accepted), true);
assert.equal(canViewConnectionDetails(c, accepted), false);
assert.throws(() => transitionConnection(accepted, b, "decline"), /pending/);
assert.equal(transitionConnection(accepted, a, "remove").state, "REMOVED");
assert.throws(() => transitionConnection(request, c, "cancel"), /requester/);

const follow = createFollow({ followerId: a, followedId: b });
assert.equal(follow.followerId, a);
assert.throws(() => createFollow({ followerId: a, followedId: a }), /yourself/);

const block = createBlock({ blockerId: a, blockedId: b });
assert.equal(isBlockedBetween(a, b, [block]), true);
const reverseBlock = createBlock({ blockerId: b, blockedId: a });
assert.notEqual(block.id, reverseBlock.id);
assert.equal(isBlockedBetween(a, b, [block, reverseBlock]), true);
assert.equal(canDiscoverProfile({ viewerId: a, profile: { id: b, visibility: "public" }, blocks: [block] }), false);
assert.equal(canDiscoverProfile({ viewerId: a, profile: { id: b, visibility: "private" } }), false);

const post = createProfessionalPost({ id: "post-1", authorId: a, body: "Built a local-first tool", visibility: "connections", kind: "project" });
assert.equal(canViewPost({ viewerId: b, post }), false);
assert.equal(canViewPost({ viewerId: b, post, acceptedConnections: [accepted] }), true);
assert.equal(canViewPost({ viewerId: c, post, acceptedConnections: [accepted] }), false);
assert.equal(canViewPost({ viewerId: a, post }), true);
assert.throws(() => createProfessionalPost({ id: "bad", authorId: a, body: " ", visibility: "public" }), /1–5000/);
assert.throws(() => createProfessionalPost({ id: "bad", authorId: a, body: "x", visibility: "world" }), /visibility/);
assert.equal(canViewPost({ viewerId: b, post, acceptedConnections: [accepted], blocks: [block] }), false);

console.log("MIV relationship domain PASS: connection state transitions, follow, block, profile discovery and post visibility");
