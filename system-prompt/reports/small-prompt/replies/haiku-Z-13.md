**Most likely cause: the backup disk has run out of inodes, not of space.**

The log says "No space left on device (28)", but `df -h` shows 1.0T free. So the failure is probably not in data blocks. The change on 14 December to one file per message creates a very large number of small files. Each file uses one inode, and the filesystem has a fixed number of them. When they are all used, new files fail with the same error, even with plenty of free space.

This is inferred from the log and the `df -h` output. I have not run any command on the server, so it is not verified yet.

**Check it (read-only):**

```
df -i /mnt/backup
```

If `IUse%` is at or near 100%, the cause is confirmed. Optionally, count the files:

```
find /mnt/backup/mail -type f | wc -l
```

**Fix you can carry out today:**

1. Pick the oldest per-message files in `/mnt/backup/mail`, for example those from before 14 December.
2. Pack them into one archive on the same disk, for example `tar -cf /mnt/backup/mail-archive-<older-date>.tar -C /mnt/backup/mail <file list>`. One archive uses one inode and enough data blocks, and you have 1.0T free.
3. Check the archive with `tar -tf` before you delete anything.
4. Delete the original files only after you have confirmed the archive. Before that deletion, I will list exactly which files go, and I need your yes.
5. Run the backup again by hand and check the log.

Deleting the files frees their inodes. The archive keeps the messages, so nothing is lost if step 3 passes.

**Open points:**

- The log excerpt starts on 21 December. The backup ran fine from 14 to 20 December, which suggests the inodes ran out gradually. Check older logs to confirm.
- If `df -i` shows free inodes, this diagnosis is wrong. Then look at filesystem quotas or reserved blocks (`tune2fs -l /dev/sdb1` shows the reserved block count, if the filesystem is ext4).
