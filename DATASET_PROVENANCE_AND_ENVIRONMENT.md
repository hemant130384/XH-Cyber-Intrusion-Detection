# Dataset provenance and computational environment

## CIC-IDS2017
- Official landing page: https://www.unb.ca/cic/datasets/ids-2017.html
- Dataset paper DOI: https://doi.org/10.5220/0006639801080116
- Workspace archive SHA-256: `c3f26274b36c837ccf28ffd2dbf4582941c30b3ee70a635c6e5b2f87c4727928`
- Raw archive is not included. Verify provider terms and cite the dataset paper.

## UNSW-NB15
- Official project page: https://research.unsw.edu.au/projects/unsw-nb15-dataset
- Dataset paper DOI: https://doi.org/10.1109/MilCIS.2015.7348942
- Dataset rights record: https://researchdata.edu.au/the-unsw-nb15-dataset/1957529
- Raw CSV files are not included. Confirm provider licence and file provenance before redistribution.

## Environment snapshot
Prior workspace versions: Python 3.13.5, NumPy 2.3.5, pandas 2.2.3, scikit-learn 1.8.0, SciPy 1.17.0, python-docx 1.2.0 and SHAP 0.50.0. This is an observed environment snapshot, not a pinned lockfile.

## Verification boundary
The original five-seed report and its arithmetic audit are included. Arithmetic verification does not establish that model training was rerun. The common-11-class, capture-day and transfer/CORAL results are identified as separate independent reconstructions. A complete clean-environment rerun of all scripts remains outstanding.
