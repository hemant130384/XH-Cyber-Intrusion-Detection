# Experiment status and reporting boundaries

Status reconciled: 28 December 2026. This file summarizes the current manuscript/reproducibility position; dated audit reports preserve their original historical findings.

| Experiment | Current status | Reporting boundary |
|---|---|---|
| Original CIC-IDS2017 variable-class five-seed report | Recovered report; aggregate arithmetic checked against five per-seed values | Seed-specific class eligibility varies; this arithmetic check is not a fresh rerun of the historical experiment |
| CIC common-11-class five-seed reconstruction | Fresh five-seed reconstruction completed and independently checked | Separate reconstruction, seeds 2026–2030; not interchangeable with the original variable-class report |
| TreeSHAP and calibration | Separate rerun/report | Its sample, split and configuration are distinct; do not pool with either five-seed result set |
| Capture-day stress test | Separate diagnostic reconstruction | The manuscript reports attack recall below 1% at validation-selected thresholds; original historical configuration was not recovered |
| CIC-to-UNSW transfer/CORAL | Five-seed independent reconstruction package available; separate exact execution of the repository's then-current transfer script also documented | Corrected 49-field UNSW schema and approximate six-feature mapping; this is not recovery of the original historical CORAL implementation |
| Complete historical bit-for-bit reproduction | Not established | Do not claim every historical experiment can be regenerated exactly |
| Live/enterprise deployment validation | Not performed | Offline benchmark results do not establish operational effectiveness or deployment readiness |

## Interpretation rules

- Keep the recovered original variable-class five-seed report separate from the independent common-11-class reconstruction.
- Five-seed standard deviations are descriptive sample standard deviations across five deterministic runs, not population confidence intervals.
- Random flow-level splits may retain dependence among related flows.
- A matching input checksum establishes file identity, not redistribution rights.
- The separate 94-file reproducibility release archive is not fully mirrored in this GitHub repository.
- The manuscript is a research-development prototype and must retain its stated limitations.
