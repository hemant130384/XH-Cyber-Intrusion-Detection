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
