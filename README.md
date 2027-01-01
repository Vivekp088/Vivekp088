<a href="https://vivekp088.github.io/?view=terminal"><picture><source media="(prefers-reduced-motion: reduce)" srcset="assets/studio/console-still.svg"><img src="assets/studio/console.svg" alt="Vivek Patel · IT operations, security and automation · Open the VivekOS terminal" width="100%"></picture></a>

[Portfolio](https://vivekp088.github.io/)　[Resume](https://vivekp088.github.io/Vivek-Patel.pdf)　[LinkedIn](https://www.linkedin.com/in/vivekp08/)　[Contact](https://vivekp088.github.io/#contact)

I work in IT support, troubleshooting Windows, Microsoft 365 and network issues. When a ticket keeps coming back, I write a check that the next technician can run.

**CompTIA A+ · Network+**　Rutgers University–New Brunswick

## Featured work

**[SOC Detection Lab](https://github.com/Vivekp088/soc-detection-lab)**　`Wazuh` `Sysmon`<br>
A signed deployment agent and an unknown process can both launch PowerShell. I built a lab where you use the process tree to decide which alerts need a closer look.<br>
[Investigate the alert →](https://vivekp088.github.io/work/soc/shift.html)

**[IT Automation Toolkit](https://github.com/Vivekp088/it-automation-toolkit)**　`PowerShell` `Python`<br>
One laptop, 15% free space, two different ticket outcomes. I separated the disk check from the warning threshold so a technician can explain why the ticket opened.<br>
[Try the ticket queue →](https://vivekp088.github.io/work/tools/queue.html)

**[Network Infrastructure Lab](https://github.com/Vivekp088/network-infrastructure-lab)**　`VLANs` `DNS`<br>
I designed a four-VLAN office network. Follow a guest device’s traffic to see where it can reach the internet and where access to staff systems stops.<br>
[Trace a packet →](https://vivekp088.github.io/work/network/wire.html)

**[F1 Race Intelligence](https://github.com/Vivekp088/f1-race-intelligence)**　`Python` `Telemetry`<br>
On weekends I study racing data. Before blaming a driver for losing 0.8 seconds, I check whether both cars actually took the same route into the pits.<br>
[Compare two laps →](https://vivekp088.github.io/?case=pace)

## Technical skills

- **Support and infrastructure** · Windows, Microsoft 365, Linux, DNS, DHCP
- **Detection and automation** · Wazuh, Sigma, Wireshark, PowerShell, Python
- **Data and delivery** · SQL, Power BI, DAX, Docker, GitHub Actions

## Recent lab results

| Experiment | What I found |
| --- | --- |
| [PowerShell triage](https://github.com/Vivekp088/soc-detection-lab/blob/main/results.json) | All 8 simulated events matched their expected labels. Three lacked enough context for a verdict. |
| [Service desk SLA](https://github.com/Vivekp088/power-bi-service-desk/blob/main/benchmark.csv) | 421 of 545 resolved tickets met the target (77.2%). I excluded 55 open tickets from the synthetic dataset. |

<a href="docs/evidence.md">Methods and limitations</a>

<details>
<summary><strong>More projects, coursework and a DNS troubleshooting exercise</strong></summary>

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
