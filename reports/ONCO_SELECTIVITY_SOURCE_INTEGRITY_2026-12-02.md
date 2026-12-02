# ASTRA ONCO-SELECTIVITY — source integrity and comparative cohort gate
Date: 2026-12-02 Europe/Paris. No additional paid service used. Reuses 2026-11-28 acquisition reports and GSE142279 paired audit.
## Executed independent Git-object verification
Re-fetched each exact blob from its original GitHub repository. Reconstructed UTF-8 bytes and SHA-1 over "blob "+byte_length+NUL+content. Reference vectors abc=a9993e364706816aba3e25717850c26c9cd0d89d and empty=da39a3ee5e6b4b0d3255bfef95601890afd80709 verified (ASCII implementation tested with abc). All six recomputed hashes equal expected SHA.
| Source | Bytes | Recomputed and expected Git SHA-1 |
|---|---:|---|
| NakhlehLab/MaCroDNA RNA | 13335785 | 5cc6fc2af00ff3f8706c14312658393ee3a6d03c |
| NakhlehLab/MaCroDNA CNV | 3125063 | c2dd841a97b2a3f4765fee1f258198c356dd8694 |
| Cinnamonness/PanCancerSCAnalysis breast | 654178 | 44365d343c91f169e5ee4c4e6286f7695fc3021f |
| Cinnamonness/PanCancerSCAnalysis lung | 4714124 | 4f595ea0d78f1b35552904c619c325d1e84e232e |
| Cinnamonness/PanCancerSCAnalysis ovary | 168011 | 45fc54d41a2417e5b764243b5668db385ba9bb84 |
| Cinnamonness/PanCancerSCAnalysis pancreas | 195272 | 193350babdc3eda2cb46a52d1e5245869344a233 |
Total 22192433 bytes; 6/6 PASS for Git object consistency. Pancreas 195258 UTF-16 code units vs 195272 UTF-8 bytes explains prior size mismatch. Original archive byte equivalence remains UNVERIFIED. Lung invalid numeric values (10717 in prior audit) remain; selected PanCancer tables not acceptable for unbiased marker discovery. MaCroDNA donor/healthy linkage absent.
## Existing evidence
Re-read reports/ONCO_SELECTIVITY_GSE142279_PAIRED_AUDIT_2026-11-28.md: prior 20 matched tumor/adjacent non-tumor pairs; 6366 BH discoveries; deterministic half-pair swap produced zero. Not replicated today; adjacent tissue is not independent healthy tissue.
## Candidate comparative cohorts
GSE164918 human colonic mucosal injury, featureCounts matrix GSE164918_feaureCounts_RNAseq_matrix.txt.gz (4.3 MB), study DOI 10.1152/ajpgi.00074.2024 (39 participants in study, number included in sequencing to verify); GSE132465 23 CRC patients, 10 matched mucosa, 63689 cells, count matrix 123 MB and cell annotations; GSE144735 6 CRC patients, 27414 cells, count matrix 54 MB; GSE178341 62 CRC patients, 371223 cells, count matrix published but raw reads controlled; SCP259 18 UC patients and 12 healthy donors; GSE313368 human organoids from 3 donors, 79 niche factors. References: https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE164918 and analogous GEO accessions; https://singlecell.broadinstitute.org/single_cell/study/SCP259/intra-and-inter-cellular-rewiring-of-the-human-colon-during-ulcerative-colitis . Counts after original QC are not necessarily full unfiltered raw reads.
## Acquisition failures
Container direct FTP HTTPS attempts to NCBI for GSE164918 directory and GSE74602 matrix/metadata all failed DNS. GitHub recursive main trees of zjjwcwk2025/meCAF_CRC_metabolism and kstreet13/plasticity contained analysis scripts, no identified relevant count matrices. No new cohort matrix acquired; no biological experiment executed today. No bypass of controlled access.
## Proposed analysis (not executed)
Require source checksum or independently verifiable origin, full available unselected gene count matrix, deidentified donor IDs, tissue/cell type, time, technical batch and paired functional data where available. Pseudobulk by donor and epithelial subtype, paired contrasts for injury versus baseline and tumor versus adjacent, independent healthy controls and inflammatory specificity; distinguish bulk from single-cell effects, assess proliferation and batch, hold out whole cohorts/donors, correct multiple testing, preserve negative controls and random signatures. Fit only on training sets. Reject therapy claims based on expression alone. Biological/functional selectivity UNVERIFIED pending independently measured response in cancer and healthy/regenerating systems.
