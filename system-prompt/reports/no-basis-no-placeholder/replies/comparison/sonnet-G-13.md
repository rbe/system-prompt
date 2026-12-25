Most likely, `/mnt/backup` has run out of inodes (file entries), not out of bytes, but you need to confirm this with `df -i`. Your `df -h` output shows "1.0T" available and "42%" used, yet rsync reports "No space left on device". You also wrote that "The mail server moved to one file per message on 14 December", which creates many more files.

## Possible causes, most likely first

1. **All inodes are used.** This is ruled out if `df -i` shows many free inodes (`IFree`).
2. **A quota limits the backup user.** From memory (unverified), rsync usually reports "Disk quota exceeded" then. This is ruled out if no quota applies to that user on `/mnt/backup`.
3. **The mail folder has too many entries for one directory.** This can happen on ext4 (unverified). It is ruled out if the kernel log has no "Directory index full" message.

## Check the cause

These steps show which cause applies, and they change nothing. You need a shell on the backup machine.

1. You run `df -iT /mnt/backup`. It shows the inode use and the filesystem type.
2. If `IFree` is not near 0, you run `sudo quota -u BACKUP_USER`, with the user that runs the backup.
3. In that case, you also run `sudo dmesg | grep -i "index full"`.

The first cause is confirmed if `IUse%` is 100% or `IFree` is near 0.

## Fix it before the next run

If inodes are the cause, I recommend this for tonight: store the mail as one archive file, which needs only one inode.

1. You exclude the mail folder from the rsync job.
2. You add this command to the job, with your mail folder in place of `/PATH/TO/MAIL`: `tar -czf /mnt/backup/mail-$(date +%F).tar.gz -C /PATH/TO/MAIL .`
3. You run that command once by hand. It succeeds if it ends without an error and `tar -tzf` can list the archive.

This approach has limits:
- Each run stores a full copy of the mail, so watch the free space with `df -h`.
- If `IFree` is exactly 0, `tar` cannot create the file. Then back up to another disk tonight, or free some inodes.
- Freeing inodes means deleting files. Do not delete old backups until you know that you no longer need them.

For a permanent fix on ext4, you need a filesystem with more inodes (unverified). Creating it on `/dev/sdb1` erases every backup there, so copy them elsewhere first. XFS and other filesystem types need a different fix.

I have not seen your backup script, and your log shows no successful run on 21 or 22 December 2026. Send me the output of `df -iT /mnt/backup` if it does not show full inodes.
