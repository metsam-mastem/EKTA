# Repository Reverse Engineering Method

**Document ID:** EKTA-RI-REM-0001  
**Principle:** infer only what the selected evidence can support.

## 1. Evidence layers

| Layer | Evidence | What it can support | What it cannot prove alone |
|---|---|---|---|
| L0 Identity | Git remote, owner/name, commit SHA, tags | Repository identity and revision | Ownership rights or deployment state |
| L1 Structure | Git tree, paths, README, manifests | Directory/module boundaries | Runtime dependency or semantic role |
| L2 Static source | Imports, declarations, API routes, schemas | Candidate dependencies and contracts | Dynamic loading or actual execution |
| L3 Configuration | YAML/TOML/JSON/env examples | Declared wiring and feature flags | Effective runtime values or secrets |
| L4 Build/test | CI definitions, lockfiles, test results | Declared build/test behavior and observed outcomes | Production behavior outside tested conditions |
| L5 Runtime | Logs, traces, health checks, live endpoints | Observed behavior under stated conditions | Universal behavior or untested paths |
| L6 Operational | Deployment manifests, backup/restore evidence | Operational controls and recovery claims | Controls not exercised or independently verified |

## 2. Procedure

1. **Freeze identity:** record repository URL, branch/tag, full commit SHA and timestamp.
2. **Inventory:** enumerate tracked paths and classify source, docs, config, schemas, tests, generated content, binary assets and submodules.
3. **Select evidence:** choose bounded paths based on the question; record filters and omissions.
4. **Extract contracts:** identify entry points, public APIs, schemas, registries, configuration and module ownership.
5. **Build candidate graphs:** static imports, package dependencies, API/event links, data flows and runtime connections must remain separate edge types.
6. **Cross-check:** compare AI summaries and diagrams with actual files, imports, tests and configuration.
7. **Identify uncertainty:** mark dynamic imports, plugin registries, generated code, remote services and unobserved runtime edges.
8. **Test hypotheses:** run only safe, reproducible tests in a controlled environment.
9. **Record findings:** use source path, line/range, revision, evidence type, confidence and limitations.
10. **Update canonical knowledge:** create or update an ADR, architecture document, test or schema only after review.

## 3. Graph contract

A repository graph must distinguish:
- `contains`: directory/file membership;
- `imports`: static source import;
- `depends_on`: declared package or service dependency;
- `calls`: observed or statically resolved call relation;
- `publishes` / `subscribes`: event relation;
- `reads` / `writes`: data access relation;
- `configures`: configuration-to-component relation;
- `deploys`: deployment target relation;
- `tests`: test-to-subject relation.

Every edge should carry:
- source and target identifiers;
- edge type;
- evidence locator;
- source revision;
- extraction method;
- confidence/status;
- observed-versus-inferred classification.

Do not merge all edges into a generic arrow. A Python AST import is not proof of runtime invocation; a README statement is not proof of an implemented adapter.

## 4. AI output validation

For each AI-generated component or relationship:
1. Resolve the file path against the selected Git tree.
2. Inspect the source file and relevant declaration.
3. Confirm the relationship using imports, schema references, configuration or runtime evidence.
4. Reject invented paths and unsupported edges.
5. Record omitted components and sampling limitations.
6. Re-run after the source revision changes.

## 5. TEIR quality loop

**Test → Evaluate → Identify deviation → Correct → Retest → Re-evaluate**

Use explicit evidence states: `PASS`, `FAIL`, `NOT RUN`, `BLOCKED`. A generated diagram or digest is not itself a test result.

## 6. EKTA-specific limitations

The current local `tools/repo_intelligence.py` import graph is Python AST-based. It does not resolve JavaScript/TypeScript, Rust, Java, C/C++, YAML plugin wiring, reflection, dynamic imports or runtime behavior. The directory diagram is a structural map, not an architecture dependency proof.

For non-Python domains, use language-specific parsers or build-system metadata only when a clear acceptance need exists. Avoid adding heavyweight parsers solely to increase graph size.
