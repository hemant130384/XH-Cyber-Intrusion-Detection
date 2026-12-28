# UNSW-NB15 uploaded-file verification addendum
Audit date: 28 December 2026

The four user-supplied UNSW-NB15 CSV files were read directly from the current conversation upload mount. SHA-256 and byte sizes were recomputed locally and match the values in the transfer reconstruction report.

| File | Rows (CSV records) | Bytes | SHA-256 |
|---|---:|---:|---|
| UNSW-NB15_1.csv | 700,000 | 168,979,718 | 7d851bbeabd27894ce39c8e78835c73341fc946652fb7743b9eff193b55eb511 |
| UNSW-NB15_2.csv | 700,000 | 165,221,021 | 6130ad02873cc6069ae695cf2844f2e8c2e9a9a1b7532dd82ab8f202757cacf8 |
| UNSW-NB15_3.csv | 700,000 | 154,588,103 | ae990a96c3dfcd425ce2801aadb1727a34d5e0ae6d8215dbcdae60dedfaef640 |
| UNSW-NB15_4.csv | 440,043 | 97,588,754 | cdf563692d51d405541dd659ddcdad9fa01f001f05fe9fc4b67f00ca12fbc96a |

A structural check found 49 comma-separated fields in the first record of each file, consistent with the corrected 49-field schema described in the report. These files are raw records without a header row; field names must be supplied explicitly and in the correct order.

## Scope and remaining work
- The four UNSW file identities and sizes are now locally verified against the report.
- The uploaded transfer audit report states that its numerical results came from an interactive analysis execution; a separate standalone script run was interrupted by the execution time limit. It recommends a clean standalone rerun before submission.
- The authentic CIC-IDS2017 `MachineLearningCSV.zip` was not included with this upload. Its reported hash is documented in the transfer report but has not been recomputed from a current file here.
- The transfer report itself explicitly calls this an independent reconstruction, not a bit-for-bit reproduction; only one seed/source split is reported; feature mappings are approximate; and the results should be treated as a diagnostic/negative-transfer finding, not evidence of robust cross-network generalisation or production readiness.
- Raw dataset files are not copied into this public GitHub repository. Keep the data under the providers' terms and publish hashes/provenance instead.
