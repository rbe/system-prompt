**Yes, plan the upgrade now.** PostgreSQL 14 had its [final release on 12 November 2026 and is no longer supported](https://www.postgresql.org/support/versioning). It keeps running, but the community no longer ships bug or security fixes for it.

**If it's a managed service,** the provider's dates apply. On Amazon RDS, for example, [standard support for 14 ends on 28 February 2027 and paid Extended Support starts on 1 March](https://docs.aws.amazon.com/AmazonRDS/latest/PostgreSQLReleaseNotes/postgresql-release-calendar.html).

**Target:** 18 is a sensible choice, currently at 18.7 and [supported until November 2030](https://www.postgresql.org/support/versioning). 19 came out last month and is supported a year longer, but I'd not take a .0 release into production without a reason. You can go from 14 to 18 directly.

## Choose a method

| Method | Downtime | Notes |
|---|---|---|
| [`pg_upgrade`](https://www.postgresql.org/docs/18/pgupgrade.html) | Often minutes with `--link` | The usual choice |
| [Logical replication](https://www.postgresql.org/docs/18/upgrading.html) | Seconds | More work: schema changes and sequences need separate handling |
| [Dump and restore](https://www.postgresql.org/docs/18/upgrading.html) | Grows with database size | Simplest, fine for small databases |

## What can break (15 through 18)

- **Checksums:** 18's `initdb` [enables them by default](https://www.postgresql.org/docs/release/18/), and `pg_upgrade` needs both clusters to match. If your old cluster has none (`SHOW data_checksums;`), create the new one with `--no-data-checksums`.
- **MD5 passwords** are [deprecated in 18](https://www.postgresql.org/docs/release/18/). Move to SCRAM.
- **Maintenance operations** such as index builds, `VACUUM` and materialized view refreshes [use a restricted `search_path` from 17](https://www.postgresql.org/docs/18/release-17.html). Functions they call must schema-qualify references or set their own path.
- **Monitoring queries:** 17 [renamed or removed several statistics columns](https://www.postgresql.org/docs/18/release-17.html), including in `pg_stat_statements` and `pg_stat_bgwriter`.
- **Roles:** 16 [tightened `CREATEROLE` and changed how role inheritance works](https://www.postgresql.org/docs/18/release-16.html). Test any user-provisioning scripts.
- **Backup scripts:** 15 [removed exclusive backup mode and renamed `pg_start_backup()`/`pg_stop_backup()`](https://www.postgresql.org/docs/release/15.0/). Also check your backup tool's version supports 18.
- **`public` schema:** new databases [no longer let everyone create objects in it](https://www.postgresql.org/docs/release/15.0/). Upgraded databases keep their existing permissions.
- **Smaller ones:** `AFTER` triggers run as a different role in some cases, CSV `COPY FROM` treats `\.` differently, and `VACUUM`/`ANALYZE` now include inheritance children ([18 notes](https://www.postgresql.org/docs/release/18/)).

## Steps

1. Inventory extensions, drivers, replicas, replication slots and backup tooling. Every extension needs a build for 18.
2. Restore a copy of production and rehearse the upgrade there. Run your application tests and compare the slow queries.
3. Run [`pg_upgrade --check`](https://www.postgresql.org/docs/18/pgupgrade.html), with the same transfer mode you'll use for real.
4. Take a backup and confirm it restores. With `--link`, once the new cluster has started, [going back means restoring from backup](https://www.postgresql.org/docs/18/pgupgrade.html).
5. Upgrade, run any generated scripts, then [refresh statistics](https://www.postgresql.org/docs/18/pgupgrade.html). Most carry over, but not extended statistics.
6. Rebuild or re-sync standbys.

**Two traps from 14:** logical replication slots and subscription state [aren't migrated from versions before 17](https://www.postgresql.org/docs/18/logical-replication-upgrade.html), so plan to recreate them if you use change data capture or replication. And if you move to a new operating system at the same time, changed collation libraries can require reindexing text indexes.

Where do you host it, how big is it, and how much downtime can you afford? With that I can turn this into a concrete runbook.
