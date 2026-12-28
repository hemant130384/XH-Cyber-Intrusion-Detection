# Five-seed CORAL evaluation — 28 December 2026

## Protocol
Five seeds (2031–2035) were run separately using the documented GitHub `reproduce_transfer_coral.py` methodology: 0.5% sampling within each 100,000-row chunk; corrected 49-column UNSW schema; six approximate mapped features; CIC-only stratified 80/20 split; CIC-training-only median imputation and scaling; 100-tree RF/ET; source-validation ROC threshold; CORAL covariance regularization epsilon 1e-5. The same verified CIC and UNSW source files were used; per-seed chunk samples and splits vary.

## Mean ± sample SD across five seeds

| Model | Treatment | Accuracy | Balanced accuracy | Macro-F1 | Attack recall | ROC-AUC |
|---|---|---:|---:|---:|---:|---:|
| Random Forest | Source-only | 87.95 ± 0.50% | 60.53 ± 13.28% | 59.55 ± 10.71% | 23.83 ± 31.19% | 83.60 ± 1.44% |
| Random Forest | CORAL | 78.06 ± 3.50% | 51.00 ± 2.41% | 50.66 ± 2.87% | 14.85 ± 7.38% | 51.31 ± 8.69% |
| Extra Trees | Source-only | 87.42 ± 0.28% | 50.03 ± 0.07% | 46.75 ± 0.21% | 0.10 ± 0.13% | 85.99 ± 2.69% |
| Extra Trees | CORAL | 84.74 ± 2.00% | 49.63 ± 1.56% | 47.57 ± 2.64% | 2.74 ± 5.15% | 70.38 ± 4.74% |

Values are percentages; SD is sample standard deviation in percentage points.

## Interpretation
- Random Forest CORAL reduces mean macro-F1 from 59.55% to 50.66% and mean ROC-AUC from 83.60% to 51.31%.
- Extra Trees has a small mean macro-F1 increase under CORAL (46.75% to 47.57%), but mean balanced accuracy decreases (50.03% to 49.63%) and attack recall remains very low (2.74%).
- CORAL therefore does not show a consistent benefit across the two models.
- Accuracy is misleading under the imbalanced UNSW target sample; emphasize balanced accuracy, macro-F1, attack recall and ROC-AUC.

## Limitations
This is a five-seed independent reconstruction, not a bit-for-bit reproduction of the unavailable original CORAL experiment. It uses one dataset pair, a single six-feature mapping and binary labels. Seed variation resamples both datasets within chunks and changes the source split; it is not independent external-dataset replication. These findings do not establish production readiness or general failure of CORAL.
