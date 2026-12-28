**Yes, plan it now. PostgreSQL 14 has been unsupported since its final release on 12 November 2026. Going to 18 is a major upgrade: a moderate job where the work is mostly testing.**

**Status.** 14 ended with minor release 14.25, and 18 is supported until November 2030 ([versioning policy](https://www.postgresql.org/support/versioning)). Nothing stops working, but I conclude you will get no further security or bug fixes from the project. If you are not on 14.25, update to it first. 19 is also listed as released, if you would rather jump further (same page). A managed service may have its own dates and extended support (from memory).

**Method.** You can go straight from 14 to 18, but read the notes for 15, 16, 17 and 18 ([versioning policy](https://www.postgresql.org/support/versioning)). The options are `pg_upgrade`, dump and restore, or logical replication ([18 release notes](https://www.postgresql.org/docs/18/release-18.html)). I would use `pg_upgrade`, unless your downtime window is so short that you need logical replication.

**Changes most likely to affect you**
- **15:** new databases no longer let everyone create objects in the `public` schema (upgraded ones keep their permissions); exclusive backup mode is gone, and `pg_start_backup()` is renamed, so check backup scripts; `plpython2u` is removed ([15 notes](https://www.postgresql.org/docs/15/release-15.html)).
- **16:** `CREATEROLE` is much more restricted and role inheritance works differently; check provisioning scripts ([16 notes](https://www.postgresql.org/docs/release/16.0/)).
- **17:** maintenance commands use a safe `search_path`, so functions in expression indexes or materialized views that use other schemas must set it; several monitoring columns are renamed or removed ([17 notes](https://www.postgresql.org/docs/release/17.0/)).
- **18:** data checksums are on by default for new clusters and `pg_upgrade` needs both sides to match; MD5 passwords are deprecated; `AFTER` triggers run as the role that queued them; full-text and `pg_trgm` indexes may need reindexing, depending on your collation provider ([18 notes](https://www.postgresql.org/docs/18/release-18.html)).

**Steps** ([pg_upgrade documentation](https://www.postgresql.org/docs/current/pgupgrade.html), except where marked)
1. Check that your extensions, drivers and tools support 18 (from memory), and install matching extension libraries on the new server.
2. Run `SHOW data_checksums;` on 14. If it is off, as was the default (from memory), create the 18 cluster with `--no-data-checksums` ([18 notes](https://www.postgresql.org/docs/18/release-18.html)).
3. Rehearse on a copy of production, starting with `pg_upgrade --check`, then test your application.
4. Take a backup. `--link` is much faster, but once the new cluster has started you cannot go back to the old one without restoring.
5. After the upgrade, run `vacuumdb --all --analyze-in-stages --missing-stats-only`, then `vacuumdb --all --analyze-only`. Most optimizer statistics carry over, but not all.
6. Plan how to rebuild or upgrade your standbys (from memory).

If you tell me how you host it, the database size, allowed downtime and extensions, I can turn this into a concrete runbook.

**Sources**
- [PostgreSQL versioning policy](https://www.postgresql.org/support/versioning): "The PostgreSQL Global Development Group supports a major version for 5 years after its initial release."
- [18 release notes](https://www.postgresql.org/docs/18/release-18.html): "Change initdb default to enable data checksums"
- [15 release notes](https://www.postgresql.org/docs/15/release-15.html): "Remove long-deprecated exclusive backup mode"
- [16 release notes](https://www.postgresql.org/docs/release/16.0/): "Restrict the privileges of CREATEROLE and its ability to modify other roles"
- [17 release notes](https://www.postgresql.org/docs/release/17.0/): "Change functions to use a safe search_path during maintenance operations"
- [pg_upgrade documentation](https://www.postgresql.org/docs/current/pgupgrade.html): "you will not be able to access your old cluster once you start the new cluster after the upgrade"
