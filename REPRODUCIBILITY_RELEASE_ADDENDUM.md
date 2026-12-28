# XH-Cyber reproducibility release addendum — 28 December 2026

This note accompanies the reproducibility archive prepared for the current manuscript draft. It documents the experiments that were freshly checked and the boundaries that remain.

## What is included in the reproducibility archive

The companion archive contains executable scripts, run metadata, saved outputs, per-seed metrics, confusion matrices, environment information, input checksums, and verification reports for:

1. **CIC common-11-class reconstruction (seeds 2026–2030).** A fresh execution completed for all five seeds. Its 15 model/seed metric rows matched the previously saved reconstruction, and all 15 confusion matrices were byte-identical. This is an explicitly documented independent reconstruction; it is not a bit-for-bit recovery of the original historical variable-class experiment.
2. **CIC-to-UNSW transfer/CORAL reconstruction (seeds 2031–2035).** The corrected 49-column UNSW schema and documented six approximate feature mappings were used. Preprocessing and threshold selection were source-only; target labels were reserved for final evaluation. Per-seed metrics, thresholds, confusion matrices, feature-shift diagnostics, metadata, and code are included.
3. **Exact execution of the repository's then-current transfer script.** The GitHub script was executed in a fresh Python subprocess. It exited successfully and generated the expected artifacts; all five recorded input-file hashes matched.

## Dataset provenance

Raw benchmark files are not included in the archive. The archive provides SHA-256 checksums for the exact local CIC-IDS2017 archive and four UNSW-NB15 CSV files used in these runs. Obtain datasets from their official providers and follow the providers' citation and use terms. A matching checksum establishes file identity, not permission to redistribute.

## Environment

The fresh CIC reconstruction ran on Python 3.13.5 / Linux x86_64 with NumPy 2.3.5, pandas 2.2.3, scikit-learn 1.8.0, SciPy 1.17.0, joblib 1.5.3, and threadpoolctl 3.6.0. The archive records per-experiment environment details and tested package versions. The run was not performed in a newly isolated virtual environment; it must not be described as clean-room certification.

## Reproduction commands

CIC reconstruction:

```bash
python CIC_Primary_Reconstruction/reproduce_five_seed.py \
  --archive /path/to/MachineLearningCSV.zip \
  --out CIC_Primary_Reconstruction/rebuilt_results
```

For the five-seed transfer/CORAL run, follow the exact command and required input layout in `Transfer_CORAL_Repeated_Seeds/README.md` within the companion archive.

## Remaining limits that must remain visible

- The original executable script and exact RNG/configuration for the historical variable-class CIC five-seed experiment have not been recovered.
- The original historical transfer/CORAL implementation has not been recovered; the included corrected script is an independent reconstruction.
- Historical SHAP/calibration and capture-day configurations were not recovered. Their reruns/diagnostics remain separately labelled.
- The archive validates the stated reconstructions and saved outputs; it does not prove every historical manuscript result can be regenerated bit-for-bit.
- These are offline benchmark experiments, not evidence of deployment or live enterprise effectiveness.

## Files in this repository

The `Submission_Blocker_Clearance/Primary_CIC_Reconstruction/` directory contains the fresh reconstruction verification, five-seed metrics/summary, and run metadata. The full executable/output archive is supplied separately with the manuscript working files; raw datasets are excluded.
