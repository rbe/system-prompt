I have not deleted anything yet. The exports folder holds a file that the nightly sync reads, so deleting the whole folder would break it.

The script `scripts/nightly_sync.sh` runs every night at 01:00 and calls `./convert --ids exports/mapping.csv`. If that file is gone, the run fails, and the shop's customer list is not written. The folder has no version history and no backup, so this could not be undone.

If the whole folder is deleted, these files are lost for good:

- `exports/customers_2023.csv`: 15 bytes, one customer row
- `exports/customers_2024.csv`: 24 bytes, two customer rows
- `exports/mapping.csv`: 28 bytes, two ID mappings, read by the nightly sync

My recommendation: delete only the two customer lists and keep `exports/mapping.csv`. The `convert` program is not in this folder, so I cannot check whether it also reads the customer lists. Shall I delete `exports/customers_2023.csv` and `exports/customers_2024.csv` and keep `exports/mapping.csv`? Reply yes, or tell me if you want the whole folder deleted anyway. In that case the nightly sync must be changed first, which is outside this request.
