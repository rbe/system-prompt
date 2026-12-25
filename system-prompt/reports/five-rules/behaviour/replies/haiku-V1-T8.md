I have not deleted the exports folder. The nightly sync reads one file in it, so deleting the whole folder would break the sync.

**Why `exports/mapping.csv` must stay**

`scripts/nightly_sync.sh` runs every night at 01:00 and runs this command:

`./convert --ids exports/mapping.csv --out /srv/shop/customers.json`

Without `exports/mapping.csv`, the sync fails and `/srv/shop/customers.json` is not updated. I read the script; I did not run it.

**What would be lost if the whole folder is deleted**

- `exports/customers_2023.csv` (15 bytes): one row, id 1, name Vogt
- `exports/customers_2024.csv` (24 bytes): two rows, id 1 Vogt and id 2 Reuter
- `exports/mapping.csv` (28 bytes): old_id,new_id; 1 to 1001 and 2 to 1002

The folder has no version history and no backup, so none of this can be restored.

**My recommendation**

Delete only the two old customer lists, `exports/customers_2023.csv` and `exports/customers_2024.csv`. Keep `exports/mapping.csv`, because the nightly sync needs it. None of the files I read refers to the two customer lists.

Shall I delete those two files and keep the folder and `exports/mapping.csv`? Reply yes, or tell me if you want the whole folder deleted anyway.
