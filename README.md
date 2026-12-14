![Vivek Patel — Technology portfolio: IT infrastructure, cybersecurity, data and software](assets/profile-banner.svg)

I'm **Vivek Patel**, an IT professional in New Jersey and a Rutgers graduate. I support people and systems at work, build data applications, and run a Windows security lab. I like turning a troubleshooting question into a repeatable test someone else can run.

[Try a race analysis](https://vivekp088.github.io/f1-race-intelligence/app/) · [Explore the code](https://github.com/Vivekp088/f1-race-intelligence) · [Security lab](#security-operations-lab) · [Skills](#technical-skills)

## Featured project · F1 Race Intelligence

**What can you learn from a 0.895-second finish?** I built an open-source platform that lets fans investigate a Grand Prix lap by lap. The browser workspace uses public historical records. A local Python and Streamlit dashboard adds telemetry, race reconstruction and optional timing connections.

[Open Melbourne 2025 on lap 57](https://vivekp088.github.io/f1-race-intelligence/app/?race=2025%7CAustralia&drivers=NOR%2CVER&lap=57&open=1#moment-heading) · [Visit the website](https://vivekp088.github.io/f1-race-intelligence/) · [Architecture](https://github.com/Vivekp088/f1-race-intelligence/blob/main/docs/architecture.md)

| Engineering question | How I approached it |
| --- | --- |
| What happens when race data is incomplete? | I separate recorded events from estimates and test how the analysis handles missing laps and pit stops. [Race analysis tests](https://github.com/Vivekp088/f1-race-intelligence/blob/main/tests/test_race_insights.py) |
| How should an app handle credentials? | I keep optional provider tokens in session memory and test expiration, disconnects and error messages for accidental disclosure. [Authentication tests](https://github.com/Vivekp088/f1-race-intelligence/blob/main/tests/test_openf1_auth.py) |
| Will the dashboard run on someone else's machine? | I use GitHub Actions to test Windows, macOS and Linux alongside a Docker build. [Automated checks](https://github.com/Vivekp088/f1-race-intelligence/actions/workflows/tests.yml) |

[Data flow](https://github.com/Vivekp088/f1-race-intelligence/blob/main/docs/data-flow.md) · [Setup guide](https://github.com/Vivekp088/f1-race-intelligence/blob/main/docs/getting-started.md) · [Release history](https://github.com/Vivekp088/f1-race-intelligence/blob/main/docs/CHANGELOG.md)

## Security operations lab

**Windows 11 · Wazuh · Docker · Sigma · MITRE ATT&CK**

I built a local monitoring lab to practice detection engineering. For my first milestone, I wrote a Wazuh rule for encoded PowerShell activity, mapped it to ATT&CK T1059.001 and created a Sigma version. I tested both matching and non-matching examples and exported the resulting alerts for review.

My next step is to validate these rules against Windows endpoint logs. The lab is currently private.

## IT and operations experience

- **IT support and business operations** · I troubleshoot Windows desktops, Microsoft 365, sign-in issues, printers and network connectivity. I also coordinate onboarding, access changes and offboarding, and document repeatable fixes.
- **Digital publishing** · I work on a private community publication using Astro, a content management system and Cloudflare Workers. My work includes responsive layouts, PDF generation and staging changes before release.
- **Rutgers MBS externship with Infragistics** · I used Python and Streamlit to explore interactive data presentation and improve the user experience for a Slingshot project.
- **Amazon operations quality internship** · I worked on process analysis and continuous improvement in fulfillment operations.

## Technical skills

| Domain | Skills and technologies |
| --- | --- |
| Programming | Python, Java, JavaScript, SQL, object-oriented programming, data structures |
| IT support | Windows 10/11, macOS, Linux fundamentals, desktop troubleshooting, imaging, printers, mobile device setup |
| Identity and endpoint management | Active Directory, Group Policy, Microsoft 365, Exchange/Outlook, Okta MFA and SSO, foundational Entra ID and Intune |
| Networking | TCP/IP, DNS, DHCP, VPN, network troubleshooting |
| Cybersecurity | Wazuh, SIEM, Windows event monitoring, MITRE ATT&CK, detection rules, Sigma, information assurance, incident response fundamentals |
| Data and business intelligence | Power BI, Excel, Streamlit, data visualization, API integration |
| Web and delivery | Astro, Git, GitHub Actions, Docker, Cloudflare Workers, CI/CD, dependency auditing |
| Cloud fundamentals | AWS and Azure fundamentals |
| Business systems | Odoo, Zoho, Teams, SharePoint, exposure to ServiceNow and Jira |
| Professional skills | Technical documentation, SOPs, project coordination, vendor coordination, process improvement, cross-functional communication |

## Education & credentials

**Rutgers University – New Brunswick**  
B.A. Information Technology and Informatics · Minor in Critical Intelligence Studies · 2025

**Certifications:** CompTIA A+ · CompTIA Network+ · IBM Cybersecurity Analyst · Google IT Support · Google Cybersecurity Foundations

**Currently studying** · Network engineering (CCNA) and security analytics (CySA+)

[Explore my repositories](https://github.com/Vivekp088?tab=repositories)
