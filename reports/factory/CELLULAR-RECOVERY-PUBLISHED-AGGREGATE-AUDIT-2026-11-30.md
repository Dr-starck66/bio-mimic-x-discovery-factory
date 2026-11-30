# BIO-MIMIC X — independent published aggregate audit, 2026-11-30
Retrospective descriptive arithmetic, not raw-data replication, experimental discovery or validation of a proprietary algorithm.

Source: Murray et al., 2023, "Proline pre-conditioning of Jurkat cells improves recovery after cryopreservation", https://pmc.ncbi.nlm.nih.gov/articles/PMC10507795/ (Results, Figures 3 and 4). The article reports mean recovery percentages, rounded. Fig 3 high-density values: control 63, L-proline 70, L-alanine 49. Fig 4 low-density values: control 53, L-proline 77, L-alanine 83. Fig 4 includes the earlier high-density experiment for comparison, not independent evidence. Article reports low-density differences significant, high-density Fig 3 contrasts not significant. No individual observations, covariance, or uncertainty estimates extracted. Different context, not a medical intervention recommendation.

| Compound | Low-density difference (percentage points) | High-density difference (pp) | Descriptive difference of differences (pp) |
|---|---:|---:|---:|
| L-proline | +24 | +7 | 17 |
| L-alanine | +30 | -14 | 44 |

Executed locally via Python:
```python
a={'L-proline':(77-53,70-63),'L-alanine':(83-53,49-63)}
for k,(low,high) in a.items():
    print(k,'low=',low,'high=',high,'contrast=',low-high)
assert a['L-alanine'][0]>0>a['L-alanine'][1]
assert sum(a['L-alanine'])/2==8
```
Observed stdout:
```
L-proline low= 24 high= 7 contrast= 17
L-alanine low= 30 high= -14 contrast= 44
PASS: arithmetic and negative-control check; no inferential test from aggregate means
```
Unweighted average of the two L-alanine contrasts is +8 pp, masking an adverse-direction high-density mean; this is a demonstration of aggregation risk, not proof of harm or statistically significant interaction. Do not combine experiments into a clinical effect. Context stratification and negative-result retention are established methods, not novel IP.

Independent datasets identified:
- Daily et al., Leeds, DOI 10.5518/782, CC BY 4.0, raw cell counts in batches a-h, https://archive.researchdata.leeds.ac.uk/647/1/raw_cell_data.csv ; actual curl returned exit 6 DNS failure; web retrieval rejected text/csv. Readme was retrieved, confirming the file structure, not the contents.
- Bailey et al., Warwick, https://wrap.warwick.ac.uk/id/eprint/154111/ , CC BY 4.0, archive contains recovery/growth CSV files; raw bytes not acquired.
- Jurkat physical cryopreservation data DOI 10.15454/1U9454; web endpoint timed out.

Acceptance boundary: PASS arithmetic on explicitly published summary values and sign reversal check. PARTIAL descriptive audit example. FAIL Leeds raw file acquisition. UNVERIFIED statistical interaction, held-out model performance, tissue efficacy and commercial acceptance. No cost or new engine.
