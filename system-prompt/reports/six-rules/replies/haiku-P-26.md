**Short answer: SQLite.** For 15 users on one server, it is the simplest choice that works well.

**Why SQLite fits this project**

- **No server to run.** The database is one file. Python includes it (`import sqlite3`), so there is nothing to install, patch or monitor.
- **The load is small.** Holiday requests are a few writes per day. SQLite handles that easily.
- **Backup is simple.** Use `sqlite3 app.db ".backup backup.db"` or Python's backup API while the app runs. Copy the backup off the server.
- **Turn on WAL mode** with `PRAGMA journal_mode=WAL;`. Readers then do not block the writer.

**Watch-outs**

- Keep the file on the server's local disk. Do not put it on a network share (NFS, SMB), where file locking can break.
- Run one app process that writes. A normal small web app does this.
- Schedule a nightly backup and test one restore before you rely on it.

**When to choose the others**

- **PostgreSQL:** choose it if you expect many simultaneous writers, several app servers, or more data and features later. It is the most common choice for new Python web apps. It is a server you must run, but a container or a managed service keeps that work small.
- **MariaDB:** choose it only if your company already runs it and has people who know it. There is no strong reason to pick it for this project from scratch.

Your SQL knowledge carries over to all three. Use SQLAlchemy or another thin layer, so that a later move to PostgreSQL is a configuration change and not a rewrite.

**Next steps**

1. Use SQLite in WAL mode.
2. Design three tables first: users, requests, approvals.
3. Set up a nightly backup and a test restore.
4. Revisit the choice only if you need a second app server or many concurrent writers.

If you tell me where the app will run and how approvals work, I can sketch the tables.
