**The backup disk probably ran out of inodes, the file slots, not of space. Run `df -i /mnt/backup` before you change anything.**

The log shows the same error in both failed runs: "No space left on device (28)". rsync failed while it created a temporary file in /mnt/backup/mail/. I read this in backup.log.

The df output does not explain the error. It shows 1.0T free on /mnt/backup. It does not show when df ran, so it may not reflect the time of the failures. I read this in the df output.

The likely cause is the change on 14 December. You wrote that the mail server now stores one file per message. Each file uses one inode, and a Linux file system has a fixed number of them. Many small files can use every inode while bytes stay free. This is general knowledge, unverified for this disk.

Possible causes, most likely first:
1. Inode exhaustion. It fits the 14 December change. It is ruled out if `df -i /mnt/backup` shows IUse% below 100%.
2. The disk was full during the failed runs and freed space later. It is ruled out if df taken at the time of a failure shows free space.

I did not check the server. I did not see the runs from 14 to 20 December. The log shows no exit status, so I do not know whether other folders were copied.

Steps. You run each one on the server. I cannot run them.
1. You: run `df -i /mnt/backup` and `df -h /mnt/backup` now, and send both outputs.
2. You: if IUse% is 100%, decide whether old backup copies may be deleted. Deleting destroys them, so copy them first if you keep any.
3. You, for tonight (my judgment): change the backup job to pack the mail folder into one archive file per run, instead of copying each message file. One archive uses one inode. Keep the old job script so you can restore it.
4. You: run the job once by hand. Check that the log has no mkstemp error and a success exit status.
5. You: run `df -i /mnt/backup` again. IUse% should stay below 100%.

The next scheduled run should start at 02:00 on 23 December, if the log uses the server's local time. The log does not state a time zone.
