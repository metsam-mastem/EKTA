# EPF-01 Value Proposition and Use Cases

## 1. Product thesis
EPF changes hardware work from isolated, one-off pin investigation into a reusable, evidence-backed capability workflow. Its value is not that every pin becomes universally programmable; its value is that identity, electrical constraints, protocols, tests and reuse decisions become structured and traceable.

## 2. Before and after
| Traditional workflow | EPF workflow |
|---|---|
| Manually inspect every donor board | Register board, connector and pin identities |
| Repeat datasheet and pinout research | Reuse sourced profiles and retain evidence |
| Write one-off test sketches | Reuse fixtures, drivers and EPCP operations |
| Store measurements in notes | Attach test runs and raw evidence to pin profiles |
| Treat guesses as likely facts | Separate hypotheses, observations and verification |
| Rebuild adapters for each project | Reuse MCU/peripheral/protocol adapters |

## 3. User capabilities
- Explore known pins and their allowed functions.
- Read analog/digital signals and generate bounded test outputs.
- Capture and compare signal behavior.
- Keep a searchable inventory of recovered chips, boards and modules.
- Reuse validated interface adapters in new builds.
- Export test reports and hardware profiles to EKTA.

## 4. Developer capabilities
- Stable device/pin identifiers and schemas.
- Common host API and EPCP command model.
- Replaceable controller, peripheral and protocol adapters.
- Reproducible test fixtures and regression procedures.
- Requirements-to-design-to-test traceability.
- Hardware digital-twin links between expected and measured behavior.
- Agent-assisted research with evidence and human approval gates.

## 5. Representative use cases
1. Recycled-board triage: identify connectors and document known pins before any powered test.
2. Sensor integration: compare sensor output types, voltage domains and protocols.
3. Legacy interface recovery: determine whether a documented UART/SPI/I2C interface is reusable.
4. Driver development: implement a driver against a known fixture and save regression tests.
5. Hardware capability harvesting: find reusable ADC, transceiver, regulator and logic functions on donor boards.
6. Lab automation: connect supported instruments through explicit USB/serial/Ethernet adapters.
7. AI-assisted engineering: let agents propose hypotheses and test plans while the safety layer retains control.

## 6. Value measurement
Measure time from donor intake to verified profile; percentage of claims with source/evidence; number of reusable adapters; number of validated donor capabilities reused; test repeatability; false identification rate; and cost avoided versus new parts. No savings or performance improvement is claimed until measured against a baseline.

## 7. Product boundaries
EPF-01A is a low-voltage development fixture, not a universal electrical tester, production programmer, certified compliance analyzer or high-speed protocol analyzer. Those functions require separate modules and validation.
