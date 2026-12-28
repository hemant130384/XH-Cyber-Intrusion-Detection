# Results reconciliation — keep both five-seed analyses separate

Status reconciled: 28 December 2026. The manuscript and archive report distinct experiment families; values must not be pooled or substituted.

## A. Recovered original variable-class report
- Seeds: 2026–2030.
- Eligibility: classes with fewer than 10 sampled examples excluded separately within each seed.
- Class coverage varies by seed.
- RF macro-F1: 0.89742 ± 0.025981.
- ET macro-F1: 0.85742 ± 0.034371.
- Validation-weighted soft voting macro-F1: 0.87122 ± 0.042583.
- Verification: displayed aggregate statistics were recalculated from the five per-seed values. This verifies arithmetic, not model training or recovery of the original split/model RNG configuration.

## B. Separate common-11-class independent reconstruction
- Seeds: 2026–2030.
- Class set: intersection of 11 labels eligible in all five sampled runs.
- Split/model RNG settings were made explicit because the exact original settings were unavailable.
- RF macro-F1: 0.904029 ± 0.034871.
- ET macro-F1: 0.898637 ± 0.030143.
- Validation-weighted soft voting macro-F1: 0.895929 ± 0.031692.
- Verification: a fresh five-seed execution completed. The 15 model/seed metric rows matched the saved reconstruction (excluding runtime fields), and all 15 confusion matrices were byte-identical. This supports reproducibility of this defined reconstruction, not bit-for-bit reproduction of experiment A.

**Do not replace A with B or pool them.** They use different class-eligibility rules and are distinct experiments.

## C. CIC-to-UNSW transfer/CORAL
The separate five-seed transfer/CORAL reconstruction (seeds 2031–2035) is documented in the companion archive with per-seed metrics, thresholds, confusion matrices, feature-shift diagnostics and metadata. It uses a corrected 49-field UNSW schema and six approximate feature mappings. The original historical CORAL implementation/configuration was not recovered, so this remains an independent reconstruction. A separate exact execution of the then-current GitHub transfer script is documented as a code-execution check, not historical experiment recovery.

## Interpretation boundary
The capture-day diagnostic reports attack recall below 1% for both base learners at validation-selected thresholds. Transfer results show weak cross-dataset performance and no consistent benefit from CORAL. These findings should be interpreted as limitations of the evaluated offline prototype, not evidence of robust cross-network generalisation or production readiness.
