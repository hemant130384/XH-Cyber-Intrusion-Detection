# XH-Cyber reproducibility release addendum — 28 December 2026

This addendum describes the separate 94-file companion reproducibility release and its verification boundaries. It does not imply that the full archive is uploaded to this GitHub repository or that every historical experiment is bit-for-bit reproducible.

## Companion archive contents

The separately supplied archive contains executable scripts, run metadata, saved outputs, per-seed metrics, confusion matrices, environment information, input checksums and verification reports for:

1. **CIC common-11-class reconstruction (seeds 2026–2030).** A fresh execution completed for all five seeds. Its 15 model/seed metric rows matched the previously saved reconstruction, and all 15 confusion matrices were byte-identical. This is an independent reconstruction, not a bit-for-bit recovery of the original historical variable-class experiment.
2. **CIC-to-UNSW transfer/CORAL reconstruction (seeds 2031–2035).** The corrected 49-column UNSW schema and six approximate feature mappings were used. Preprocessing and threshold selection were source-only; target labels were reserved for final evaluation. Per-seed metrics, thresholds, confusion matrices, feature-shift diagnostics, metadata and code are included.
3. **Exact execution of the repository's then-current transfer script.** The GitHub script was executed in a fresh Python subprocess and generated the expected artifacts; the five recorded input-file hashes matched.
4. **Dataset and saved-results verification.** The archive includes dataset checksums, audit utilities and verification outputs. Raw benchmark data are not included.

The archive contains 94 files. It is a separate companion deliverable; it has not been fully uploaded or mirrored file-by-file in this GitHub repository.

## Dataset provenance

The authentic CIC-IDS2017 archive and four UNSW-NB15 CSV inputs were supplied in the working session and their SHA-256 hashes and byte sizes were checked against the recorded provenance. The four UNSW files were structurally checked for 49 fields per data row. Obtain benchmark datasets from their providers and follow provider citation and use terms. A matching checksum establishes file identity, not permission to redistribute.

Exact UNSW release/version, access date and rights notice still require authoritative source-level confirmation. Do not assign a blanket redistribution licence to third-party datasets.

## Environment

The fresh CIC common-11-class reconstruction ran on Python 3.13.5 / Linux x86_64 with NumPy 2.3.5, pandas 2.2.3, scikit-learn 1.8.0, SciPy 1.17.0, joblib 1.5.3 and threadpoolctl 3.6.0. The run was not performed in a newly isolated virtual environment; it must not be described as clean-room certification. Experiment-specific environment notes are included in the companion archive.

## Reproduction commands

For the common-11-class reconstruction, use the script and command documented in the archive's CIC reconstruction README. For the five-seed transfer/CORAL reconstruction, follow the exact command and input layout in the archive's transfer README. Use the recorded requirements and verify the input checksums before execution.

## Remaining limits

- The original executable script and exact RNG/configuration for the historical variable-class CIC five-seed experiment have not been recovered. The manuscript's primary results from that report are therefore described as recovered results with arithmetic verification, not a fresh historical rerun.
- The original historical transfer/CORAL implementation has not been recovered; the supplied five-seed script is an independent reconstruction.
- Historical SHAP/calibration and capture-day configurations were not recovered. Their reruns/diagnostics remain separately labelled.
- The archive verifies the stated reconstructions and saved outputs; it does not prove every historical manuscript result can be regenerated bit-for-bit.
- These are offline benchmark experiments, not evidence of live enterprise effectiveness or deployment readiness.

## GitHub contents versus companion archive

The GitHub repository contains selected manuscripts, scripts, reports, supporting packages and audit materials. It does not contain the complete 94-file companion archive. See the repository README for the current file-level overview. The earlier Zenodo record is a separately versioned deposit; do not imply that it automatically contains this later archive or the current V8 manuscript.
