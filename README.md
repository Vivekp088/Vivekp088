![Vivek Patel • IT operations, network design and automation](assets/profile-banner.svg?v=41b2c76)

[**Portfolio**](https://vivekp088.github.io/) · [LinkedIn](https://www.linkedin.com/in/vivekp08/) · [Interactive network lab](https://vivekp088.github.io/#lab) · [Projects](#selected-work) · [Skills](#technical-skills) · [Background](#background)

I work in **IT support and business operations**. I help people regain access, resolve Windows and Microsoft 365 issues, and document the fix for the next person on shift.

I like problems where the first answer looks right. A disk shows 15% free. A route matches. A lap is the fastest on record. What would make each of those answers misleading?

## Selected work

### [F1 Race Intelligence](https://vivekp088.github.io/f1-race-intelligence/)

**What can you learn from a 0.895-second finish?** Compare Norris and Verstappen in a browser, or use the local Streamlit dashboard for deeper analysis. In one test, the fastest lap happened under a yellow flag. I separated raw timing from representative pace and showed how many laps survived the filter.

[Open Melbourne’s final lap](https://vivekp088.github.io/f1-race-intelligence/app/?race=2025%7CAustralia&drivers=NOR%2CVER&lap=57&open=1#moment-heading) · [Engineering notes](https://github.com/Vivekp088/Vivekp088/blob/main/work/race-data.md) · [Source](https://github.com/Vivekp088/f1-race-intelligence)

| Project | What went wrong | How to check the fix |
| --- | --- | --- |
| [SOC detection lab](https://github.com/Vivekp088/soc-detection-lab) | The first rule misclassified five of eight synthetic events. | [Compare decisions](https://github.com/Vivekp088/soc-detection-lab/blob/main/results.json) after adding context and a separate outcome for missing evidence. |
| [Network infrastructure](https://github.com/Vivekp088/network-infrastructure-lab) | Removing a local route still left a matching default route. | [Trace the model](https://github.com/Vivekp088/network-infrastructure-lab/blob/main/test_lab.py) and verify guest isolation after recovery. |
| [PowerShell toolkit](https://github.com/Vivekp088/it-automation-toolkit) | Rounding 14.999% to 15% hid a storage warning. | [Try the boundary](https://vivekp088.github.io/#tools) or [run nine checks](https://github.com/Vivekp088/it-automation-toolkit/blob/main/Test-Support.ps1). |
| [Service desk analytics](https://github.com/Vivekp088/power-bi-service-desk) | Including open tickets lowered reported compliance from 77.2% to 70.2%. | [Reconcile the queues](https://github.com/Vivekp088/power-bi-service-desk/blob/main/benchmark.csv) across 600 synthetic tickets using SQLite and Power BI. |

### [Rutgers University · Cybersecurity coursework](https://github.com/Vivekp088/Vivekp088/blob/main/work/rutgers.md)

My team and I conducted a contained GoPhish awareness simulation at Rutgers. I also practiced incident triage and reviewed Windows and Linux events alongside network evidence in Wireshark. The case study includes a reporting-rate comparison and a fictional incident handoff.

### Operations and infrastructure

- [Shift desk](https://github.com/Vivekp088/service-desk-operations) · Test an account departure with an open ticket and a laptop still assigned.
- [Inventory intelligence](https://github.com/Vivekp088/pharma-inventory-intelligence) · Reproduce an order that looks possible until a held lot is excluded.
- [Infrastructure assurance](https://github.com/Vivekp088/infrastructure-assurance) · Compare restored files, test PowerShell storage thresholds and check a mock AWS network plan.

[Professional profile](https://vivekp088.github.io/profile/) · [Eight browser labs](https://vivekp088.github.io/#labs) · [Engineering journal](https://vivekp088.github.io/journal/)

### Workflow applications

- [Laboratory sample tracking & validation](https://github.com/Vivekp088/laboratory-sample-validation) · A Python and SQLite register with exception holds, required fields, ordered history and transaction rollback checks.
- [IT support & onboarding simulator](https://github.com/Vivekp088/it-onboarding-simulator) · Six readiness checks determine when a technician can hand off a request. A failed check stays in the history even after resolution.

### Network and web applications

- [Network monitoring replay](https://github.com/Vivekp088/network-monitoring-replay) · Import poller exports into SQLite and review device availability and latency incidents in Flask. [Adjust the threshold](https://vivekp088.github.io/#monitor).
- [Cookie consent lab](https://github.com/Vivekp088/cookie-consent-lab) · Install the WordPress plugin to manage a cookie inventory and change optional preferences. [Change a preference](https://vivekp088.github.io/#consent).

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
