# XH-Cyber: Intelligent ML-Based Cyber Threat Detection

Research companion repository for **“An Intelligent Machine Learning-Based Framework for Cyber Threat Detection in Digital Business Ecosystems.”**

## Authors
- Mr. Hemant Kumar
- Ms. Shefali Aggarwal

Department of Computer Applications, Post Graduate Government College, Sector-46, Chandigarh, India.

## Contents
- `Manuscript/` — corrected Word and PDF manuscript.
- `Source_Code/` — experiment scripts. The common-11-class script is explicitly named as a separate reconstruction.
- `Experimental_Results/` — original recovered five-seed per-run metrics and arithmetic-verified summary.
- `Audit_Reports/` — original validation report and independent audit/reconstruction reports.
- `Capture_Day/`, `Transfer_CORAL/`, `SHAP_Calibration_Rerun/` — supporting experiment packages.
- `Reproducibility/` — experiment distinctions and verification limitations.
- `Figures/` — framework architecture image.

## Important: two different five-seed analyses
1. **Original recovered five-seed validation report** — primary five-seed results in the corrected manuscript. Classes with fewer than 10 sampled records were excluded separately within each seed, so class coverage varied between runs. Aggregate means and sample SD values were arithmetically checked against the five per-seed values. See `Experimental_Results/` and `Audit_Reports/`.
2. **Separate common-11-class reconstruction** — an independent sensitivity reconstruction using a common intersection of 11 labels and explicit deterministic split/model random states. It is not a bit-for-bit reproduction of the original report and is not interchangeable with the primary results. See `Reproducibility/Common_11_Class_Reconstruction_Package.zip`.

Do not combine these result sets or describe the common-11-class reconstruction as the original five-seed experiment.

## Reproducibility status
Some experiments are independent reconstructions because original executable configurations were unavailable. A clean-environment, end-to-end rerun of every experiment has **not** been certified. This package does not claim bit-for-bit reproducibility or deployment readiness.

## Datasets
Raw benchmark datasets are not bundled. Obtain them from their official providers and follow provider terms:
- CIC-IDS2017: https://www.unb.ca/cic/datasets/ids-2017.html
- UNSW-NB15: https://research.unsw.edu.au/projects/unsw-nb15-dataset

See `Dataset_Provenance/DATASET_PROVENANCE_AND_ENVIRONMENT.md`. Dataset files are not redistributed here.

## Citation and licence
See `CITATION.cff` for citation metadata and `LICENSE` for the MIT License covering original project code and documentation owned by the named authors. Third-party datasets and materials subject to separate notices or terms are not relicensed and remain subject to their providers’ conditions. No DOI or published GitHub URL is claimed by this archive.


## Submission blocker clearance (28 December 2026)

The `Submission_Blocker_Clearance/` directory contains the reference audit, five-seed result reconciliation, saved-results integrity report, environment notes, corrected independent reconstruction script and saved-results verifier.

Start with:
1. `Submission_Blocker_Clearance/SUBMISSION_BLOCKER_STATUS.md`
2. `Submission_Blocker_Clearance/RESULTS_RECONCILIATION.md`
3. `Submission_Blocker_Clearance/SAVED_RESULTS_AUDIT.txt`

The saved-results verifier checks existing outputs; it does not retrain models. The independent reconstruction script requires the authentic CIC-IDS2017 `MachineLearningCSV.zip` archive and must be executed in the recorded environment for a fresh run. The repository does not claim clean-room, end-to-end reproduction or journal submission readiness.


## Reproducibility release addendum

See [`REPRODUCIBILITY_RELEASE_ADDENDUM.md`](REPRODUCIBILITY_RELEASE_ADDENDUM.md) for the scope of fresh reruns, dataset checksum policy, execution environment, commands, and explicit remaining historical-reproduction limitations. Fresh CIC reconstruction metrics and metadata are in `Submission_Blocker_Clearance/Primary_CIC_Reconstruction/`.
