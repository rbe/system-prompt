**Incident report: shop outage on Monday, 14 December 2026**

**Summary**
The shop was down on Monday, 14 December, and was back at 10:05. The first customer called at 9:12. The cause was a full disk on the database server, filled by log files. 14 orders were paid but did not reach our system; they were entered by hand.

**Timeline (14 December)**

| Time | Event |
|---|---|
| 9:12 | First customer calls. |
| 9:20 | I check the shop; the page shows error 502. |
| 9:35 | The database server disk is found to be full (log files, 180 GB). |
| 9:50 | Old logs deleted, restart. |
| 10:05 | Shop back online. |
| until 13:00 | Olga enters the 14 missing orders by hand. |

**Cause**
Logging had been set to debug since the update on 9 December, and nobody switched it back. The log files filled the disk.

**Why we did not notice earlier**
Monitoring sent no alarm. Its e-mail goes to Peter, who left the company in October.

**Impact**
- The shop was unavailable until 10:05.
- According to the payment provider, 14 orders were paid but were not in our system. Olga had entered them by 13:00.

**Done**
- Old logs deleted and server restarted.
- Logging switched back to normal on the same day.

**Still open**
- Change the alarm e-mail address.
- Set up an alarm for the disk limit.
- Introduce a checklist to follow after updates.

Management may also want to know the following, which your notes do not give: when the outage actually began, who owns each open item and by when, and whether the 14 customers were affected further (for example by late delivery) or have been informed.
