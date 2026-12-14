# Rutgers University · Security awareness and incident review

**Cybersecurity coursework · 2024–25**  |  [Portfolio](https://vivekp088.github.io/#rutgers) · [LinkedIn](https://www.linkedin.com/in/vivekp08/)

## Rutgers GoPhish simulation

My team and I worked through a contained phishing awareness campaign at Rutgers. We examined how a message could feel credible when it included a familiar name or appeared to come from a university contact. The exercise covered simulated links and attachments. Our goal was to understand what a recipient might trust and how the reporting process could improve.

### What I took away

- **Recognition** · A familiar display name and accurate personal details can create false confidence. I would teach people to verify unexpected requests through a separately known channel.
- **Reporting** · Someone who already interacted with a message still needs a clear way to ask for help. I would put reporting instructions in the same place people read their mail and explain what happens next.
- **Review** · Count unique reports, distinguish a report from an interaction and track time to the first report. Treat missing observations as unknown.
- **Privacy** · This public case study omits recipient lists, identities, campaign assets and individual outcomes. The worked examples below are fictional.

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
