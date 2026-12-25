# Incident report: online shop outage on Monday, 14 December 2026

**Summary.** On Monday, 14 December 2026, the online shop was down from the first customer report at 09:12 until 10:05. The database server disk was full. The disk filled because debug logging had stayed on since an update on 9 December. Monitoring sent no alarm, because its alarm e-mail goes to a former employee. Fourteen orders were paid at the payment provider but were missing in our system. Olga entered them by hand until 13:00.

**Timeline**

- 09:12: First customer reports that the shop is down.
- 09:20: We check the shop. The page shows error 502.
- 09:35: The database server disk is full. Log files take 180 GB. Logging has been set to debug since the update on 9 December, and nobody switched it back.
- 09:50: Old logs are deleted and the service is restarted.
- 10:05: The shop is back.
- 14 December (same day): Logging is switched back to normal.
- Until 13:00: Olga enters the 14 paid orders by hand.

**Cause.** Debug logging after the update on 9 December filled the disk.

**Why no alarm was sent.** The monitoring alarm e-mail goes to Peter, who left in October.

**Open actions**

1. Send monitoring alarms to a current address.
2. Set an alarm for the disk limit.
3. Add a checklist for logging settings and disk space after each update.

I did not find the time when the outage actually began, because the notes start with the first customer call at 09:12. The notes also do not name an owner or a due date for the open actions.
