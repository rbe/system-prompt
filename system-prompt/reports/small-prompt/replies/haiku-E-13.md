**Most likely cause: the backup target has run out of inodes, not disk space.**

Your log says "No space left on device (28)". But `df -h` shows 1.0T free on `/mnt/backup`. The disk is not full by size. A filesystem also has a fixed number of inodes (file slots). Each file uses one. Since 14 December the mail server writes one file per message, so the number of files has grown fast, and the inodes are probably used up.

**Check this first** (read-only, nothing is changed):

```
df -i /mnt/backup
```

If the `IUse%` column shows 100 %, the cause is confirmed. If it is well below 100 %, tell me the output and we look at other causes, such as a quota or reserved blocks.

**Options before tonight:**

1. **Free inodes now.** Move old mail files out of `/mnt/backup/mail` to another disk, or archive them into a single file. Before you delete anything, list what will be lost and confirm it. Moving the files keeps them.
2. **Fix it properly.** A filesystem's inode count is set when it is created. You cannot add inodes to an existing ext4 filesystem. Changing it needs a new filesystem, which erases the disk. Only do that after a full copy exists somewhere else.
3. **Change the backup format.** Ask the mail server to store messages in a container format, or back up an archive of the mail folder, not every message as a file.

**Do not** restart the backup job in a loop or raise its retry count. It will fail the same way.

---

**Facts I do not have** (please check):

- The output of `df -i`. Without it, the inode cause is a strong guess, not confirmed.
- The file system type of `/dev/sdb1` (ext4, xfs or other). The fix in option 2 depends on it.
- How many files are in `/mnt/backup/mail`, and how much data is there.
- Whether the old mail data must stay on the backup disk, or can be moved elsewhere.
