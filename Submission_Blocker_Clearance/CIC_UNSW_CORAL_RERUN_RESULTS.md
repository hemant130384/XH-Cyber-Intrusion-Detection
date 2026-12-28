# CIC-IDS2017 → UNSW-NB15 transfer/CORAL independent rerun

Date: 28 December 2026
Seed: 2031

## Input identity
The CIC archive and all four UNSW-NB15 CSV files supplied for this run were SHA-256 checked. All five hashes and byte sizes match the previously recorded provenance values. Each UNSW data row has 49 comma-separated fields; the corrected 49-column schema includes `ct_dst_src_ltm`.

## Reconstructed protocol
- 0.5% uniform sampling within each 100,000-row chunk of all eight CIC CSV members and four UNSW files, using seed 2031.
- Six approximate cross-dataset features: `dur`, `dsport`, `Spkts`, `Dpkts`, `sbytes`, `dbytes`.
- CIC Flow Duration converted from microseconds to seconds; CIC labels mapped to BENIGN/ATTACK.
- Negative feature values clipped to zero and log1p applied.
- Stratified CIC-only 80/20 train/validation split, random_state=2031.
- Median imputation and StandardScaler fitted on CIC training data only.
- Random Forest: 100 trees, min_samples_leaf=2, class_weight=balanced_subsample.
- Extra Trees: 100 trees, min_samples_leaf=2, class_weight=balanced.
- Each threshold selected by maximizing balanced accuracy on CIC validation only, using distinct validation probabilities.
- CORAL applied to unlabeled UNSW features only; UNSW labels were reserved for final scoring.

## Results
| Model | Treatment | Threshold | Accuracy | Balanced accuracy | Macro-F1 | Attack recall |
|---|---|---:|---:|---:|---:|---:|
| Random Forest | Source-only | 0.279589 | 88.1102% | 57.7108% | 60.0794% | 16.8305% |
| Random Forest | CORAL | 0.279589 | 78.1260% | 52.0370% | 51.9947% | 16.9533% |
| Extra Trees | Source-only | 0.628181 | 87.1811% | 50.0000% | 46.5758% | 0.0000% |
| Extra Trees | CORAL | 0.628181 | 85.8504% | 49.3154% | 46.3587% | 0.1843% |

These values reproduce the independent reconstruction report's displayed values to its rounding precision. The Random Forest source-only accuracy is high while attack recall is low, so accuracy alone must not be presented as strong intrusion detection. CORAL reduced Random Forest accuracy and macro-F1 and did not materially improve attack recall. Extra Trees did not detect target attacks in the source-only condition at its CIC-selected threshold.

## Interpretation and limits
This is a successful fresh execution of the written independent reconstruction protocol using the supplied authentic input files. It is **not** a bit-for-bit reproduction of the original CORAL experiment: the original executable and saved original predictions were not recovered. It is one seed and one CIC split, not repeated-seed validation. The six feature correspondences are approximate; the experiment does not establish robust cross-network generalization or production readiness.

Detailed CSV metrics, confusion matrices, classification reports, predictions, input hashes, environment metadata, and the standalone script are in the downloadable rerun package.
