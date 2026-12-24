**Likely cause: the backup disk has run out of inodes, not disk space.**

The log says "No space left on device" (errno 28). But `df -h` shows 1.0T free and only 42% used. So the byte space is not the limit. The most likely limit is the **number of inodes** (the file-entry table). Each file, however small, uses one inode. Since 14 December the mail server writes one file per message, so the backup now creates very many small files. That fills the inode table even when plenty of bytes are free. The timing fits: the failures start after the change.

I have no access to your machine, so I have not confirmed this. The check takes one command:

```
df -i /mnt/backup
```

- If **IUse%** is at or near **100%**, the inodes are used up. This is the cause.
- If IUse% is low, check the other causes below.

**Other causes to rule out**
- A quota on `/mnt/backup` or on the `mail` directory. Check with `quota` or your storage setup.
- The filesystem is mounted read-only or has errors. Check `dmesg` or `mount` for the mount options.
- Reserved blocks: unlikely with 1.0T free, but you can check with `tune2fs -l /dev/sdb1` if the filesystem is ext4.

**How to fix it before tonight**
1. Run `df -i /mnt/backup` to confirm the cause.
2. Free inodes. Do not delete backup data without a copy. Options:
   - Remove old backup snapshots that you no longer need, if your retention policy allows it.
   - Pack the old per-message mail files into archives, for example `tar` files per day, and remove the originals only after you have checked the archive.
3. Run the backup manually to confirm it works: `rsync` or your backup script, then check the log.

**Longer-term fix**
The one-file-per-message layout will keep using inodes. Options:
- Make the backup target a filesystem with more inodes. On ext4 you can set this when you create the filesystem with `mkfs.ext4 -i <bytes-per-inode>`. This means a new filesystem, so copy the data first.
- Archive mail into larger units before backing up, or back up the mail server's own storage in its native format, if it has one.

**What I could not check**
- The actual inode counts and mount options on your machine.
- Your retention policy, so I do not know which backups you may delete.
- Whether the mail server's new layout is the only change since Monday.

**Next step:** run `df -i /mnt/backup` and send me the output. That tells us whether this is the cause.
