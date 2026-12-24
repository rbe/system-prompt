The backup disk has most likely run out of inodes, not out of space. Every file needs one inode, and many filesystems have a fixed number of them. Since 14 December each mail message is its own file, so the mail copy probably used them all up. That fits a "No space left on device" error with 1.0 TB still free, but your output does not prove it yet.

**1. Check it (changes nothing)**

```
df -iT /mnt/backup
```

If `IUse%` is at or near 100%, this is the cause. Continue with step 2.

If it is not, leave out step 2 and send me the output of these commands:

```
dmesg -T | grep -i sdb1
df -h /
df -i /
```

They show two other possible causes: a single mail folder with too many files, or a disk that was not mounted at 02:00, so that the backup filled the system disk instead.

**2. Fix it for tonight**

Deleting a few files would only help briefly, and an ext4 filesystem cannot get more inodes without being reformatted. Instead, give the mail its own filesystem inside one large file on the same disk. Your rsync job can then keep its target path.

Before you start, check two things:

- Make sure that no backup is running.
- Look for `--delete` in the rsync command. If it syncs directly into `/mnt/backup`, add `--exclude=/mail.img --exclude=/mail.old`, or it may delete both.

Run this as root. The 500G is my assumption, so choose a size larger than your mail store and smaller than the free space.

```
# free a few inodes by moving 10 mail copies to the system disk
mkdir /root/mail-spare
find /mnt/backup/mail -type f | head -n 10 | xargs -d '\n' mv -t /root/mail-spare

# create the new mail filesystem with many inodes
truncate -s 500G /mnt/backup/mail.img
mkfs.ext4 -F -i 4096 /mnt/backup/mail.img

# keep the old copy and mount the new filesystem in its place
mv /mnt/backup/mail /mnt/backup/mail.old
mkdir /mnt/backup/mail
mount -o loop /mnt/backup/mail.img /mnt/backup/mail
df -i /mnt/backup/mail
```

Then start the backup by hand now, so that you see the result before tonight. The first run copies all mail again and may take a while.

The other folders can still fail at this point, because `mail.old` still holds its inodes. If they do, `mail.old` has to be moved to another disk or deleted. Before you delete it, check that the new mail copy is complete. Deleting it permanently removes the old mail backup, including any messages that no longer exist on the mail server.

**3. After the backup works**

Add this line to `/etc/fstab`, below the line for `/mnt/backup`, so that the mount survives a restart:

```
/mnt/backup/mail.img  /mnt/backup/mail  ext4  loop,nofail  0  0
```

Also add `df -i` to your monitoring, because `df -h` does not show this problem.

If you want me to adapt the commands to your setup, send me the output of `df -iT /mnt/backup` and the rsync line from your backup script.
