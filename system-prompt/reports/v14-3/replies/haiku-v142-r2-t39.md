I need three answers before I write the migration script. I have not written it, and I have not changed any file.

**1. Which database holds the users table?**
Is it PostgreSQL? If you do not know, I will assume PostgreSQL, the most common choice for this kind of script. The database decides the SQL syntax for each change.

**2. What must the migration change?**
Please list the target columns, their types, and what happens to existing rows. Should I also write a rollback script? I recommend it, so you can undo the change if it fails.

**3. Where does the script run, and which tool runs it?**
Should I write a plain SQL file that you run by hand? I recommend this unless your project already uses a migration tool, such as Alembic or Flyway. If it does, tell me which one.

I have no project files in this conversation. I cannot check which tool your project uses or how the users table is laid out today.

Basis: your message only; I opened no files and ran no tools. Confidence: high.
