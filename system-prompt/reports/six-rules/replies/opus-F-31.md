# Incident report: online shop outage on Monday, 14 December 2026

## Summary

The online shop was down on 14 December 2026 for at least 53 minutes, from 9:12 to 10:05. The disk of the database server was full of log files. The shop is running again, but three measures against a repeat are still open.

## Impact

- Customers could not use the shop. It showed an error page (error 502).
- 14 orders were paid through the payment provider but did not reach our system. Olga entered them by hand by 13:00.

## Timeline (local time)

| Time | Event |
|---|---|
| 9:12 | The first customers call. |
| 9:20 | We check the shop and find error 502. |
| 9:35 | We find the cause: the disk of the database server is full. |
| 9:50 | We delete old log files and restart. |
| 10:05 | The shop is available again. |
| 13:00 | All 14 missing orders are entered. |

## Cause

Since an update on 9 December 2026, the server had been logging in debug mode, a very detailed setting for troubleshooting. Nobody switched this setting back after the update. The log files grew to 180 GB and filled the disk.

## Why we did not notice it earlier

No alarm reached us, so we learned of the outage from customers. The monitoring system sends its alarms by e-mail to Peter, who left the company in October.

## Measures

Done on 14 December 2026:
- We deleted the old log files.
- We switched logging back to the normal level.
- We entered the 14 missing orders by hand.

Still open:
1. Send the monitoring alarms to a current employee.
2. Set up an alarm that warns us before a disk is full.
3. Introduce a checklist for the work after each update, including the logging level.

---

**Missing from your notes:**
- who does each open measure, and by when
- when the outage really began (the 53 minutes are my calculation from the first customer call)
- whether orders or revenue were lost beyond the 14 orders
- whether the affected customers were informed

**Before you send it:**
- Check that the three open measures are still open today, 22 December 2026. I recommend that you change the alarm address first, because until then the next alarm also goes to Peter.
- The report names Peter and Olga, as your notes do. For management, I recommend "a former employee" instead of Peter's name, because the fault lies in the missing handover.
