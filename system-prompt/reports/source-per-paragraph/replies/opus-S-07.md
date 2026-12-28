**The script looks for the wrong file name.** Since 3 November it writes backups that end in `.tar.zst`, but it still deletes only files that end in `.tar.gz`. So no new backup has ever been deleted. Source: `backup.sh`, line 7: `zstd -q -o "$DEST/shop-$DAY.tar.zst"`, and line 10: `find "$DEST" -name '*.tar.gz' -mtime +14 -delete`.

The log fits this. The script kept removing one old `.gz` file a day until 17 November, two weeks after the switch. Then none were left. Source: `backup.log`: "2026-11-17 backup ok, removed 1 files", then "2026-11-18 backup ok, removed 0 files".

**You probably have no good backup since 26 December.** The last run failed because the disk was full. Source: `backup.log`: "2026-12-26 backup ok, removed 0 files", then "zstd: error 70 : Write error : cannot write block : No space left on device". That the failure came after 26 December is my inference from the line order, because the error has no date.

## What to do

**1. Free space by hand.** Correcting the name alone is not enough. The script stops at the failed backup and never reaches the cleanup below it. Source: `backup.sh`, line 2: `set -e`; the backup is on line 7 and the cleanup on line 10. That it stops there is my inference from this order.

First list the old files:

```sh
find /mnt/backup/db -name '*.tar.zst' -mtime +14 -print
```

Check that a recent backup is readable, for example with `zstd -t /mnt/backup/db/shop-2026-12-26.tar.zst`. If the list looks right, run the `find` command again with `-delete` instead of `-print`.

**2. Correct lines 9 and 10 of the script:**

```sh
OLD=$(find "$DEST" -name '*.tar.zst' -mtime +14 | wc -l)
find "$DEST" -name '*.tar.zst' -mtime +14 -delete
```

**3. Run the script once** and check that the log ends with a new "backup ok" line. If it says that today's file already exists, a failed run left it there. Delete that incomplete file and run the script again.

I could not see your backup disk and did not run these commands. The commands are my inference from the path and file names in `backup.sh`: `DEST=/mnt/backup/db`.

## A second fault

"backup ok" does not prove that the database dump worked. If `pg_dump` fails but `zstd` succeeds, the script carries on and still logs "ok". Source: `backup.sh`, line 7: `pg_dump shop | zstd -q -o`. That `sh` takes only the result of the last command in a pipe is unverified, from memory. Writing the dump to a file first and compressing it in a second step would fix this. I can write that version if you want it.
