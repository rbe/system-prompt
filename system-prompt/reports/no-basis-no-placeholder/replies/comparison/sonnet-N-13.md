The most likely cause is that `/mnt/backup` has run out of inodes (file entries), although it still has 1.0T of free space. In my judgment, the move to one file per message on 14 December 2026 created too many files. The `df -i` command will confirm or rule out this cause.

## Why I think so

- Your log says `No space left on device (28)` on 21 and 22 December 2026.
- Your `df -h` output shows `1.8T 710G 1.0T 42%`, so free space is probably not the problem.
- Both errors occur when rsync tries to create a file in `/mnt/backup/mail`.
- `df -h` does not show inodes.

## Find the cause

These commands only read. You need a shell on the backup server.

1. You run `df -i /mnt/backup /mnt/backup/mail`. If `IUse%` is 100% or `IFree` is 0, the inodes are used up.
2. You run `findmnt -T /mnt/backup/mail`. It shows which filesystem holds the folder, and that filesystem's type.

If the inodes are not used up, check these causes, in order of likelihood:

| Cause | What rules it out |
|---|---|
| `mail` is on a different, full filesystem. | `df -h /mnt/backup/mail` shows the same device, `/dev/sdb1`, with free space. |
| The backup user or folder has a quota. | No quota applies to that user, group or folder. |
| One folder holds more files than the filesystem's folder index allows (unverified for your setup). | The folders under `/mnt/backup/mail` hold only a few thousand files each. |

## Fix it before the next run

I assume that your log uses CET, so the next run starts on 23 December 2026 at 02:00 CET. If the inodes are used up, you have these options:

| Option | Effect | Drawback |
|---|---|---|
| Send tonight's backup to another filesystem with enough free inodes and space. | The existing backups stay untouched. | You need such a disk, and a full copy takes longer. |
| Back up the mail folder as one archive file, for example with `tar`. | The archive needs only one inode on the target. | You must change the job, each run takes a full copy, and at least one free inode is required. |
| Delete old backups on `/mnt/backup`. | This frees inodes. | You lose those restore points, and the problem can return. |

I recommend the first option if you have a second disk, because it destroys nothing. For a lasting fix, move the backup to a filesystem with more inodes. On ext4, you cannot add inodes without enlarging or reformatting the filesystem. Reformatting erases all backups on it.

To check the fix, run the backup job by hand today. It should finish without errors and with rsync exit code 0.

Your log excerpt shows no successful run since the first failure on 21 December 2026. Treat the mail backup as incomplete since then.
