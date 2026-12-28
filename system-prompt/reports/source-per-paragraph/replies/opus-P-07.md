**The script deletes only `*.tar.gz` files, but since 3 November it has been writing `*.tar.zst` files.** The switch from gzip to zstd changed the file name in the `pg_dump` line, but not in the two `find` lines. So no backup made since then has ever been deleted.

The log fits: the last old `.tar.gz` file was removed on 17 November, and from 18 November on it says "removed 0 files".

**Correcting the name is not enough while the disk is full.** The script writes the new backup first and cleans up afterwards. Because of `set -e`, it stops when zstd fails and never reaches the cleanup. You have to free space by hand once.

**1. Check that a recent backup is intact.** The last one logged as ok is from 26 December:

```sh
zstd -t /mnt/backup/db/shop-2026-12-26.tar.zst
```

**2. List the old files, and look through the list:**

```sh
find /mnt/backup/db -name 'shop-*.tar.zst' -mtime +14
```

**3. If the list is right, delete them.** This can't be undone:

```sh
find /mnt/backup/db -name 'shop-*.tar.zst' -mtime +14 -delete
```

**4. Correct the two lines in `backup.sh`:**

```sh
OLD=$(find "$DEST" -name 'shop-*.tar.zst' -mtime +14 | wc -l)
find "$DEST" -name 'shop-*.tar.zst' -mtime +14 -delete
```

**5. Run the script once by hand.** It should end with "backup ok". The failed run may have left an incomplete file, so also check any file dated after 26 December with `zstd -t`, and delete it if it is broken.

**A second problem: "backup ok" does not prove that the backup is good.** In `pg_dump shop | zstd ...`, the script only notices if zstd fails. If `pg_dump` breaks off, you still get "backup ok" with an incomplete or empty dump, and `zstd -t` won't show that either. Writing the dump to a file first and compressing it afterwards fixes this, but needs more disk space. Until then, a test restore is the only real proof.

I only read the script and the log. I haven't seen the backup disk or run any of these commands.
