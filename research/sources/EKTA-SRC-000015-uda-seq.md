---
id: EKTA-SRC-000015
title: "UDA-seq: universal droplet microfluidics-based combinatorial indexing for massive-scale multimodal single-cell sequencing"
source_type: original-research-article
publisher: "Nature Methods"
authors: "Yun Li et al."
published: 2025-01-20
accessed: 2026-12-15
volume_pages: "22, 1199–1212 (2025)"
doi: "10.1038/s41592-024-02586-y"
url: "https://www.nature.com/articles/s41592-024-02586-y"
data:
  - "Genome Sequence Archive: PRJCA025219"
  - "HRA007205; HRA009268; HRA007355"
  - "OMIX: OMIX007175"
code:
  - "https://github.com/lanjiangbig/UDA-seq-analysis"
protocols:
  - "https://doi.org/10.17504/protocols.io.n2bvjne15gk5/v1"
  - "https://doi.org/10.17504/protocols.io.5qpvokd4xl4o/v1"
status: RESEARCHED
evidence_role: primary-research
license_access: "Article is identified as open access; verify the article's exact license and third-party asset terms before reuse. Human-genetics data include controlled-access restrictions."
related_source: EKTA-SRC-000012
---
# UDA-seq — Primary Research Source Record

## Research question and method
The study presents UDA-seq, a universal droplet microfluidics-based combinatorial-indexing workflow. It performs an initial indexing round in droplets, releases cells or nuclei, and adds a second indexing round after droplet processing. The authors position this post-indexing step as a way to increase throughput and adapt existing droplet-based single-cell multimodal methods.

## Modalities and reported applications
The paper demonstrates co-assays including:
- RNA and chromatin accessibility;
- RNA and VDJ immune-receptor information;
- RNA and CRISPR perturbation.

The authors report more than 100,000 high-quality single-cell datasets from three dozen frozen clinical biopsy specimens in a single-channel droplet-microfluidics experiment. The paper also describes kidney biopsy and PBMC applications. These figures are study-specific and must not be generalized without matched replication.

## Data, code and protocols
- Raw sequence data: Genome Sequence Archive accession PRJCA025219.
- Associated dataset identifiers: HRA007205, HRA009268 and HRA007355.
- Processed data: OMIX007175.
- Human-genetics data are subject to controlled-access restrictions described by the authors.
- Analysis code: https://github.com/lanjiangbig/UDA-seq-analysis.
- Protocols.io records: DOI 10.17504/protocols.io.n2bvjne15gk5/v1 and DOI 10.17504/protocols.io.5qpvokd4xl4o/v1.

## Appraisal and limitations
- Evidence role: original research article; performance claims are author-reported.
- The authors report a patent application naming some authors as inventors. Record this as an IP consideration; do not infer that the method is unavailable for all uses.
- Some human-genetics data have controlled access; metadata availability does not imply unrestricted raw-data access.
- The method's versatility is demonstrated across the reported modalities and samples; universal compatibility with every assay or instrument is not established.
- Independent reproduction and external-laboratory benchmarking have not been performed by EKTA.

## EKTA extraction targets
1. Two-round combinatorial indexing architecture.
2. Post-droplet indexing and sample multiplexing.
3. Modality adapters for RNA/VDJ, RNA/chromatin and RNA/CRISPR.
4. Sample preparation, cell/nuclei integrity and batch handling.
5. Throughput, quality, doublet and demultiplexing metrics.
6. Controlled-access data governance and patent/IP metadata.

## Status
- Article identity, method summary, data/code and protocol references: RESEARCHED.
- Full methods/supplement extraction: NOT RUN.
- Independent reproduction: NOT RUN.
- Patent landscape and freedom-to-operate review: NOT RUN.
- Engineering transfer: PROPOSED only.
