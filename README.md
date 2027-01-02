<a href="https://github.com/Vivekp088/Vivekp088/blob/harbor/scene/README.md"><picture><source media="(prefers-reduced-motion: reduce)" srcset="https://raw.githubusercontent.com/Vivekp088/Vivekp088/harbor/scene/console-still.svg"><source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/Vivekp088/Vivekp088/harbor/scene/console-day.svg"><img src="https://raw.githubusercontent.com/Vivekp088/Vivekp088/harbor/scene/console.svg" alt="Vivek Patel · IT support and networking. A desk overlooking the waterfront. Open this week’s puzzle." width="100%"></picture></a>

[Portfolio](https://vivekp088.github.io/)　[Resume](https://vivekp088.github.io/Vivek-Patel.pdf)　[LinkedIn](https://www.linkedin.com/in/vivekp08/)　[Contact](https://vivekp088.github.io/#contact)　<a href="https://github.com/Vivekp088/Vivekp088/blob/main/ferry/README.md" title="Play Last Ferry" aria-label="Play Last Ferry">⛴</a>

I’m Vivek. I coordinate orders and shipments at Amerise Pharmaceuticals. If a coworker gets locked out of Microsoft 365, I help them figure out why.

I also install networks with a teammate. Before we leave, I walk the customer through what to check if their Wi-Fi drops.

**CompTIA A+ and Network+** · Rutgers University–New Brunswick · <a href="https://vivekp088.github.io/profile/#career">Work history</a>

**The site loads by IP but not by name.** [Try the DNS case →](https://vivekp088.github.io/triage/#outage)

<details>
<summary>What I’d check first</summary>

The office DNS server says the name doesn’t exist. The backup returns 192.0.2.18. I’d compare the office response with the authoritative record for that network first.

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

## Featured work

**[Kitefold](https://kitefold.pages.dev/)** · [Walk through an AI access review](work/kitefold.md)<br>
I built a tool to compare approved permissions with recorded access. In the demo, a supplier email assistant can send messages even though its team only approved reading them.

**[SOC Detection Lab](https://github.com/Vivekp088/soc-detection-lab)** · [Open workspace](https://vivekp088.github.io/soc-console/) · [Guide](https://vivekp088.github.io/soc-console/guide.html)<br>
Triage a suspicious message, review the event timeline and write a handoff. Three of eight simulated alerts lacked enough evidence for a verdict.

**[IT Automation Toolkit](https://github.com/Vivekp088/it-automation-toolkit)** · [Compare the thresholds](work/threshold.md)<br>
I ran the same disk reading through two policies. Only one flagged it.

<a href="work/threshold.md"><picture><source media="(prefers-reduced-motion: reduce)" srcset="assets/studio/disk-still.svg"><img src="assets/studio/disk.svg" alt="A disk with 15% free passes a 15% threshold and needs review at 20%." width="100%"></picture></a>

**[Network Infrastructure Lab](https://github.com/Vivekp088/network-infrastructure-lab)** · [Trace the packet](https://vivekp088.github.io/work/network/wire.html)<br>
I removed a route in a simulated office. My first test missed the fault because the router still had a default route.

**[F1 Race Intelligence](https://github.com/Vivekp088/f1-race-intelligence)** · [Compare two laps](https://vivekp088.github.io/?case=pace)<br>
I use Python to compare laps and check whether traffic or a pit stop explains a gap between drivers.

### Open source

- [ING](https://github.com/uniqueopensource/ING/pull/32) · The validator now reports several task errors in one run.
- [Unique SheetReview](https://github.com/uniqueopensource/unique-sheetreview/pull/36) · Fixed a CSV reader that treated a whole row of tab-separated headers as one column.

## On the job

During my Amazon internship, I looked for defects that kept turning up across quality audits. I used SQL, Excel and Power BI to check the records and wrote down what the next shift needed to look for.

## Asteron Supply

[Explore the dashboard](https://vivekp088.github.io/work/bi/enterprise/) · [Follow order 4112](https://vivekp088.github.io/work/bi/enterprise/#guide) · [Compare models](https://vivekp088.github.io/work/bi/enterprise/#ml) · [Source](https://github.com/Vivekp088/enterprise-data-lab)

The sample order was for 50 sensors. The supplier billed for 52. At $400 each, that left an $800 difference to trace from the ticket to the journal entry.

## Why did the same report say 70.2% and 77.2%?

In my sample queue, 421 tickets were resolved on time. That’s 70.2% of all 600 tickets, or 77.2% of the 545 that were closed. [Check the calculation](https://vivekp088.github.io/journal/queues/)

<a href="docs/evidence.md">Test records</a> · [Project catalog](docs/project-catalog.md) · [Case studies](docs/case-studies.md)

<a href="https://vivekp088.github.io/journal/"><picture><source media="(prefers-reduced-motion: reduce)" srcset="assets/generated/journal-still.svg"><img src="assets/generated/journal.svg" alt="Latest note from my engineering journal" width="100%"></picture></a>

## Troubleshooting notes

[Download DeskChecks](https://github.com/Vivekp088/it-automation-toolkit/releases/tag/v2.2.0) · [Public roadmap](https://github.com/users/Vivekp088/projects/2)

- [Why did one disk report pass and the other fail?](work/threshold.md) Compare the raw reading with the warning threshold.
- [The file size matches. Why is the order wrong?](https://github.com/Vivekp088/it-automation-toolkit/blob/main/docs/troubleshooting/restore.md) [Watch the comparison](assets/studio/restore.gif).
- [The print alert disappeared. Can I close the ticket?](https://github.com/Vivekp088/it-automation-toolkit/blob/main/docs/troubleshooting/spooler.md) Three snapshots of the Windows Print Spooler.
