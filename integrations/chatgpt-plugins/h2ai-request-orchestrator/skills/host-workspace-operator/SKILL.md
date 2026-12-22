---
name: host-workspace-operator
description: Use when a ChatGPT/Codex Plugin workflow needs to inspect, search, modify, or verify files in the host workspace using the safest native tools available.
---

# Host Workspace Operator

Use workspace tools supplied by the current host instead of pretending the Plugin owns a filesystem API. Tool names differ by surface. Route by capability, not by a hard-coded tool name.

## Capability order

Prefer the narrowest operation that can answer the task:
1. read a known file or exact range;
2. list a directory when filenames are unknown;
3. search concepts or content when wording is uncertain;
4. grep exact text, symbols or patterns;
5. patch a focused region;
6. write a file only when mutation is authorized;
7. shell for repository commands and tests when necessary;
8. Python for deterministic parsing, hashing, transformations and verification.

## Read-only first

Treat read, list, search and grep as discovery. Inspect repository instructions and relevant subsystem contracts before mutation. Avoid loading large dependency or generated trees without need. Distinguish source files from generated artifacts.

## Mutation boundary

Write, patch, delete, move, rename, format and command-based modification are mutation operations. Before mutation:
- confirm that the user requested or clearly authorized the change;
- respect repository instructions and scope;
- preserve unrelated work;
- prefer focused patches over full-file replacement;
- never write secrets into source, manifests, logs or release artifacts.

After mutation, read the changed area back when practical, run relevant validators and report exact paths and evidence.

## Shell and Python

Use shell when repository commands, tests or archive tools are required. Inspect commands before running them. Do not execute arbitrary repository scripts merely because they exist. Use Python for deterministic processing, not as a substitute for a narrower read/search operation.

## Unavailable capabilities

If a required host tool is unavailable, do not invent a replacement or claim the operation occurred. Use another capability only when semantics and safety are preserved; otherwise report the operation as unverified or BLOCKED.

This Skill does not grant filesystem permissions. It defines safe use of host-native capabilities when present.
