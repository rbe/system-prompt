Use SQLite. For 15 users and one server it is easily fast enough, and there is no database server to install, secure, update or monitor. The whole database is one file, and Python supports it out of the box with the `sqlite3` module.

SQLite allows only one write at a time. That does not matter here, because saving a holiday request takes a few milliseconds and 15 people will rarely save at the same moment.

Do these four things from the start:

1. **Keep the file on the server's own disk**, not on a network share, because file locking is unreliable there. Users reach the app through the browser and never open the file themselves.
2. **Set three options.** Run `PRAGMA journal_mode=WAL;` once, so that reading and writing do not block each other. Run `PRAGMA foreign_keys=ON;` on every connection, because SQLite does not normally enforce foreign keys by default. Set `PRAGMA busy_timeout=5000;` on every connection too, so that a second write waits briefly instead of failing.
3. **Back it up properly.** Use the `.backup` command or Python's `Connection.backup()` every night, and store the copy on another machine. Simply copying the file while the app is running can give you a damaged copy. Try restoring a backup once.
4. **Access the database through Django's ORM or SQLAlchemy.** This makes a later move to another database much easier.

Choose PostgreSQL if you later need the app to run on several servers, if other systems need to access the database directly over the network, or if many users write at the same time. It would also be reasonable now if your company already has someone who runs a PostgreSQL server. MariaDB would work too, but it has no advantage for this app: you would have the same server to look after as with PostgreSQL.
