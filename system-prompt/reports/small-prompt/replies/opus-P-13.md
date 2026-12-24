**Most likely, the backup disk has run out of inodes, not storage space.** Every file needs one inode, and many filesystems have a fixed number of them. Since 14 December, each email is its own file, so the mail backup uses far more inodes than before. When none are left, Linux reports "No space left on device", even with 1.0 TB free.

## Check it first

```
df -i /mnt/backup
df -T /mnt/backup
```

If `IUse%` is at or near 100%, the cause is confirmed. The second command shows the filesystem type, which you need for the permanent fix.

## Fix for tonight

Pack the mail into one archive, which needs only one inode. Replace `/path/to/mail` with your mail directory and `/other/disk` with a different disk that has enough space.

1. Create the archive and check that it is readable:

   ```
   tar -czf /other/disk/mail-2026-12-22.tar.gz -C /path/to/mail .
   tar -tzf /other/disk/mail-2026-12-22.tar.gz > /dev/null && echo OK
   ```

2. Look at what is in `/mnt/backup/mail`. Keep any mailbox files from before 14 December and anything that no longer exists on the mail server.
3. Delete only the single-message copies that are in the archive. This frees the inodes. **The deletion cannot be undone, so do it only after step 1 printed `OK`.**
4. Add `--exclude` for the mail directory to the rsync command in the backup script, and add the `tar` command as a separate step. Give each archive a new date in its name.
5. Start the backup by hand now instead of waiting for 02:00. Then check the log and run `df -i /mnt/backup` again.

If you have no other disk with enough space, don't delete anything yet. Send me the output of the two check commands and the backup script first.

## Permanent fix

- **Keep the archive:** this is the simplest option, but each run copies all the mail again, and restoring a single message takes longer.
- **Reformat the backup disk:** XFS creates inodes as needed. On ext4, you can only set a higher number when you format. Formatting erases all backups on the disk, so copy them elsewhere first.

## If `df -i` shows plenty of free inodes

Then check these two causes:

- **The disk was not mounted at 02:00.** The backup would then have written to the system disk. Check `df -h /` and `journalctl --since "2026-12-21 01:50" --until "2026-12-21 02:20"`.
- **One directory holds too many files.** ext4 can report the same error in that case. Check `dmesg | grep -i "directory index full"`.

Both logged runs stopped with an error, so assume that you have no complete backup since Monday. Avoid risky changes on the mail server until a run has succeeded.
