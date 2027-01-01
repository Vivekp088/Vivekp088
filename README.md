<a href="https://vivekp088.github.io/triage/#outage"><picture><source media="(prefers-reduced-motion: reduce)" srcset="assets/studio/console-still.svg"><img src="assets/studio/console.svg" alt="Vivek Patel | DNS lab. Office DNS returns NXDOMAIN, backup DNS returns 192.0.2.18. Open the case" width="100%"></picture></a>

[Portfolio](https://vivekp088.github.io/)　[Resume](https://vivekp088.github.io/Vivek-Patel.pdf)　[LinkedIn](https://www.linkedin.com/in/vivekp08/)　[Contact](https://vivekp088.github.io/#contact)

**The site loads by IP. Would you restart the server?** <a href="https://vivekp088.github.io/triage/#outage">Try the DNS case →</a>

I’m Vivek. I’ve worked on **150+ client installations** as part of a two-person crew. Before we pack up, I walk the customer through the setup and what to check if the Wi-Fi drops.

At Amerise Pharmaceuticals, I help coworkers set up devices and troubleshoot Microsoft 365 alongside my work coordinating orders and shipments.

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

## On the job

During my Amazon internship, I used **SQL, Excel and Power BI** to investigate recurring defects across 15+ quality audits. At Amerise, I use **Odoo** to track orders, invoices and supplier follow-ups.

## Why did the same report say 70.2% and 77.2%?

[Enterprise Data Lab](https://github.com/Vivekp088/enterprise-data-lab) · I counted 421 tickets resolved on time in a simulated service desk. Dividing by all 600 tickets gave me 70.2%. Excluding 55 open tickets raised it to 77.2%. [Check the calculation](https://vivekp088.github.io/journal/queues/)

<a href="docs/evidence.md">Test records</a> · [Project catalog](docs/project-catalog.md) · [Case studies](docs/case-studies.md)

<details>
<summary>My answer to the DNS case</summary>

I’d hold off on the restart. The server answered by IP, and the two resolvers disagree. I’d compare the office response with the authoritative record for that network first.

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

## Troubleshooting notes

- [The file size matches. Why is the order wrong?](https://github.com/Vivekp088/it-automation-toolkit/blob/main/docs/troubleshooting/restore.md) A one-digit change in a restored CSV.
- [The print alert disappeared. Can I close the ticket?](https://github.com/Vivekp088/it-automation-toolkit/blob/main/docs/troubleshooting/spooler.md) Three snapshots of the Windows Print Spooler.
