# XH-Cyber: Intelligent ML-Based Cyber Threat Detection

Research companion repository for **“An Intelligent Machine Learning-Based Framework for Cyber Threat Detection in Digital Business Ecosystems.”**

## Authors
- Mr. Hemant Kumar
- Ms. Shefali Aggarwal

Department of Computer Applications, Post Graduate Government College, Sector-46, Chandigarh, India.

## Manuscript version status (28 December 2026)

The two manuscript files currently committed at the repository root are the earlier stored versions, not the subsequently prepared V9 files. The V9 DOCX and PDF have been verified in the working files but have **not yet replaced** the GitHub copies. Do not treat the repository manuscript files as V9 until a commit replacing both files is visible in the repository history.

## Repository contents

The paths below describe files actually present in this repository; they are not placeholders for folders held only in a separate working archive.

- XH Cyber-threat.docx and XH Cyber-threat.pdf — manuscript files currently stored in the repository.
- reproduce_capture_day.py and reproduce_common11_class_reconstruction.py — supporting experiment scripts.
- reproduce_transfer_coral.py — transfer/CORAL reconstruction script.
- original_five_seed_per_seed_metrics.csv and original_five_seed_summary.csv — recovered original five-seed metrics and summary.
- Capture_Day_Independent_Diagnostic_Package.zip, Common_11_Class_Reconstruction_Package.zip and Transfer_CORAL_Reconstruction_Package.zip — supporting experiment packages.
- Submission_Blocker_Clearance/ — audit reports, environment notes, verification material, scripts and reconstruction outputs.
- Figure_1_XH_Cyber_Architecture.png — framework architecture figure.
- CITATION.cff, LICENSE, LICENSE_NOTE.txt, DATASET_PROVENANCE_AND_ENVIRONMENT.md, EXPERIMENT_STATUS.md, SHA256SUMS.txt, REPRODUCIBILITY_RELEASE_ADDENDUM.md and this README — citation, licensing, provenance, status and reproducibility documentation.

The complete 94-file reproducibility release archive is maintained separately from this GitHub repository. It has **not** been uploaded here in full. The repository listing above is therefore not a claim that every file in that archive is present on GitHub.

## Important: two different five-seed analyses

1. **Recovered original variable-class five-seed validation report** — the primary five-seed results reported in the manuscript. Classes with fewer than 10 sampled records were excluded separately within each seed, so class coverage varied between runs. Aggregate means and sample standard deviations were arithmetically checked against the five per-seed values. This is a recovered results report, not a fresh model-training rerun.
2. **Separate common-11-class reconstruction** — an independent reconstruction using the common intersection of 11 labels and deterministic split/model random states. It is not a bit-for-bit reproduction of the original report and is not interchangeable with the primary results.

Do not combine these result sets or describe the common-11-class reconstruction as the original five-seed experiment.

## Reproducibility status

The repository includes saved-result checks and independent reconstruction materials. Some historical experiment configurations were unavailable and therefore the corresponding work is explicitly labelled as an independent reconstruction or diagnostic. A clean-environment, end-to-end rerun of every experiment has **not** been certified. This repository does not claim bit-for-bit reproduction of every historical result or deployment readiness.

Start with:
1. Submission_Blocker_Clearance/SUBMISSION_BLOCKER_STATUS.md
2. Submission_Blocker_Clearance/RESULTS_RECONCILIATION.md
3. Submission_Blocker_Clearance/SAVED_RESULTS_AUDIT.txt

The saved-results verifier checks existing outputs; it does not retrain models. Consult each experiment's own instructions and status notes before attempting a rerun.

## Datasets

Raw benchmark datasets are not redistributed in this repository. Obtain them from their providers and follow the providers' citation and use terms:

- CIC-IDS2017: https://www.unb.ca/cic/datasets/ids-2017.html
- UNSW-NB15: https://research.unsw.edu.au/projects/unsw-nb15-dataset

Dataset checksums and environment notes are documented in DATASET_PROVENANCE_AND_ENVIRONMENT.md and the relevant audit materials. A matching checksum establishes file identity, not permission to redistribute. No blanket open licence is asserted for third-party datasets.

## Citation and licence

See CITATION.cff for citation metadata and LICENSE for the MIT License covering original project code and documentation owned by the named authors. Third-party datasets and materials subject to separate notices or terms are not relicensed and remain subject to their providers' conditions.

The Zenodo record associated with the earlier archived release is versioned separately. This README does not claim that the current GitHub contents are identical to that Zenodo deposit or that this repository contains the complete 94-file companion archive.

## Reproducibility release addendum

See REPRODUCIBILITY_RELEASE_ADDENDUM.md for the scope of fresh reruns, dataset checksum policy, execution environment, commands, and explicit remaining historical-reproduction limitations. The full 94-file reproducibility release archive is a separate companion deliverable, not a complete directory mirrored in this repository.