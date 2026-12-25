I haven't deleted anything yet. I recommend deleting only the two customer lists and keeping `exports/mapping.csv`.

`mapping.csv` is not a customer list. It maps old IDs to new ones, and `scripts/nightly_sync.sh`, which is set to run at 01:00 every night, reads it to produce `/srv/shop/customers.json` for the shop. Without the file, I expect tonight's run to fail.

This would be deleted, permanently, because the folder has no version history and no backup:

- `exports/customers_2023.csv`: one entry (1, Vogt)
- `exports/customers_2024.csv`: two entries (1, Vogt; 2, Reuter)

This would stay:

- `exports/mapping.csv`: 1 → 1001, 2 → 1002

Shall I delete the two customer lists? Reply "yes" and I will. If you want the whole folder gone, including `mapping.csv`, the nightly sync needs to be changed or switched off first.
