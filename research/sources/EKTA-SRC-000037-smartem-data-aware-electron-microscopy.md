---
id: EKTA-SRC-000037
title: "SmartEM: machine learning-guided electron microscopy"
source_type: original-research-article
publisher: "Nature Methods"
authors: "Yaron Meirovitch et al."
published: 2025-12-29
accessed: 2026-12-15
volume_pages: "23, 193–204 (2026 issue; published online 2025)"
doi: "10.1038/s41592-025-02929-3"
url: "https://www.nature.com/articles/s41592-025-02929-3"
data:
  - "BossDB: https://bossdb.org/project/meirovitch2025"
code:
  - "https://github.com/cfpark00/SmartEM"
status: RESEARCHED
evidence_role: primary-research
license_access: "Analysis code is MIT-licensed; datasets and article assets require separate checks."
related_source: EKTA-SRC-000033
---
# SmartEM — Primary Research Source Record

## Research question and method
SmartEM integrates machine learning into real-time scanning electron microscopy acquisition. It first scans the full field rapidly, predicts regions requiring better image quality, and selectively rescans those regions with longer pixel dwell times.

## Reported capability
The authors report up to approximately sevenfold faster acquisition on connectomic samples from nematode, mouse and human brain, and reconstruct a portion of mouse cortex with accuracy comparable to conventional electron microscopy under the evaluated conditions.

## Data and code
- Datasets and machine-learning models: BossDB project https://bossdb.org/project/meirovitch2025.
- Implementation code: https://github.com/cfpark00/SmartEM (MIT license).

## Appraisal and limitations
- Evidence role: original research article; speed and accuracy claims are author-reported.
- Faster acquisition depends on the accuracy of the initial low-dwell-time scan and the model's ability to select regions requiring rescan.
- Evaluate segmentation and synapse reconstruction error, not only acquisition speed.
- The reported sevenfold acceleration is specific to the tested specimens, microscope and imaging parameters.
- Several authors are employees of Thermo Fisher Scientific; retain this competing-interest disclosure.
- EKTA has not reproduced the method.

## EKTA extraction targets
1. Low-dwell scan and adaptive rescan policy.
2. ML model architecture and training data.
3. Region-of-interest selection and uncertainty thresholds.
4. Image homogenization and reconstruction pipeline.
5. Acquisition-time versus segmentation-quality trade-off.
6. BossDB data and code revision pinning.

## Status
- Article identity, reported acceleration, data/code pointers and competing-interest disclosure: RESEARCHED.
- Full supplementary extraction: NOT RUN.
- Independent reproduction: NOT RUN.
