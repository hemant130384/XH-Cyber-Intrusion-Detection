# XH-Cyber — current submission and reproducibility status

**Status date: 28 December 2026.** This is the current consolidated status note. It supersedes earlier audit snapshots where their findings were later resolved; dated historical reports remain available for audit trail.

## Verified work completed

- The original variable-class CIC-IDS2017 five-seed report's aggregate arithmetic was recalculated from its five per-seed values. This is arithmetic verification, not a fresh rerun of that historical experiment.
- The separate common-11-class reconstruction (seeds 2026–2030) was freshly executed. Its 15 model/seed metric rows matched the saved reconstruction (excluding runtime fields), and all 15 confusion matrices were byte-identical.
- The authentic CIC-IDS2017 archive and four UNSW-NB15 CSV inputs were supplied in the working session. Their SHA-256 hashes and byte sizes were recomputed and matched the recorded provenance values. Each UNSW data row was structurally checked as 49 fields.
- The then-current GitHub `reproduce_transfer_coral.py` was executed in a fresh Python subprocess, exited with code 0, and generated the expected artifacts. All five input hashes matched. This verifies execution of that independent reconstruction script, not recovery of the original historical CORAL experiment.
- A separate five-seed CIC-to-UNSW/CORAL independent reconstruction package is available in the companion archive.
- The V8 working manuscript corrected the Table 6/7/8 placement without changing table values.
- Reference identity and citation-numbering checks were previously completed for the reference-corrected manuscript lineage. The V8-specific full-text bibliography comparison has not been independently rerun in this GitHub audit.

## Result sets that must remain separate

1. **Recovered original variable-class CIC five-seed report:** RF macro-F1 0.89742 ± 0.025981; ET 0.85742 ± 0.034371; validation-weighted soft voting 0.87122 ± 0.042583. Class eligibility varies by seed. Arithmetic is checked; historical model training/configuration is not freshly reproduced.
2. **Independent common-11-class reconstruction:** RF macro-F1 0.904029 ± 0.034871; ET 0.898637 ± 0.030143; validation-weighted soft voting 0.895929 ± 0.031692. Fresh five-seed reconstruction checks passed. It is not interchangeable with result set 1.
3. **Transfer/CORAL:** The current GitHub script execution and the separate five-seed package are independent reconstructions. The original historical CORAL implementation was not recovered. Six cross-dataset feature mappings are approximate; transfer performance is weak and CORAL did not provide a consistent benefit.

## Dataset provenance and licensing

- CIC-IDS2017 recorded archive SHA-256: `c3f26274b36c837ccf28ffd2dbf4582941c30b3ee70a635c6e5b2f87c4727928`.
- UNSW-NB15_1.csv: `7d851bbeabd27894ce39c8e78835c73341fc946652fb7743b9eff193b55eb511`.
- UNSW-NB15_2.csv: `6130ad02873cc6069ae695cf2844f2e8c2e9a9a1b7532dd82ab8f202757cacf8`.
- UNSW-NB15_3.csv: `ae990a96c3dfcd425ce2801aadb1727a34d5e0ae6d8215dbcdae60dedfaef640`.
- UNSW-NB15_4.csv: `cdf563692d51d405541dd659ddcdad9fa01f001f05fe9fc4b67f00ca12fbc96a`.

The four UNSW files were verified as 49-field headerless records. Exact UNSW release/version, access date and applicable rights notice still require confirmation against the authoritative provider record. Hashes prove file identity, not redistribution permission. Raw datasets are not redistributed.

## Items that are not honestly markable as cleared

- **Full duplicate/data-leakage audit:** not completed. Do not claim that every possible leakage source has been ruled out.
- **Figure 2:** the manuscript audit identified it as an illustration from an earlier, unverified result set, not a result of the reported five-seed analysis. It should be removed or replaced with a clearly sourced, reproducible figure before submission. This repository update does not edit the manuscript binary.
- **Author declarations:** funding, competing interests, contributions and final approval statements require confirmation from both authors. The repository cannot establish their personal approval.
- **V8 manuscript identity in GitHub:** the GitHub repository currently exposes manuscript files named `XH Cyber-threat.docx` and `XH Cyber-threat.pdf`; separate files named `XH_Cyber_Final_Manuscript_v8.docx/.pdf` are not present at the repository root. The manuscript binaries could not be decoded as text through the repository file reader, so identity/equivalence to local V8 has not been verified here.
- **Full clean-room historical reproduction:** not certified. Some original historical scripts/configurations were not recovered.
- **Journal-specific formatting:** intentionally left to the author, as requested.

## Repository and archive boundary

The separate 94-file companion reproducibility archive is not fully mirrored file-by-file in this GitHub repository. The earlier Zenodo deposit is separately versioned; do not imply it contains the later V8 manuscript or the entire subsequent companion archive. Existing releases and DOI history should not be overwritten.

## Current decision

The repository documentation has been reconciled to distinguish completed verification from remaining scientific and author-confirmation work. This is not a claim that the manuscript is fully submission-ready.