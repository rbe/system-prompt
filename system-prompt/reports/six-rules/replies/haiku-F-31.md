# Incident report: shop outage on Monday, 14 December 2026

On Monday, 14 December 2026, the shop was down until 10:05, about 53 minutes after the first customer call at 9:12. A full disk on the database server caused the outage. Fourteen paid orders were missing from our system, and staff entered them by hand until 13:00. Monitoring sent no alarm.

## Timeline

At 9:12 the first customer called to report the outage.

At 9:20 I checked the shop. It showed error 502.

At 9:35 we found the database server's disk full. The log files used 180 GB.

At 9:50 we deleted the old log files and restarted the server.

At 10:05 the shop was back.

## Impact

Fourteen orders were paid at the payment provider but were not in our system. Olga entered them by hand until 13:00.

## Causes

Logging stayed on the debug level after the update on 9 December 2026. Nobody switched it back, so the logs filled the disk.

Monitoring sent no alarm. Its e-mail goes to Peter, who left in October 2026.

## Done

We switched logging back to normal on 14 December 2026.

## Open

1. The monitoring alarm address still needs to change from Peter's address.
2. A disk limit alarm is not yet set up.
3. A checklist for checks after updates is not yet written.

Your notes give no owner or date for the three open items. The notes also give times without a time zone; I used them as given.
