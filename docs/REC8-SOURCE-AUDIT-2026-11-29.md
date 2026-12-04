# BIO-MIMIC X — REC8/OMC1 source audit, 2026-11-29

## Acquisition (actual execution)
Public PMC S3 mirror: PMC12618256.1 (9 XLSX), PMC13754574.1 (16 XLSX). All 25 downloaded and parsed in DUALITY X VM. Full XML read: PMC12618256.2 and PMC13754574.1, HTTP 200. Figshare 32586201 archives Fig4_revice.zip and FigS6_revice.zip verified against publisher MD5. No claim of permanent raw-data storage.

## Results
OMC1 figure 6a: PSSC 2/25 WT versus 13/18 KO, descriptive difference 64.22 percentage points. No donor IDs; no independent-animal inference. Original PR #50 requires donor and experiment identifiers, and is not bypassed.

OMC1 FigS7b-left: 30 trajectories, 19 measurements 2.5–4h after NEBD. Fixed 3h score AUC 0.67556, negative temporal mean 0.60000, mean absolute first difference 0.55556; 2,000 ovocyte-level shuffled-label null median 0.50222, 95% range [0.28889,0.71556]. This is exploratory genotype discrimination, not prediction of PSSC; no animal-level independence. Temporal scores do not outperform the baseline.

## Cross-workbook independence audit
Source: https://pmc-oa-opendata.s3.amazonaws.com/PMC12618256.1/43587_2025_997_MOESM{N}_ESM.xlsx, N=20,21,22,24.
Parse sheet1, split on time reset to 0; time columns M,I,M,G respectively. For each block, retain exactly 16 timepoints 0,6,...,90 min and numeric complete columns right of the time column. Group identical ordered numeric vectors (exact equality, no tolerance). Counts 59,60,111,142; total 372. Unique vectors 140; 59 repeated-vector groups, of which 58 span multiple workbooks. 232 redundant vector occurrences by this definition. Examples (workbook:block zero-based:column): 20:0:T = 21:0:AF = 22:0:AF; 20:0:AB = 21:0:J. Shared controls or overlapping presentation may explain these matches; this is NOT evidence of misconduct or proof of biological identities. Do not treat figure workbooks as independent cohorts; exclude identical traces from opposite folds, and require donor/batch provenance before scientific validation.

## Status
Acquisition and exploratory calculations PASS; temporal superiority FAIL; independently validated nonlinear predictor UNVERIFIED. Fig5 REC8 intensity and later chromosome counts are measured in separate fixed/prepared populations; row-order pairing would be invalid. CENP-A centromere measurements likewise cannot be joined to individual live-cell outcomes by row index. No commercial efficacy claim. No new deployment or spending authorized.
