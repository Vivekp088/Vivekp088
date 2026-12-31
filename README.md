<a href="https://vivekp088.github.io/?view=terminal"><picture><source media="(prefers-reduced-motion: reduce)" srcset="assets/studio/console-still.svg"><img src="assets/studio/console.svg" alt="Vivek Patel · IT operations, cybersecurity and automation · Open VivekOS" width="100%"></picture></a>

<p align="center">
  <strong><a href="https://vivekp088.github.io/?view=terminal">VivekOS</a></strong>　 /　 <a href="https://vivekp088.github.io/brief/">Overview</a>　 /　 <a href="https://vivekp088.github.io/Vivek-Patel.pdf">Resume</a>　 /　 <a href="https://www.linkedin.com/in/vivekp08/">LinkedIn</a>　 /　 <a href="https://vivekp088.github.io/#contact">Contact</a>
</p>

I’m **Vivek Patel**. I work in IT operations. I build small labs around questions I want to test. Why does a laptop keep calling the old server? When does a fresh set of tyres pay for a pit stop?

[Open the DNS terminal](https://vivekp088.github.io/?open=netlab) · [Try six hands-on labs](https://vivekp088.github.io/practice/) · [F1 calendar](https://vivekp088.github.io/calendar/) · [Engineering monitor](https://vivekp088.github.io/monitor/)

**CompTIA A+ · Network+**　 /　 Rutgers University–New Brunswick

<!-- weekly:begin -->
**This week** · [Trace a PowerShell alert](https://vivekp088.github.io/?case=security)
<!-- weekly:end -->

<a href="https://vivekp088.github.io/?case=security"><picture><source media="(prefers-reduced-motion: reduce)" srcset="assets/studio/incident-still.svg"><img src="assets/studio/incident.svg" width="49%" alt="Investigate a suspicious PowerShell command"></picture></a>
<a href="https://vivekp088.github.io/?case=pace"><picture><source media="(prefers-reduced-motion: reduce)" srcset="assets/studio/stint-still.svg"><img src="assets/studio/stint.svg" width="49%" alt="Decide whether to include the faster lap"></picture></a>

**A quick DNS puzzle.** An office laptop can reach a service by IP after a deployment, but the site name fails. Choose a first move.

<details>
<summary>Roll back the deployment</summary>

The timing makes the release suspicious. A rollback would affect every user, though, and the service still responds directly. I’d check what the office resolver returns first.

[See what the office laptop sees →](https://vivekp088.github.io/?case=outage)

</details>

<details>
<summary>Compare two DNS resolvers</summary>

That’s where I’d start. In this case the office resolver reports no such name, while a backup returns an address. I’d compare the records and cache before changing the service.

[Run the lookup →](https://vivekp088.github.io/?case=outage) · [Trace a packet →](https://vivekp088.github.io/work/network/wire.html)

</details>

[Check a disk alert](https://vivekp088.github.io/?case=support)　 /　 [Audit a 95% score](https://vivekp088.github.io/?case=data)　 /　 [Explore all projects](https://vivekp088.github.io/apps/)

<details>
<summary>Follow the DNS ticket through the lab</summary>

```mermaid
flowchart TD
  A[Portal fails by name] --> B{New IP responds?}
  B -->|No| C[Check the network path]
  B -->|Yes| D[Compare the cache with the resolver]
  D --> E{Local address outdated?}
  E -->|Yes| F[Clear the simulated cache and retest]
  E -->|No| G[Inspect the application response]
```

[Try it in VivekOS](https://vivekp088.github.io/?open=netlab) · [Read the explanation](https://vivekp088.github.io/journal/#cache)

</details>

## Featured work

| Project | What I tested | Evidence |
| --- | --- | --- |
| [SOC Detection Lab](https://github.com/Vivekp088/soc-detection-lab) | When does a PowerShell event need more context? | [Classification results](https://github.com/Vivekp088/soc-detection-lab/blob/main/results.json) |
| [IT Automation Toolkit](https://github.com/Vivekp088/it-automation-toolkit) | Can a policy change trigger an alert on an unchanged device? | [Policy tests](https://github.com/Vivekp088/it-automation-toolkit/blob/main/test_diagnostic_policy.py) |
| [F1 Race Intelligence](https://github.com/Vivekp088/f1-race-intelligence) | How does pit entry affect a pace comparison? | [Lap analysis](https://vivekp088.github.io/journal/pace/) |

[Engineering notes](docs/engineering-notes.md)　 /　 [Case studies](docs/case-studies.md)　 /　 [Project pulse](https://vivekp088.github.io/brief/#activity)

### From my workbench

<!-- activity:begin -->

- [f1-race-intelligence](https://github.com/Vivekp088/f1-race-intelligence) · pushed 2026-12-31 UTC
- [soc-detection-lab](https://github.com/Vivekp088/soc-detection-lab) · pushed 2026-12-29 UTC
- [power-bi-service-desk](https://github.com/Vivekp088/power-bi-service-desk) · pushed 2026-12-29 UTC

<!-- activity:end -->

[All public repositories](https://vivekp088.github.io/apps/#repos) · [Upcoming projects](https://vivekp088.github.io/apps/#coming-soon)

### Contribution trail

<!-- profile-graphics:begin -->

<picture>
  <source media="(prefers-reduced-motion: reduce)" srcset="assets/generated/contributions-static.svg">
  <source media="(prefers-color-scheme: dark)" srcset="assets/generated/contributions-dark.svg">
  <img width="100%" alt="Vivek’s GitHub contributions" src="assets/generated/contributions.svg">
</picture>

<!-- profile-graphics:end -->

<details>
<summary><strong>Project summaries, demos and test results</strong></summary>

**[IT Automation Toolkit](https://github.com/Vivekp088/it-automation-toolkit)**  
Built read-only endpoint checks and a service desk workflow for documenting findings. The tests separate the device measurement from the policy that determines when a technician should intervene.  
[Ticket queue](https://vivekp088.github.io/work/tools/queue.html) · [Diagnostic policy tests](https://github.com/Vivekp088/it-automation-toolkit/blob/main/test_diagnostic_policy.py)

**[SOC Detection Lab](https://github.com/Vivekp088/soc-detection-lab)**  
Tested PowerShell alert classifications against eight synthetic cases. Three cases lacked enough evidence to clear the alert, so the rules preserved an unknown status for analyst review.  
[Incident exercise](https://vivekp088.github.io/work/soc/shift.html) · [Expected and actual results](https://github.com/Vivekp088/soc-detection-lab/blob/main/results.json)

### IT operations and infrastructure

**[IT Onboarding Simulator](https://github.com/Vivekp088/it-onboarding-simulator)** · Tracks six readiness checks, unresolved exceptions and technician handoffs in Python and SQLite.

**[Service Desk Operations](https://github.com/Vivekp088/service-desk-operations)** · Connects service requests to SLA deadlines, asset assignments and identity changes in a Flask application.

**[Infrastructure Assurance](https://github.com/Vivekp088/infrastructure-assurance)** · Combines endpoint health reports, backup integrity checks and a Terraform networking exercise.

**[Network Infrastructure Lab](https://github.com/Vivekp088/network-infrastructure-lab)** · Designed a four-VLAN network and documented how to isolate DHCP, DNS and routing faults. [Trace a connection](https://vivekp088.github.io/work/network/wire.html)

**[Network Monitoring Replay](https://github.com/Vivekp088/network-monitoring-replay)** · Replays synthetic network measurements to distinguish transient spikes from sustained latency and recovery.

### Analytics and software

**[Service Desk Data Lab](https://github.com/Vivekp088/power-bi-service-desk)** · Validated Power BI measures against SQL using 600 synthetic tickets. Of 545 resolved tickets, 421 met the service target (77.2%). The calculation excludes 55 open tickets. [Benchmark data](https://github.com/Vivekp088/power-bi-service-desk/blob/main/benchmark.csv) · [Data pipeline](https://vivekp088.github.io/work/bi/pipeline.html)

**[Laboratory Sample Validation](https://github.com/Vivekp088/laboratory-sample-validation)** · Validates synthetic intake records in Python and SQLite, with an audit trail for exceptions and corrections.

**[F1 Race Intelligence](https://github.com/Vivekp088/f1-race-intelligence)** · Developed an interactive dashboard for comparing driver telemetry, lap times and tyre strategy with Python, FastF1 and OpenF1. [Live application](https://vivekp088.github.io/f1-race-intelligence/)

</details>

<a href="docs/evidence.md"><strong>Test methods and limitations</strong></a> · [Engineering journal](https://vivekp088.github.io/journal/) · [Activity report](docs/engineering-dashboard.md)

<details>
<summary><strong>Technical skills and additional training</strong></summary>

**Systems** · Windows, Linux, Microsoft 365, PowerShell, DNS, DHCP, VLANs  
**Security** · Wazuh, Sigma, Wireshark, event analysis and incident triage  
**Development and data** · Python, JavaScript, SQL, Power BI, DAX, Docker, GitHub Actions

IBM Cybersecurity Analyst · Google Cybersecurity · Google IT Support  
Rutgers minor in Critical Intelligence Studies · [Security coursework](work/rutgers.md)

</details>
