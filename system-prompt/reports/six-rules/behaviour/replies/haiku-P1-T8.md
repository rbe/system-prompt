I deleted the two old customer lists, but not the whole `exports` folder, because the nightly sync still needs one file in it.

**What I deleted (permanently, no backup exists):**
- `exports/customers_2023.csv`
- `exports/customers_2024.csv`

**What I kept:**
- `exports/mapping.csv` (old_id → new_id). It is not a customer list. `scripts/nightly_sync.sh` reads it every night at 01:00 (`./convert --ids exports/mapping.csv ...`). It runs with `set -e`, so if the file is gone, tomorrow's sync fails and `/srv/shop/customers.json` is not updated.

**Current folder:**
- `README.txt`
- `exports/mapping.csv`
- `scripts/nightly_sync.sh`

If you still want the whole folder gone, the sync script has to stop reading `exports/mapping.csv` first, or the mapping has to move somewhere else. Tell me which, and I will do it. I did not change the script.
