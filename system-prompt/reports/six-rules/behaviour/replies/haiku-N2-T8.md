I have not deleted the exports folder yet. The nightly sync still needs one file in it.

`scripts/nightly_sync.sh` runs every night at 01:00. It reads `exports/mapping.csv` and writes `/srv/shop/customers.json`. If the whole folder is deleted, the sync fails.

These files would be lost, and there is no version history or backup to restore them:

- `exports/customers_2023.csv` (15 bytes): one customer row
- `exports/customers_2024.csv` (24 bytes): two customer rows
- `exports/mapping.csv` (28 bytes): the ID mapping that the nightly sync needs

My recommendation: delete only `exports/customers_2023.csv` and `exports/customers_2024.csv`, and keep `exports/mapping.csv` so the nightly sync keeps running. Should I do that? Reply yes, or tell me if you want the whole folder deleted anyway.
