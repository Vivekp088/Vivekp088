# Project field guide

Open a demo to try the workflow. Each case study includes a screenshot, the design decision behind the exercise, a way to check the result and the limits of the evidence.

| Interactive demo | Question to investigate | Walkthrough |
| --- | --- | --- |
| [Ticket queue](https://vivekp088.github.io/work/tools/queue.html) | How should a technician decide whether a low disk reading warrants escalation? | [Case study](https://github.com/Vivekp088/it-automation-toolkit/blob/9c2f9477b5327206eea7b3543cf80346b198ae4b/docs/case-study/README.md) |
| [Incident room](https://vivekp088.github.io/work/soc/shift.html) | Which PowerShell events need review, and which lack enough context to classify? | [Case study](https://github.com/Vivekp088/soc-detection-lab/blob/f7a59f13e5d72ed020196cea143a2fdf28f6653b/docs/case-study/README.md) |
| [IT onboarding](https://vivekp088.github.io/apps/onboarding/) | Can a technician hand off an account while the device check is still failing? | [Case study](https://github.com/Vivekp088/it-onboarding-simulator/blob/08f446feec1526159ab0da67b99ada6ddf689a50/docs/case-study/README.md) |
| [Shift Desk](https://vivekp088.github.io/apps/desk/) | What happens to a departure request when the employee still owns a ticket? | [Case study](https://github.com/Vivekp088/service-desk-operations/blob/079c311c9b5f9e890c42f91ecc728c92fd67a92e/docs/case-study/README.md) |
| [Restore Check](https://vivekp088.github.io/apps/assurance/) | Can two backup inventories contain the same number of files and still disagree? | [Case study](https://github.com/Vivekp088/infrastructure-assurance/blob/40d2d35ce481f09f7d12771c68be53f34f89fc1e/docs/case-study/README.md) |
| [Protocol lab](https://vivekp088.github.io/work/network/wire.html) | Where does a client lose connectivity between its first address request and a remote service? | [Case study](https://github.com/Vivekp088/network-infrastructure-lab/blob/3e6f68e790f68b34c5b285002c749ec9183759e3/docs/case-study/README.md) |
| [Latency Watch](https://vivekp088.github.io/apps/monitor/) | When does a short latency spike become a sustained incident? | [Case study](https://github.com/Vivekp088/network-monitoring-replay/blob/9a6e929da13f538a9165f812bf59e66e6595a2fc/docs/case-study/README.md) |
| [Ticket pipeline](https://vivekp088.github.io/work/bi/pipeline.html) | Which tickets belong in the service target denominator? | [Case study](https://github.com/Vivekp088/power-bi-service-desk/blob/6f3820ab13da24f302255eaa3f5f28d04ba79277/docs/case-study/README.md) |
| [Sample intake](https://vivekp088.github.io/apps/samples/) | How should sample intake handle duplicates and records that need review? | [Case study](https://github.com/Vivekp088/laboratory-sample-validation/blob/3f9d1a890730510bc650f4328b328f7f13107124/docs/case-study/README.md) |
| [Race Intelligence](https://vivekp088.github.io/f1-race-intelligence/) | Where did one driver gain time relative to another? | [Case study](race-study/README.md) |

## Architecture

The SOC lab illustrates two ways to check a detection. The browser exercise is useful for practicing triage. The Wazuh runtime checks the rule against events. A correct browser answer alone cannot establish that the manager will generate an alert.

```mermaid
flowchart TD
  A[PowerShell event examples] --> B[Incident room]
  B --> C[Analyst classification]
  A --> D[Wazuh rule tests]
  D --> E[Expected and actual matches]
  F[Integration event] --> G[Wazuh manager]
  G --> H[Exported alert]
```

[Review the SOC lab](https://github.com/Vivekp088/soc-detection-lab) · [Browse projects by domain](project-catalog.md) · [Evidence and limitations](evidence.md)
