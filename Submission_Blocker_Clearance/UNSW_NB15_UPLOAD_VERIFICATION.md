# UNSW-NB15 input identity and execution verification

**Status date: 28 December 2026.** This note consolidates the later input and execution checks. Earlier statements in historical audit snapshots that the CIC archive was absent or that the standalone transfer run had timed out are superseded by the successful checks below.

## Input files

The four user-supplied UNSW-NB15 CSV files were read in the working session. SHA-256, byte sizes and row structure were checked.

| File | CSV records | Bytes | SHA-256 |
|---|---:|---:|---|
| UNSW-NB15_1.csv | 700,000 | 168,979,718 | `7d851bbeabd27894ce39c8e78835c73341fc946652fb7743b9eff193b55eb511` |
| UNSW-NB15_2.csv | 700,000 | 165,221,021 | `6130ad02873cc6069ae695cf2844f2e8c2e9a9a1b7532dd82ab8f202757cacf8` |
| UNSW-NB15_3.csv | 700,000 | 154,588,103 | `ae990a96c3dfcd425ce2801aadb1727a34d5e0ae6d8215dbcdae60dedfaef640` |
| UNSW-NB15_4.csv | 440,043 | 97,588,754 | `cdf563692d51d405541dd659ddcdad9fa01f001f05fe9fc4b67f00ca12fbc96a` |

Each file is headerless. Structural checks found 49 comma-separated fields in each data row; the explicit corrected schema must be supplied in the correct order.

The authentic CIC-IDS2017 `MachineLearningCSV.zip` was also supplied later and its SHA-256 was recomputed to match the recorded value:

- Bytes: 235,102,953
- SHA-256: `c3f26274b36c837ccf28ffd2dbf4582941c30b3ee70a635c6e5b2f87c4727928`

## Execution checks

The then-current GitHub `reproduce_transfer_coral.py` was subsequently run in a fresh Python subprocess against the verified inputs. It exited with code 0 and generated the expected metrics, threshold-sensitivity, feature-shift, confusion-matrix, classification-report, prediction and metadata outputs. All five input hashes matched the recorded expected values.

See `EXACT_GITHUB_CORAL_EXECUTION_VERIFICATION.md` for the execution environment and exact results.

A separate five-seed transfer/CORAL package is also available in the companion archive. It is an independent reconstruction, not recovery of the original historical CORAL implementation. The one-seed exact script execution and five-seed package are separate experiment records and must not be pooled.

## Limits

- These checks verify input identity, schema shape and execution of the current independent reconstruction script.
- They do not establish the exact historical UNSW release/version, access date or dataset redistribution rights. Confirm those against the authoritative provider and rights record.
- A checksum establishes file identity, not permission to redistribute.
- The six CIC-to-UNSW feature correspondences are approximate; transfer performance is weak and the experiments do not establish robust cross-network generalisation or production readiness.
- Raw dataset files are not included in the public GitHub repository or companion archive.
