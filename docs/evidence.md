# Engineering evidence

Evidence links point to repository artifacts; a link is not an independent certification or a claim that the latest tests passed.

| Domain | Engineering question | Evidence |
| --- | --- | --- |
| Cybersecurity | Can alert context distinguish true risk from incomplete evidence? | [SOC results](https://github.com/Vivekp088/soc-detection-lab/blob/main/results.json), [failure journal](https://github.com/Vivekp088/soc-detection-lab/blob/main/docs/failure-journal.md) |
| IT operations | Do diagnostic thresholds behave correctly at boundary values? | [PowerShell tests](https://github.com/Vivekp088/it-automation-toolkit/blob/main/Test-Support.ps1), [case study](../work/support.md) |
| Infrastructure | Does guest isolation survive routing changes? | [Network tests](https://github.com/Vivekp088/network-infrastructure-lab/blob/main/test_lab.py), [architecture](https://github.com/Vivekp088/network-infrastructure-lab/blob/main/docs/architecture.md) |
| Data | Are service-level metrics independently reproducible? | [Benchmark](https://github.com/Vivekp088/power-bi-service-desk/blob/main/benchmark.csv), [failure journal](https://github.com/Vivekp088/power-bi-service-desk/blob/main/docs/failure-journal.md) |
| Data engineering | How is race telemetry processed and interpreted? | [Race engineering notes](../work/race-data.md), [architecture](https://github.com/Vivekp088/f1-race-intelligence/blob/main/docs/architecture.md) |
| Academic security | What can a contained awareness exercise teach? | [Rutgers coursework](../work/rutgers.md) |

For reproducibility, record the commit, runtime version, input provenance, command, expected result, actual result and limitations before reporting any new finding.
