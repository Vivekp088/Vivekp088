![Vivek Patel • IT operations, network design and automation](assets/profile-banner.svg?v=41b2c76)

[**Portfolio**](https://vivekp088.github.io/) · [LinkedIn](https://www.linkedin.com/in/vivekp08/) · [Explore eight projects](https://vivekp088.github.io/apps/) · [Projects](#selected-work) · [Skills](#technical-skills) · [Background](#background)

I work in **IT support and business operations**. I help people regain access, resolve Windows and Microsoft 365 issues, and document the fix for the next person on shift.

I build browser labs around decisions I’ve had to make or wanted to understand. Can I release this lot? Which alert deserves a closer look? Did the fastest lap actually reflect the driver’s pace?

[Investigate a sign-in](https://vivekp088.github.io/work/soc/case.html) · [Resolve a support ticket](https://vivekp088.github.io/work/tools/inbox.html) · [Trace a packet](https://vivekp088.github.io/work/network/path.html) · [Audit service targets](https://vivekp088.github.io/work/bi/review.html)

## Selected work

### [F1 Race Intelligence](https://vivekp088.github.io/f1-race-intelligence/)

Start with the [season globe](https://vivekp088.github.io/f1-race-intelligence/#atlas). Pick Austin, enlarge the circuit and explore the approximate sector and corner guides. Then [replay a historical lap](https://vivekp088.github.io/f1-race-intelligence/replay.html) to compare two drivers’ speed, throttle and braking on the same clock.

I used Canvas, SVG and Web Workers for the replay, and D3 for the globe. Race data coverage varies by session. The globe follows published session end times and falls back to an estimate when timing data is unavailable.

[Open Melbourne’s final lap](https://vivekp088.github.io/f1-race-intelligence/app/?race=2025%7CAustralia&drivers=NOR%2CVER&lap=57&open=1#moment-heading) · [Engineering notes](https://github.com/Vivekp088/Vivekp088/blob/main/work/race-data.md) · [Source](https://github.com/Vivekp088/f1-race-intelligence)

| Project | What went wrong | How to check the fix |
| --- | --- | --- |
| [SOC detection lab](https://github.com/Vivekp088/soc-detection-lab) | The first rule misclassified five of eight synthetic events. | [Compare decisions](https://github.com/Vivekp088/soc-detection-lab/blob/main/results.json) after adding context and a separate outcome for missing evidence. |
| [Network infrastructure](https://github.com/Vivekp088/network-infrastructure-lab) | Removing a local route still left a matching default route. | [Trace the model](https://github.com/Vivekp088/network-infrastructure-lab/blob/main/test_lab.py) and verify guest isolation after recovery. |
| [PowerShell toolkit](https://github.com/Vivekp088/it-automation-toolkit) | Rounding 14.999% to 15% hid a storage warning. | [Try the boundary](https://vivekp088.github.io/#tools) or [run nine checks](https://github.com/Vivekp088/it-automation-toolkit/blob/main/Test-Support.ps1). |
| [Service desk analytics](https://github.com/Vivekp088/power-bi-service-desk) | Including open tickets lowered reported compliance from 77.2% to 70.2%. | [Reconcile the queues](https://github.com/Vivekp088/power-bi-service-desk/blob/main/benchmark.csv) across 600 synthetic tickets using SQLite and Power BI. |

### [Rutgers University · Cybersecurity coursework](https://github.com/Vivekp088/Vivekp088/blob/main/work/rutgers.md)

My team and I conducted a contained GoPhish awareness simulation at Rutgers. I also practiced incident triage and reviewed Windows and Linux events alongside network evidence in Wireshark. In the [interactive case study](https://vivekp088.github.io/work/rutgers/), review a fictional message, compare reporting rates and decide what to include in an incident handoff.

### Operations and infrastructure

| Open the application | Try this task | Code |
| --- | --- | --- |
| [Lot Ledger](https://vivekp088.github.io/apps/inventory/) | Assign a Code 128 barcode, scan a lot and check how expiry and holds affect the order. | [Warehouse ERP](https://github.com/Vivekp088/pharma-inventory-intelligence) |
| [Laboratory Validation](https://vivekp088.github.io/apps/samples/) | Correct a sample record and follow its audit history. | [Python and SQLite](https://github.com/Vivekp088/laboratory-sample-validation) |
| [Shift Desk](https://vivekp088.github.io/apps/desk/) | Move tickets through the operations board and review the handoff. | [Service desk](https://github.com/Vivekp088/service-desk-operations) |
| [IT Onboarding](https://vivekp088.github.io/apps/onboarding/) | Work through an employee setup and resolve a failed readiness check. | [Setup simulator](https://github.com/Vivekp088/it-onboarding-simulator) |
| [Latency Watch](https://vivekp088.github.io/apps/monitor/) | Replay a latency incident and draft a support ticket. | [Network monitoring](https://github.com/Vivekp088/network-monitoring-replay) |
| [Consent Studio](https://vivekp088.github.io/apps/consent/) | Change a visitor’s consent and inspect which simulated requests are allowed. | [Privacy lab](https://github.com/Vivekp088/cookie-consent-lab) |
| [Infrastructure Assurance](https://vivekp088.github.io/apps/assurance/) | Compare restored files against a baseline and investigate changed hashes. | [Recovery checks](https://github.com/Vivekp088/infrastructure-assurance) |

### Inside the portfolio

I built a [pixel-art terminal](https://vivekp088.github.io/#guide) with two new scenes. Type `scene f1` for a sunset race or `summit` for the observatory. Run `lights` to test your start reaction, `atlas` to visit the circuits, or `launch inventory` to jump straight to the warehouse.

[Professional profile](https://vivekp088.github.io/profile/) · [Practice labs](https://vivekp088.github.io/#labs) · [Engineering journal](https://vivekp088.github.io/journal/)

### Interactive tools

- [Access review](https://vivekp088.github.io/#access) · Filter synthetic permission records by missing owner, inactive account or unexpected role.
- [Uptime calculator](https://vivekp088.github.io/#reliability) · Change the monthly availability target and see why overlapping incidents can distort downtime.

## Technical skills

| Area | How I use it |
| --- | --- |
| Endpoint support | Troubleshoot Windows, Outlook, Microsoft 365 and access issues. [Read an illustrative ticket](https://github.com/Vivekp088/Vivekp088/blob/main/work/support.md). |
| Security monitoring | Document Wazuh and Sigma rule behavior in a [private lab summary](https://github.com/Vivekp088/Vivekp088/blob/main/work/security-lab.md). Test classification logic separately in Python. |
| Networking | Troubleshoot DNS, DHCP and VPN connectivity. Model IPv4 subnetting, VLANs and routing decisions in a lab. |
| Interface design | Design responsive navigation, keyboard controls and interactive data views with HTML, CSS, JavaScript and Streamlit. [Explore the portfolio source](https://github.com/Vivekp088/vivekp088.github.io). |
| Data and delivery | Prepare and compare data with Python, SQL, Power Query, DAX and Excel. Use Git, Docker and GitHub Actions for repeatable builds and tests. |

<details>
<summary>Other platforms and tools</summary>

I use Teams, SharePoint, Odoo and Zoho. I have foundational experience with Linux, Entra ID, Intune, AWS and Azure, plus exposure to ServiceNow and Jira.

</details>

## Background

As part of a two-person freelance team I have contributed to over 150 client installations, from requirements through network setup, readiness checks and customer handoff. I worked on fulfillment quality at Amazon and built Python and Streamlit data views during a Rutgers MBS externship with Infragistics. I also maintain a private community publication with responsive layouts, PDF generation and staged deployments using Astro and Cloudflare Workers.

**Rutgers University–New Brunswick** · B.A. in Information Technology and Informatics, 2025 · Minor in Critical Intelligence Studies

**Credentials** · CompTIA A+ · CompTIA Network+ · Google Cybersecurity Certificate · IBM Cybersecurity Analyst training

**Studying** · Cisco CCNA and CompTIA CySA+

[Contact me](https://vivekp088.github.io/#contact) · English, Gujarati and Hindi
