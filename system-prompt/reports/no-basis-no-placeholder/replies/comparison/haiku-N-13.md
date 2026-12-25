# Why the nightly backup fails

The backup most likely runs out of inodes, not disk space. Inodes are the per-file records that a file system holds, and the mail server now writes one file per message. Your df output shows 1.0T free, so the free bytes do not explain the error.

I read only your pasted log and df output. I ran no command and did not open the server.

## What the log and df show

Your df output reads: "/dev/sdb1  1.8T 710G 1.0T  42% /mnt/backup". The disk has 1.0T available.

Your log reads: "No space left on device (28)" for each failed write into /mnt/backup/mail.

## Why free space does not explain it

A file system has a fixed number of inodes, set when the file system was made. When they run out, a new file fails with "No space left on device", even if bytes are free. This is from my training knowledge and is unverified; the first check below tests it.

Since 14 December the mail server writes one file per message. Each new message needs its own inode, so the count rises every day.

Your log starts on 21 December, so I cannot see 14 to 20 December. The timing fits: the change came on Monday 14 December, and the first failure in your log is on Monday 21 December. I worked out both weekdays from the dates myself.

## Causes, most likely first

1. The inodes of /mnt/backup are used up. This is my main suspicion. It is ruled out if the IUse% column of df -i is below 100%.
2. A file-count quota on the mail folder blocks new files. It is ruled out if your quota report shows room for more files.
3. The mail folder is on a different mount than /mnt/backup. It is ruled out if findmnt names the same device, /dev/sdb1, for the mail folder.

## Checks to run first (read-only)

1. Run `df -i /mnt/backup`. Read the IUse% column.
2. Run `findmnt -T /mnt/backup/mail`. Read the SOURCE column.
3. Run `ls /mnt/backup/mail | wc -l`. This shows how many message files exist.

## Fix before tonight

Tonight's run starts at 02:00 on 23 December 2026, if the log times are server time. Your log shows no time zone.

If check 1 shows full inodes, the fix must remove files from the backup. Removing backup files destroys restore points, so you must approve each option first.

- Option A: Delete the oldest message files in /mnt/backup/mail. This frees inodes at once. It removes the oldest backup history. I do not recommend it.
- Option B: Pack the older message files into one archive file, check that the archive opens and lists every message, then delete the originals. This frees inodes and keeps the data. The disk has room for the archive. I recommend this option, in my judgment.
- Option C: Make a new file system with more inodes and copy the backup to it. This takes longer than tonight allows. I recommend planning it after tonight, in my judgment.

I have not carried out any of these options. Option B needs your approval before any original file is deleted.

## Check the result

After the run at 02:00, backup.log should show a "start" line and no "rsync: mkstemp" error for 23 December 2026.
