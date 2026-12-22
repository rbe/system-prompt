Do not switch off the nightly backups: a RAID 1 mirror protects you only against the failure of a disk, not against the loss of data.

You write that "the mirror already keeps a second copy of every block". That is correct, but the mirror copies every change at once, including the harmful ones. It keeps no earlier state that you could return to.

| Event | RAID 1 mirror | Nightly backup |
|---|---|---|
| One disk fails | The database keeps running | You can restore, with downtime |
| Someone deletes or overwrites invoices by mistake | Both copies lose the data | You can restore the state of the last good backup |
| A software fault or a failed update writes damaged data | Both copies hold the damage | You can restore, if a backup from before the damage exists |
| Ransomware encrypts the server | Both copies are encrypted | You can restore, if the backup is stored out of the attacker's reach |
| Fire, theft, or a controller fault hits the server | Both copies can be lost | You can restore, if the backup is stored on another site |

This is your only production database, so without backups any of the last four events could destroy the customer invoices permanently. Many countries also require companies to keep invoices for several years. I do not know which rules apply to you, so ask your tax adviser before you reduce how long you keep backups.

I recommend that you keep both the mirror and the nightly backups, and cut the cost of the backups instead. I would take these steps in this order:

1. Find out what causes the cost: storage, licences, or working time. Your message does not say.
2. Compress the backups, and move older ones to a cheaper storage class.
3. Keep fewer old backups, for example 7 daily, 4 weekly, and 12 monthly ones. These numbers are my suggestion, not a standard.
4. If the database is large, store only the changes each night and make a full backup once a week.

Your current plan also has a gap: a nightly backup can lose up to about 24 hours of new invoices. PostgreSQL can close most of this gap by continuously archiving its change log (the write-ahead log). Whichever option you choose, keep one copy off the server and test a restore regularly, because an untested backup may not work.

Basis: training knowledge about RAID 1 and PostgreSQL, plus your message; I did not see your setup. Confidence: medium.
