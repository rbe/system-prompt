**Most likely cause: the backup disk has run out of inodes, not out of space.** Every file needs one inode, and many filesystems have a fixed number of them. When none are left, creating a file fails with "No space left on device", even with 1.0 TB free.

This is an inference from your log, but the evidence fits:

- The error comes from `mkstemp`, so it occurs when rsync creates a new file.
- It hits `/mnt/backup/mail`, and the mail server has written one file per message since 14 December.
- Monday's run lasted 14 minutes before the error. Tuesday's failed after 7 seconds, as you would expect if the disk was already full of files.

## Check it

```
df -i /mnt/backup
```

`IUse%` at 100% (`IFree` at or near 0) confirms the cause. If so, use the fix below. If not, go to the last section.

## Fix for today

Store the mail as one archive, which needs one inode instead of one per message. Replace `/path/to/mail` with the live mail directory. Run this as root.

1. **Check the size.** It must fit in the 1.0 TB that is free.
   ```
   du -sh /path/to/mail
   ```
2. **Create the archive.**
   ```
   tar -czf /mnt/backup/mail-2026-12-22.tar.gz -C /path/to/mail .
   ```
   If this also fails with "No space left on device", there is not even one free inode. Write the archive to another disk first and copy it over after step 4.
3. **Check that the archive is readable.** Continue only if this prints `OK`.
   ```
   tar -tzf /mnt/backup/mail-2026-12-22.tar.gz > /dev/null && echo OK
   ```
4. **Free the inodes.** Look at the directory first:
   ```
   ls /mnt/backup/mail | head -50
   ```
   Then delete the single-message copies there (`.msg-…` or `msg-…`) that are in the archive. **The deletion is permanent.** Keep anything that no longer exists on the mail server, such as mailboxes in the old format from before 14 December.
5. **Change the backup script.** Exclude the mail directory from rsync, for example with `--exclude='mail/'`, and add the `tar` command with the date as `$(date +%F)`. That pattern excludes every directory called `mail`, so make it more specific if you have others. Also have the script delete old archives, because each one is a full copy.
6. **Test before tonight.** Run `df -i /mnt/backup` again, then start the backup by hand and check that it finishes without an error.

**Permanent fix, not for today:** ext4 sets its number of inodes when it is formatted, and you cannot raise it on the same partition later. To go back to single files, reformat the disk with more inodes or with XFS, which allocates them as needed. Reformatting erases all backups on the disk, so copy them elsewhere first.

## If `df -i` shows plenty of free inodes

The next suspect is a single directory with too many files, which gives the same error on ext4. Check it with:

```
dmesg -T | grep -i "directory index full"
```

A match confirms it, and the archive fix above works for that too. If there is no match, send me the output of `df -i /mnt/backup`, `mount | grep backup` and the rsync line from your script.
