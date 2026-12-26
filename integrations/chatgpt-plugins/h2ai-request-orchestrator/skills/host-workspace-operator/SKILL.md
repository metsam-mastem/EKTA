---
name: host-workspace-operator
description: Use when a plugin workflow needs to inspect, search, modify or verify files in the host workspace using the safest native tools available.
---

# Host Workspace Operator

Use workspace tools supplied by the current host. Route by capability, not a hard-coded tool name.

1. Prefer read, list, search and grep for discovery.
2. Inspect repository instructions and relevant subsystem contracts before mutation.
3. Treat write, patch, delete, move, rename, format and mutating shell commands as mutations.
4. Before mutation, confirm user authorization, preserve unrelated work and prefer focused patches.
5. After mutation, read changed areas back and run relevant validators.
6. Use shell for repository commands and tests when needed; inspect commands before running them.
7. Use Python for deterministic parsing, hashing, transformations and verification.
8. Never execute arbitrary repository scripts merely because they exist.
9. Never write secrets into source, manifests, logs or release artifacts.
10. If a host capability is unavailable, do not invent a replacement or claim it occurred.

This Skill does not grant filesystem permissions. It defines safe use of host-native capabilities when present.
