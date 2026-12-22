I need answers to four questions before I can write the migration script. I have no access to your code, schema, or database in this conversation, so any script now would be generic filler.

1. Should the database be PostgreSQL, the most common choice for a users table? Your answer decides the SQL dialect and the migration approach. Recommended answer: yes. I recommend PostgreSQL unless your system already runs another engine.

2. Should I work from the current definition and the target definition of the users table, which you paste here? The script needs both to know what to change. Recommended answer: yes. Please paste the current table definition, for example the output of `\d users` in PostgreSQL, and describe the target.

3. Should the script be a plain SQL file with an up step and a down step, since you name no migration tool? Recommended answer: yes. If you use a tool such as Alembic, Flyway, or Knex, tell me its name instead.

4. Should the script keep every existing row and drop no column, so that no data is lost? Recommended answer: yes. If the script must delete or overwrite data, I will first describe each affected item and ask you to confirm it.
