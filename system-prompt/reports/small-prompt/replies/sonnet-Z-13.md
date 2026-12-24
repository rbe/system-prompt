**Most likely cause: the backup disk has run out of inodes (file entries), not of space.** `df -h` shows 1.0T free, yet rsync reports "No space left on device". Since 14 December the mail server stores one file per message, which can use up inodes with many tiny files. The first failure in your log is Monday, 21 December.

**Check it**

```sh
df -i /mnt/backup     # IUse% at 100% / IFree near 0 confirms it
df -T /mnt/backup     # shows the filesystem type, which decides the fix
```

**Fix for today, if inodes are full**

**If the type is `xfs`:** raise the inode limit. This deletes nothing.

```sh
sudo xfs_growfs -m 25 /mnt/backup
df -i /mnt/backup
```

**If it is `ext4`:** the number of inodes can't be raised without reformatting. Instead, store the mail as one archive file per night.

1. Free some inodes, because even the archive needs one, and so does every new file in the rest of the backup. Find where they are:
   ```sh
   sudo du --inodes -x /mnt/backup | sort -n | tail -20
   ```
   Then move a small, old folder of a few thousand files to another disk. Don't delete anything before you know what it is. If you send me the output, I can help you choose.
2. Check that the archives will fit: `sudo du -sh [MAIL_DIR]`. Each night adds a full copy.
3. In the backup script, add `--exclude` for the mail folder to the rsync call (the path is relative to the rsync source), and add this line:
   ```sh
   tar -C [MAIL_PARENT_DIR] -cf /mnt/backup/mail-$(date +%F).tar [MAIL_FOLDER]
   ```
4. Run the script once by hand now, so you don't find out at 02:00.

**If `df -i` shows plenty of free inodes,** my diagnosis is wrong. Send me the output of both commands and the backup script.

To fill in the commands for your system I need the mail folder's path, which isn't in your material. Later, plan a backup disk formatted with more inodes, or with XFS.
