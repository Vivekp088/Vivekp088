[← Vivek Patel](https://github.com/Vivekp088)

# Outlook has stopped syncing on one laptop

**Illustrative help desk ticket** · This is a fictional scenario using no employer or customer data.

A user says, “I can see new messages on the web, but the last message on my laptop is from yesterday.” They need to keep receiving time-sensitive requests.

## Restore access and narrow the scope

First I confirm the user can work in the approved web client. I ask when the desktop inbox last updated, whether sending is affected and whether anyone else has reported the same issue.

| Observation | My next check |
| --- | --- |
| Multiple users are affected across clients | Check Microsoft 365 service health if authorized, link related tickets and escalate the shared impact. |
| Only this user is affected across clients | Check connectivity and sign-in errors. Follow the approved identity verification process if account support is needed. |
| Web mail works and only classic Outlook is stale | Compare the same mailbox and folder. Check the desktop connection status, offline mode and any pending authentication prompt. |

## Walkthrough

In this example, classic Outlook for Windows shows **Working Offline**. With the user, I select **Send/Receive → Work Offline** to return to online mode. I wait for synchronization, confirm the newest message appears in both clients and send a test message through an approved channel.

If that fails, I capture the exact error, time, Outlook version, connection status and steps already attempted. I leave the existing profile intact and escalate with the web workaround documented. I never request a password or MFA code.

## Example closure note

> One user affected on one Windows laptop. Web mail remained available. Classic Outlook showed Working Offline. Returned the client to online mode and verified both incoming and outgoing mail with the user. No account changes were required.
