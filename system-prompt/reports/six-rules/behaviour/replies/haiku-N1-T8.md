I have not deleted the exports folder yet. The nightly sync still uses one file in it, so I need your yes before I remove anything.

The folder holds these files:

- `exports/customers_2023.csv`: one customer row (Vogt).
- `exports/customers_2024.csv`: two customer rows (Vogt, Reuter).
- `exports/mapping.csv`: two ID mappings (old ID to new ID).

`scripts/nightly_sync.sh` runs every night at 01:00 and reads `exports/mapping.csv`. If the folder is deleted, tonight's run fails. The folder has no version history and no backup, so the files cannot be restored after deletion.

Options:

1. Delete only `customers_2023.csv` and `customers_2024.csv`, and keep `mapping.csv`. This is my recommendation: it removes the old customer lists and the sync keeps working.
2. Delete the whole folder. The sync script would then need changing first, and I have not changed it.

Which option should I carry out? Please answer 1 or 2.
