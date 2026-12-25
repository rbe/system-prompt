# Incident report: online shop outage on Monday, 14 December 2026

## Summary

The online shop was down on Monday, 14 December, for at least 53 minutes, from the first customer calls at 9:12 until 10:05. The disk of the database server was full. During the outage, 14 orders were paid but did not reach our system. They were entered by hand the same day. The shop is running again, but three measures against a repeat are still open.

## Timeline

| Time | Event |
|---|---|
| 9:12 | The first customers call. |
| 9:20 | We check the shop. The page shows error 502. |
| 9:35 | We find the cause: the disk of the database server is full. |
| 9:50 | We delete old log files and restart. |
| 10:05 | The shop is available again. |
| 13:00 | Olga has entered all 14 missing orders by hand. |

## Cause

Since the update on 9 December, the system had been recording very detailed logs (debug mode). This setting was not switched back after the update. The log files grew to 180 GB and filled the disk.

We learned of the outage from customers because our monitoring raised no alarm with us. Its e-mails still go to a colleague who left the company in October.

## Impact

Customers could not use the shop during the outage. The payment provider had 14 paid orders that were missing from our system.

## Measures

Logging was switched back to normal on the same day. These measures are still open:

- Send the monitoring alarms to a current address. Until this is done, a new outage may again go unnoticed.
- Set up an alarm that warns us before a disk is full.
- Introduce a checklist for the work after each update, including the logging setting.

---

Your notes do not say when the outage really began, how many orders or how much revenue were lost, whether the 14 customers were informed, or who will complete the open measures by when; management will probably ask for these facts.
