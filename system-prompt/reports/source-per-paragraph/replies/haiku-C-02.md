**Short answer:** Yes, plan the upgrade now. PostgreSQL 14 reached end of life on 12 November 2026, so it gets no more fixes, including security fixes. The current major version is 18, supported until November 2030. The usual route is an in-place upgrade with `pg_upgrade`.

**Why now.** The project supports a major version for five years after its first release. After that, a final minor version is released and the version is unsupported ([PostgreSQL versioning policy](https://www.postgresql.org/support/versioning/)). PostgreSQL 14 was first released on 30 September 2021. Its last minor release is 14.25.

**What the upgrade involves.** These steps come from the sources below. The advice after them is mine.

1. **Run the checks first.** `pg_upgrade --check` only checks and changes no data. You can run it while the old server is still running ([pg_upgrade docs](https://www.postgresql.org/docs/18/pgupgrade.html)). If you use a link, clone, copy-file-range or swap mode, add the matching option to the check.
2. **Plan the downtime.** Stop both servers. Nobody should access the clusters during the upgrade. Streaming replication and log-shipping standbys must be running during the shutdown so they receive all changes (pg_upgrade docs).
3. **Check changes that can break the application.** The PostgreSQL 18 release notes list these:
   - **Data checksums** are now on by default for new clusters. `pg_upgrade` needs matching checksum settings. If your PostgreSQL 14 cluster has no checksums, create the new cluster with `initdb --no-data-checksums`.
   - **Virtual generated columns** are now the default. If you need the value stored on write, declare the column `STORED`.
   - **Full-text search and pg_trgm indexes:** reindex them after the upgrade if you use them.
   - **Foreign key violations on RESTRICT** now report SQLSTATE 23001, not 23503. If your application matches on 23503, change that code.
   - **MD5 passwords** are deprecated. `CREATE ROLE` and `ALTER ROLE` warn about them. Move to SCRAM before a later release removes MD5.
   - Smaller changes: `\.` in CSV input must stand alone on its line, unlogged partitioned tables are no longer allowed, rule privileges are removed, and time zone abbreviation handling changed.
4. **Rebuild the statistics after the upgrade.** `pg_upgrade` keeps the optimizer statistics, but extended statistics are not kept. Then run `vacuumdb --all --analyze-in-stages --missing-stats-only`, followed by `vacuumdb --all --analyze-only`. Add `--jobs` to speed up both (pg_upgrade docs).

**My suggestions.** Rehearse the upgrade on a copy of production first, take a verified backup before the real run, and test the application's error handling against the SQLSTATE change. Dump-and-restore or logical replication are other routes. I have not checked their docs, so from memory they are the usual alternatives for a lower-downtime move.

Sources:
- PostgreSQL versioning policy, https://www.postgresql.org/support/versioning/: "After this, a final minor version will be released and the software will then be unsupported (end-of-life)."
- PostgreSQL 18 release notes, https://www.postgresql.org/docs/18/release-18.html: "Checksums can be disabled with the new initdb option `--no-data-checksums`."
- PostgreSQL 18 pg_upgrade docs, https://www.postgresql.org/docs/18/pgupgrade.html: "You can use `pg_upgrade --check` to perform only the checks, even if the old server is still running."
