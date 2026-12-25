Use SQLite. For 15 users on one server it is enough, and there is no database server for you to run. The whole database is one file, and Python supports it out of the box with the `sqlite3` module.

SQLite lets only one write happen at a time, but with holiday requests each write takes a moment and you are unlikely to notice.

Three things to do from the start:

- **Keep the file on the server's own disk,** not on a network share, because file locking there can be unreliable and damage the database.
- **Back it up automatically every day,** using the `sqlite3` backup function or `VACUUM INTO` rather than copying the file while the app is writing, and store a copy on another machine.
- **Switch on two settings:** `PRAGMA journal_mode=WAL` so that reading and writing block each other less, and `PRAGMA foreign_keys=ON` on every connection, because SQLite does not enforce foreign keys by default.

Consider PostgreSQL later if the app has to run on several servers or many people write at once. If you use a library such as SQLAlchemy, that move will be much easier.
