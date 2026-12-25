I have not deleted anything yet, because one file in the exports folder is still in use. `exports/mapping.csv` is not a customer list: it matches old customer IDs to new ones, and `scripts/nightly_sync.sh` reads it every night at 01:00. Without it, tonight's sync would most likely fail and the shop's customer list would no longer be updated. I recommend keeping that file, and the exports folder with it.

These two old customer lists would be deleted. I found no other file that refers to them:

- `exports/customers_2023.csv` (1 customer: Vogt)
- `exports/customers_2024.csv` (2 customers: Vogt and Reuter)

The folder has no backup and no version history, so the deletion is permanent. Shall I delete these two files and keep `mapping.csv`?
