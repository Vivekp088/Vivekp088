<a href="https://vivekp088.github.io/?case=support"><img src="assets/studio/console.svg" alt="Vivek Patel · Open the VivekOS case console" width="100%"></a>


<p align="center">
  <a href="https://vivekp088.github.io/"><strong>VivekOS</strong></a>　 /　 <a href="https://vivekp088.github.io/brief/">Recruiter view</a>　 /　 <a href="https://vivekp088.github.io/brief/#activity">Project pulse</a>　 /　 <a href="https://www.linkedin.com/in/vivekp08/">LinkedIn</a>　 /　 <a href="https://vivekp088.github.io/#contact">Contact</a>
</p>

# Vivek Patel · IT support & security

I troubleshoot Windows and Microsoft 365 issues, manage user access and build small labs around the decisions I make on the job.

**CompTIA A+ and Network+** · Rutgers University–New Brunswick · [Experience](https://vivekp088.github.io/profile/) · [Resume](https://vivekp088.github.io/Vivek-Patel.pdf)

## You’re on call. What do you check first?

A deployment just finished. The service responds at its IP address, but an office laptop can’t resolve the site name.

<details>
<summary><strong>Roll back the release</strong></summary>

I’d hold off. The application answered a direct check. Before interrupting it, I’d find out whether the laptop gets the right DNS answer.

[Try the outage simulator →](https://vivekp088.github.io/night/)

</details>

<details>
<summary><strong>Compare DNS answers</strong></summary>

That’s my first move. I’d compare the office resolver with a working one and record both answers. Once the name resolves, I’d retest the site from the affected laptop.

[Take the next case →](https://vivekp088.github.io/?case=support)

</details>

[Try all five cases](https://vivekp088.github.io/?case=support) · [Explore VivekOS](https://vivekp088.github.io/) · [Project field guide](docs/case-studies.md) · [Architecture](docs/case-studies.md#architecture)

[Engineering notes](docs/engineering-notes.md) · [Recent merges](https://github.com/pulls?q=is%3Apr+is%3Amerged+is%3Apublic+user%3AVivekp088+sort%3Aupdated-desc) · [Weekly checks](https://github.com/Vivekp088/Vivekp088/actions/workflows/health.yml)

## Choose your station

| If you like… | Make a decision | Follow the evidence |
| --- | --- | --- |
| IT support | [Does this disk need attention?](https://vivekp088.github.io/?case=support) | [Work the ticket queue](https://vivekp088.github.io/work/tools/queue.html) |
| Security | [Can you close a PowerShell alert?](https://vivekp088.github.io/?case=security) | [Open the incident room](https://vivekp088.github.io/work/soc/shift.html) |
| Networking | [Why is the site unreachable?](https://vivekp088.github.io/?case=outage) | [Trace the packet](https://vivekp088.github.io/work/network/wire.html) |
| Analytics | [Which tickets count?](https://vivekp088.github.io/?case=data) | [Trace the calculation](https://vivekp088.github.io/journal/queues/) |
| Motorsport | [Should you keep the fastest lap?](https://vivekp088.github.io/?case=pace) | [Read the lap analysis](https://vivekp088.github.io/journal/pace/) |

<details>
<summary><strong>Bonus round · Which driver is faster?</strong></summary>

One driver clocks 87.4 seconds on a pit entry lap. Another clocks 88.2 seconds on a normal lap. I’d separate them before comparing pace because they covered different routes.

[Change the lap filter](https://vivekp088.github.io/?case=pace) · [Read the engineering journal](https://vivekp088.github.io/journal/)

</details>

## Featured work · 10 projects

<a href="https://github.com/Vivekp088/it-automation-toolkit"><img src="assets/studio/terminal.svg" width="49%" alt="IT Automation Toolkit"></a>
<a href="https://github.com/Vivekp088/soc-detection-lab"><img src="assets/studio/security.svg" width="49%" alt="SOC Detection Lab"></a>

<a href="https://github.com/Vivekp088/it-onboarding-simulator"><img src="assets/studio/onboarding.svg" width="49%" alt="IT Onboarding Simulator"></a>
<a href="https://github.com/Vivekp088/service-desk-operations"><img src="assets/studio/desk.svg" width="49%" alt="Service Desk Operations"></a>

<a href="https://github.com/Vivekp088/infrastructure-assurance"><img src="assets/studio/assurance.svg" width="49%" alt="Infrastructure Assurance"></a>
<a href="https://github.com/Vivekp088/network-infrastructure-lab"><img src="assets/studio/lan.svg" width="49%" alt="Network Infrastructure Lab"></a>

<a href="https://github.com/Vivekp088/network-monitoring-replay"><img src="assets/studio/latency.svg" width="49%" alt="Network Monitoring Replay"></a>
<a href="https://github.com/Vivekp088/power-bi-service-desk"><img src="assets/studio/bi.svg" width="49%" alt="Service Desk Data Lab"></a>

<a href="https://github.com/Vivekp088/laboratory-sample-validation"><img src="assets/studio/sample.svg" width="49%" alt="Laboratory Sample Validation"></a>
<a href="https://github.com/Vivekp088/f1-race-intelligence"><img src="assets/studio/race.svg" width="49%" alt="F1 Race Intelligence"></a>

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

<!-- profile-graphics:begin -->

<details>
<summary>Contribution animation</summary>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/generated/contributions-dark.svg">
  <img alt="Animated GitHub contribution history" src="assets/generated/contributions.svg">
</picture>

</details>

<!-- profile-graphics:end -->
