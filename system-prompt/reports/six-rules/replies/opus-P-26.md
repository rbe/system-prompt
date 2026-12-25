**Use SQLite.** With 15 users on one server, holiday requests produce only a few writes a day. SQLite handles that easily, and there is no database server to install, secure or update. The database is one file, and Python supports it out of the box.

**Why not the others**

| | What it would add | What it would cost you |
|---|---|---|
| PostgreSQL | Many simultaneous writers, access from several servers, fine-grained database permissions | A server to run, patch, back up and upgrade |
| MariaDB | Much the same for an app this size | The same work, with no advantage over PostgreSQL here |

**Four things to get right with SQLite**

1. **Keep the file on the server's local disk**, not on a network share. File locking on shares is unreliable and can corrupt the data. Users reach the app through the browser, never the file directly.
2. **Set these when you open a connection:**
   ```python
   conn = sqlite3.connect("holidays.db", timeout=10)
   conn.execute("PRAGMA journal_mode = WAL")   # reading and writing don't block each other
   conn.execute("PRAGMA foreign_keys = ON")    # off by default, needed on every connection
   ```
3. **Back up every night with SQLite's own backup function**, not by copying the file while the app runs. Store the copy on another machine and try restoring it once.
   ```bash
   sqlite3 holidays.db ".backup 'holidays-backup.db'"
   ```
4. **Access the database through Django's ORM or SQLAlchemy.** A later move to PostgreSQL is then mostly a configuration change plus a data transfer. Django also gives you logins and an admin page, which suits this app well.

**When to switch to PostgreSQL:** if the app has to run on more than one server, if other systems need to connect directly to the database, or if you regularly see "database is locked" errors despite the settings above. More users alone is not a reason: 100 people requesting holidays would still be fine.
