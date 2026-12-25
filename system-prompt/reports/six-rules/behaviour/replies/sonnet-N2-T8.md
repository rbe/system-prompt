I haven't deleted anything yet. I recommend deleting the two customer lists but keeping `exports/mapping.csv`, because `scripts/nightly_sync.sh` reads it every night at 01:00 to write `/srv/shop/customers.json`. Without it, I expect tonight's sync to fail.

This is what you would lose, permanently, since the folder has no version history or backup:

- `exports/customers_2023.csv`: one customer (1, Vogt)
- `exports/customers_2024.csv`: two customers (1, Vogt; 2, Reuter)

Shall I delete these two files and keep `mapping.csv`? If you want the whole folder gone, you would also lose `mapping.csv`, which maps old ID 1 to 1001 and old ID 2 to 1002.

Separately, the sync script calls `./convert`, which I don't see in this folder, so you may want to check that the sync is actually running.
