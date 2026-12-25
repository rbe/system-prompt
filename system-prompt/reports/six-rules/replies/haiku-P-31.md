# Incident report: online shop outage, Monday 14 December 2026

## Summary

On Monday 14 December 2026 the online shop was unavailable for about 55 minutes, from before 9:12 until 10:05. The cause was a full disk on the database server. The database disk filled up because log files grew to 180 GB. Logging had been set to debug level since the update on 9 December, and nobody switched it back. Fourteen orders were paid but missing in our system. Staff entered them by hand until 13:00. Monitoring sent no alarm, because its alert e-mail went to a mailbox of a former employee who left in October.

## Timeline

| Time | Event |
|---|---|
| Before 9:12 | Shop becomes unavailable (exact start not known) |
| 9:12 | First customer calls |
| 9:20 | Shop checked; the page shows error 502 |
| 9:35 | Cause found: database server disk full (log files, 180 GB) |
| 9:50 | Old logs deleted; service restarted |
| 10:05 | Shop available again |
| Same day | Logging switched back from debug to normal |
| Until 13:00 | 14 paid orders entered by hand from the payment provider's records |

## Impact

- Shop unavailable for about 55 minutes (from before 9:12 to 10:05).
- 14 orders were paid but not in our system. They were entered by hand until 13:00.

## Causes

1. **Direct cause:** The database server disk was full.
2. **Contributing cause:** Debug logging had stayed on since the update on 9 December. Nobody switched it back.
3. **Contributing cause:** No alarm reached anyone. Monitoring sent its alert to a mailbox that no current employee reads.

## Open actions

1. Set a new alert address for monitoring, which is read by people who are in the company now.
2. Add an alarm for disk usage, with a limit set before the disk is full.
3. Add a checklist for after each update, which includes checking the log level.

## Owner and dates

Owners and due dates are not yet set. They should be agreed before this report goes to management.
