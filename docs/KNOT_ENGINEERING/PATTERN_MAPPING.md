# Physical Knot to Software Pattern Mapping

## Method
For every proposed mapping: (1) document the physical property from a reliable source; (2) state the abstraction; (3) define the target software construct; (4) identify non-equivalences; (5) define a falsifiable test; (6) assign maturity. The following entries are design hypotheses, not established equivalences.

| Physical inspiration | Abstract property to investigate | Candidate software pattern | Key limitation |
|---|---|---|---|
| Alpine butterfly | Intermediate attachment / branch point | Fan-out / parallel branch node | Branching semantics need explicit ports and join policy |
| Figure-eight family | Repeatable, inspectable path structure | Canonical interface assembly / validation template | Visual repeatability does not imply API correctness |
| Bowline | Fixed loop around a reference | Stable endpoint binding | Not equivalent to dynamic service discovery |
| Prusik hitch | Friction-dependent relative movement | Back-pressure / flow-control analogy | Friction is not a software lock or synchronization primitive |
| Clove hitch | Adjustable attachment around a support | Temporary resource binding | May slip under some physical conditions; do not infer software safety |
| Double fisherman's | Joining rope ends | Adapter-mediated integration | Integration requires schema/version compatibility |
| Munter hitch | Controlled frictional motion | Rate limiting / flow control analogy | Must use measurable queue/rate semantics, not rope intuition |
| Multi-point anchor | Multiple support points | Redundancy and quorum topology | Anchor equalization and load sharing are physical design questions |

## Candidate reusable patterns
### KNOT-PAT-BRANCH-001 — Explicit Fan-out
One input is routed to N independently identified outputs. Required controls: per-branch status, timeout, failure policy, cancellation semantics and deterministic join behavior.

### KNOT-PAT-ANCHOR-001 — Redundant Dependency
A service depends on multiple providers. Required controls: failure independence evidence, selection policy, health observation, quorum/failover semantics and correlated-failure analysis.

### KNOT-PAT-JOIN-001 — Contracted Integration
Two or more streams are joined through a declared adapter. Required controls: input schema compatibility, version negotiation, idempotency, provenance and conflict resolution.

### KNOT-PAT-FLOW-001 — Bounded Flow Control
A producer-consumer edge has explicit capacity, rate, queue policy and overload behavior. Use established queueing and concurrency theory to validate the design.

## Anti-patterns
- Treating physical knot strength as a software reliability score.
- Calling a node an anchor without defining its logical role.
- Assuming multiple connections provide independent redundancy.
- Treating friction as mutual exclusion.
- Treating a branching diagram as a complete workflow without failure, cancellation and join semantics.
- Promoting an analogy to VERIFIED without reproducible tests and cited evidence.
