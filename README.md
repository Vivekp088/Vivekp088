<a href="https://vivekp088.github.io/profile/"><picture><source media="(prefers-reduced-motion: reduce)" srcset="assets/studio/console-still.svg"><img src="assets/studio/console.svg" alt="Vivek Patel · IT support and network installations. Open my work history" width="100%"></picture></a>

[Portfolio](https://vivekp088.github.io/)　[Resume](https://vivekp088.github.io/Vivek-Patel.pdf)　[LinkedIn](https://www.linkedin.com/in/vivekp08/)　[Contact](https://vivekp088.github.io/#contact)

At Amerise Pharmaceuticals, I handle orders and shipments and help coworkers with Microsoft 365 and device setup.

I also install networks and security equipment. Our two-person crew has worked on **150+ client installations**. Before I leave, I show the customer what to check if the Wi-Fi drops.

**CompTIA A+ and Network+** · Rutgers University–New Brunswick · <a href="https://vivekp088.github.io/profile/#career">Work history</a>

## Featured work

**[SOC Detection Lab](https://github.com/Vivekp088/soc-detection-lab)** · [Investigate an alert](https://vivekp088.github.io/work/soc/shift.html)<br>
I used Wazuh and Sysmon to review eight simulated alerts. Three lacked enough context to clear.

**[IT Automation Toolkit](https://github.com/Vivekp088/it-automation-toolkit)** · [Compare the thresholds](https://github.com/Vivekp088/it-automation-toolkit/blob/main/test_diagnostic_policy.py)<br>
I wrote read-only checks in PowerShell and Python. A laptop with 15% free space passes one policy and fails another.

**[Network Infrastructure Lab](https://github.com/Vivekp088/network-infrastructure-lab)** · [Trace the packet](https://vivekp088.github.io/work/network/wire.html)<br>
I removed a route in a simulated office. My first test missed the fault because the router still had a default route.

**[F1 Race Intelligence](https://github.com/Vivekp088/f1-race-intelligence)** · [Compare two laps](https://vivekp088.github.io/?case=pace)<br>
I use Python to compare laps and check whether traffic or a pit stop explains a gap between drivers.

## Technical skills

During my Amazon internship, I used **SQL, Excel and Power BI** to investigate recurring defects across 15+ quality audits. At Amerise, I use **Odoo** to track orders, invoices and supplier follow-ups.

## Recent lab results

[Enterprise Data Lab](https://github.com/Vivekp088/enterprise-data-lab) · The same 421 on-time tickets gave me **70.2%** or **77.2%**. The difference was 55 open tickets in the simulated queue. [Check the calculation](https://vivekp088.github.io/journal/queues/)

<a href="docs/evidence.md">Test records</a> · [Project catalog](docs/project-catalog.md) · [Case studies](docs/case-studies.md)

<details>
<summary>How I’d troubleshoot a site that works by IP but fails by name</summary>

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

[More labs](https://vivekp088.github.io/apps/) · [Rutgers security coursework](work/rutgers.md)

</details>
