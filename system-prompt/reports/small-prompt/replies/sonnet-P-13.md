Most likely the backup disk has run out of **inodes**, not space. Every file needs one inode, and since the mail server switched to one file per message on 14 December, the number of files has probably exploded. That would explain "No space left on device" with only 42% used. Confirm it first:

```
df -i /mnt/backup
df -T /mnt/backup
```

**If IUse% is at or near 100%**, you need to free inodes or need fewer of them. For tonight:

1. **Free a few inodes.** Remove something on the disk that you're sure is expendable, such as temporary files or an old backup generation that also exists elsewhere. Don't delete blindly: these are your backups. If the generations are hard-linked (`rsync --link-dest`), removing one frees inodes only for files that no other generation still uses.
2. **Back up the mail as one archive**, which takes a single inode. Replace the source path with yours:
   ```
   tar -cf /mnt/backup/mail-$(date +%F).tar -C /path/to/parent mail
   ```
3. **Exclude mail from the rsync job** (for example `--exclude=/mail/`, adjusted to your source layout), and add the `tar` command to the nightly script. Don't use `--delete-excluded`, or rsync will delete the old mail backup.

Check the mail size with `du -sh` first. You have 1.0T free, but a full archive every night adds up.

**Permanent fix:** if the filesystem is ext4, the inode count is set when it's created. So you'd need a new filesystem with more inodes (`mkfs.ext4 -i`) or one that allocates them dynamically, such as XFS. Formatting erases the disk, so do that on a new disk or after copying the backups elsewhere.

**If `df -i` shows plenty of free inodes**, my diagnosis is wrong. Send me its output, the `df -T` output, your rsync command, and the results of `quota -s` (as the backup user) and `dmesg | tail -50`.
