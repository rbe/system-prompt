**Most likely cause: the backup disk has run out of inodes, not space.** Every file needs one inode, and many file systems (ext4, for example) have a fixed number of them. Since 14 December each mail message is its own file, so the mail backup uses them up. This fits your material: `df -h` shows 1.0 TB free, yet rsync cannot create a new file in `mail/` and reports "No space left on device".

**Check it now**

```
df -i /mnt/backup
df -T /mnt/backup
```

`IUse%` at or near 100% confirms the cause. The second command shows the file system type. If `IUse%` is clearly lower, stop here and send me both outputs, because the fix below would not help.

**Fix for today: store the mail as one tar file instead of single files**

1. Pack the mail that is already in the backup, then compare the archive with the original:

   ```
   tar -cf /mnt/backup/mail-old.tar -C /mnt/backup mail
   tar -df /mnt/backup/mail-old.tar -C /mnt/backup && echo OK
   ```

   If the first command also fails with "No space left on device", not even one inode is free. Move one file from `/mnt/backup` to another disk and run it again.

2. Change the backup script. Exclude mail from rsync, and pack it **after** the rsync line:

   ```
   rsync <your options> --exclude='/mail/' --exclude='/mail-*.tar' <source> /mnt/backup/
   tar -cf /mnt/backup/mail-$(date +%F).tar -C <parent folder of mail> mail
   ```

   I have not seen your script, so fill in the parts in `<...>`. The excludes assume that `mail` lies directly under the rsync source. The second one also stops an rsync `--delete` from removing the archives.

3. Free the inodes. **This permanently deletes the single-file mail backup in `/mnt/backup/mail`.** Its only copy on this disk is then `mail-old.tar`, so run it only if step 1 printed `OK`:

   ```
   rm -rf /mnt/backup/mail
   df -i /mnt/backup
   ```

   `IUse%` should drop sharply.

4. Run the backup script once by hand today, and check that it ends without an error. The last two runs stopped or failed in `mail/`, so other folders may also be missing from Monday and Tuesday.

**After today**

- Each night now writes a full mail archive. Watch the free space and decide how many archives to keep.
- For a permanent fix, move the backup to a file system that creates inodes as needed, such as XFS, or to ext4 created with more inodes. Reformatting erases the whole disk, so copy the existing backups elsewhere first.
