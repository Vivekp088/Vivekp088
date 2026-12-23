# Engineering evidence

Evidence links point to repository artifacts; a link is not an independent certification or a claim that the latest tests passed.

## Lab notebook — recorded evidence

The profile notebook highlights distinct engineering questions rather than repository popularity. These are educational, synthetic examples, not production performance metrics.

| Observation | Interpretation | Source |
| --- | --- | --- |
| 8 alert cases: 2 review, 3 clear, 3 unknown; no mismatches against expected labels | Incomplete evidence remains unknown rather than being treated as safe. This small fixture is not a detection accuracy estimate. | [SOC recorded results](https://github.com/Vivekp088/soc-detection-lab/blob/main/results.json) |
| 600 service tickets: 545 resolved, 55 open | The benchmark separates open and resolved records before calculating compliance; 421 of 545 resolved tickets met their target (77.2%). These are synthetic service records, not workplace results. | [Benchmark CSV](https://github.com/Vivekp088/power-bi-service-desk/blob/main/benchmark.csv), [independent SQL validation notes](https://github.com/Vivekp088/power-bi-service-desk/blob/main/docs/failure-journal.md) |
| Storage free: 15%; expected OK at threshold 15%, Review at 20% | The regression cases distinguish observations from policy and exercise both boundary and override behavior. This describes test expectations, not a fresh run. | [Endpoint policy tests](https://github.com/Vivekp088/it-automation-toolkit/blob/main/test_diagnostic_policy.py), [policy notes](https://github.com/Vivekp088/it-automation-toolkit/blob/main/docs/quality-v2.3.md) |

Observed from the linked source files on December 22, 2026. See the individual repositories for evolving test results and limitations.

## Additional investigations

| Domain | Engineering question | Evidence |
| --- | --- | --- |
| Cybersecurity | Can alert context distinguish true risk from incomplete evidence? | [SOC results](https://github.com/Vivekp088/soc-detection-lab/blob/main/results.json), [failure journal](https://github.com/Vivekp088/soc-detection-lab/blob/main/docs/failure-journal.md) |
| IT operations | Do diagnostic thresholds behave correctly at boundary values? | [PowerShell tests](https://github.com/Vivekp088/it-automation-toolkit/blob/main/Test-Support.ps1), [case study](../work/support.md) |
| Infrastructure | Does guest isolation survive routing changes? | [Network tests](https://github.com/Vivekp088/network-infrastructure-lab/blob/main/test_lab.py), [architecture](https://github.com/Vivekp088/network-infrastructure-lab/blob/main/docs/architecture.md) |
| Data | Are service-level metrics independently reproducible? | [Benchmark](https://github.com/Vivekp088/power-bi-service-desk/blob/main/benchmark.csv), [failure journal](https://github.com/Vivekp088/power-bi-service-desk/blob/main/docs/failure-journal.md) |
| Data engineering | How is race telemetry processed and interpreted? | [Race engineering notes](../work/race-data.md), [architecture](https://github.com/Vivekp088/f1-race-intelligence/blob/main/docs/architecture.md) |
| Academic security | What can a contained awareness exercise teach? | [Rutgers coursework](../work/rutgers.md) |

For reproducibility, record the commit, runtime version, input provenance, command, expected result, actual result and limitations before reporting any new finding.
