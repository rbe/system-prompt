The most likely cause is that the backup disk has run out of inodes, not of space. The disk has 1.0 TB free, so the blocks are not full. But the mail server now writes one file per message since 14 December, and every file uses one inode. When the inodes are used up, the system reports "No space left on device", the same error as a full disk. I have not checked this on your system, because I have no tools here.

Missing from your message: the output of `df -i /mnt/backup`, the file system type (for example ext4 or xfs), and whether a quota is set on the backup target.

Run this first. It shows the inode use of the same disk:

    df -i /mnt/backup

If the column IUse% is at or near 100 %, the inodes are the cause. Then you have two ways to get the backup running tonight:

1. **Free inodes.** Delete old backup copies or other small files that you no longer need. Before you delete anything, list exactly what will go, and check that the list is correct. Deleted files cannot be restored from this disk. Only you can decide what goes.
2. **Change the backup target for tonight.** Point the backup to a disk with free inodes, or to the same disk with a copy of the mail folder left out. Leaving out the mail folder means the mail is not backed up tonight, so decide this yourself.

A long-term fix needs a file system with enough inodes. On ext4 you can only set the inode count when the file system is created, so that means a new file system and a copy of the data. Plan that for after tonight.

If `df -i` shows free inodes, tell me the output and the file system type. Then the cause is something else, and I can look at it again.
