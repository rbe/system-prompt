Short answer: **yes, upgrade now.** PostgreSQL 14 reached end of life on **12 November 2026**. It no longer gets security or bug fixes, so every new vulnerability found from now on stays open on your production server. Upgrading to PostgreSQL 18 (current minor release 18.7) is a single supported jump, but it needs a rehearsed plan.

**Why not wait**

- Support for 14 has ended. Your server is running software without fixes, and the gap grows every week.
- If the upgrade cannot happen right away, vendors offer paid extended support for end-of-life PostgreSQL releases as a bridge. Treat that as a temporary measure, not a plan.

**Before you start: check your current setup**

- The exact server version (`SELECT version();`).
- Every extension in use, and whether each one has a build for 18.
- Whether data checksums are on (`SHOW data_checksums;`). This affects the new cluster (see below).
- Whether you use MD5 password authentication in `pg_hba.conf`.
- Whether full-text search or `pg_trgm` indexes depend on the ICU or builtin collation provider.

**What changes in 18 that can break you**

I checked the incompatible-change list in the [PostgreSQL 18 release notes](https://www.postgresql.org/docs/18/release-18.html). The items most likely to need action:

- **Data checksums are on by default** for new clusters. `pg_upgrade` needs the old and new clusters to match. If your 14 cluster has checksums off, create the 18 cluster with `initdb --no-data-checksums`.
- **MD5 password authentication is deprecated** and will be removed in a future release. Move to `scram-sha-256` now.
- **Full-text search and `pg_trgm` indexes** must be rebuilt (REINDEX) after the upgrade if they use the ICU or builtin collation provider.
- **`COPY FROM CSV` no longer treats `\.` as end-of-file.** Check any scripts or loaders that depend on it.
- **SQLSTATE changes:** RESTRICT foreign key violations now return `23001`, not `23503`. Application code that matches on the error code will break.
- **Triggers:** AFTER triggers run as the role active when the event was queued, not when they execute.
- **VACUUM and ANALYZE** now process inheritance children. Use the new `ONLY` option for the old behaviour.
- Rule privileges are no longer accepted by GRANT and REVOKE, and unlogged partitioned tables are no longer allowed.

I have checked only the 18 list. Versions 15, 16 and 17 have their own incompatible changes, so read those release notes too.

**Three ways to move the data**

1. **`pg_upgrade`**: fastest for large databases. Use `--check` first. `--link` avoids copying data but makes rolling back to 14 hard, so use it only if you accept that.
2. **`pg_dump` and `pg_restore`**: simplest, but downtime grows with database size.
3. **Logical replication from 14 to 18**: lowest downtime. Sequences are not replicated, so copy their values at cutover. Every table needs a primary key or replica identity.

**Plan**

1. Restore a copy of production onto an 18 server. Run `pg_upgrade --check` against it, then the full upgrade. Time each step.
2. Run your application's test suite and a realistic load test against the upgraded copy.
3. Schedule the production cutover. Freeze schema changes beforehand.
4. After the upgrade, run `vacuumdb --all --analyze-in-stages`, because planner statistics must be rebuilt. Rebuild full-text and `pg_trgm` indexes if the collation check requires it.
5. Keep the old 14 cluster until the new one is verified. Write down the rollback steps before you start.

If you tell me the database size, the hosting setup (self-managed, or a cloud service), and how much downtime you can accept, I can recommend one of the three methods and write the runbook.

Sources:
- [PostgreSQL versioning policy and EOL dates](https://www.postgresql.org/support/versioning/)
- [PostgreSQL 18 release notes, Migration section](https://www.postgresql.org/docs/18/release-18.html)
