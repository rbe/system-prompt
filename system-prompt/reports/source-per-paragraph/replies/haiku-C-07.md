**Short answer:** The script deletes only old `.tar.gz` backups. Since 3 November you write `.tar.zst` backups, so nothing new is ever deleted, and the disk fills up.

What happened:
- On 3 November you switched from gzip to zstd [backup.sh, line 3]. From then on the script writes `shop-<date>.tar.zst` [backup.sh, line 7].
- The cleanup still looks only for `*.tar.gz` files older than 14 days [backup.sh, lines 9–10]. A `.tar.zst` file never matches, so the cleanup never removes the new backups. The old gzip files ran out in November. The log shows "removed 0 files" from 18 November on [backup.log].
- Each day adds one backup, so the disk filled up. The last line of the log is the zstd error "No space left on device" [backup.log].
- The script uses `set -e`, so the failed run stops before its "backup ok" line. The error line has no date. My reading is that it comes from the newest run.
- The log has no lines for many days, for example 4 to 15 November and 20 November to 25 December. I cannot tell from the log whether the script ran every day.

What I could not check: I cannot see `/mnt/backup`, so I do not know how much space is free or whether the newest file is incomplete.

Next steps:
1. Check the space with `df -h /mnt/backup` and list the files there.
2. Look at the newest `shop-<date>.tar.zst` from the failed run. It is probably incomplete. Delete it only after you confirm the backup is not usable.
3. Make sure older backups exist somewhere else before you delete any. Then free space by deleting old `.tar.zst` files.
4. Change the cleanup line so it matches both formats, for example:
   `find "$DEST" \( -name '*.tar.gz' -o -name '*.tar.zst' \) -mtime +14 -delete`
   Use the same pattern for the `OLD=` count on line 9.

Sources:
- backup.sh: `find "$DEST" -name '*.tar.gz' -mtime +14 -delete`
- backup.log: "zstd: error 70 : Write error : cannot write block : No space left on device"
