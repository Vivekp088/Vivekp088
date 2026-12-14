# Rutgers University · Security awareness and incident review

**Cybersecurity coursework · 2024–25**  |  [Portfolio](https://vivekp088.github.io/#rutgers) · [LinkedIn](https://www.linkedin.com/in/vivekp08/)

## Phishing awareness campaign

I supported a GoPhish awareness exercise at Rutgers. The question I would put first in a review is whether people knew how to report a suspicious message. A click alone cannot tell us that.

### How I would measure the outcome

These figures illustrate the calculation with fictional cohorts. They are separate from the university exercise.

| Practice round | Delivered | Unique people reporting | Reporting rate |
| --- | ---: | ---: | ---: |
| A | 80 | 12 | 15% |
| B | 50 | 10 | 20% |

Round B received fewer reports, yet a higher share of recipients reported. The change is **5 percentage points**. Before attributing it to training, I would check whether the two groups, observation periods and reporting channels were comparable. Duplicate reports from one recipient count once. A round with zero deliveries has no measurable rate.

**Follow-up** · Make reporting steps easy to find. Compare the next exercise over the same reporting window and record how quickly the first report arrived.

## Security operations lab

I reviewed Windows and Linux logs, used Wireshark for network context and documented triage decisions and escalation steps. The handoff below is a new fictional example of that workflow.

| UTC | Observation | Open question |
| --- | --- | --- |
| 09:04 | A user reports an unexpected message. | Did anyone else receive it? |
| 09:06 | A sign-in failure appears under the same account alias. | Is the source a known device? |
| 09:08 | A sign-in succeeds. Network records are incomplete. | Can the user confirm that session through a trusted channel? |

**Disposition** · Escalate for identity review. The sequence warrants investigation. Timing alone does not establish a link between the message and the sign-in.

**Handoff** · Give the analyst the time range, the account alias and the missing network evidence. Ask the identity team to verify the successful session. Record the confirmation source and the final decision before closing the case.

No participant identifiers, message templates, credentials or original university logs are included.
