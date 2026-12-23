# Suggested tools

Connect each one through your platform's connector screen or the tool's own sign-in.
Check current prices on the vendor's page. Never paste a key in chat.

| Need | Suggested | Required? |
|---|---|---|
| Find people and work emails | Apollo, https://www.apollo.io | Yes, or treg.to |
| Verify emails, enrich companies, local business data | treg.to, https://treg.to (paid per call; set a daily cap) | Recommended |
| Send sequences and collect replies | Instantly, https://instantly.ai | Yes for volume. Send the first ten by hand |
| Sending inboxes | Google Workspace on lookalike domains | Yes with Instantly |
| Receive interested leads | Any CRM, a Google Sheet, or a CSV | Optional |
| Booking link | Cal.com or Calendly | Optional |
| Connect apps your platform does not support | Composio, https://composio.dev | Optional |
| Research | Web search | Yes |
| Local record | Python 3 with SQLite, for `init_db.py` in `crm-sync` | Otherwise a tracker table |

## Before real volume

Do not send cold email from the main company domain. It can hurt normal mail.

1. One to three lookalike domains that redirect to the real site.
2. One to three inboxes on each, in the owner's name, with SPF, DKIM and DMARC.
3. Two to three weeks of warmup.
4. About 20 emails per inbox per day at most. Pause if bounces pass about 3 percent.
5. A real sender, a real postal address and an easy opt-out in every email.

The owner is responsible for following CAN-SPAM, GDPR and other laws that apply.
