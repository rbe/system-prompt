# Incident report: shop outage on Monday, 14 December 2026

## Summary
The shop was down on Monday morning and was back at 10:05. The first customer calls came in at 9:12. The cause was a full disk on the database server, filled by log files. Logging had been left on debug level since the update on 9 December. 14 orders were paid but did not reach our system; they were entered by hand.

## Impact
- **Outage:** at least 53 minutes (9:12 to 10:05). When it actually began is not known.
- **Orders:** 14 orders paid at the payment provider but missing in our system. Olga entered them by hand, finishing at 13:00.

## Timeline (14 December)
| Time | Event |
|---|---|
| 9:12 | First customer calls |
| 9:20 | Page checked: error 502 |
| 9:35 | Found the database server's disk full (log files, 180 GB) |
| 9:50 | Old logs deleted, restart |
| 10:05 | Shop back online |
| until 13:00 | 14 missing orders entered by hand (Olga) |
| same day | Logging switched back to normal |

## Causes
- **Direct cause:** the database server's disk filled up with log files.
- **Why the logs grew:** logging was set to debug with the update on 9 December and was not switched back.
- **Why we heard it from customers:** no monitoring alarm reached us. The monitoring e-mail is addressed to Peter, who left in October.

## Measures
**Done**
- Old logs deleted and server restarted
- Missing orders entered
- Logging set back to normal

**Open**

| Measure | Owner | Due |
|---|---|---|
| Change the alarm e-mail address | to be named | to be set |
| Set up an alarm for the disk limit | to be named | to be set |
| Introduce a checklist to follow after updates | to be named | to be set |

---

*Before you send it:*
- Fill in owners and due dates. Your notes don't give any.
- Changing the address may not be enough. Your notes say no alarm was sent, so test that monitoring actually raises and delivers one.
