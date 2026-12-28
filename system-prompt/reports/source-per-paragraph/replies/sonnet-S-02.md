**Yes, plan the upgrade now. PostgreSQL 14 is out of support.** You can go from 14 straight to 18; the work is mostly testing for changes in 15 to 18 and choosing how much downtime you can accept.

## Do you have to?

PostgreSQL 14's final release date was 12 November 2026, and it is listed as unsupported. The last minor release is 14.25.
Source: [PostgreSQL versioning policy](https://www.postgresql.org/support/versioning): "supports a major version for 5 years after its initial release." Table row for 14: "14.25 | No", final release "November 12, 2026".

Nothing stops your server from running, but you should not expect further bug or security fixes. If you are not on 14.25 yet, update to it now while you prepare. If a vendor or cloud provider runs the database, check their own dates and fees.
My inference from the policy above.

18 is supported until November 2030. 19 is also out (19 November 2026); I would take 18 unless you need something in 19, because it has had more than a year of minor releases.
Source: same page, rows "18 | 18.7 | Yes" (final release "November 14, 2030") and "19 | 19.0 | Yes". The recommendation is my inference.

## What to test

**18.** New clusters have data checksums on by default, and `pg_upgrade` needs old and new to match. If your 14 cluster has no checksums, create the new one with `--no-data-checksums`.
Source: [Release 18 notes, Migration](https://www.postgresql.org/docs/current/release-18.html): "pg_upgrade requires matching cluster checksum settings"

**18.** MD5 passwords are deprecated, so plan a move to SCRAM. `AFTER` triggers now run as the role that was active when they were queued. `VACUUM` and `ANALYZE` on a parent table now include its inheritance children.
Source: same notes: "Support for MD5 passwords will be removed in a future major version release." and "Execute AFTER triggers as the role that was active when trigger events were queued". SCRAM as the replacement is unverified, from memory.

**17.** Maintenance operations such as `ANALYZE`, `REINDEX` and `VACUUM` use a safe `search_path`. Check functions used in expression indexes and materialized views. Some monitoring columns were also renamed, so check your dashboards.
Source: [Release 17 notes](https://www.postgresql.org/docs/release/17.0/): "Functions used by expression indexes and materialized views that need to reference non-default schemas must specify a search path" and "Rename I/O block read/write timing statistics columns of pg_stat_statements"

**16.** `CREATEROLE` is much more limited. Check any scripts or applications that manage users.
Source: [Release 16 notes](https://www.postgresql.org/docs/release/16.0/): "Restrict the privileges of CREATEROLE and its ability to modify other roles"

**15.** The old exclusive backup mode is gone and `pg_start_backup()` was renamed, so check your backup tooling. New databases no longer let everyone create objects in `public`; upgraded databases keep their old permissions.
Source: [Release 15 notes](https://www.postgresql.org/docs/release/15.0/): "Remove long-deprecated exclusive backup mode" and "Upgrading a cluster or restoring a database dump will preserve public's existing permissions."

These are the items I picked as most likely to matter, not the full lists. Read each "Migration" section against your own application.
My inference.

## How to upgrade

There are three routes: dump and restore, `pg_upgrade`, or logical replication. I would start with `pg_upgrade`; consider logical replication if you can only afford a very short outage.
Source: [Release 18 notes](https://www.postgresql.org/docs/current/release-18.html): "A dump/restore using pg_dumpall or use of pg_upgrade or logical replication is required". The choice is my inference.

1. **Prepare.** Install 18 and builds of your extensions that match it.
Source: [pg_upgrade docs](https://www.postgresql.org/docs/18/pgupgrade.html): "shared object files matching the new server binary must be installed in the new cluster"

2. **Check.** Run `pg_upgrade --check`; it can run while the old server is up.
Source: same page: "check clusters only, don't change any data."

3. **Rehearse** on a copy of production, including your application tests, and time it.
My inference.

4. **Back up, then choose the file mode.** `--link` is much faster than copying, but you lose the easy way back once the new cluster has started.
Source: same page: "you will not be able to access your old cluster once you start the new cluster after the upgrade."

5. **Finish.** Run any scripts `pg_upgrade` generates. Most planner statistics carry over, but not all, so run `vacuumdb --all --analyze-in-stages --missing-stats-only`, then `vacuumdb --all --analyze-only`.
Source: same page: "pg_upgrade will transfer most optimizer statistics from the old cluster to the new cluster."

6. **Reindex and replicas.** If your cluster's default collation provider is not libc (for example ICU), reindex full-text search and `pg_trgm` indexes. Standbys need upgrading or recreating too.
Sources: [Release 18 notes](https://www.postgresql.org/docs/current/release-18.html): "it is recommended to reindex all indexes related to full-text search and pg_trgm after the upgrade." and [pg_upgrade docs](https://www.postgresql.org/docs/18/pgupgrade.html): "simply recreate the standby servers once pg_upgrade completes"

If you tell me how you host it, how big it is, which extensions you use and how much downtime is acceptable, I can turn this into a concrete runbook.
