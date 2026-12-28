# XH-Cyber — Submission blocker clearance audit

Audit date: 28 December 2026

## Completed in this audit
- Recomputed the common-11-class reconstruction summary directly from the saved five per-seed metrics.
- Checked that the 15 saved confusion matrices have matching row/column labels and totals equal to the corresponding held-out test sizes.
- Checked per-class support totals against held-out test sizes.
- Corrected the reconstruction script's result-field names and added per-model elapsed-time capture so its output schema matches the saved CSV schema.
- Recorded the reconstruction environment: Python 3.13.5; NumPy 2.3.2; pandas 2.2.3; scikit-learn 1.8.0.
- Preserved the existing saved outputs and did not replace their metrics.

## Result sets that must remain separate
1. **Recovered original variable-class five-seed report:** RF macro-F1 0.89742 ± 0.025981; ET 0.85742 ± 0.034371; validation-weighted voting 0.87122 ± 0.042583. Its displayed summary arithmetic is independently verified from the five per-seed values. This is not a fresh model-training rerun, and class coverage varies by seed.
2. **Independent common-11-class reconstruction:** RF macro-F1 0.904029 ± 0.034871; ET 0.898637 ± 0.030143; validation-weighted voting 0.895929 ± 0.031692. Its saved per-seed metrics, class reports and confusion matrices pass local consistency checks. It is not a bit-for-bit reproduction of the original variable-class experiment.

## Still blocking a fully certified submission
- The authentic CIC-IDS2017 `MachineLearningCSV.zip` is not present in the audit runtime, so the corrected script cannot be executed end-to-end here. The archive identity is recorded in prior metadata, but the input bytes were not available for a fresh hash check.
- The UNSW-NB15 source files are not present in the audit runtime. Their four hashes are recorded in prior provenance, but cannot be freshly recomputed here.
- The exact UNSW release/version, access date and rights notice for the files actually used still need to be reconciled against the official source and Australian Research Data Commons rights record. The CIC provider requests citation but the checked landing page does not state a clear standard open licence. Do not add a blanket redistribution licence to either dataset.
- Original SHAP and calibration arrays/configuration were not recovered; those results remain historical/preliminary unless regenerated.
- The original capture-day estimator configuration was not recovered. Keep only the explicitly labelled independent diagnostic reconstruction or recover the original source.
- The original CIC-to-UNSW/CORAL code and full configuration were not recovered. The transfer result remains an independent reconstruction, not an exact rerun.
- Bibliographic identity checks have been completed for references [1]–[10] in the reference-corrected v3 manuscript; in-text numbering integrity passes. Journal-specific formatting remains pending.
- A target journal has not been selected, so journal-specific word limits, reference style, figure specifications, declarations and cover-letter requirements cannot be finalized.
- Use `XH_Cyber-threat_reference-corrected_v3.docx` as the current author-review base rather than `XH_Cyber_Final_Consolidated_Manuscript.docx`: v3 contains ten references with complete citation-number coverage, whereas the consolidated copy contains only six references and leaves reference [5] uncited. This is a version-control recommendation, not a certification that v3 is ready to submit.
- Do not overwrite the existing GitHub archive or Zenodo v1.0.0 record. A new release should be built from a reconciled manuscript and verified package, then archived as a new version.

## Submission decision
**Not yet certified submission-ready.** This audit improves saved-result integrity checks and documents remaining limitations. It does not substitute for missing dataset inputs, original scripts, complete clean-room execution, or journal-specific checks.


## Complete dataset-input availability and identity check — 28 December 2026
All five required raw dataset inputs have now been supplied in the working session and their SHA-256 hashes and byte sizes recomputed. The values match the earlier provenance record exactly:
- `MachineLearningCSV.zip`: 235,102,953 bytes; SHA-256 `c3f26274b36c837ccf28ffd2dbf4582941c30b3ee70a635c6e5b2f87c4727928`. The archive contains eight CSV members.
- `UNSW-NB15_1.csv`: 168,979,718 bytes; SHA-256 `7d851bbeabd27894ce39c8e78835c73341fc946652fb7743b9eff193b55eb511`.
- `UNSW-NB15_2.csv`: 165,221,021 bytes; SHA-256 `6130ad02873cc6069ae695cf2844f2e8c2e9a9a1b7532dd82ab8f202757cacf8`.
- `UNSW-NB15_3.csv`: 154,588,103 bytes; SHA-256 `ae990a96c3dfcd425ce2801aadb1727a34d5e0ae6d8215dbcdae60dedfaef640`.
- `UNSW-NB15_4.csv`: 97,588,754 bytes; SHA-256 `cdf563692d51d405541dd659ddcdad9fa01f001f05fe9fc4b67f00ca12fbc96a`.

A first-data-row structural check found 49 comma-separated fields in each UNSW CSV, consistent with the corrected 49-field schema. The authentic CIC archive is now available, so dataset absence is no longer a blocker. The remaining execution task is to run the corrected reconstruction pipeline end-to-end in the recorded compatible environment, save outputs, and independently verify them. The previously supplied CORAL report remains an independent one-seed reconstruction, not proof of exact reproduction of the original experiment.
