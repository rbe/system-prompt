**Yes, plan the upgrade now. PostgreSQL 14 reached end of life on 12 November 2026 and gets no more security fixes. You can go straight from 14 to 18; most of the work is testing, and the switch itself can take minutes.**

## How urgent it is

Nothing stops working, but any hole found from now on stays open. The last release, 14.25, came out in an update that [fixed 52 security vulnerabilities](https://www.postgresql.org/about/news/postgresql-187-1712-1616-1520-1425-and-19-rc-2-released-3442/) across the supported versions. If you aren't on 14.25, install it first: it is a minor update that needs no data migration (from memory).

If a cloud provider runs your database, its dates apply. Amazon RDS, for example, keeps version 14 in standard support [until 28 February 2027 and starts charging for Extended Support on 1 March](https://docs.aws.amazon.com/AmazonRDS/latest/PostgreSQLReleaseNotes/postgresql-release-calendar.html).

18 is a sensible target. It is [supported until November 2030](https://www.postgresql.org/support/versioning), while 19 only came out on 19 November 2026. I'd let 19 mature for a few more minor releases.

## Choose a method

| Method | Downtime | Best for |
|---|---|---|
| `pg_upgrade` | [Minutes, particularly with `--link`](https://www.postgresql.org/docs/18/static/upgrading.html) | Most self-hosted systems |
| Logical replication | [Several seconds](https://www.postgresql.org/docs/18/static/upgrading.html) | Systems that can't stop for minutes |
| Dump and restore | Grows with the size of the data (from memory) | Small databases |

I'd use `pg_upgrade` unless you can't afford a short outage. Replication takes more preparation, because [schema changes, sequence values and large objects aren't copied](https://www.postgresql.org/docs/18/logical-replication-restrictions.html).

## What can break

You can skip 15, 16 and 17, but you should [read the release notes of all of them](https://www.postgresql.org/docs/18/static/upgrading.html). These are the changes I'd check first:

- **Checksums (18):** new clusters now have data checksums on, and `pg_upgrade` needs the setting to match the old one. If yours are off, create the new cluster with `--no-data-checksums` ([18 notes](https://www.postgresql.org/docs/release/18/)).
- **MD5 passwords (18):** they still work but are deprecated, so plan a move to SCRAM ([18 notes](https://www.postgresql.org/docs/release/18/)).
- **Full-text search and `pg_trgm` (18):** if your cluster's default collation provider isn't libc, reindex the related indexes afterwards ([18 notes](https://www.postgresql.org/docs/release/18/)).
- **Functions in expression indexes and materialized views (17):** they must set their own `search_path` if they use non-default schemas ([17 notes](https://www.postgresql.org/docs/release/17.0/)).
- **Monitoring queries (17):** some columns in `pg_stat_statements` and `pg_stat_bgwriter` were renamed or removed ([17 notes](https://www.postgresql.org/docs/release/17.0/)).
- **`CREATEROLE` (16):** roles with this privilege can do less than before ([16 notes](https://www.postgresql.org/docs/release/16.0/)).
- **Backup scripts (15):** `pg_start_backup()` and `pg_stop_backup()` were renamed, and exclusive backup mode is gone ([15 notes](https://www.postgresql.org/docs/release/15.0/)).
- **`public` schema (15):** in newly created databases, ordinary users can no longer create objects there. Upgraded databases keep their permissions ([15 notes](https://www.postgresql.org/docs/release/15.0/)).

## Steps with `pg_upgrade`

1. List your extensions and confirm that each one has a version for 18. Their [library files must be installed for the new server](https://www.postgresql.org/docs/18/pgupgrade.html) before the upgrade.
2. Restore a production backup on a test machine, upgrade it, and run your application and slowest queries against it. Time the run.
3. Run [`pg_upgrade --check`](https://www.postgresql.org/docs/18/pgupgrade.html) against production. It changes no data and works while the old server is running.
4. Take a fresh backup and test that it restores.
5. Stop the application and the old server, run `pg_upgrade`, and start 18.
6. Refresh the statistics with the [two `vacuumdb` commands in the manual](https://www.postgresql.org/docs/18/pgupgrade.html). Version 18 carries over most planner statistics, [but not extended ones](https://www.postgresql.org/docs/release/18/).
7. Upgrade any standby servers, then check backups and monitoring.

**Decide on your way back before step 5.** In the default copy mode, the old cluster stays intact and can be restarted. With `--link`, you can't safely go back [once the new server has started](https://www.postgresql.org/docs/18/pgupgrade.html), and with `--swap` that point comes even earlier, during the file transfer. After that, only a backup helps. In every mode, going back loses whatever was written to 18 in the meantime.

To narrow this down, tell me where the database runs, how big it is, which extensions you use and how much downtime you can accept.

## Sources

- [PostgreSQL versioning policy](https://www.postgresql.org/support/versioning): "supports a major version for 5 years after its initial release"
- [Release announcement for 14.25](https://www.postgresql.org/about/news/postgresql-187-1712-1616-1520-1425-and-19-rc-2-released-3442/): "PostgreSQL 14 is now end-of-life and will no longer receive security and bug fixes."
- [Amazon RDS release calendar](https://docs.aws.amazon.com/AmazonRDS/latest/PostgreSQLReleaseNotes/postgresql-release-calendar.html), row "PostgreSQL 14": "28 February 2027"
- [Manual for 18, upgrading a cluster](https://www.postgresql.org/docs/18/static/upgrading.html): "you should read the major release notes of all intervening versions"
- [Manual for 18, `pg_upgrade`](https://www.postgresql.org/docs/18/pgupgrade.html): "If you did start the new cluster, it has written to shared files and it is unsafe to use the old cluster."
- [Manual for 18, logical replication restrictions](https://www.postgresql.org/docs/18/logical-replication-restrictions.html): "The database schema and DDL commands are not replicated."
- [Release notes 18](https://www.postgresql.org/docs/release/18/): "pg_upgrade requires matching cluster checksum settings"
- [Release notes 17](https://www.postgresql.org/docs/release/17.0/): "must specify a search path during function creation"
- [Release notes 16](https://www.postgresql.org/docs/release/16.0/): "Restrict the privileges of `CREATEROLE` and its ability to modify other roles"
- [Release notes 15](https://www.postgresql.org/docs/release/15.0/): "Remove long-deprecated exclusive backup mode"
