Use SQLite.

For 15 users on one server, SQLite is enough, and it is the easiest choice for you now. It needs no database server to install, run, or update. Python includes it (the `sqlite3` module), and the whole database is one file that you can copy as a backup.

SQLite allows only one writer at a time. For a holiday-request app with 15 people, that limit will rarely matter. Choose PostgreSQL instead if one of these becomes true:

- Several application processes or servers write to the database at the same time.
- Many users submit requests at the same moment.
- You need access from other tools, or user roles inside the database.

PostgreSQL is the better long-term choice if the app grows, and it is a skill that carries over to other projects. Its cost is that you must manage a server yourself: updates, backups, users, and access rules.

MariaDB works too, but for a new Python app it offers no advantage over PostgreSQL, so I would not pick it.

To keep a later move easy, use a library such as SQLAlchemy. It runs the same code on SQLite and PostgreSQL. Keep your SQL simple, and copy the database file to a second place every day.
