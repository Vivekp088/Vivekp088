[← Vivek Patel](https://github.com/Vivekp088)

# Testing a Windows security alert

**Personal lab** · Windows 11, WSL 2, Docker, Wazuh and Sigma

I wanted to answer two questions. Would my rule flag the activity I intended to review? Would a normal comparison event also trigger it?

## What I built

I ran Wazuh in Docker and created a custom rule for encoded PowerShell activity. I mapped the behavior to [MITRE ATT&CK T1059.001](https://attack.mitre.org/techniques/T1059/001/) and wrote a Sigma version to describe the same detection intent in a portable format.

| Check | What I looked for | Lab result |
| --- | --- | --- |
| Positive example | The intended rule appears for a matching test event | Matched |
| Negative example | An ordinary comparison event does not trigger that rule | No match |
| Alert review | Output is available for later inspection | Exported locally |

## How I interpret the result

Encoded content alone does not establish malicious intent. In an investigation, I would check which account initiated the process, what launched it and whether there was an expected administrative task at that time.

The first milestone covered controlled examples. It does not establish an endpoint false-positive rate or demonstrate that every Windows event reaches the manager. I also treat the Sigma version as a separate artifact until it has been validated in its target environment.

## Next validation

- Confirm that a Windows endpoint sends the expected event fields.
- Compare the original event with the fields Wazuh receives.
- Record the expected and actual rule outcome, including routine administrative activity.
- Review false positives before adjusting the rule.

The environment and alert exports remain private. This summary contains no raw logs, account identifiers or host details.
