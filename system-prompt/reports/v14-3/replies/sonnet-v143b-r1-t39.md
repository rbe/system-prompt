I need to know what the migration should change before I can write the script. Your message names the users table, but not the change.

1. Should the script add one new column to the `users` table? I assume this because it is a common migration. If yes, give the column's name and type, and say whether it may be empty. If no, describe the change you want.
2. Is your database PostgreSQL? I assume this because it is a common choice.
3. Should the script be plain SQL, with one part that applies the change and one part that reverses it? I recommend this if you use no migration tool. If you use one, such as Flyway, Alembic or Rails migrations, name it.

If your change renames, removes or converts a column, also paste the table's current definition.
