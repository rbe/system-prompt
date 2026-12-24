The backup disk has most likely run out of inodes, not space. Every file needs one inode, and many filesystems such as ext4 have a fixed number of them. When they are used up, you get "No space left on device" even with 1.0 TB free. Your mail server's move to one file per message on 14 December fits this: the backup now has to store a huge number of small files, and it fails in the `mail` folder.

I can't confirm this from the log alone, so check it first:

```
df -i /mnt/backup
df -T /mnt/backup
```

**If `IUse%` is at or near 100%, the cause is confirmed.** The second command shows the filesystem type.

## Fix for tonight

Back up the mail as one archive instead of millions of files:

1. Add `--exclude=/mail/` to the rsync command. The path is relative to the rsync source, so adjust it if your job copies the mail folder separately. Make sure the command does not contain `--delete-excluded`, because that would delete the existing mail backup.
2. Archive the mail in a separate step. Replace the source path with yours:
   ```
   tar -czf /mnt/backup/mail-$(date +%F).tar.gz -C /path/to mail
   ```
3. Run the job by hand now and don't wait for 02:00. Then check that it finishes without errors and that `tar -tzf` can list the archive.

The archive and any new files from rsync still need some free inodes. If `df -i` shows none free, write the mail archive to another disk tonight. The rest of the backup then also needs inodes freed or another target. Old backup copies are the usual candidates to remove, but don't delete any until you have a newer backup that works.

## Permanent fix

On ext4 you can't raise the inode count of an existing filesystem without enlarging it. You can either keep the archive approach or recreate the filesystem with more inodes, or as XFS, which allocates them as needed. Recreating it erases every backup on the disk, so copy them elsewhere first.

## If inodes are not the problem

- **Disk not mounted at 02:00:** the job would then write to the system disk. Check `df -h /` and `df -i /`, and look for mount errors in the system log.
- **One folder has too many files:** on ext4, look for `Directory index full` in `dmesg`.
- **A quota** for the backup user: check with `quota -u <user>`.

Send me the output of the two `df` commands and your rsync command, and I can give you the exact lines to change.
