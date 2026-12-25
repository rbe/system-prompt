# Incident report: online shop outage on Monday, 14 December 2026

## Summary

The online shop was down on 14 December for at least 53 minutes, from the first customer calls at 9:12 until 10:05. The disk of the database server was full because detailed logging had stayed switched on after an update on 9 December. 14 orders were paid but did not reach our system. They were entered by hand the same day. The cause is fixed, but three measures to prevent a repeat are still open. Until they are done, a similar fault could again go unnoticed.

## Impact

- **Customers:** The shop showed an error page (error 502) instead of its content.
- **Orders:** 14 orders were paid through the payment provider but were missing from our system. Olga had entered them by hand by 13:00.
- **Not known:** how long the shop was down before the first call, and how many customers gave up on an order.

## Timeline

| Time | Event |
|---|---|
| Wed 9 Dec | Update; detailed logging ("debug") stays on afterwards |
| Mon 14 Dec, 9:12 | First customer calls |
| 9:20 | Check begins; the shop shows error 502 |
| 9:35 | Cause found: the disk of the database server is full, with 180 GB of log files |
| 9:50 | Old log files deleted, restart |
| 10:05 | Shop is back |
| 13:00 | All 14 missing orders entered by hand |
| Same day | Logging switched back to normal |

## Cause

Detailed logging was on from the update on 9 December, and nobody switched it back. In five days, the log files filled the disk.

We learned of the outage from customers because no alarm reached us. The monitoring e-mails go to the address of an employee who left in October. There is also no alarm that warns us when a disk is filling up.

## Open measures

| Measure | What it prevents | Responsible | Due |
|---|---|---|---|
| Send monitoring alarms to a current address | Alarms that nobody reads | [name] | [date] |
| Set up an alarm for the disk limit | A disk filling up unnoticed | [name] | [date] |
| Introduce a checklist after updates, including the logging setting | Temporary settings staying on | [name] | [date] |

---

**Before you send it:**

- **Fill in** a name and a date for each open measure.
- **Change the alarm address first**, ideally before the holidays. As long as it is open, nobody receives an alarm. It is probably quick to do, and you could then report it as done.
- **Check one assumption:** your notes do not say that a disk alarm was missing, only that it is still open. I took that to mean there was none.
- I left out Peter's name, because the report is about the address and not the person.
