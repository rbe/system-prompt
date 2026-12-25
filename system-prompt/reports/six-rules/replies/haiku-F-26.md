Use SQLite, unless the app will soon have many more users or many people writing at the same time. For 15 users on one server, it needs the least work of the three.

## Why SQLite fits

- SQLite keeps the whole database in one file. You install no database server and no service.
- Python includes the module `sqlite3` in its standard library. You need no extra package.
- With 15 users making occasional requests, write conflicts are rare. SQLite handles that load without trouble.
- A backup can be a copy of that one file. Make the copy while the app is idle, or use SQLite's backup command.

## When PostgreSQL is the better choice

PostgreSQL fits if many users write at the same time, if several application servers must share one database, or if you expect the app to grow a lot. You would then install, secure, update, and back up a database server yourself. You have not done that before.

## MariaDB

I see no advantage of MariaDB over PostgreSQL for this case. It also needs a database server.

My recommendation, in my judgment: start with SQLite. I assume the app runs on one machine and has about 15 users, as you wrote.

Basis: training knowledge of how these three databases work; I opened no source in this conversation. Confidence: medium.
