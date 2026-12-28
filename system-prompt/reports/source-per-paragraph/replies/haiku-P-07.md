**Why it does not work:**

- Since 3 November, `backup.sh` writes `shop-DATE.tar.zst` (see the comment at the top of the script).
- The cleanup line only deletes files named `*.tar.gz`. It finds nothing, so the log shows "removed 0 files" since 18 November.
- Every new backup stays on the disk, and the disk fills up.
- The last line of `backup.log` is `zstd: error 70 ... No space left on device`. It has no date, so it is from the newest run. Because of `set -e`, the script stops at the failed dump and never reaches the cleanup line.

I have not changed the script or the disk. What I found comes from reading the script and the log only.

**What to do:**

1. **Now:** check the free space with `df -h /mnt/backup/db`, then list the files with `ls -lt /mnt/backup/db`. Delete the `.tar.zst` backups older than 14 days by hand. Check the dates first, and keep the newest backup.
2. **In `backup.sh`:** change the cleanup to match `*.tar.zst`. For example: `find "$DEST" \( -name '*.tar.gz' -o -name '*.tar.zst' \) -mtime +14 -delete`.
3. **Also in `backup.sh`:** move the cleanup line above the `pg_dump` line. Then old backups are removed before the new one needs space.
4. **Check the backups:** `pg_dump` is in a pipe, and `sh` has no `pipefail`. So if `pg_dump` fails, the script can still report "ok" with an empty or broken file. Test a backup with `zstd -t` after the change.
