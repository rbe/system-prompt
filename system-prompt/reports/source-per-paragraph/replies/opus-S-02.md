**Nothing stops working, but you should schedule the upgrade now.** PostgreSQL 14 reached end of life on 12 November 2026, so new security holes will no longer be patched by the project. You can go straight from 14 to 18; the main work is testing your application and extensions.

Source for end of life: [PostgreSQL release announcement, November 2026](https://www.postgresql.org/about/news/postgresql-187-1712-1616-1520-and-1425-released-3442/): "PostgreSQL 14 is now end-of-life and will no longer receive security and bug fixes." The date is in the [versioning table](https://www.postgresql.org/support/versioning): "November 12, 2026".

## Do this now

**Update to 14.25 if you haven't.** It is the last 14 release, and that round of updates across all versions fixed 52 vulnerabilities. The announcement doesn't say how many affect 14. Source: [same announcement](https://www.postgresql.org/about/news/postgresql-187-1712-1616-1520-and-1425-released-3442/): "This release fixes 52 security vulnerabilities and over 140 bugs".

**If you use a managed service, check its own deadline.** On Amazon RDS, standard support for 14 runs until 28 February 2027, and paid Extended Support starts on 1 March 2027. Source: [RDS release calendar](https://docs.aws.amazon.com/AmazonRDS/latest/PostgreSQLReleaseNotes/postgresql-release-calendar.html), PostgreSQL 14 row: "28 February 2027".

**18 is a sensible target.** It is supported until November 2030. Version 19 is out too, but only since November 2026. Source: [versioning table](https://www.postgresql.org/support/versioning): 18 ends "November 14, 2030"; 19 first released "November 19, 2026". Preferring 18 is my inference from those dates: it has had a year of fixes.

## Choose a method

| Method | Downtime | Best for |
|---|---|---|
| `pg_upgrade` | Often minutes with `--link` | Most self-hosted systems |
| Logical replication | Seconds at switchover | Very little downtime allowed; more setup |
| Dump and restore | Grows with database size | Small databases |

Source for the first two downtimes: [Upgrading a PostgreSQL Cluster](https://www.postgresql.org/docs/current/upgrading.html): "Upgrades can be performed in minutes, particularly with `--link` mode" and "only several seconds of downtime for an upgrade". The dump and restore row and the "best for" column are my inference from how each method works.

**I'd start with `pg_upgrade`** unless minutes of downtime are too many. Be careful with `--link`: it is fast, but once the new server has started, going back means restoring a backup. The default copy mode leaves the old cluster usable. Source: [pg_upgrade docs](https://www.postgresql.org/docs/18/pgupgrade.html): "you will not be able to access your old cluster once you start the new cluster after the upgrade."

## What is likely to break

**Checksums (18).** New clusters now have data checksums on by default, and `pg_upgrade` needs both clusters to match. If `SHOW data_checksums;` says `off` on your 14 server, run the new `initdb` with `--no-data-checksums`, or enable checksums on the old one first. Source: [18 release notes](https://www.postgresql.org/docs/release/18/): "pg_upgrade requires matching cluster checksum settings". The `SHOW` check and enabling them first (offline, with `pg_checksums`) are unverified, from memory.

**MD5 passwords (18).** They still work but are deprecated, so plan a move to SCRAM. Source: [18 release notes](https://www.postgresql.org/docs/release/18/): "Support for MD5 passwords will be removed in a future major version release."

**Full-text search and `pg_trgm` (18).** If your cluster's default collation provider is not libc, reindex the related indexes after `pg_upgrade`. Source: [18 release notes](https://www.postgresql.org/docs/release/18/): "it is recommended to reindex all indexes related to full-text search and pg_trgm after the upgrade."

**Functions in expression indexes and materialized views (17).** If they use objects in non-default schemas, they must now set their own search path. Source: [17 release notes](https://www.postgresql.org/docs/release/17.0/): "must specify a search path during function creation."

**Monitoring queries (17).** Some statistics columns were renamed or removed, including in `pg_stat_statements` and `pg_stat_bgwriter`. Source: [17 release notes](https://www.postgresql.org/docs/release/17.0/): "This renames `blk_read_time` to `shared_blk_read_time`".

**Admin roles (16).** `CREATEROLE` is much more restricted, which can break scripts that provision users. Source: [16 release notes](https://www.postgresql.org/docs/release/16.0/): "Restrict the privileges of `CREATEROLE` and its ability to modify other roles".

**Backup scripts and Python 2 (15).** `pg_start_backup()` and `pg_stop_backup()` were renamed and exclusive backup mode is gone. `plpython2u` was removed. Source: [15 release notes](https://www.postgresql.org/docs/release/15.0/): "Remove long-deprecated exclusive backup mode".

**The `public` schema (15).** In newly created databases, ordinary users can no longer create objects there. Upgraded databases keep their old permissions. Source: [15 release notes](https://www.postgresql.org/docs/release/15.0/): "Remove `PUBLIC` creation permission on the `public` schema".

This is a selection. Read the "Migration to Version" section for 15, 16, 17 and 18. Source: [Upgrading a PostgreSQL Cluster](https://www.postgresql.org/docs/current/upgrading.html): "you should read the major release notes of all intervening versions."

## Steps with `pg_upgrade`

1. List your extensions and confirm each has a version for 18. Install those packages on the new server, but don't run `CREATE EXTENSION`.
2. Restore a production backup to a test machine, upgrade it, and run your application against it. Time it.
3. Install 18 next to 14 and run `initdb` with matching checksum settings.
4. Run `pg_upgrade --check`. This works while the old server is running.
5. Take a backup and test that it restores. Stop the application and both servers, then run `pg_upgrade`.
6. Carry over your settings from `postgresql.conf` and `pg_hba.conf`, then start 18.
7. Run `vacuumdb --all --analyze-in-stages --missing-stats-only`, then `vacuumdb --all --analyze-only`.
8. Rebuild your standby servers, or use the documented `rsync` procedure if you used `--link`.
9. Run any extension update script that `pg_upgrade` created. Keep the old cluster until you're confident.

Source for steps 1, 4, 7, 8 and the script in 9: [pg_upgrade docs](https://www.postgresql.org/docs/18/pgupgrade.html): "You can use `pg_upgrade --check` to perform only the checks, even if the old server is still running." The checksum setting in step 3 is from the 18 release notes above. The rest is unverified, from memory of normal practice.

To narrow this down, tell me where it runs (self-hosted or which cloud), the database size, how much downtime you can accept, and which extensions you use.
