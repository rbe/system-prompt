I cannot write a usable script yet, because your message does not say what should change in the users table. It also does not name the database system. A script based on a wrong guess could fail or damage user data.

Please answer these three questions:

1. **Change:** Should the script add new columns to the existing users table and leave all existing data as it is?
   - I assume this because it is the most common case, and I recommend it because no existing data is lost.
   - If yes, please send the name and type of each new column.
   - If no, please describe the change, for example renaming a column, splitting a column, or moving the table to another database. These changes can lose data or break running applications, so the script then also needs a step that copies and checks the data.
   - In both cases, please paste the current table definition (the `CREATE TABLE` statement), without any user data.

2. **Database:** Is the database PostgreSQL?
   - I assume this because it is widely used. Nothing in your message points to a system.
   - The syntax and the locking of the table differ between systems, so a script for PostgreSQL may fail on MySQL or SQL Server.
   - If no, please name the system. In both cases, please add the version if you know it.

3. **Format:** Should I write two plain SQL files, one that applies the change and one that reverses it?
   - I recommend this because plain SQL needs no additional tool, and the second file lets you undo the change to the table structure.
   - If your project already uses a migration tool, such as Flyway, Alembic, or Prisma, please name it. The script must then follow the file format of that tool.
