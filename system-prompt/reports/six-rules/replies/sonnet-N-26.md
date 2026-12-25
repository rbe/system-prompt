Use PostgreSQL if you want room to grow, but for this app I recommend SQLite: it is enough for 15 users and there is no database server to run.

SQLite is a single file that your Python program reads and writes directly, and Python includes the `sqlite3` module. Occasional holiday requests are far below its limits, since it only lets one write happen at a time and each write takes a moment. You have no accounts, ports or server updates to manage.

Two things to do from the start: turn on WAL mode (`PRAGMA journal_mode=WAL`) so reading and writing do not block each other, and back up the database daily with SQLite's backup function (`sqlite3` `Connection.backup()`) rather than copying the file while the app is writing. Keep the file on the server's local disk, not on a network share.

Move to PostgreSQL if you later run the app on more than one server or have many people writing at once. If you use a layer such as SQLAlchemy, that move is much easier. MariaDB would also work, but I see no reason to prefer it here.
