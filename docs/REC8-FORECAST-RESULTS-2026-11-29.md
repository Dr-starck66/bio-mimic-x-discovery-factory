# REC8 — Exploratory scattering-volume forecast
Executed on existing DUALITY X VM. No deployment or expenditure authorized.

## Fixed forecasts, 60 min to 120 min
372 complete traces, 140 exact groups using 0–90 min, one group with conflicting 120-min target excluded. 139 groups evaluated. MAE: persistence 0.648809; median of last five samples 0.677286; linear extrapolation 0.717211; robust trend 0.710742. This retrospective deduplication uses data after the forecast cutoff, hence the following stricter sensitivity analysis.

## Cross-workbook test
Grouping uses only 0–60 min observations, exact equality. All groups spanning a held-out workbook and others excluded from its training and test. Fixed ridge penalty 1, training-only scaling; linear features last level, slope, mean, standard deviation, roughness; nonlinear adds squared level/slope and interaction. No tuning on test. 132 groups, 5 with conflicting targets (mean of distinct targets in first analysis). Two evaluable exclusive workbook folds:
- Workbook 20: 82 train, 13 test; persistence MAE 0.208345, linear 0.609894, nonlinear 0.606730.
- Workbook 24: 30 train, 62 test; persistence 0.857583, linear 0.814426, nonlinear 0.808587.
- Weighted over 75 test groups: persistence 0.745049, linear 0.778974, nonlinear 0.773599.
Sensitivity: exclude all 5 ambiguous targets. 127 groups, 74 evaluated; weighted MAE persistence 0.751905, linear 0.788414, nonlinear 0.782267. No overall gain. Nonlinear improves workbook 24 only; worse on workbook 20. No independent donor labels, no claim of external biological validation, no PSSC prediction.

## Reproduction
Node 20+ (network access), run analysis/rec8_scattering_forecast.mjs then analysis/rec8_cross_workbook_ridge.mjs. For sensitivity, set records used in both train and test to records.filter(d=>!d.ambiguous). Source SHA-256 printed by first script. No original data redistribution. Results are scientific negative controls and not clinical claims.
