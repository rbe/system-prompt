**The script only deletes `*.tar.gz` files, but since the switch to zstd it has been writing `*.tar.zst` files.** So none of the new backups is ever removed.

The script names each new backup `shop-<date>.tar.zst`, while both `find` lines look for `*.tar.gz`; a comment dates the switch to 3 November (backup.sh). The log fits this: it removed one file a day up to 17 November and none from 18 November on, while still reporting "backup ok" (backup.log). My reading is that the last old gzip backups had been used up by then.

There is a second problem. The disk is now full (backup.log), and because of `set -e` a failed backup stops the script before it reaches the deletion (backup.sh; I also ran a small `sh` test of that behaviour). So correcting the pattern alone won't free any space: you have to clear some first.

**What to do**

1. List what would be deleted, and check that newer backups exist and are complete:
   ```sh
   find /mnt/backup/db -name 'shop-*.tar.zst' -mtime +14 -print
   ```
2. If the list looks right, run the same command with `-delete` instead of `-print`.
3. In the script, change `*.tar.gz` to `shop-*.tar.zst` in both `find` lines.

I would keep the deletion after the backup, so that a run of failing backups can't gradually delete all your good ones.

One more risk: in `pg_dump shop | zstd ...`, a failing `pg_dump` does not stop the script as long as `zstd` succeeds (same `sh` test), so "backup ok" can sit on an incomplete dump. Test a restore of a recent backup before you rely on it.

I haven't seen the backup directory, so I don't know whether something else is also filling the disk.

Sources
- backup.sh: `find "$DEST" -name '*.tar.gz' -mtime +14 -delete`
- backup.log: "zstd: error 70 : Write error : cannot write block : No space left on device"
- My test, `sh -c 'set -e; true | false; echo reached'` and the reverse `false | true`: only the reverse printed "reached"
