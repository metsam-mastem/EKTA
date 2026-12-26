# USEF Metrics and Assurance

## 1. Measurement contract

Every metric requires: stable ID, name, purpose, formula, unit, numerator/denominator, population, time window, segmentation, source, owner, refresh frequency, baseline, target, tolerance, exclusions and known limitations.

Separate leading indicators, lagging outcomes, guardrails and diagnostic metrics. Do not combine incompatible units or time windows.

## 2. Metric domains

| Domain | Example measures |
|---|---|
| Customer | activation, time-to-value, retention, satisfaction, complaint rate |
| Market / sales | qualified pipeline, win rate, sales cycle, realized price |
| Product / service | task success, adoption, defects, availability, support burden |
| Process | throughput, cycle time, WIP, first-pass yield, rework |
| Finance | revenue, contribution margin, cash conversion, burn, runway |
| Organization | capacity, workload, role coverage, decision latency, turnover where relevant |
| Technology | latency, error rate, recovery time, vulnerability age, unit compute cost |
| Quality / safety | nonconformities, incidents, severity, residual risk, corrective-action closure |
| Sustainability | material/energy intensity, waste, repairability, lifecycle impact |

## 3. Assurance levels

- **Structural validation:** schemas, IDs, references and required fields are valid.
- **Analytical verification:** calculations, assumptions and model behavior are checked.
- **System verification:** implementation satisfies allocated requirements.
- **Operational validation:** intended users/operators achieve outcomes in context.
- **Commercial validation:** customers adopt/pay/renew and unit economics are evidenced.
- **Compliance assessment:** applicable obligations are mapped and reviewed by qualified authority.

Passing one level does not imply passing the others.

## 4. Review cadence

Set cadence according to risk and speed: operational daily/weekly, financial cash review weekly or as needed, product/customer review per experiment, governance monthly/quarterly, and architecture review on material change.

## 5. TEIR

Test → Evaluate → Identify deviation → Correct → Retest → Re-evaluate. Retain failures, negative results, test configuration and evidence. Status is PASS / FAIL / NOT RUN / BLOCKED.
