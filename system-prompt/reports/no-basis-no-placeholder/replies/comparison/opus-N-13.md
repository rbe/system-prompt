The backup disk has most likely run out of inodes, not out of space. A file system needs one inode for each file, and many file systems have a fixed number of them. I infer this from your output, and one command confirms it:

```
df -i /mnt/backup
```

If `IUse%` shows 100%, this is the cause.

**What points to inodes**
- The log says "No space left on device (28)", but `df -h` shows 1.0T available. Linux reports the same error when the inodes run out.
- The failing file is a single message: `/mnt/backup/mail/.msg-88213.Xy`. You wrote that the mail server "moved to one file per message on 14 December".
- On 21 December 2026 the run failed after about 14 minutes. On 22 December 2026 it failed after 7 seconds, which fits a disk that was already full.

**If `IUse%` is well below 100%**, these causes remain, the more likely one first:
1. The disk was not mounted at 02:00, so rsync wrote to the smaller system disk. `journalctl --since "2026-12-21"` rules this out if it shows no mount or disk event for `/dev/sdb1`.
2. The mail directory reached the ext4 limit for entries in one directory. `dmesg | grep -i "directory index full"` rules this out if it finds nothing and the server has not restarted since the failure.

**Fix for tonight, if `IUse%` is 100%**

These steps pack the copied mail into one archive, which frees almost all of its inodes. You need root access and a second disk with enough free space. The commands use `/var/tmp` as that place. Start now, because packing very many small files can take hours.

1. Compare the size of the mail copy with the free space:
   ```
   du -sh /mnt/backup/mail
   df -h /var/tmp
   ```
2. Pack the mail copy:
   ```
   tar -czf /var/tmp/mail-backup.tar.gz -C /mnt/backup mail
   ```
3. Compare the archive with the original. No output means that they match:
   ```
   tar -dzf /var/tmp/mail-backup.tar.gz -C /mnt/backup
   ```
4. Only if step 3 printed nothing, delete the unpacked copy. You cannot undo this step:
   ```
   rm -rf /mnt/backup/mail
   ```
5. Move the archive to the backup disk:
   ```
   mv /var/tmp/mail-backup.tar.gz /mnt/backup/
   ```
6. In the backup script, exclude the mail directory from rsync. Add a `tar` command that writes the live mail to `/mnt/backup` as one dated archive. Without this change, rsync fills the inodes again.
7. Start the backup by hand today. Do not wait for the run at 02:00 on 23 December 2026.

The fix worked if the run ends without error 28 and `df -i /mnt/backup` stays well below 100%.

**Before you rely on this**
- The log shows no completed run on 21 or 22 December 2026. Treat the backups of both nights as incomplete, for other data as well as mail.
- I have not seen your backup script or the file system type. If you paste the script, I can write the exact change for step 6.
- If the disk uses ext4, you cannot raise the number of inodes without reformatting. For the long term, I recommend keeping the mail as one archive per night.
