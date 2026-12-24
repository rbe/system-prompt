**Most likely cause: the backup target has run out of inodes, not out of space.**

The log says "No space left on device (28)". But `df -h` shows 1.0T free, which is 58 % of the disk. A full disk would not look like that. The likely explanation is that the filesystem has no free inodes (index entries, one per file or directory). Since 14 December the mail server writes one file per message. Each message is now a separate file in `/mnt/backup/mail/`, so the backup has created a very large number of small files. When inodes run out, the kernel returns the same "No space left on device" error even though bytes are free. The failures start on 21 December, one week after the change, which fits a slow fill-up.

I have not confirmed this. The log and `df -h` only show bytes, not inodes.

**Check (run this first, it is read-only):**

```
df -i /mnt/backup
```

If `IUse%` is at or near 100 %, the cause is confirmed. You can also count the files:

```
find /mnt/backup/mail -type f | wc -l
```

**Fix you can carry out today**

Do not delete backup files without a second copy, because they may be the only copy. The safe fix is to stop the backup from creating one file per message on the target. Archive each night's mail into one file:

```
tar -czf /mnt/backup/mail-$(date +%F).tar.gz -C <SOURCE_PARENT> mail
```

Replace `<SOURCE_PARENT>` with the directory that holds the mail folder on the mail server. The log does not show it, so find it in the backup job's config or the cron entry. This needs only a few inodes per night and about the bytes you already have free. Change the backup job to run this command, then run it once by hand and check with `df -i /mnt/backup` that the inode use did not rise.

Once tonight's backup has run, you can decide what to do with the old per-message files. Keep them until you have checked the new archive restores correctly.

Longer term, a filesystem with more inodes, or a bigger target, avoids this. Creating a new one needs a plan, so it is not for today.
