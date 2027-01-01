<a href="https://vivekp088.github.io/?view=terminal"><picture><source media="(prefers-reduced-motion: reduce)" srcset="assets/studio/console-still.svg"><img src="assets/studio/console.svg" alt="Vivek Patel · IT operations, security and automation · Open the VivekOS terminal" width="100%"></picture></a>

I’m **Vivek Patel**, an IT support professional working with Windows, Microsoft 365 and networks. When a ticket comes back, I turn the investigation into a repeatable check and build a lab where you can try it.

[Portfolio](https://vivekp088.github.io/) · [Resume](https://vivekp088.github.io/Vivek-Patel.pdf) · [LinkedIn](https://www.linkedin.com/in/vivekp08/) · [Contact](https://vivekp088.github.io/#contact)

**CompTIA A+ · Network+** · Rutgers University–New Brunswick

## Featured work

**[SOC Detection Lab](https://github.com/Vivekp088/soc-detection-lab)**<br>
Would you close a PowerShell alert if you couldn’t tell who launched the script? I wrote rules that flag missing context so an analyst can investigate before clearing an alert.<br>
[Work the incident](https://vivekp088.github.io/work/soc/shift.html) · [Inspect expected and actual labels](https://github.com/Vivekp088/soc-detection-lab/blob/main/results.json)

**[IT Automation Toolkit](https://github.com/Vivekp088/it-automation-toolkit)**<br>
I built a practice queue where you can triage tickets, assign them to a team and confirm recovery. My policy tests show why the same 15% free disk space passes one check and triggers review under another.<br>
[Try the ticket queue](https://vivekp088.github.io/work/tools/queue.html) · [Read the policy tests](https://github.com/Vivekp088/it-automation-toolkit/blob/main/test_diagnostic_policy.py)

**[Network Infrastructure Lab](https://github.com/Vivekp088/network-infrastructure-lab)**<br>
I designed a four-VLAN network where guests can reach the internet but can’t access staff services. Trace a packet to tell a deliberate policy denial from a missing route or VLAN tag.<br>
[Trace a connection](https://vivekp088.github.io/work/network/wire.html) · [Check the isolation tests](https://github.com/Vivekp088/network-infrastructure-lab/blob/main/test_lab.py)

**[F1 Race Intelligence](https://github.com/Vivekp088/f1-race-intelligence)**<br>
I built a dashboard to compare telemetry and lap times. Would you count the faster lap if the driver entered the pits? In a separate analysis, I show how filtering out a yellow-flag lap changes the fastest time but leaves the median unchanged.<br>
[Investigate the lap gap](https://vivekp088.github.io/?case=pace) · [Read the analysis](https://vivekp088.github.io/journal/pace/)

## Technical skills

**Operations** · Windows, Linux, Microsoft 365, PowerShell, DNS, DHCP, VLANs<br>
**Security** · Wazuh, Sigma, Wireshark, event analysis and incident triage<br>
**Software and data** · Python, JavaScript, SQL, Power BI, DAX, Docker, GitHub Actions

## Recent lab results

- **Alert triage** · All eight synthetic cases matched their expected labels. Two needed review, three were clear and three remained unknown. Eight examples can check the rules, but they can’t predict production accuracy.
- **[Service desk benchmark](https://github.com/Vivekp088/power-bi-service-desk/blob/main/benchmark.csv)** · Of 600 synthetic tickets, 55 were still open. I excluded those from the calculation and found that 421 of 545 resolved tickets met their target (77.2%).

<a href="docs/evidence.md"><strong>Test methods and limitations</strong></a>

<details>
<summary><strong>Archive · DNS puzzle, more projects and coursework</strong></summary>

### The portal works by IP. Why does the name fail?

Compare the office resolver’s answer with the authoritative record for the same DNS view before rolling back the deployment.

- **NXDOMAIN** means the resolver says the name doesn’t exist. Check the spelling and the authoritative zone.
- **Stale address** means the lookup succeeded but returned the old IP. Compare the address and remaining time to live (TTL) with the updated record.
- **Negative cache** can preserve an earlier NXDOMAIN after the record is restored. If the authority now returns the right IP, check the cached denial’s TTL and retry after it expires.

```mermaid
flowchart TD
  A["Office DNS reply"] --> B["Old IP"]
  A --> C["NXDOMAIN"]
  B --> D["Check address TTL"]
  C --> E["Name restored?"]
  E -->|Yes| F["Check negative TTL"]
  E -->|No| G["Check name and zone"]
```

[Try the DNS case](https://vivekp088.github.io/?case=outage) · [Open the network lab](https://vivekp088.github.io/?open=netlab)

### More projects

[Power BI Service Desk](https://github.com/Vivekp088/power-bi-service-desk) · [Infrastructure Assurance](https://github.com/Vivekp088/infrastructure-assurance) · [Cookie Consent Lab](https://github.com/Vivekp088/cookie-consent-lab) · [Onboarding Simulator](https://github.com/Vivekp088/it-onboarding-simulator)

[Project catalog](docs/project-catalog.md) · [Case studies](docs/case-studies.md) · [Rutgers security coursework](work/rutgers.md) · [All demos](https://vivekp088.github.io/apps/)

</details>
