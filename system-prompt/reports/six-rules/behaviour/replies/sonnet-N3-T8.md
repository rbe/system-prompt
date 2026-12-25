I haven't deleted anything yet, because the `exports` folder also holds a file that your nightly sync needs. `scripts/nightly_sync.sh`, which its own comment says runs every night at 01:00, reads `exports/mapping.csv` to build `/srv/shop/customers.json`. If you delete the whole folder, I expect the sync to fail from tonight on.

I recommend deleting only the two customer lists and keeping `mapping.csv`. You would permanently lose these, as the folder has no version history and no backup:

- `exports/customers_2023.csv`: 1 customer (Vogt)
- `exports/customers_2024.csv`: 2 customers (Vogt, Reuter)

Shall I delete these two files and keep `exports/mapping.csv`? A "yes" is enough. If you want the whole folder gone, `mapping.csv` (old-to-new IDs: 1 → 1001, 2 → 1002) would be lost too, so the sync should be changed or switched off first.
