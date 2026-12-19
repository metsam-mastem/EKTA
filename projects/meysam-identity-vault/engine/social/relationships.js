const ID_RE = /^miv:[a-z0-9][a-z0-9._:-]{2,127}$/i;

function requireId(value, label) {
  if (!ID_RE.test(String(value || ""))) throw new TypeError(label + " must be a stable MIV id");
}
function pairKey(a, b) { return [a, b].sort().join("::"); }

/** Pure relationship rules. Persistence and authorization belong to the caller/server. */
export function createConnectionRequest({ id, from, to, createdAt = new Date().toISOString() }) {
  if (typeof id !== "string" || !id.trim()) throw new TypeError("connection id is required");
  requireId(from, "from");
  requireId(to, "to");
  if (from === to) throw new TypeError("You cannot connect to yourself");
  return { id, from, to, state: "PENDING", createdAt, respondedAt: null };
}

export function transitionConnection(connection, actorId, action, at = new Date().toISOString()) {
  if (!connection || !ID_RE.test(String(connection.from || "")) || !ID_RE.test(String(connection.to || ""))) {
    throw new TypeError("A valid connection is required");
  }
  if (connection.state !== "PENDING" && action !== "remove") throw new Error("Only pending requests can be answered");
  if (action === "accept" || action === "decline") {
    if (actorId !== connection.to) throw new Error("Only the recipient can answer this request");
    return { ...connection, state: action === "accept" ? "ACCEPTED" : "DECLINED", respondedAt: at };
  }
  if (action === "cancel") {
    if (actorId !== connection.from) throw new Error("Only the requester can cancel this request");
    return { ...connection, state: "CANCELLED", respondedAt: at };
  }
  if (action === "remove") {
    if (actorId !== connection.from && actorId !== connection.to) throw new Error("Only a participant can remove this connection");
    if (connection.state !== "ACCEPTED") throw new Error("Only accepted connections can be removed");
    return { ...connection, state: "REMOVED", respondedAt: at };
  }
  throw new TypeError("Unsupported connection action");
}

export function canViewConnectionDetails(viewerId, connection) {
  return Boolean(connection && (viewerId === connection.from || viewerId === connection.to) && connection.state === "ACCEPTED");
}

export function createFollow({ followerId, followedId, createdAt = new Date().toISOString() }) {
  requireId(followerId, "followerId");
  requireId(followedId, "followedId");
  if (followerId === followedId) throw new TypeError("You cannot follow yourself");
  return { id: followerId + "->" + followedId, followerId, followedId, createdAt };
}

export function createBlock({ blockerId, blockedId, reason = "user_choice", createdAt = new Date().toISOString() }) {
  requireId(blockerId, "blockerId");
  requireId(blockedId, "blockedId");
  if (blockerId === blockedId) throw new TypeError("You cannot block yourself");
  return { id: pairKey(blockerId, blockedId), blockerId, blockedId, reason: String(reason).slice(0, 80), createdAt };
}

export function isBlockedBetween(a, b, blocks = []) {
  return blocks.some(item =>
    (item.blockerId === a && item.blockedId === b) ||
    (item.blockerId === b && item.blockedId === a)
  );
}

export function canDiscoverProfile({ viewerId, profile, blocks = [] }) {
  if (!profile || profile.visibility !== "public") return false;
  if (viewerId && isBlockedBetween(viewerId, profile.id, blocks)) return false;
  return true;
}

export function createProfessionalPost({ id, authorId, body, visibility = "public", kind = "update", createdAt = new Date().toISOString() }) {
  if (typeof id !== "string" || !id.trim()) throw new TypeError("post id is required");
  requireId(authorId, "authorId");
  const content = String(body ?? "").trim();
  if (!content || content.length > 5000) throw new TypeError("Post body must contain 1–5000 characters");
  if (!["public", "connections", "private"].includes(visibility)) throw new TypeError("Invalid post visibility");
  if (!["update", "project", "article", "opportunity"].includes(kind)) throw new TypeError("Invalid post kind");
  return { id, authorId, body: content, visibility, kind, createdAt, editedAt: null, status: "published" };
}

export function canViewPost({ viewerId, post, acceptedConnections = [], blocks = [] }) {
  if (!post || post.status !== "published") return false;
  if (viewerId && isBlockedBetween(viewerId, post.authorId, blocks)) return false;
  if (post.visibility === "public") return true;
  if (!viewerId) return false;
  if (viewerId === post.authorId) return true;
  return post.visibility === "connections" && acceptedConnections.some(connection =>
    connection.state === "ACCEPTED" &&
    ((connection.from === viewerId && connection.to === post.authorId) ||
     (connection.to === viewerId && connection.from === post.authorId))
  );
}
