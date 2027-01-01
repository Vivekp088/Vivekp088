<a href="https://vivekp088.github.io/?view=terminal"><picture><source media="(prefers-reduced-motion: reduce)" srcset="assets/studio/console-still.svg"><img src="assets/studio/console.svg" alt="Vivek Patel · After hours at my desk with a DNS lookup and a lap trace. Open the VivekOS terminal" width="100%"></picture></a>

[Portfolio](https://vivekp088.github.io/)　[Resume](https://vivekp088.github.io/Vivek-Patel.pdf)　[LinkedIn](https://www.linkedin.com/in/vivekp08/)　[Contact](https://vivekp088.github.io/#contact)

**Hi, I’m Vivek.** I work in IT support. My favorite part of a tricky ticket is the moment someone says, “Wait, it works on *this* laptop.” Now we have something to compare.

I help people with Windows, Microsoft 365 and network issues. After hours, I like to recreate the parts I didn’t quite understand. Sometimes that turns into a PowerShell script. Sometimes it’s a diagram I wish I’d had the first time around.

I’m learning to ask better questions before I reach for a fix. If you’d try a different first step in one of these labs, I’d love to hear why.

## Featured work

**[SOC Detection Lab](https://github.com/Vivekp088/soc-detection-lab)**　`Wazuh` `Sysmon`<br>
Who started PowerShell? I built eight simulated cases to practice tracing an alert back to its parent process. In three of them, I still needed more context.<br>
[Investigate an alert →](https://vivekp088.github.io/work/soc/shift.html)

**[IT Automation Toolkit](https://github.com/Vivekp088/it-automation-toolkit)**　`PowerShell` `Python`<br>
Would you open a ticket for a laptop with 15% free space? I kept the reading fixed and changed the warning threshold so you can see what the policy decides.<br>
[Try the ticket queue →](https://vivekp088.github.io/work/tools/queue.html)

**[Network Infrastructure Lab](https://github.com/Vivekp088/network-infrastructure-lab)**　`VLANs` `DNS`<br>
A guest can get online. Can they also reach a staff computer? I mapped a small office network so you can follow the packet to the exact point where access stops.<br>
[Trace a packet →](https://vivekp088.github.io/work/network/wire.html)

**[F1 Race Intelligence](https://github.com/Vivekp088/f1-race-intelligence)**　`Python` `Telemetry`<br>
I love the little mysteries in a race. In this example, a driver lost eight tenths. Was it pace, or did one car take the pit entry? I built a comparison so you can check my reasoning.<br>
[Compare two laps →](https://vivekp088.github.io/?case=pace)

## Technical skills

**CompTIA A+ · Network+**　Rutgers University–New Brunswick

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
