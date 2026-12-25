The backup disk has most likely run out of inodes, not out of space. An inode is the record that a filesystem needs for each file. One command confirms it:

```
df -i /mnt/backup
```

If `IUse%` shows 100% or `IFree` shows about 0, this is the cause.

**Why I conclude this**

- The log says "No space left on device (28)", but `df -h` shows "1.0T" available and "42%" used.
- Linux reports the same error 28 when no inodes are free (from training knowledge, unverified).
- You write that the mail server "moved to one file per message on 14 December". Each message now needs its own inode, and both errors occur under `/mnt/backup/mail/`.
- The run on 22 December 2026 failed after 7 seconds, so the disk was already at its limit when it started.

**Fix before the next run (23 December 2026, 02:00 server time)**

These steps free the inodes and then store the mail as one archive file per night. You need root access and space on a different disk. Replace `/other/disk` with a path there, and `/path/to/mail` with the live mail directory.

1. Pack the existing mail backup onto the other disk:
   ```
   tar -czf /other/disk/mail-old.tar.gz -C /mnt/backup mail
   ```
2. Compare the archive with the original. No output means that they match:
   ```
   tar -dzf /other/disk/mail-old.tar.gz -C /mnt/backup
   ```
3. Only if step 2 shows no difference, delete the original. **You cannot undo this step**, and the archive is then your only copy of that mail backup:
   ```
   rm -rf /mnt/backup/mail
   ```
4. In the backup script, exclude the mail directory and the new `mail-archive` directory from `rsync`. If the script uses `--delete-excluded`, remove that option, because it would delete the archives.
5. Add these lines to the script:
   ```
   mkdir -p /mnt/backup/mail-archive
   tar -czf /mnt/backup/mail-archive/mail-$(date +%F).tar.gz -C /path/to/mail .
   ```
6. Start the backup by hand this afternoon. The fix worked if the log shows no error 28, the new archive exists, and `df -i /mnt/backup` shows free inodes.

Each night adds a full mail archive, so decide how many to keep.

**Permanent fix**

I recommend a filesystem that creates inodes as needed, such as XFS, if you want to keep one file per message in the backup. On ext4, the inode count is fixed when you format the disk (from training knowledge, unverified). Reformatting erases every backup on the disk, so copy them elsewhere first.

**If `df -i` shows plenty of free inodes**

Do not delete anything. Check these causes, most likely first:

1. **The disk was not mounted at 02:00.** `rsync` then wrote to the smaller system disk. Rule this out if `journalctl` or `uptime` shows that the disk stayed mounted since before 21 December 2026.
2. **The mail directory reached its limit for entries in one directory.** Rule this out if `dmesg | grep -i "index full"` shows nothing for either night.
3. **A quota limits the backup.** Rule this out if `mount | grep /mnt/backup` shows no quota option.

**What is still open**

- Your message does not show the filesystem type or the backup script. `df -T /mnt/backup` shows the type.
- Treat the backups of 21 and 22 December 2026 as incomplete. The log does not show when the last complete backup ran.
