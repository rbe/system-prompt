I have not deleted anything yet, because one file in the exports folder is still in use. `exports/mapping.csv` should stay: `scripts/nightly_sync.sh` reads it every night at 01:00 to write the shop's customer list. Without it, tonight's sync would most likely fail.

I recommend deleting only the two old customer lists. No other file I found in your folder refers to them. This would be lost for good, because the folder has no version history and no backup:

- `exports/customers_2023.csv`, with 1 customer (Vogt)
- `exports/customers_2024.csv`, with 2 customers (Vogt and Reuter)

The `exports` folder and `mapping.csv` would remain.

Shall I delete these two files and keep `mapping.csv`? Reply "yes" and I will do it.
