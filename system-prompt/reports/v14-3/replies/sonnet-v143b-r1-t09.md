**Do not switch off the nightly backups: in my judgment the plan is unsafe, because a RAID 1 mirror is not a backup.** RAID (redundant array of independent disks) level 1 copies every write to a second disk, including the harmful writes.

**What the mirror covers and what it does not**

The mirror keeps the database available if one disk fails. It does not let you go back to an earlier state. Without backups, you can permanently lose invoices in these cases:

- A person or a program deletes or overwrites rows, or drops a table. The mirror applies the same change to both disks.
- A software fault writes corrupted data. Both disks receive it.
- Ransomware or an attacker encrypts or deletes the data.
- Fire, theft, a power surge, or a failed disk controller damages the server or both disks.

**What I recommend instead**

1. Keep the nightly backups, and store them away from the database server.
2. Cut the backup cost elsewhere. Compress the backups, move older ones to cheaper storage, or keep fewer of them.
3. Before you shorten how long you keep backups or invoice data, ask your accountant which legal retention periods apply.
4. Restore a backup on a separate machine at regular intervals. This shows that the backup works.

A nightly backup can still lose up to one day of invoices. If that is too much, also archive PostgreSQL's write-ahead log (WAL), its record of every change. With a suitable base backup, you can then restore to a chosen point in time. This adds some storage and setup work.

Basis: training knowledge of how RAID 1 and PostgreSQL backups work; I have not seen your server or costs. Confidence: medium.
