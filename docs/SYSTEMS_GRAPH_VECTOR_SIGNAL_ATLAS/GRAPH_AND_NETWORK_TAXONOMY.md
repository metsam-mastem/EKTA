# Graph and Network Taxonomy

## 1. Formal core

A graph is G=(V,E), where V is a vertex set and E is an edge set. Additional structure may include direction, multiplicity, weights, labels, temporal intervals, layers, attributes and hyperedge incidence. A network is commonly a graph with application-specific data and interpretation; the terms are not universally interchangeable.

## 2. Structural classes

| Family | Variants | Distinguishing property |
|---|---|---|
| Direction | Undirected, directed (digraph), mixed | Edge orientation |
| Multiplicity | Simple, multigraph, pseudograph | Parallel edges and loops |
| Weight | Unweighted, weighted, signed | Edge/vertex values |
| Connectivity | Connected, disconnected, strongly/weakly connected | Reachability |
| Density | Sparse, dense | Edge count relative to possible edges |
| Cyclicity | Acyclic, cyclic, DAG | Directed/undirected cycle structure |
| Hierarchy | Rooted tree, forest, arborescence | Parent/child organization |
| Bipartition | Bipartite, complete bipartite, multipartite | Vertex partitions and allowed edges |
| Planarity | Planar, non-planar | Embedding without crossings |
| Regularity | Regular, irregular | Degree distribution constraints |
| Completeness | Complete, null, empty | Adjacency coverage |
| Geometry | Geometric, spatial, proximity | Vertices/edges tied to geometric embedding |
| Time | Temporal, dynamic, event graph | Time-varying nodes/edges |
| Layering | Multilayer, multiplex, interdependent | Multiple relation layers |
| Higher-order | Hypergraph, simplicial complex, cell complex | Relations involving sets/higher-order cells |
| Randomness | Random, stochastic block, scale-free model families | Generative/statistical assumptions |
| Flow | Flow network, capacitated network | Capacity, conservation and flow |
| Knowledge | Semantic graph, knowledge graph, property graph, RDF graph | Typed entities and relations |

## 3. Network families by application

- Communication: physical/logical topology, routing, overlay, mesh, cellular and optical networks.
- Electrical: circuit graphs, power grids, equivalent networks and signal-flow graphs.
- Transport: road, rail, air, logistics and multimodal networks.
- Biological: gene regulation, protein interaction, metabolic and neural networks.
- Social/economic: affiliation, transaction, influence and supply-chain networks.
- Software: dependency, call, control-flow, data-flow, build and service graphs.
- Knowledge: ontology, concept, provenance, citation and evidence graphs.
- Robotics: configuration-space connectivity, task/motion planning and sensor-fusion graphs.

## 4. Graph representations

- Adjacency list: efficient for sparse traversal.
- Adjacency matrix: algebraic operations and dense graphs.
- Incidence matrix: vertex-edge relationships.
- Edge list: compact interchange and streaming.
- CSR/CSC: compressed sparse representations for numerical computation.
- Property graph: nodes/edges with properties and labels.
- RDF triples/quads: subject-predicate-object with optional graph context.
- Hypergraph incidence: set-valued relations.

Representation choice is workload-dependent; no one representation is universally optimal.

## 5. Core metrics and algorithms

- Degree, in-degree, out-degree, strength.
- Components, reachability, shortest paths, diameter, eccentricity.
- Clustering coefficient, transitivity, assortativity.
- Centrality: degree, closeness, betweenness, eigenvector, PageRank.
- Community detection and modularity.
- Spanning trees, minimum spanning trees, cuts and flows.
- Matching, coloring, planarity and graph isomorphism.
- Spectral analysis: adjacency/Laplacian eigenvalues and eigenvectors.
- Graph embeddings and representation learning.
- Temporal motifs, diffusion and contagion models.

Metrics require definitions and assumptions. For example, centrality rankings may change with direction, weights, disconnected components and normalization.

## 6. Spectral graph bridge

For an undirected graph with adjacency matrix A, degree matrix D, the combinatorial Laplacian is L=D-A. Its spectrum relates to connectivity and graph structure. The normalized Laplacian has alternative conventions and must be declared. Graph signal processing uses graph shift operators and graph Fourier bases; these are not ordinary time-frequency transforms unless the graph structure is explicitly mapped to a temporal domain.

## 7. Engineering and knowledge-graph constraints

- Keep node identity independent from layout coordinates.
- Keep edge predicate independent from visual arrow style.
- Preserve unresolved/ambiguous relations rather than inventing endpoints.
- Include provenance, revision and status on canonical knowledge relations.
- Treat force-directed and hierarchical layouts as projections, not semantic truth.
- Record graph scope and coverage denominator before claiming completeness.

## 8. Suggested tooling families

NetworkX / igraph / graph-tool for algorithmic analysis; Graphviz for deterministic structural diagrams; Cytoscape for exploratory network analysis; Gephi for large interactive network exploration; RDFLib and Apache Jena for RDF workflows; Neo4j for property-graph workloads. Tool selection is an adapter decision, not a new EKTA source of truth.
