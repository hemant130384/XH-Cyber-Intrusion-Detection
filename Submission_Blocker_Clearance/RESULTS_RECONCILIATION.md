# Results reconciliation — keep both five-seed analyses separate

## A. Recovered original variable-class report
- Seeds: 2026–2030.
- Eligibility: classes with fewer than 10 sampled examples excluded separately within each seed.
- Class coverage varies by seed.
- RF macro-F1: 0.89742 ± 0.025981.
- ET macro-F1: 0.85742 ± 0.034371.
- Validation-weighted soft voting macro-F1: 0.87122 ± 0.042583.
- Verification: displayed aggregate statistics were recalculated from the five per-seed values. This verifies arithmetic, not model training or original split/model RNG settings.

## B. Separate common-11-class independent reconstruction
- Seeds: 2026–2030.
- Class set: intersection of 11 labels eligible in all five sampled runs.
- Split/model RNG settings were made explicit because the exact original settings were unavailable.
- RF macro-F1: 0.904029 ± 0.034871.
- ET macro-F1: 0.898637 ± 0.030143.
- Validation-weighted soft voting macro-F1: 0.895929 ± 0.031692.
- Verification: saved per-seed metrics, per-class supports and all 15 confusion matrices passed local consistency checks. The training script passes syntax compilation and its output schema has been corrected, but the raw CIC archive was not available for a new end-to-end execution in this audit runtime.

**Do not replace A with B or pool them.** They use different class-eligibility rules and are distinct experiments.
