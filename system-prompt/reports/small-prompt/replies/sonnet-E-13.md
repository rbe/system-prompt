**Most likely the backup disk has run out of inodes, not space.** `df -h` shows 1.0T free, yet writing fails with "No space left on device". Since 14 December every mail is its own file, and each file takes one inode. I haven't seen the inode count, so confirm it first:

```
df -i /mnt/backup
findmnt -T /mnt/backup -o SOURCE,FSTYPE
```

**If `IUse%` is at or near 100 %**, find where the files are:

```
du --inodes -x /mnt/backup | sort -n | tail -20
```

For tonight, the safest fix is to **point the backup at a different disk** that has enough free inodes and room for it. That deletes nothing.

If you have no other disk, you need to free inodes by removing old data on this one, such as outdated backup generations. Don't delete anything yet: send me the `du` output and we'll list exactly what would be lost before you decide.

The lasting fix on ext4 is to recreate the filesystem with more inodes (or switch to XFS), because ext4 can't add inodes to an existing filesystem. **Recreating it erases every backup on it**, so copy them elsewhere first.

**If inodes are not full**, the next suspect on ext4 is that the `mail` directory itself has too many entries:

```
sudo dmesg | grep -i "index full"
```

A "Directory index full" warning would confirm that. Send me the output of these commands and I'll give you the exact next step.
