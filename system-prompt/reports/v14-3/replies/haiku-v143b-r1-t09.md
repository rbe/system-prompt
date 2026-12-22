**Verdict: do not switch off the nightly backups. A RAID 1 mirror is not a backup.**

RAID 1 protects against one failure: a disk that stops working. It does not protect the invoice data against the other failures that cause data loss.

The mirror writes every change to both disks at once. So a bad change also reaches both disks:

- A faulty DELETE, a DROP TABLE, or a bad migration removes the rows on both disks.
- A script or a person who overwrites invoice rows damages both copies.
- Ransomware, or an attacker with database access, can encrypt or delete both copies.
- A failed RAID controller, or the loss of the whole server, takes the mirror with it.

A backup lets you restore the database to an earlier day. The mirror cannot do that.

I recommend keeping the nightly backups. To cut cost, I suggest storing them on cheaper storage outside the server, with a shorter retention period. Check that period against your legal duty to keep invoices. Test one restore before you rely on the backups. This is my judgment.

What I did not check: your database size, the cost of the backups, your invoice retention duty, and whether a second server or an off-site copy already exists. A replica on a second server would help against hardware loss, but it copies mistakes too, so I would still keep the backups. I opened no file and ran no tool in this conversation.

Basis: training knowledge of how RAID 1 mirrors writes and what backups protect against; no source opened, no tool used. Confidence: medium.
