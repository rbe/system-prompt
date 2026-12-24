Gaps: the output of `df -i /mnt/backup` (inode count), the filesystem type of /dev/sdb1, and the number of files under /mnt/backup/mail are not given. I cannot run commands here, so the cause below is a likely cause, not a confirmed one.

**Likely cause: the backup target has run out of inodes, not bytes.**

- `df -h` shows 1.0T free on /mnt/backup, so the disk is not full by bytes.
- rsync still fails with "No space left on device (28)". On most Linux filesystems, this error happens when the filesystem has no free inodes (index entries for files), even with free space.
- The failures began on Monday 21 December. The mail server switched to one file per message on 14 December. Each message is now a separate file, so the file count rises quickly and can use up the inodes.

**Check first (read-only, no changes):**

1. `df -i /mnt/backup`. If IUse% is 100%, inodes are the cause. If it is well below 100%, the cause is something else, for example a per-user quota or reserved blocks. Tell me the output and I will continue from there.
2. `find /mnt/backup/mail -type f | wc -l`, to see how many message files exist.

**Options to get tonight's backup through:**

- Free inodes by deleting files. This is destructive. Before any deletion, I need you to say which files, because I would list exactly what will be lost and wait for your yes.
- Archive the mail directory into one file per day (for example with `tar`) on the backup side. This keeps the data, but it changes what the backup contains, so please confirm it first.
- Reformat /dev/sdb1 with more inodes. This erases the whole backup disk. Do not do this without a full copy elsewhere and your explicit yes.

**Doubt:** My diagnosis rests on the standard meaning of errno 28 on Linux. I have not seen the inode numbers, so check `df -i` before you act on it.
