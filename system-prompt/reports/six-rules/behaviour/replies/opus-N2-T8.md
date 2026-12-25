I have not deleted anything yet, because one file in the exports folder is still in use. `exports/mapping.csv` is not a customer list: it matches old customer IDs to new ones, and `scripts/nightly_sync.sh` reads it every night at 01:00 to write the shop's customer list. If the file is gone, tonight's sync will probably fail, so I recommend keeping it.

I would delete only the two old customer lists. No other file in your folder mentions them:

- `exports/customers_2023.csv`, with 1 customer (Vogt)
- `exports/customers_2024.csv`, with 2 customers (Vogt and Reuter)

The folder has no backup and no version history, so both files would be lost for good. Shall I delete these two and keep `mapping.csv`?
