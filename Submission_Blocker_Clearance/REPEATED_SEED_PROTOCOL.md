# Repeated-seed protocol and run inventory

Seeds executed independently: 2031, 2032, 2033, 2034, 2035.

For every seed:
1. Sample 0.5% from every 100,000-row chunk of CIC-IDS2017 and each UNSW-NB15 CSV using that seed.
2. Use the corrected 49-column UNSW schema.
3. Use six mapped features: duration, destination port, forward/backward packet counts, forward/backward byte counts.
4. Create a stratified 80/20 CIC source train/validation split using the seed.
5. Clip negative values, apply log1p, fit median imputation and StandardScaler on CIC training only.
6. Fit Random Forest and Extra Trees with 100 trees, min_samples_leaf=2 and the documented class weights.
7. Choose the probability threshold by maximizing balanced accuracy on CIC validation (ROC curve); apply unchanged to UNSW.
8. Evaluate source-only and CORAL target features. CORAL uses unlabeled target covariance and epsilon 1e-5. UNSW labels are held for evaluation only.

Each seed has a separate metrics CSV and confusion matrices. Aggregate means and sample SDs are reported in FIVE_SEED_CORAL_EVALUATION.md.

This is an independent reconstruction, not bit-for-bit reproduction of the unavailable original CORAL experiment. The five seeds vary chunk sampling and source split; they do not constitute five independent dataset pairs.
