Use SQLite. For 15 users on one server it needs the least work, and Python already includes it, so you install nothing extra.

| | SQLite | PostgreSQL | MariaDB |
|---|---|---|---|
| Server to run | No. The database is one file. | Yes, a separate program that runs all the time. | Yes, a separate program that runs all the time. |
| Set-up | Almost none. Python's `sqlite3` module opens the file. | Install it, create a database and a user, set permissions. | Install it, create a database and a user, set permissions. |
| Fit for 15 users | Good. Writes happen one after another, which is fast enough for holiday requests. | Good, and it handles many writes at the same time. | Good, and it handles many writes at the same time. |
| Backup | Copy the file while the app is stopped, or use SQLite's backup command. | Standard tools such as `pg_dump`. | Standard tools such as `mariadb-dump`. |
| Growing later | Possible, but moving to a server database then takes work. | Easy to scale. | Easy to scale. |

Choose PostgreSQL instead if other programs will also read this data. I do not know whether they will, and that is the one fact that would change this recommendation.
