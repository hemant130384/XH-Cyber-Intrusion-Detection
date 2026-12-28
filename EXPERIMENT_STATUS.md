# Experiment status and reporting boundaries

| Experiment | Status | Reporting boundary |
|---|---|---|
| Original CIC-IDS2017 five-seed report | Recovered report; aggregate arithmetic independently checked | Seed-specific class eligibility; class coverage varies by seed; not a new model rerun |
| Common-11-class five-seed analysis | Independent reconstruction | Separate sensitivity analysis; not interchangeable with original report |
| TreeSHAP and calibration | Independent rerun package supplied | Separate sample/split; not pooled with five-seed metrics |
| Capture-day stress test | Independent diagnostic reconstruction | Attack recall below 1% at validation-selected thresholds |
| CIC-to-UNSW transfer/CORAL | Independent reconstruction | Binary, approximate feature mapping, transductive CORAL; weak transfer |
| Clean-room end-to-end reproduction | Not completed for all experiments | Do not claim full bit-for-bit reproducibility |

Five-seed standard deviations are descriptive sample standard deviations across five deterministic runs, not population confidence intervals. Random flow-level splits may retain dependence among related flows.
