**Most likely cause: the backup disk has run out of inodes.** An inode is the entry a filesystem needs for each file. Your disk has 1.0T free but still reports "No space left on device", and the mail server switched to one file per message on 14 December, which creates very many small files. This is an inference until you check it:

```sh
df -i /mnt/backup
```

`IUse%` at or near 100% confirms it. If it isn't, run these, because a single huge mail directory on ext4 can give the same error:

```sh
findmnt -no FSTYPE /mnt/backup
sudo dmesg | grep -iE 'ext4|index full|xfs|btrfs'
```

**Fix for tonight: store the mail as one archive file**, which needs only one inode. Replace `/path/to/mail` with your mail directory:

```sh
du -sh /path/to/mail     # check that it fits, once per night you keep
sudo tar -C /path/to -cf /mnt/backup/mail-$(date +%F).tar mail
```

Then, in the backup script:

1. Exclude the mail directory from rsync (`--exclude=...`; the pattern depends on which source path your script uses).
2. Add the `tar` line above.

Run the `tar` command once by hand this afternoon, so you know it works and how long it takes.

**If it can't create the archive because there are no free inodes**, you need to remove at least one file from `/mnt/backup` first. Choose one you know exists elsewhere, such as the copy of a message that is still on the mail server. Don't bulk-delete the old mail backup: it may hold the only copy of messages since deleted on the server.

**Afterwards**
- Each archive is a full copy, so delete or rotate old ones before the disk fills.
- For a lasting solution on ext4, the number of inodes is set when the filesystem is created. You would need a new filesystem with more of them (on another disk, since reformatting this one erases the backups), XFS, or a backup tool that packs small files together, such as restic or Borg.

If `df -i` shows plenty of free inodes, send me its output and that of the two other checks before changing anything.
