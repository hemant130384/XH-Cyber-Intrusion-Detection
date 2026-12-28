# Recorded reconstruction environments and verification status

## Common-11-class CIC reconstruction

The fresh five-seed independent reconstruction ran on Python 3.13.5 / Linux x86_64 with NumPy 2.3.5, pandas 2.2.3, scikit-learn 1.8.0, SciPy 1.17.0, joblib 1.5.3 and threadpoolctl 3.6.0. Its 15 model/seed metric rows matched the saved reconstruction (excluding runtime fields), and all 15 confusion matrices were byte-identical.

## CIC-to-UNSW transfer/CORAL repository script

The then-current `reproduce_transfer_coral.py` was subsequently executed in a fresh Python subprocess. It exited with code 0 and generated the expected artifacts. All five input-file SHA-256 hashes matched the recorded values. The exact execution environment and metrics are recorded in `EXACT_GITHUB_CORAL_EXECUTION_VERIFICATION.md`.

## Dataset inputs

The authentic CIC-IDS2017 archive and four UNSW-NB15 CSV files were supplied in the working session and their hashes were recomputed to match the recorded provenance. The UNSW files were structurally checked as 49-field records.

## Limits

These checks support the defined independent reconstructions and execution of the current transfer script. They do not establish a clean-room rerun of every experiment, recovery of unavailable historical executable configurations, or bit-for-bit reproduction of all manuscript results. Environment snapshots are experiment-specific; do not treat one package list as a universal lockfile.
