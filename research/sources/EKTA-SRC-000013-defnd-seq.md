---
id: EKTA-SRC-000013
title: "Scalable co-sequencing of RNA and DNA from individual nuclei"
source_type: original-research-article
publisher: "Nature Methods"
authors: "Timothy R. Olsen et al."
published: 2025-02-12
accessed: 2026-12-15
volume_pages: "22, 477–487 (2025)"
doi: "10.1038/s41592-024-02579-x"
url: "https://www.nature.com/articles/s41592-024-02579-x"
data:
  - "GEO: GSE224149"
  - "Zenodo: https://doi.org/10.5281/zenodo.13984672 (GBM tumor fragment files)"
code:
  - "https://github.com/simslab/"
status: RESEARCHED
evidence_role: primary-research
license_access: "Article and asset-specific reuse terms require verification; metadata and EKTA-authored synthesis only."
related_source: EKTA-SRC-000012
---
# DEFND-seq — Primary Research Source Record

## Research question and method
The study presents DNA and expression following nucleosome depletion sequencing (DEFND-seq), a single-nucleus method designed to co-profile genomic DNA (gDNA) and nuclear RNA. The reported workflow depletes nucleosomes, tagmentates exposed genomic DNA, and uses droplet microfluidics with barcoded beads and reverse-transcription reagents to associate RNA and gDNA libraries with the originating nucleus.

## Reported capability
The authors report high-complexity mRNA and gDNA libraries from thousands of individual nuclei, including cell lines and fresh or archived surgical specimens. The method is intended to associate gene-expression phenotypes with copy-number variation and single-nucleotide variants.

## Evidence and data
- Sequencing data and count matrices: GEO GSE224149.
- GBM tumor fragment files: Zenodo DOI 10.5281/zenodo.13984672.
- The article identifies Sims Laboratory code resources, including DropSeqPipeline8, cluster_diffex2018 and dna10x under https://github.com/simslab/.
- The Nature Methods article is the primary source; subsequent protocol or review articles must not replace it as evidence for original performance claims.

## Appraisal and limitations
- Evidence role: original research article; findings are author-reported and have not been independently reproduced by EKTA.
- The described implementation relies on droplet microfluidics and commercial 10x Genomics reagents/equipment after nuclei preparation; platform dependency and cost/access implications should be considered in engineering comparisons.
- Performance generalization across tissues, laboratories, instruments and sample quality is not established by the bibliographic record alone.
- A claim about clinical diagnostic utility would exceed the evidence captured here.
- Conflict-of-interest and funding statements must be checked directly in the article and retained in any claim-level record.

## EKTA extraction targets
1. Nucleosome-depletion and gDNA accessibility mechanism.
2. Nucleus-level linkage between transcriptomic and genomic libraries.
3. Tagmentation and droplet barcoding process.
4. Variant/CNV detection performance and error modes.
5. Tissue/sample compatibility, including archived specimens.
6. Dataset provenance and computational dependencies.

## Status
- Article identity and abstract-level method description: RESEARCHED.
- Data and code locations: RESEARCHED from article availability statements.
- Full methods/supplement extraction: NOT RUN.
- Independent reproduction: NOT RUN.
- Engineering transfer: PROPOSED only.
