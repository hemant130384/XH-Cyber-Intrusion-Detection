# Fresh CIC reconstruction verification

Date: 28 December 2026

- Five seeds completed: 2026–2030.
- Per-seed/model metric rows: 15 (expected 15).
- Metric values and recorded model weights match the previously saved independent reconstruction: **PASS**.
- Confusion matrices byte-identical: **15/15**.
- All five seeds completed with 70 numeric predictors and 11 common eligible classes.
- Fresh run used Python 3.13.5, NumPy 2.3.5, pandas 2.2.3, scikit-learn 1.8.0, SciPy 1.17.0.

This verifies the documented independent reconstruction against its previously saved output. It does **not** verify the unavailable original historical experiment script or establish bit-for-bit reproduction of the historical variable-class results.

Raw dataset files are not included. Their SHA-256 values and the exact command are in the reproducibility addendum attached to the manuscript workspace.
