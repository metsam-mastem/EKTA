# Computational Intelligence Atlas — Capability Catalog

**Status:** CATALOGUED / SPECIFICATION IN PROGRESS · **Version:** 0.1.0

Candidate listing is not endorsement, integration, license approval, security review or runtime availability. Pin exact versions and inspect licenses before adoption.

## Modelling and simulation

| Capability | Methods | Candidate ecosystems | Verification |
|---|---|---|---|
| Discrete-event | Event queues, resources, queues | SimPy, salabim, JaamSim | Event ordering, reproducibility, conservation |
| System dynamics | Stocks, flows, feedback | PySD, Insight Maker | Dimensional consistency and reference trajectories |
| Agent-based | Agents, environment, interactions | Mesa, NetLogo, Repast | Seed control, invariants and sensitivity |
| Numerical simulation | ODE/PDE, FEM/FVM/FDM/BEM | SciPy, SUNDIALS, FEniCSx, MOOSE, OpenFOAM | Analytic references, convergence and error budgets |
| Robotics dynamics | Kinematics, dynamics, contact | MuJoCo, Gazebo, Project Chrono | Frame/unit checks and hardware correlation |
| Co-simulation | FMI/FMU, synchronized subsystems | FMPy, OpenModelica, mosaik | Causality, time synchronization and error propagation |
| Stochastic | Sampling, uncertainty, reliability | NumPy, SciPy, SALib, OpenTURNS | Distribution checks and seed reproducibility |
| Circuit simulation | SPICE, mixed signal, HDL | ngspice, Qucs-S, Verilator, GHDL | Golden waveforms and tolerances |
| Spatial simulation | Geometry, rendering, scene state | Blender, OpenUSD, Open3D, trimesh | Coordinate frames, units and topology |

## Digital twin and industrial integration

| Capability | Candidate standards/ecosystems | Boundary |
|---|---|---|
| Asset identity | IEC 63278 AAS, OPC UA information models | Versioned asset mapping |
| Industrial exchange | OPC UA, MQTT, Modbus, DDS | Read-only telemetry first; control separated |
| Industrial automation | IEC 61131-3, IEC 61499 | Import/export and test harness before PLC deployment |
| Robotics middleware | ROS 2, DDS, URDF, SDF | Simulated topics isolated from hardware |
| Twin interoperability | FMI/FMU, AAS, OPC UA | Explicit semantic mapping and time alignment |
| Twin observability | InfluxDB, TimescaleDB, Grafana, OpenTelemetry | Projections only; EKTA evidence remains canonical |

## Knowledge, second-brain and retrieval

| Capability | Candidate ecosystems | Controls |
|---|---|---|
| Canonical records | EKTA Git-native records | Stable IDs, revisions and provenance |
| Full-text search | SQLite FTS5, OpenSearch, Tantivy | Rebuildable index and access filtering |
| Vector retrieval | FAISS, Qdrant, pgvector, LanceDB | Embedding version, chunk lineage and recall tests |
| Graph projection | EKTA graph runtime; NetworkX, RDFLib adapters | Typed relations and unresolved-edge handling |
| Extraction | spaCy, GLiNER, Presidio | Human review for canonical promotion |
| Retrieval evaluation | Ragas, BEIR, custom gold sets | Recall, precision, citation and abstention |
| Memory orchestration | LangGraph, LlamaIndex, bounded stores | Memory class separation and retention |

## Intelligent models and agentic systems

| Capability | Candidate ecosystems | Controls |
|---|---|---|
| Local inference | Ollama, llama.cpp, vLLM | Model checksum, license, resources and isolation |
| Model interchange | ONNX, safetensors, GGUF | Format validation and provenance |
| Serving | OpenAI-compatible APIs, vLLM, TGI | Provider routing, privacy, cost and timeout |
| Agent graphs | LangGraph, AutoGen, CrewAI, Semantic Kernel | Typed tasks, bounded loops and evaluations |
| Tool protocols | MCP, OpenAPI, JSON Schema | Authentication, authorization and audit |
| Agent-to-agent | A2A protocol | Identity, trust, task scope and provenance |
| Evaluation | lm-evaluation-harness, promptfoo, inspect-ai | Frozen datasets and regression thresholds |

## Workflow orchestration and automation

| Capability | Candidate ecosystems | Role |
|---|---|---|
| Visual integration | n8n | External service integration and human approvals |
| Durable execution | Temporal | Long-running retryable workflows |
| Data/ML orchestration | Prefect, Dagster, Airflow | Data pipelines and scheduled compute |
| Task queues | Celery, RQ, Dramatiq | Bounded background workers |
| Event streaming | NATS, RabbitMQ, Kafka, Redis Streams | Event transport, not canonical workflow authority |
| State machines | XState, SCXML implementations | Explicit finite-state transitions |
| Edge integration | Node-RED, PLC runtimes, OPC UA servers | Industrial safety boundary |

## Git and development environments

| Capability | Candidate ecosystems | Role |
|---|---|---|
| Version control | Git, GitHub, GitLab | Change history, review and provenance |
| Reproducible environments | Dev Containers, Nix, uv, Poetry, Conda | Pinned dependencies |
| IDE/workbench | VS Code, VSCodium, JupyterLab, code-server | Editor and notebook adapters |
| CI | GitHub Actions, GitLab CI, Woodpecker | Validation evidence |
| Build | CMake, Meson, Bazel, Cargo, Gradle | Reproducible build adapters |
| Debug/trace | GDB, LLDB, DAP, OpenTelemetry | Correlated debugging |
| Artifacts | OCI registries, Git LFS, content-addressed stores | Immutable digest and retention |

## Intelligent networks

| Capability | Candidate ecosystems | Verification |
|---|---|---|
| Topology/graph | NetworkX, graph-tool, ns-3 | Topology and routing fixtures |
| Network simulation | ns-3, CORE, Mininet | Latency/loss and fault-injection fixtures |
| SDN/control | OpenFlow, P4, ONOS, OpenDaylight | Isolated testbed and controller authorization |
| Observability | OpenTelemetry, Prometheus, Grafana | Time sync, cardinality and alert tests |
| Edge/fog | K3s, KubeEdge, Eclipse ioFog | Partition/reconnect and resource bounds |
| IoT messaging | MQTT, DDS, CoAP | QoS, authentication, replay and schema validation |

## Automata and formal verification

| Theory | Candidate tools | Validation |
|---|---|---|
| DFA/NFA/regular languages | AutomataLib, dk.brics.automaton | Membership and equivalence fixtures |
| Temporal logic/model checking | nuXmv, SPIN, TLA+ | State-space assumptions and counterexamples |
| Timed automata | UPPAAL | Clock constraints and reachability |
| Probabilistic models | PRISM | Probability bounds and assumptions |
| Hybrid systems | SpaceEx, HyST and research tools | Continuous/discrete coupling |
| Cellular automata | Golly, custom NumPy/C++ | Rule correctness and boundary conditions |
| Quantum automata/circuits | Qiskit, Cirq, PennyLane | Formal semantics, simulator agreement and noise model |

## Tool/library entry contract
Each entry records stable EKTA reference, name, category, upstream URL, version/release, license/SPDX where known, supported platforms, language/runtime, interfaces, formats, dependencies, security advisories, maintenance, offline capability, hardware needs, resource estimate, adapter status, validation fixtures, provenance and review date.

## Selection policy
Prefer maintained open source with reproducible releases and compatible licenses. Select by measured workload fit. Require offline mode where needed. Avoid overlapping engines without benchmark evidence. Keep provider behavior behind adapters. Distinguish archived, research-only and commercial dependencies. Catalog inclusion never triggers installation, deployment or cloud cost.
