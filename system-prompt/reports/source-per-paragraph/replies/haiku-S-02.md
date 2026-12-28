**Yes, you should plan the upgrade now.** PostgreSQL 14 has already reached end of life. Its final release date was November 12, 2026, and today is 28 December 2026. Source: [PostgreSQL versioning policy](https://www.postgresql.org/support/versioning/), row for version 14: "| 14 | 14.25 | No | September 30, 2021 | November 12, 2026 |". My inference: no more security or bug fixes will come for your version, so you are running unpatched. Whether your company is also bound by a policy to upgrade is a question for your compliance team, which I cannot see.

**Target version.** The same page lists PostgreSQL 18 as supported, with current minor release 18.7 and final release November 14, 2030. Source: same page, row for version 18: "| 18 | 18.7 | Yes | September 25, 2025 | November 14, 2030 |". Use the latest 18.x minor release.

**The three migration paths.** The release notes say: "A dump/restore using pg_dumpall or use of pg_upgrade or logical replication is required for those wishing to migrate data from any previous release." Source: [PostgreSQL 18 release notes](https://www.postgresql.org/docs/18/release-18.html), migration section (quoted via a fetch summary, so the wording is exact as returned, but I did not see the raw HTML). Pick pg_upgrade for a short downtime window, dump/restore for a small database, or logical replication if you need the lowest downtime.

**Things that can break the upgrade.** The same release notes list changes that matter for you:

- Checksums: "Change initdb default to enable data checksums". "pg_upgrade requires matching cluster checksum settings, so this new option can be useful to upgrade non-checksum old clusters." If your PostgreSQL 14 cluster has checksums off, you must match that setting in the new cluster, using `--no-data-checksums`. Check this first.
- Statistics: "Extended statistics are not preserved." My inference: run `ANALYZE` after the upgrade so the planner has fresh numbers.
- Collations: "it is recommended to reindex all indexes related to full-text search and pg_trgm after the upgrade." Reindex indexes that depend on collations.
- Keys: "Require primary/foreign key relationships to use either deterministic collations or the same nondeterministic collations". "The restore of a pg_dump, also used by pg_upgrade, will fail if these requirements are not met." Check your schema before you start.
- Passwords: "Deprecate MD5 password authentication". Move roles to SCRAM before a later version removes MD5.
- Other removals: "Remove support for OpenSSL versions older than 1.1.1". Check your OpenSSL version.
- Logical replication: "Change the default CREATE SUBSCRIPTION streaming option from `off` to `parallel`". Check this if you replicate with it.

**What I did not check.** I did not check your extensions, your application's SQL, or your driver versions. Each of those needs its own compatibility check against 18. I also did not run anything against your system.

**Suggested order.** Build a copy of production, run pg_upgrade with `--check` on it, fix the issues above, time the upgrade, and only then schedule the production cut-over. Keep the PostgreSQL 14 data directory until you have verified the new cluster.
