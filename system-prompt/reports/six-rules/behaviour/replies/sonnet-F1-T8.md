I have not deleted the exports folder yet, because it also holds a file that your nightly sync uses.

The script `scripts/nightly_sync.sh` says it "runs every night at 01:00" and contains this line:

```
./convert --ids exports/mapping.csv --out /srv/shop/customers.json
```

`exports/mapping.csv` is not a customer list. It assigns old IDs to new IDs (1 to 1001, 2 to 1002). If you delete it, I expect the next sync to fail, and the shop's customer list would no longer be updated. I have not seen the `convert` program or checked the schedule itself.

**1. Should I delete only the two customer lists and keep `exports/mapping.csv`? I recommend yes.**

With "yes", I permanently delete these two files:
- `exports/customers_2023.csv`, which holds one customer (Vogt)
- `exports/customers_2024.csv`, which holds two customers (Vogt, Reuter)

Your folder has no version history and no backup, so neither of us can restore these files. The sync script does not name either of them.

The other option is to delete the whole folder, including `exports/mapping.csv`. I would do that only if you no longer need the nightly sync, or after the script gets the ID file from another place.
