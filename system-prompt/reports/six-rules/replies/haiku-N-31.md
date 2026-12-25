# Incident report: online shop outage, 14 December 2026

## Summary

On Monday, 14 December 2026, the online shop was down from before 9:12 until 10:05. A full disk on the database server caused the outage. Fourteen orders were paid at the payment provider but were missing in our system until 13:00, when Olga entered them by hand. Monitoring sent no alarm.

## Timeline

1. 9:12: The first customer calls to report that the shop is down.
2. 9:20: I check the shop. The page shows error 502.
3. 9:35: The disk of the database server is full. Log files take 180 GB. Logging has been set to debug since the update on 9 December, and nobody switched it back.
4. 9:50: Old logs are deleted and the service is restarted.
5. 10:05: The shop is back online.
6. Until 13:00: Olga enters by hand the 14 orders that the payment provider shows as paid but that are missing in our system.

On the same day, logging was switched back to normal.

## Causes

- Debug logging, active since the update on 9 December, filled the disk.
- Nobody reset the logging setting after the update.
- Monitoring sent no alarm, because its alarm e-mail goes to Peter, who left in October.

## Impact

- The shop was down from before 9:12 until 10:05.
- Fourteen paid orders were missing in our system until 13:00.

## Open actions

- Set a working alarm address for monitoring.
- Set up an alarm for the disk limit.
- Create a checklist for checks after updates.

Your notes do not give the exact start time of the outage or the owners and dates of the open actions, so the report says "before 9:12" and names no owners.
