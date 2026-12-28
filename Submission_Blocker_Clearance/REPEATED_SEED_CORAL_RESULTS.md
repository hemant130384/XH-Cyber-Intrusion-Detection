# Five-seed CIC-IDS2017 to UNSW-NB15 transfer and CORAL evaluation

**Run date:** 28 December 2026  
**Seeds:** 2031, 2032, 2033, 2034, 2035  
**Status:** Five independent seed runs completed.

## Protocol
- Sample 0.5% within each 100,000-row chunk, using the current seed as the sampling random state for both datasets.
- Corrected 49-field UNSW-NB15 positional schema.
- Six approximate mapped features: duration, destination port, forward/backward packet counts and forward/backward byte counts.
- CIC-only stratified 80/20 train/validation split for each seed.
- Clip negative values to zero, apply log1p, fit median imputation and standardization on CIC training data only.
- Random Forest and Extra Trees, 100 trees each, min_samples_leaf=2, documented class weights.
- Threshold selected by maximizing balanced accuracy on CIC validation ROC curve, then applied unchanged to UNSW.
- CORAL uses unlabeled target features, covariance regularization epsilon 1e-5.
- UNSW labels are used only for final evaluation, not training, preprocessing, threshold selection or CORAL alignment.

## Five-seed summary

Values are mean ± sample standard deviation, in percentage points.

| Model | Treatment | Balanced accuracy | Macro-F1 | Attack recall |
|---|---|---:|---:|---:|
| Random Forest | Source-only | 60.53 ± 13.28 | 59.55 ± 10.71 | 23.83 ± 31.19 |
| Random Forest | CORAL | 51.00 ± 2.41 | 50.66 ± 2.87 | 14.85 ± 7.38 |
| Extra Trees | Source-only | 50.03 ± 0.07 | 46.75 ± 0.21 | 0.10 ± 0.13 |
| Extra Trees | CORAL | 49.63 ± 1.56 | 47.57 ± 2.64 | 2.74 ± 5.15 |

## Interpretation
CORAL reduced mean Random Forest macro-F1 by about 8.89 percentage points. Extra Trees macro-F1 increased by about 0.48 points, but balanced accuracy remained close to 50% and attack recall remained very low. These results do not demonstrate a consistent CORAL benefit.

The seed-wise variation combines chunk-level sampling variation, source split variation and estimator randomness. It is not five independent external-dataset replications. This is an independent reconstruction based on the documented protocol, not a bit-for-bit reproduction of the unavailable original CORAL experiment.

## Limitations
One dataset pair, binary labels, six approximate feature correspondences and one fixed transfer direction. Results do not establish robust cross-network generalization or production readiness. Report macro-F1, balanced accuracy, attack recall and ROC-AUC alongside accuracy because the target sample is imbalanced.

## Companion artifacts
- The complete run package is available as the conversation attachment `XH_Cyber_CORAL_Repeated_Seeds_2031_2035.zip`.
- The revised manuscript adds Table 12 with these five-seed results; manuscript files are provided separately in the conversation.
