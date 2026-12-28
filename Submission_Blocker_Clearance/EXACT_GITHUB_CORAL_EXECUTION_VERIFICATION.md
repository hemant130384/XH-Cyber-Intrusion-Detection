# Exact GitHub CORAL script — clean execution verification

Date: 28 December 2026

The repository's `reproduce_transfer_coral.py` (Git blob SHA `2f9f5e460bacf1d449e0fab626781bb04483622b`) was executed in a fresh Python subprocess against the five verified dataset files. The process returned exit code 0 and generated the metrics, threshold-sensitivity, feature-shift, confusion-matrix, classification-report, prediction and metadata outputs.

Input identity: all five SHA-256 hashes recorded in `run_metadata.json` matched the previously recorded expected hashes.
Rows: CIC 14,155; UNSW 12,700 (11,072 benign; 1,628 attack).
Schema: 49 UNSW fields.
Environment: Python 3.13.5; NumPy 2.3.5; pandas 2.2.3; scikit-learn 1.8.0.

## Exact repository-script results

| Model | Treatment | Threshold | Accuracy | Balanced accuracy | Macro-F1 | Attack recall | ROC-AUC |
|---|---|---:|---:|---:|---:|---:|---:|
| Random Forest | SourceOnly | 0.279589 | 88.1102% | 57.7108% | 60.0794% | 16.8305% | 85.9853% |
| Random Forest | CORAL | 0.279589 | 78.1181% | 52.0325% | 51.9896% | 16.9533% | 60.7258% |
| Extra Trees | SourceOnly | 0.628181 | 87.1811% | 50.0000% | 46.5758% | 0.0000% | 87.7487% |
| Extra Trees | CORAL | 0.628181 | 85.8504% | 49.3154% | 46.3587% | 0.1843% | 69.8899% |

The exact repository script's outputs match the earlier interactive reconstruction to displayed rounding. The clean run confirms that the repository script can execute end-to-end with the supplied inputs and recorded environment.

## Interpretation and limits
CORAL did not improve the tested transfer performance. Accuracy alone is misleading under target class imbalance. This is a single-seed, single-source-split binary transfer diagnostic with six approximate feature correspondences. It does not establish robust cross-network generalization or production readiness. This is an independent reconstruction, not recovery of the unavailable original CORAL experiment.
