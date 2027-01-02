# Kitefold · Reviewing an AI assistant’s email access

[Open Kitefold](https://kitefold.pages.dev/) · [First review (PDF)](https://kitefold.pages.dev/Kitefold-First-Review.pdf) · [Architecture (PDF)](https://kitefold.pages.dev/Kitefold-Infrastructure.pdf)

A purchasing team wants a daily summary of supplier emails. Reading messages is part of the job. Sending a message on behalf of the company would require a separate decision.

I built Kitefold to compare what a team approved with the permissions its tools actually have on record. The public demo uses a practice company with 75 systems. You can try it without signing in.

## Follow one finding

1. Choose **Explore a company**. Open **Operations → Assistant** and select **Who can send email?**
2. Choose **Inspect evidence** for Supplier digest. Its approved grant includes `Mail.Read`. The observed export also includes `Mail.Send`.
3. Choose **Preview changes**, select the extra grant and save the proposal. This records the recommendation. An administrator would still need to change the permission in the source system and provide a fresh export.
4. Open **Operations → Board report** to see what leadership needs to decide. Use **Rehearse review** to try the approval flow without writing a company decision.

## What I tested

| Question | Check |
| --- | --- |
| Can someone sign off on their own submission? | A database test rejected the submitter and accepted a separate auditor. |
| Can a backup be read back? | The practice round trip preserved 75 systems and 75 history entries. |
| Can the monitoring tools read the export? | An isolated Docker test checked the Prometheus sample, five alert rules and eight Grafana panels. |

The browser handles local reviews. Cloudflare Pages serves the client. Supabase Auth and PostgreSQL support shared workspaces and revision decisions. The optional monitoring stack runs separately. The assistant matches review topics locally and checks the loaded inventory. An incomplete export can miss access.

[Company walkthrough (PDF)](https://kitefold.pages.dev/Kitefold-Company-Guide.pdf) · [More projects](https://vivekp088.github.io/apps/)
