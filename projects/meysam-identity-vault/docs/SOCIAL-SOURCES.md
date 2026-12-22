# Social network source register

Reviewed 2026-12-19.

| Source | License / protocol | Useful capability | MIV use |
|---|---|---|---|
| GoToSocial — https://github.com/superseriousbusiness/gotosocial | AGPL-3.0 / ActivityPub | Lightweight Go server, Mastodon-compatible API, SQLite | Optional federation gateway; review AGPL deployment implications before code reuse |
| Mastodon — https://github.com/mastodon/mastodon | AGPL-3.0 / ActivityPub | Mature API, moderation, follows, timeline | API interoperability and moderation reference |
| Friendica — https://github.com/Friendica/Friendica | AGPL-3.0 / ActivityPub and other protocols | Broad social platform | Evaluate for ready-made community deployment |
| Hubzilla — https://github.com/Hubzilla/Hubzilla | MIT (verify exact upstream license at pinned revision) | Identity-centric channels and access controls | Conceptual research; verify license before any code reuse |
| Yjs — https://github.com/yjs/yjs | MIT | Offline collaborative documents | Optional co-editing only |
| SQLite — https://www.sqlite.org/ | Public domain | Local relational storage and FTS5 | Default single-node database/search |

## Selection rule

Do not vendor a whole social platform to obtain a profile search box. MIV's differentiator is verified professional identity, evidence/provenance, portable resume data and explicit sharing. Keep that domain model native and use an established ActivityPub implementation only at the federation boundary.

Before importing any source code, pin a commit/tag, inspect the exact LICENSE file and dependencies, record notices, run a security review and document any network/data-retention behavior. Links above are discovery references, not proof that the latest revision has been audited.
