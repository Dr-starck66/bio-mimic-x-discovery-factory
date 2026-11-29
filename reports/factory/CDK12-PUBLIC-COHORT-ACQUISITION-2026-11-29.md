# CDK12 public cohort acquisition — 2026-11-29
Research-stage audit. No clinical or industrial performance claim. No patient-level data copied into this repository.

## Executed acquisition
The cBioPortal REST API study metadata and CDK12-specific mutation responses were retrieved through a remote content reader after direct runtime DNS failure. Markdown escape normalization (backslash before underscore, asterisk, backtick or tilde) enabled JSON parsing. The reader is not a raw binary transport.

For each study, GET https://www.cbioportal.org/api/studies/{studyId} and GET https://www.cbioportal.org/api/molecular-profiles/{studyId}_mutations/mutations?sampleListId={studyId}_all&entrezGeneId=51755&projection=DETAILED&pageSize=1000

| Study ID | Sequenced samples in metadata | Returned CDK12 records | Distinct carrier IDs | IDs with >1 mutation record |
|---|---:|---:|---:|---:|
| prad_cdk12_mskcc_2020 | 1465 | 138 | 88 | 49 |
| prad_su2c_2019 | 444 | 37 | 26 | 11 |
| prad_tcga_pan_can_atlas_2018 | 494 | 15 | 9 | 6 |

All returned records matched Entrez gene 51755. Pairwise exact carrier patient-ID overlap was zero, which does not establish biological independence across pseudonym namespaces. Multiple mutations do not prove biallelic inactivation. MSK returned 138 records with mutationStatus SOMATIC; the other two responses had no records with that exact uppercase status. Status coding harmonization is required.

## Integrity check
Git LFS pointer for MSK data_clinical_patient.txt: expected bytes 22070, SHA-256 2de81ec43d5e6f739db708d714f72321289e29a1f5c11cee2fbdb903e97a109a.
Remote text reader returned 1470 lines including 5 metadata/header lines and 1465 distinct patient IDs. Sample file also returned 1470 lines and 1465 distinct patient IDs. Mutation TSV retrieval returned HTTP 404. Direct runtime curl failed DNS resolution.
Attempt to restore tab delimiters and trailing newlines produced 22070 bytes but SHA-256 78c58297b875ccef1bb1f079f4d1df53fbdad59628896d869cc5a1e7e9c808f4, not the expected digest. SHA-256 implementation passed the standard abc test vector. FAIL for exact binary reconstruction; do not treat as verified source bytes.

## Interpretation and benchmark gate
MSK metadata exposes mutation, copy-number and structural-variant profiles but no RNA-seq profile. TCGA metadata lists 493 RNA-seq v2 samples, 489 CNA samples and 494 sequenced samples. MSK targeted sequencing and TCGA primary tumour profiles are not automatically interchangeable with metastatic SU2C. Require independently adjudicated biallelic status, structural-variant signatures, matched RNA expression where available, verified patient-level cohort disjointness and data-use authorization.
Compare a published structural signature baseline with a preregistered multimodal model on external cohorts. Do not include CDK12-defining label features in a predictor intended to infer CDK12 deficiency indirectly. Use PR-AUC and sensitivity at prespecified specificity; report patient-level confidence intervals and failed/negative controls. No model benchmark has been run.

## References
- https://pubmed.ncbi.nlm.nih.gov/32317181/
- https://pubmed.ncbi.nlm.nih.gov/31061129/
- https://www.cbioportal.org/datasets
- https://github.com/cBioPortal/datahub/tree/master/public/prad_cdk12_mskcc_2020
- https://github.com/GavinHaLab/CDK12-CRPC-paper

Status: acquisition of selected CDK12 annotations PASS; raw integrity FAIL; independence PARTIAL; algorithm performance UNVERIFIED. No patient identifiers or raw genomic matrices persisted here.
