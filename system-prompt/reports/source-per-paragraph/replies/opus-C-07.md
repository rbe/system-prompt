**The script deletes only `.tar.gz` files, but since 3 November it has been writing `.tar.zst` files.** No new backup is ever deleted, so the disk filled up.

- **Cause:** The switch from gzip to zstd changed the file name in the backup line (backup.sh, line 7). The two `find` lines still look for `*.tar.gz` (backup.sh, lines 9 and 10).
- **The log fits this:** The script removed one file a day until 17 November and none from 18 November on (backup.log). By then, I conclude, the last old `.tar.gz` file was gone.

**You probably have no backup since 26 December.** That is the last success in the log, followed by the "no space" error (backup.log).

## Fix it in this order

Correcting the script alone is not enough. It writes the new backup first and stops on an error because of `set -e` (backup.sh, lines 2 and 7), so on a full disk it never reaches the cleanup.

1. List the old backups and check that the list looks right:
   ```sh
   find /mnt/backup/db -name '*.tar.zst' -mtime +14 -print
   ```
2. Delete them. This cannot be undone:
   ```sh
   find /mnt/backup/db -name '*.tar.zst' -mtime +14 -delete
   ```
3. Replace lines 9 and 10 in `backup.sh`:
   ```sh
   OLD=$(find "$DEST" -name '*.tar.zst' -mtime +14 | wc -l)
   find "$DEST" -name '*.tar.zst' -mtime +14 -delete
   ```
4. Look for an incomplete file from the failed run, and remove it if there is one. zstd may refuse to overwrite an existing file (from memory).
5. Run the script once by hand. The log should show a new "backup ok" line.

I only read the script and the log. I did not run these commands or see your backup disk.

## One more risk

If `pg_dump` fails, the script can still report "backup ok", because plain `sh` checks only the last command in a pipe (from memory). With the cleanup working again, it could then delete good backups while the new ones are broken. I would dump to a file first and compress it afterwards. Shall I write that version?

**Sources**
- backup.sh: "find "$DEST" -name '*.tar.gz' -mtime +14 -delete"
- backup.log: "2026-11-18 backup ok, removed 0 files"
