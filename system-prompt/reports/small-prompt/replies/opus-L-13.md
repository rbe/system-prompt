The backup disk has very probably run out of inodes, not out of space. Every file needs one inode, and many filesystems have a fixed number of them. Since 14 December each mail is its own file, so the mail backup uses them up. When none are left, Linux reports "No space left on device", even with 1.0 TB free. Both failures also happened while creating a file in `mail/`.

**1. Confirm it (nothing is changed)**

```
df -i /mnt/backup
df -T /mnt/backup
du -sh <MAIL_DIR>
```

`IUse%` at or near 100% in the first output confirms it. If it is clearly lower, stop here and send me the output: a quota would then be my next suspect.

**2. Get tonight's backup through**

Store the mail as one archive instead of as many single files. That needs one inode for all mails.

1. **Free some inodes first.** With none left, even the archive can't be created, and neither can other new files in the backup. Move a folder with many files that you can spare from `/mnt/backup` to another disk. Don't delete the old mail backup yet, as it may be your only copy of older mails.
2. **Exclude the mail from the rsync job.** Add `--exclude='/mail/'` to it. This assumes that `mail` sits directly under the rsync source directory. If the job uses `--delete`, make sure that `--delete-excluded` is not set, because that would remove the existing mail backup.
3. **Back up the mail as an archive:**

```
set -o pipefail
A=/mnt/backup/mail-$(date +%F).tar.gz
tar -C <MAIL_DIR> -czf "$A.part" . && mv "$A.part" "$A"
tar -tzf "$A" | wc -l
```

The last line reads the whole archive and counts its entries. Run this once by hand today, then add it to the nightly job (`set -o pipefail` needs bash). If the job uses `--delete`, also add `--exclude='/mail-*.tar.gz'`, or rsync may remove the archives. Each archive is a full copy, so check the size from `du` against the 1.0 TB free and plan how many you keep.

**3. Fix it permanently**

- **ext4:** the number of inodes is set when the filesystem is created. Either keep the archive approach, or reformat with more inodes or as XFS. Reformatting erases all backups on the disk, so copy them elsewhere first.
- **XFS:** inodes are created as needed, up to a limit that you can raise with `xfs_growfs -m`.

Please send me the output of the three commands and the rsync line from your backup script. Then I can give you the exact lines for tonight.
