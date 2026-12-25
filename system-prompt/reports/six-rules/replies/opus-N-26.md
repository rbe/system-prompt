Use SQLite. With 15 users on one server, holiday requests produce only a few writes a day, and SQLite handles that easily. It is a single file that your Python app opens through the built-in `sqlite3` module, so there is no database server to install, secure or update.

| | SQLite | PostgreSQL | MariaDB |
|---|---|---|---|
| Setup | None, it comes with Python | Install and run a server | Install and run a server |
| Users and passwords | None, file permissions protect it | You manage them | You manage them |
| Simultaneous writes | One at a time, enough for 15 users | Many | Many |
| Backup | One safe copy of one file | Dump tool | Dump tool |
| Type checking | Loose by default | Strict | Strict in its default mode |

Three things matter when you set it up:

- Keep the database file on the server's local disk, not on a network share, because file locking is unreliable there.
- Run `PRAGMA foreign_keys = ON` on every connection, because SQLite does not enforce foreign keys by default. Run `PRAGMA journal_mode = WAL` once, so that reading and writing do not block each other.
- Make a daily backup with SQLite's own backup function (`.backup` in the command line tool or `Connection.backup()` in Python) and store it on another machine. A plain copy of the file while the app is running can be damaged.

Choose PostgreSQL instead if the app will later run on several servers or if many other programs will write to the same database. If you access the database through an ORM such as SQLAlchemy or Django's, a later move is manageable.
