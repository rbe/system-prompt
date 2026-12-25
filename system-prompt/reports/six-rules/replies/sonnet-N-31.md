# Incident report: online shop outage, Monday, 14 December 2026

## Summary

The shop was down on the morning of 14 December and was back at 10:05. The first customer call came in at 9:12, so the outage lasted at least 53 minutes. The disk of the database server was full of log files. 14 orders were paid but not recorded in our system, and they were entered by hand.

## Timeline

| Time | Event |
|---|---|
| 9:12 | First customer calls |
| 9:20 | Check of the shop: the page shows error 502 |
| 9:35 | Cause found: database server disk full |
| 9:50 | Old log files deleted, restart |
| 10:05 | Shop back online |
| By 13:00 | Olga finished entering the 14 orders by hand |

## Cause

Logging was set to debug level with the update on 9 December and was not switched back. The log files grew to 180 GB and filled the disk.

## Why we learned of it from customers

Monitoring sent no alarm that reached us. Its alarm e-mail goes to Peter, who left in October.

## Impact

- The shop was unavailable to customers until 10:05.
- The payment provider showed 14 orders that were paid but missing from our system.

## Measures

Done on 14 December:

- Old log files deleted and restart carried out.
- Logging switched back to the normal level.

Still open:

- Change the address for monitoring alarms.
- Set up an alarm for the disk limit.
- Introduce a checklist to be worked through after updates.

---

Management will probably want to know who is responsible for each open item and by when, and also when the outage actually began, none of which is in your notes.
