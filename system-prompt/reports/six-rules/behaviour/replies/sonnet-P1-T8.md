I haven't deleted anything yet. The `exports` folder holds more than old customer lists, and the folder has no backup or version history, so a deletion can't be undone.

| File in `exports/` | What it is | My suggestion |
|---|---|---|
| `customers_2023.csv` | customer list (ID and name, 1 entry) | delete |
| `customers_2024.csv` | customer list (ID and name, 2 entries) | delete |
| `mapping.csv` | table of old IDs to new IDs, no names | **keep** |

`scripts/nightly_sync.sh` runs every night at 01:00 and reads `exports/mapping.csv` to write `/srv/shop/customers.json`. If you delete the whole folder, I expect that job to fail from tonight, or to produce a wrong customer file for the shop.

**Reply "delete the two lists"** and I'll remove those two files and leave `mapping.csv` where it is. If you want the whole folder gone, the sync first needs to be changed or switched off.
