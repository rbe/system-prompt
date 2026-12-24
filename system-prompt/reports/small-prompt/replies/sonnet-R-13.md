**Most likely `/mnt/backup` has run out of inodes (file entries), not space.** The disk is only 42% full, and since 14 December the mail server creates one file per message. Confirm it:

```
df -i /mnt/backup
findmnt -no FSTYPE /mnt/backup
```

If `IUse%` is at or near 100%, that is the cause.

**Fix for tonight: store the mail as one archive**

A single archive needs only one inode, and you have 1.0 TB free. Replace `/path/to/mail` with your mail directory:

```
tar -czf /mnt/backup/mail-$(date +%F).tar.gz -C /path/to/mail .
```

In the backup script, put this in place of the mail copy and exclude the mail directory from `rsync`. Each night then stores a full copy, so watch the free space.

If `IFree` is exactly 0, even this file cannot be created. Then either write the archive to another disk, or free a few inodes by removing files you no longer need. List them first, because they may be your only copy of that data.

**Lasting fix**

On ext4 the number of inodes is set when the filesystem is created and cannot be raised in place. You need a new target with more inodes, or a filesystem that allocates them as needed, such as XFS or Btrfs. Do not reformat `/dev/sdb1` while it holds your only backups.

**If `df -i` shows plenty free**

Send me its output, the output of `sudo dmesg | grep -iE 'ext4|xfs|index full|sdb1' | tail -20`, and the backup script. A very large single directory or a quota can cause the same error.
