**Why it doesn't work:** the script deletes the wrong file type. It writes backups as `.tar.zst`, but its cleanup step only looks for `.tar.gz`. So the old backups are never found, and the disk fills up.

**The evidence.** On 3 November 2026 the script was switched from gzip to zstd. Source: `/tmp/spp/box/7/backup.sh`, line 3: "# 2026-11-03 kb: switched from gzip to zstd, much faster". Since then the cleanup step only matches `*.tar.gz`. Source: `/tmp/spp/box/7/backup.sh`, lines 9–10: `find "$DEST" -name '*.tar.gz' -mtime +14 -delete`. The new backups are written as `.tar.zst`. Source: `/tmp/spp/box/7/backup.sh`, line 7: `zstd -q -o "$DEST/shop-$DAY.tar.zst"`. The log agrees: from 18 November on, the script reports "removed 0 files" every day. Source: `/tmp/spp/box/7/backup.log`, lines 6–8, for example "2026-12-26 backup ok, removed 0 files". My inference: the last `.tar.gz` files were removed on 16–17 November, and since then nothing has been deleted.

**The disk-full error.** The log ends with: "zstd: error 70 : Write error : cannot write block : No space left on device". Source: `/tmp/spp/box/7/backup.log`, last line. The log line has no date, so I cannot say which run it came from. The script runs with `set -e`, so when the write fails, it stops before the cleanup step. My inference: a full disk also blocks the cleanup. Fixing the file type alone is not enough, because the cleanup never runs on a full disk.

**Fix (my suggestion, not tested on your server):**
1. Change `*.tar.gz` to `*.tar.zst` in lines 9 and 10 of `backup.sh`.
2. Move the two cleanup lines above the `pg_dump` line, so old backups are deleted before the new one is written.
3. Before you delete anything by hand, list what would go: `find /mnt/backup/db -name '*.tar.zst' -mtime +14 -print`. Check the list, then remove it.

**What I could not check.** The folder has only the script and the log. I could not see `/mnt/backup`. The `df` I ran shows 60 GB free on the root file system, but that is the wrong volume, so it does not tell us about the backup disk. Run `df -h /mnt/backup` on the server to confirm.
