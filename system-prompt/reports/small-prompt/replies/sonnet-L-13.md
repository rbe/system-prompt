Most likely the backup disk has run out of **inodes**, not space. Each file uses one inode. `df -h` shows 1.0T free, yet creating a file fails with "No space left on device", and this began a week after the mail server switched to one file per message. I haven't seen the inode count, so confirm it first:

```
df -i /mnt/backup
findmnt -no FSTYPE /mnt/backup
```

**If `IUse%` is 100% (or `IFree` is 0)**, that is the cause. On ext4 you can't add inodes to the filesystem at its current size. For tonight:

1. **Best: back up to a different disk or share** that has enough free space and inodes. Change only the target in the backup job. Check it with `df -h` and `df -i`.
2. **Or pack the mail into one archive**, which needs only one inode for all messages:
   `tar -czf /mnt/backup/mail-2026-12-22.tar.gz -C /path/to mail`
   Replace `/path/to` with the parent of the mail directory. This needs at least one free inode, and a full archive every night uses much more space and time than rsync.
3. **Or free inodes** by removing old backups you no longer need. Don't delete anything until you have listed what is in it and are sure you can lose it. Old mail backups may be your only copy.

**If there are free inodes**, run:

```
dmesg | grep -iE 'index full|ext4|xfs|btrfs'
quota -s -u <backup user>
```

A "Directory index full" message means one directory holds too many files (ext4; the `large_dir` feature addresses this). A quota limit on files or space is the other thing to rule out.

**For a lasting fix**, move the backup to a filesystem made for many small files: XFS, or ext4 created with more inodes (`mkfs.ext4 -i 4096`). Formatting erases the disk, so only do that on an empty one.

Send me the output of the first two commands and your backup command, and I can give you the exact change.
