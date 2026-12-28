**The script makes `.tar.zst` files but only deletes `.tar.gz` files.** Since the switch on 3 November, none of the new backups has ever matched the cleanup.
(Source: backup.sh: `# 2026-11-03 kb: switched from gzip to zstd, much faster`, `zstd -q -o "$DEST/shop-$DAY.tar.zst"` and `find "$DEST" -name '*.tar.gz' -mtime +14 -delete`)

The log fits this. Old `.gz` files were removed until they ran out, and from 18 November nothing was removed. The log has gaps, so I only see the days listed. (Source: backup.log: "2026-11-17 backup ok, removed 1 files", then "2026-11-18 backup ok, removed 0 files"; the link between the two is my inference.)

**Fixing the pattern alone won't rescue you now.** When `zstd` fails on the full disk, `set -e` stops the script before it reaches the cleanup. (Source: backup.sh: `set -e` above the dump line; backup.log: "No space left on device"; command `sh -c 'set -e; true | false; echo reached'` printed nothing and ended with "exit 1".)

There is a second problem: if `pg_dump` fails but `zstd` succeeds, the script carries on and logs "backup ok". So don't trust the "ok" lines without checking the files. (Source: command `sh -c 'set -e; false | true; echo reached'`: "reached".)

**1. Free space once, by hand.** List first, check that recent backups are there and have a plausible size, then run it again with `-delete` added:

```sh
ls -l /mnt/backup/db
find /mnt/backup/db -name 'shop-*.tar.zst' -mtime +14
```

`-mtime +14` really means 15 full days or older. (Unverified, from memory.)

**2. Replace the script:**

```bash
#!/bin/bash
set -euo pipefail
DEST=/mnt/backup/db
DAY=$(date +%F)
OUT="$DEST/shop-$DAY.sql.zst"
trap 'rm -f "$OUT.part"' EXIT
pg_dump shop | zstd -q -f -o "$OUT.part"
mv "$OUT.part" "$OUT"
OLD=$(find "$DEST" \( -name 'shop-*.sql.zst' -o -name 'shop-*.tar.zst' \) -mtime +14 -print -delete | wc -l)
echo "$DAY backup ok, removed $OLD files"
```

`pipefail` makes a `pg_dump` failure stop the script, and a half-written file is removed. Cleanup still runs only after a good backup, so a long run of failures can't delete your last copies. I renamed the files to `.sql.zst` because this `pg_dump` call writes plain SQL, not a tar archive; the old name is still cleaned up. (`pipefail` and the dump format: unverified, from memory. The rest is my inference from the script above. I only syntax-checked it with `bash -n`, "syntax ok"; I haven't run it against your database.)

If the script is started with `sh backup.sh` in cron, change that to call bash, or `pipefail` may fail. (Unverified, from memory.)

Also check that the disk is filled by these backups and not by something else, with `du -sh /mnt/backup/*`. The folder you gave me doesn't show that. (My inference.)
