# Incident report: online shop outage on Monday, 14 December 2026

## Summary

On Monday, 14 December 2026, our online shop was down for at least 53 minutes, from the first customer calls at 9:12 until 10:05. The disk of the database server was full because detailed logging had stayed switched on after an update on 9 December. Fourteen orders were paid but did not reach our system. They were entered by hand by 13:00 the same day. The shop is running again and the cause has been corrected, but three measures to prevent a repeat are still open.

## Effect on customers and orders

- Customers could not use the shop and saw an error page (error 502).
- The payment provider had 14 paid orders that were missing from our system. Olga entered them by hand.

## Timeline

| Time | Event |
|---|---|
| Wed 9 Dec | Update; detailed logging is on from this point and is not switched back |
| Mon 14 Dec, 9:12 | First customers call |
| 9:20 | Investigation starts; the shop shows error 502 |
| 9:35 | Cause found: the disk of the database server is full |
| 9:50 | Old log files deleted, server restarted |
| 10:05 | Shop is available again |
| 13:00 | All 14 missing orders are entered |
| Same day | Logging is set back to normal |

## Cause

Since the update on 9 December, the system had been logging at a very detailed level that is meant for troubleshooting ("debug"). Nobody switched it back afterwards. The log files grew to 180 GB and filled the disk of the database server, and the shop stopped working.

## Why we did not notice it ourselves

Our monitoring did not alert us, so we learned of the outage from customers. Its alarm e-mails still go to the address of Peter, who left the company in October.

## Open measures

1. Send the monitoring alarms to an address that is read by current staff.
2. Set up an alarm that warns us before a disk is full.
3. Introduce a checklist for the work after updates, including switching logging back to normal.

---

Management will probably also want to know when the outage actually began, what revenue was lost, and who will complete each open measure by when, and your notes do not say.
