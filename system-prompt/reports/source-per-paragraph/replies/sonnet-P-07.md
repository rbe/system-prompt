**The script deletes the wrong file type.** On 3 November it was switched from gzip to zstd, so new backups end in `.tar.zst`, but the cleanup still looks for `*.tar.gz`. The log fits: it removed one file a day until 17 November, when the old `.gz` files ran out, and 0 from 18 November. It still said "ok".

**Changing the pattern alone won't free the disk.** With `set -e`, the script stops when `zstd` fails with "No space left", before it reaches the cleanup. So clean up once by hand.

First look at what you have:

```sh
ls -l /mnt/backup/db
find /mnt/backup/db -name '*.tar.zst' -mtime +14 -print
```

Check that the recent files have a plausible size, because the script would also report "ok" if `pg_dump` failed halfway. For the newest one, this should show "PostgreSQL database dump complete" near the end:

```sh
zstd -dc /mnt/backup/db/shop-YYYY-MM-DD.tar.zst | tail -n 5
```

If that is fine, run the `find` command again with `-delete` instead of `-print`.

Then fix the script:

```bash
#!/bin/bash
set -euo pipefail
DEST=/mnt/backup/db
DAY=$(date +%F)
OUT="$DEST/shop-$DAY.tar.zst"
trap 'rm -f "$OUT.part"' EXIT

pg_dump shop | zstd -q -f -o "$OUT.part"
mv "$OUT.part" "$OUT"

OLD=$(find "$DEST" -name '*.tar.zst' -mtime +14 | wc -l)
find "$DEST" -name '*.tar.zst' -mtime +14 -delete
echo "$DAY backup ok, removed $OLD files"
```

`pipefail` makes a failed `pg_dump` count as a failure, and the `.part` file keeps a half-written dump from looking like a backup. If your cron job calls the script as `sh backup.sh`, change that to `bash`.

I left the cleanup after the dump on purpose: if backups fail for weeks, it won't delete your last good ones. Also check that the disk can hold about 15 daily backups plus the one being written.
