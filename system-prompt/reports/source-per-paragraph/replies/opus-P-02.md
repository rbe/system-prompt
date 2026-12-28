**Yes, plan the upgrade now.** Community support for PostgreSQL 14 ended on 12 November 2026, and 14.25 was the last release ([versioning policy](https://www.postgresql.org/support/versioning)). Your database keeps running, but newly found security holes and bugs no longer get community fixes.

Two things affect the urgency:

- **Managed hosting may give you longer.** Amazon RDS, for example, has standard support for 14 until 28 February 2027, then paid Extended Support ([AWS calendar](https://docs.aws.amazon.com/AmazonRDS/latest/PostgreSQLReleaseNotes/postgresql-release-calendar.html)). Check your own provider's date.
- **If you run it yourself**, install 14.25 now if you haven't. It is a minor update: replace the binaries and restart, after reading its release notes.

**18 is a sensible target.** It is supported until November 2030. Version 19 came out on 19 November 2026 ([versioning policy](https://www.postgresql.org/support/versioning)), so I would let it mature first. You can go straight from 14 to 18.

## Choose a method

| Method | Downtime | Best for |
|---|---|---|
| Dump and restore | Longest, grows with data size | Small databases |
| `pg_upgrade` | Usually minutes with `--link`; longer when copying | Most cases |
| Logical replication | Shortest, just the switchover | Very little tolerable downtime; most work |

The [18 release notes](https://www.postgresql.org/docs/release/18/) list these three methods; the downtime comparison is my general judgement. I'd default to `pg_upgrade`.

Its file mode decides your way back ([pg_upgrade docs](https://www.postgresql.org/docs/18/pgupgrade.html)). With the default copy, the old cluster stays intact. With `--link`, once you have started the new server, going back means restoring a backup.

## What can break

**During the upgrade**
- **Checksums:** 18 turns data checksums on by default, and `pg_upgrade` needs both clusters to match. If your old one has none, create the new one with `initdb --no-data-checksums`, or enable them on the old one first ([18 notes](https://www.postgresql.org/docs/release/18/)). `SHOW data_checksums;` tells you.
- **Extensions:** install versions built for 18 (PostGIS, pgvector and so on) before upgrading ([pg_upgrade docs](https://www.postgresql.org/docs/18/pgupgrade.html)).
- **Standbys:** they must be recreated, or synced with the documented `rsync` procedure in link mode ([pg_upgrade docs](https://www.postgresql.org/docs/18/pgupgrade.html)).

**In your application and scripts**
- **From 15:** in newly created databases, ordinary users can no longer create objects in the `public` schema. `pg_start_backup()` and `pg_stop_backup()` were renamed, which breaks old backup scripts. `plpythonu` (Python 2) is gone ([15 notes](https://www.postgresql.org/docs/release/15.0/)).
- **From 17:** functions used in expression indexes or materialized views must set their own `search_path` if they use non-default schemas. Some monitoring columns were renamed or removed ([17 notes](https://www.postgresql.org/docs/release/17.0/)).
- **From 18:** MD5 passwords still work but are deprecated, so plan a move to SCRAM. `RESTRICT` foreign key violations now return error code `23001` instead of `23503` ([18 notes](https://www.postgresql.org/docs/release/18/)).

This is a selection. I did not check the 16 notes, so read those too, along with the full lists for the others.

## Steps

1. Inventory extensions, client drivers, replicas, backup tools and monitoring.
2. Restore a production copy, upgrade it to 18, and run your application tests and heaviest queries. Time it.
3. Run `pg_upgrade --check` against production. It changes no data and works while the old server is running.
4. Take a backup and test that it restores.
5. In the maintenance window, stop writes, upgrade, then run the `vacuumdb` analyze commands from the [pg_upgrade docs](https://www.postgresql.org/docs/18/pgupgrade.html). 18 carries over most planner statistics, but not all.
6. Take a fresh backup of the new cluster, and keep the old one until you are confident.

On a managed service, the provider runs the upgrade itself, but the testing and application checks are still yours.

**Where does it run (self-hosted, RDS or another service), how big is it, and how much downtime can you accept?** With that I can recommend a method and write out the commands.
