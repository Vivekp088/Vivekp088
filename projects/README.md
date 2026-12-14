# Project directory

Each folder is self-contained. Open the README for its setup, assumptions, test evidence and limitations. All included ticket and security-event inputs are synthetic.

| Project | Start here | What to inspect |
| --- | --- | --- |
| [Personal portfolio](vivekp088.github.io/) | Open index.html | Responsive layout, project filters and interactive threshold example |
| [SOC detection lab](soc-detection-lab/) | python validate.py | Compare the baseline with eight labeled outcomes |
| [IT automation toolkit](it-automation-toolkit/) | pwsh -NoProfile -File Example.ps1 | Review an example ticket and run nine checks |
| [Network infrastructure lab](network-infrastructure-lab/) | python lab.py | Restore a missing VLAN and route, then verify guest isolation |
| [Power BI service desk](power-bi-service-desk/) | python check.py | Reconcile SQL totals with the model and review eight visuals |

## Reproduction checklist

Run commands inside each project directory. Python exercises use only the standard library. PowerShell examples require PowerShell 7.2 or later. The Power BI report is editable source for Windows Power BI Desktop.

Each lab describes where simulation ends. The detection harness uses invented normalized records. The network simulator sends no traffic. The BI data generator deliberately creates a weak queue. The service toolkit only observes local state.

[Return to profile](https://github.com/Vivekp088)
