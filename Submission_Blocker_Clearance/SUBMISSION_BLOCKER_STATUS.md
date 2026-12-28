

## Current-state reconciliation — 28 December 2026, later verification

This section supersedes earlier statements in this historical audit where they say the raw inputs were unavailable or that a fresh common-11-class run remained outstanding. Those statements describe an earlier audit stage and are retained above as an audit trail.

- All five required raw input files were subsequently supplied in the working session. Their SHA-256 hashes and byte sizes were recomputed and matched the recorded provenance values. The four UNSW CSVs were structurally checked as 49-field records.
- The common-11-class reconstruction was subsequently executed for all five seeds. Its 15 model/seed metric rows matched the saved reconstruction (excluding runtime fields), and all 15 confusion matrices were byte-identical.
- The repository's then-current `reproduce_transfer_coral.py` was subsequently executed in a fresh Python subprocess with exit code 0 and generated the expected artifacts. This verifies execution of that independent reconstruction script; it does not recover the original historical CORAL implementation.
- The separate five-seed CIC-to-UNSW/CORAL reconstruction is documented in the companion archive. It remains an independent reconstruction with approximate feature mapping, not historical bit-for-bit reproduction.
- The complete 94-file companion reproducibility archive remains separate and is not fully mirrored in this GitHub repository.
- V8 is the current corrected manuscript working master. The Table 6/7/8 placement issue was corrected without changing table values. Earlier audit references to v3 as the current manuscript base are historical and should not be used for version selection.

## Current decision boundary
The repository and manuscript have substantial checked supporting material, but this is not a blanket certification of submission readiness. The exact UNSW release/version, access date and rights notice still need authoritative confirmation; the full duplicate/data-leakage audit remains outstanding; Figure 2 is an earlier unverified result illustration and should be removed or clearly excluded from empirical evidence; and both authors must confirm the declarations. Journal-specific formatting and submission requirements remain the author's responsibility.
