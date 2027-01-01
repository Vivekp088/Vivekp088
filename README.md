<a href="https://vivekp088.github.io/triage/#outage"><picture><source media="(prefers-reduced-motion: reduce)" srcset="assets/studio/console-still.svg"><img src="assets/studio/console.svg" alt="Vivek Patel | DNS lab. Office DNS returns NXDOMAIN, backup DNS returns 192.0.2.18. Open the case" width="100%"></picture></a>

[Portfolio](https://vivekp088.github.io/)　[Resume](https://vivekp088.github.io/Vivek-Patel.pdf)　[LinkedIn](https://www.linkedin.com/in/vivekp08/)　[Contact](https://vivekp088.github.io/#contact)

**The site loads by IP. Would you restart the server?** <a href="https://vivekp088.github.io/triage/#outage">Try the DNS case →</a>

I’m Vivek. I’ve worked on **150+ client installations** as part of a two-person crew. Before we pack up, I walk the customer through the setup and what to check if the Wi-Fi drops.

At Amerise Pharmaceuticals, I help coworkers set up devices and troubleshoot Microsoft 365 alongside my work coordinating orders and shipments.

**CompTIA A+ and Network+** · Rutgers University–New Brunswick · <a href="https://vivekp088.github.io/profile/#career">Work history</a>

## Featured work

**[SOC Detection Lab](https://github.com/Vivekp088/soc-detection-lab)** · [Investigate an alert](https://vivekp088.github.io/work/soc/shift.html)<br>
I used Wazuh and Sysmon to review eight simulated alerts. Three lacked enough context to clear.

**[IT Automation Toolkit](https://github.com/Vivekp088/it-automation-toolkit)** · [Compare the thresholds](work/threshold.md)<br>
I packaged my ticket checks for PowerShell and Python. You can try them on a sample laptop or compare two copies of a file.

**[Network Infrastructure Lab](https://github.com/Vivekp088/network-infrastructure-lab)** · [Trace the packet](https://vivekp088.github.io/work/network/wire.html)<br>
I removed a route in a simulated office. My first test missed the fault because the router still had a default route.

**[F1 Race Intelligence](https://github.com/Vivekp088/f1-race-intelligence)** · [Compare two laps](https://vivekp088.github.io/?case=pace)<br>
I use Python to compare laps and check whether traffic or a pit stop explains a gap between drivers.

### Open source

- [ING](https://github.com/uniqueopensource/ING/pull/32) · I changed the validator so you can see several task errors in one run.
- [Unique SheetReview](https://github.com/uniqueopensource/unique-sheetreview/pull/36) · I fixed a CSV import that read the whole header as one column when the file used semicolons or tabs.

## On the job

During my Amazon internship, I used **SQL, Excel and Power BI** to investigate recurring defects across 15+ quality audits. At Amerise, I use **Odoo** to track orders, invoices and supplier follow-ups.

## Asteron Supply

[Explore the dashboard](https://vivekp088.github.io/work/bi/enterprise/) · [Follow order 4112](https://vivekp088.github.io/work/bi/enterprise/#guide) · [Compare models](https://vivekp088.github.io/work/bi/enterprise/#ml) · [Source](https://github.com/Vivekp088/enterprise-data-lab)

I built a purchasing and service desk workspace where you can trace an $800 invoice discrepancy from a support ticket to the accounting journal. I used SQL to reconcile the records and compared four ways to flag tickets at risk of missing a deadline.

## Why did the same report say 70.2% and 77.2%?

I counted 421 tickets resolved on time in a simulated service desk. Dividing by all 600 tickets gave me 70.2%. Excluding 55 open tickets raised it to 77.2%. [Check the calculation](https://vivekp088.github.io/journal/queues/)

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

[Download DeskChecks](https://github.com/Vivekp088/it-automation-toolkit/releases/tag/v2.2.0) · [Public roadmap](https://github.com/users/Vivekp088/projects/2)

<img src="assets/studio/restore.gif" width="100%" alt="A CSV restore with the right file size and the wrong quantity. The second comparison matches.">

- [Why did one disk report pass and the other fail?](work/threshold.md) The percentage on screen rounds up before you see it.
- [The file size matches. Why is the order wrong?](https://github.com/Vivekp088/it-automation-toolkit/blob/main/docs/troubleshooting/restore.md) A one-digit change in a restored CSV.
- [The print alert disappeared. Can I close the ticket?](https://github.com/Vivekp088/it-automation-toolkit/blob/main/docs/troubleshooting/spooler.md) Three snapshots of the Windows Print Spooler.
