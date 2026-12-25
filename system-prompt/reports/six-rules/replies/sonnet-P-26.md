**Use SQLite.** It isn't a server: your database is a single file, and Python supports it out of the box (`import sqlite3`). There is nothing to install, configure, patch or secure separately. For 15 people filing holiday requests, it is far more than enough.

PostgreSQL and MariaDB are good databases, but they would have you managing users, passwords, updates and a running service, with no real benefit at this size.

Four things to do from the start:

1. **Turn on foreign keys** for every connection, because SQLite leaves them off by default: `PRAGMA foreign_keys = ON`
2. **Turn on WAL mode** once, so reading and writing get in each other's way less: `PRAGMA journal_mode = WAL`
3. **Keep the file on the server's local disk**, not on a network share. Only your app should access it, and users go through the app.
4. **Back it up daily** to another machine. Don't just copy the file while the app is running; use `sqlite3 holidays.db ".backup backup.db"` (needs the `sqlite3` command-line tool) or the `backup()` method in Python. Try restoring it once.

Switch to PostgreSQL if the app later has to run on several servers, or many people are writing at the same moment. If you use a layer such as SQLAlchemy, or your web framework's own database layer (Django has one), that move is much easier.
