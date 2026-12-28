# CORAL source and results reconciliation — 28 December 2026

## Implementations and their status

1. `cross_dataset_transfer.py` is an older recovered script with a 48-field UNSW positional schema despite the supplied CSV rows containing 49 fields. Its sampling procedure also differs from the documented 0.5% uniform chunk sample. Do not treat its outputs as verified evidence.
2. `reproduce_transfer_coral.py` is the current independent reconstruction script. It uses the corrected 49-field UNSW schema, 0.5% per 100,000-row chunk, seed 2031, CIC-only 80/20 split, CIC-train-only imputation/scaling, 100-tree RF/ET, source-validation thresholds and CORAL. It is not the unavailable original historical CORAL script.
3. A separate interactive reconstruction on 28 December used the same broad sampling and feature protocol but differed in implementation details (including covariance regularization and threshold search). Do not describe the implementations as byte-for-byte identical.

## Exact GitHub script execution — later verification

The then-current GitHub `reproduce_transfer_coral.py` was subsequently executed in a fresh Python subprocess against the five verified dataset inputs. It exited with code 0 and generated the expected metrics, threshold-sensitivity, feature-shift, confusion-matrix, classification-report, prediction and metadata outputs. All five input SHA-256 hashes matched the recorded values.

See `EXACT_GITHUB_CORAL_EXECUTION_VERIFICATION.md` for exact metrics and environment. This later successful execution supersedes the earlier note below that a standalone run remained advisable because the run had timed out. It verifies execution of the current independent reconstruction script, not recovery of the original historical CORAL implementation.

## Results and interpretation

The exact repository-script results are:
| Model | Treatment | Accuracy | Balanced accuracy | Macro-F1 | Attack recall |
|---|---|---:|---:|---:|---:|
| Random Forest | Source only | 88.1102% | 57.7108% | 60.0794% | 16.8305% |
| Random Forest | CORAL | 78.1181% | 52.0325% | 51.9896% | 16.9533% |
| Extra Trees | Source only | 87.1811% | 50.0000% | 46.5758% | 0.0000% |
| Extra Trees | CORAL | 85.8504% | 49.3154% | 46.3587% | 0.1843% |

CORAL did not improve the tested transfer performance. Accuracy alone is misleading under class imbalance; balanced accuracy, macro-F1 and attack recall show weak attack detection. The exact repository-script run is a single-seed, single-source-split binary transfer diagnostic using six approximate feature correspondences. The separately supplied five-seed transfer/CORAL package is a distinct independent reconstruction; do not pool it with this exact-script run.

## Reproducibility boundary

The input identities and successful execution of the current reconstruction script have been checked. This does not recover the original historical CORAL implementation, establish robust cross-network generalisation, or demonstrate production readiness. Keep the older 48-column/double-sampled script and its outputs clearly labelled as superseded if retained.
