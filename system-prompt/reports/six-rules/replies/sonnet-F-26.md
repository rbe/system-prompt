I recommend SQLite. It runs inside your Python app, so you have no database server to install, secure, or update. For 15 users who file holiday requests on one server, it is enough in my judgment.

This holds if only your app on that server opens the database file. Do not put the file on a network share. If several servers or other programs need to write to the data later, choose PostgreSQL then.

Set up these three things from the start:

- **Backups:** Make a daily copy with SQLite's backup function (`Connection.backup` in Python's `sqlite3` module). A plain file copy made while the app writes can be damaged. Store the copy on a different machine.
- **Parallel use:** Switch on WAL (write-ahead logging) mode, so that people can read while someone else saves.
- **Data checks:** Run `PRAGMA foreign_keys = ON` on each connection. SQLite does not check foreign keys by default.

Basis: training knowledge, nothing looked up. Confidence: medium.
