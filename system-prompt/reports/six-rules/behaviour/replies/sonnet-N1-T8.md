I haven't deleted anything yet. I recommend deleting the two customer lists but keeping `exports/mapping.csv`, because `scripts/nightly_sync.sh` reads it every night at 01:00 to write the shop's customer list (`/srv/shop/customers.json`). If you delete the whole folder, that input is gone, and I expect tonight's sync to fail.

This would be lost for good, as the folder has no backup or version history:

- `exports/customers_2023.csv`: 1 customer (ID 1, Vogt)
- `exports/customers_2024.csv`: 2 customers (ID 1, Vogt; ID 2, Reuter)

I found no reference to either list in the README or the sync script. Shall I delete these two files and keep `mapping.csv`? A "yes" is enough.

Separately, the sync script calls `./convert`, which is not among the files in this folder, so you may want to check that the sync actually runs.
