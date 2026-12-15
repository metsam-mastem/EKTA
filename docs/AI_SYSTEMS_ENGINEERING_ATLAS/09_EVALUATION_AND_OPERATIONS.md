# 09 — Evaluation, Observability and Operations

## Evaluation levels
Model capability; component correctness; workflow completion; product usefulness/safety; operational reliability/economics; governance and policy compliance.

## Metrics
- Quality: task success, exact-match/F1 where suitable, groundedness, citation precision, schema validity, refusal correctness.
- Retrieval: recall@k, precision@k, MRR, nDCG, reranker lift, freshness, authorization leakage.
- Runtime: time-to-first-token, inter-token latency, p50/p95/p99, tokens/s, queue wait, error/timeout/cancel rate.
- Reliability: availability, successful completion, retry rate, recovery time, queue age, data loss, rollback time.
- Economics: cost per successful task, tokens/task, tool spend, GPU utilization, cache hit rate, human review time.
- Safety: policy violations, injection success, data leakage, unsafe tool-call rate, approval bypass.

## Methods
Unit tests; versioned golden datasets; rubric/human review; adversarial red-team; differential provider tests; prompt/model/parser/retrieval regression; load/soak; fault injection; shadow/canary.

## Observability
Structured logs, metrics and distributed traces with request/session/task IDs. Record model/provider/version, prompt/template version, tool names, retrieval sources, latency, usage, errors and policy decisions. Redact secrets and minimize personal data; do not indiscriminately log full prompts or sensitive media.

## Release lifecycle
Research → design review → implementation → unit/integration/security tests → evaluation → staging → canary → production promotion → monitoring → rollback/retirement. Bind every result to exact commit, model version, configuration, dataset, command and output.

## Runbooks
Provider outage; GPU OOM; queue backlog; index corruption; unsafe tool behavior; credential compromise; cost runaway; degraded model quality; deletion request.

## Minimum dashboard
Request volume, successful task rate, p95 latency, cost/success, tool error rate, citation quality, policy denials, queue depth, provider availability and model-version distribution.
