# Dataset provenance and computational environment

Status reconciled: 28 December 2026. Raw benchmark data are not redistributed in this repository or in the companion reproducibility archive.

## CIC-IDS2017
- Official landing page: https://www.unb.ca/cic/datasets/ids-2017.html
- Dataset paper DOI: https://doi.org/10.5220/0006639801080116
- Recorded workspace archive SHA-256: `c3f26274b36c837ccf28ffd2dbf4582941c30b3ee70a635c6e5b2f87c4727928`
- The authentic archive was supplied in the working session and its hash was recomputed to match this value.
- Cite the dataset paper and follow the provider's terms. Do not assume a blanket open licence where the provider has not granted one.

## UNSW-NB15
- Official project page: https://research.unsw.edu.au/projects/unsw-nb15-dataset
- Dataset paper DOI: https://doi.org/10.1109/MilCIS.2015.7348942
- Dataset rights record: https://researchdata.edu.au/the-unsw-nb15-dataset/1957529
- Four supplied CSV files were checked in the working session. Their recorded SHA-256 values are:
  - UNSW-NB15_1.csv — `7d851bbeabd27894ce39c8e78835c73341fc946652fb7743b9eff193b55eb511`
  - UNSW-NB15_2.csv — `6130ad02873cc6069ae695cf2844f2e8c2e9a9a1b7532dd82ab8f202757cacf8`
  - UNSW-NB15_3.csv — `ae990a96c3dfcd425ce2801aadb1727a34d5e0ae6d8215dbcdae60dedfaef640`
  - UNSW-NB15_4.csv — `cdf563692d51d405541dd659ddcdad9fa01f001f05fe9fc4b67f00ca12fbc96a`
- Structural checks found 49 fields in each raw data row. The CSVs have no header row; the corrected schema must be supplied explicitly.
- Exact release/version, access date and applicable rights terms still require authoritative source-level confirmation before making a more specific licensing claim.

A checksum establishes identity of the checked file, not permission to redistribute it.

## Computational environment

The fresh CIC common-11-class reconstruction was recorded on Python 3.13.5 / Linux x86_64 with NumPy 2.3.5, pandas 2.2.3, scikit-learn 1.8.0, SciPy 1.17.0, joblib 1.5.3 and threadpoolctl 3.6.0. Individual packages and tested versions are documented in the companion archive. This run was not performed in a newly isolated virtual environment and is not clean-room certification.

Other experiment packages record their own environment details. Do not treat one environment snapshot as a universal lockfile for every experiment.

## Verification boundaries

- The recovered original variable-class five-seed report has arithmetic verification; this does not establish fresh retraining of the historical experiment.
- The common-11-class reconstruction was freshly executed for five seeds; its saved model/seed metric rows and confusion matrices passed the recorded comparisons.
- The transfer/CORAL five-seed package is an independent reconstruction, not recovery of the original historical implementation. A separate exact execution of the repository's then-current transfer script is also documented.
- Historical SHAP/calibration and capture-day configurations were not recovered; their results remain separately labelled.
- A complete clean-environment rerun of every historical experiment has not been certified.
