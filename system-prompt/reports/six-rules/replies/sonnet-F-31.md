# Incident report: shop outage on Monday, 14 December 2026

## Summary
The shop was down on Monday, 14 December 2026, and was back at 10:05. The database server's disk was full of log files. 14 orders were paid but missing from our system, and Olga entered them by hand.

## Impact
- The first customer calls came in at 9:12. From then until 10:05, 53 minutes passed.
- The shop page showed error 502.
- The payment provider showed 14 paid orders that were not in our system. Olga entered them by hand until 13:00.

## Timeline (14 December 2026)
| Time | Event |
|---|---|
| 9:12 | First customer calls |
| 9:20 | Check of the shop page: error 502 |
| 9:35 | Cause found: database server disk full |
| 9:50 | Old log files deleted, restart |
| 10:05 | Shop back online |
| until 13:00 | Olga enters the 14 missing orders |

## Cause
Log files of 180 GB filled the disk of the database server. Logging had been set to debug since the update on 9 December 2026, and nobody switched it back.

## Why no alarm warned us
The monitoring sent no alarm. Its alarm e-mail goes to Peter, who left the company in October 2026.

## Done
- Old log files deleted and restart carried out (14 December 2026).
- Logging switched back to normal (14 December 2026).
- Missing orders entered by hand (14 December 2026).

## Open actions
- Change the address for monitoring alarms.
- Set up an alarm for the disk limit.
- Introduce a checklist to follow after updates.

---

Before you send it, note these gaps: your notes name no owner or due date for the open actions, and do not say when the outage began. They also leave open whether the 14 customers were informed. "Sent no alarm" and "its e-mail goes to Peter" can mean two things: no alarm was triggered, or it went to Peter's address. Check which one is true.
