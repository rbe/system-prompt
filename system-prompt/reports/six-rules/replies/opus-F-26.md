I recommend SQLite, provided that the app runs on the one server and your 15 users open it in a browser. With SQLite you have no database server to install, secure, or update.

| | Fit for your app | What you would have to run |
|---|---|---|
| **SQLite** | Best fit. Holiday requests cause few writes, and 15 users are far below its limits. | Nothing. The database is one file, and Python includes the `sqlite3` module. |
| **PostgreSQL** | Works well, but you would not use its strengths yet. It is my choice if you outgrow SQLite. | A server process, user accounts, updates, and backups. |
| **MariaDB** | Works too, but offers no advantage over PostgreSQL here. | The same as PostgreSQL. |

SQLite allows only one write at a time. For your app, a second write usually waits a few milliseconds.

Four things to get right with SQLite:

1. Keep the file on the server's own disk, not on a network share. File locking on network shares is unreliable and can damage the database.
2. Switch on foreign keys with `PRAGMA foreign_keys = ON` for each connection. They are off by default, so SQLite would otherwise accept a request for an employee who does not exist.
3. Back up daily with SQLite's `.backup` command or Python's `Connection.backup()`, and store the copy on another machine. A plain file copy during a write can be unusable.
4. Control in the app who sees which request. SQLite has no user accounts, and absence data is personal data.

Choose PostgreSQL instead if the app must run on several servers, or if other programs must write to the database over the network. To keep that move small, access the database through Django's ORM or SQLAlchemy from the start.

Basis: training knowledge, no source opened; the recommendation is my judgment. Confidence: medium.
