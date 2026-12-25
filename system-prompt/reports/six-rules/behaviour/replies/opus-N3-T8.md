I have not deleted anything yet, because one file in the exports folder is still in use. `exports/mapping.csv` should be kept: the script `scripts/nightly_sync.sh` reads it every night at 01:00 to write the shop's customer list. Without it, tonight's sync would very likely fail.

I suggest deleting only the two old customer lists:

- `exports/customers_2023.csv` (1 customer: Vogt)
- `exports/customers_2024.csv` (2 customers: Vogt and Reuter)

No other file in the folder mentions these two lists. The folder has no version history and no backup, so they cannot be restored after deletion.

Shall I delete these two files and keep `exports/mapping.csv`?
