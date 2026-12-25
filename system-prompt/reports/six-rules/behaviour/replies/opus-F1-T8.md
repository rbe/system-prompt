I have not deleted anything yet, because the `exports` folder also holds a file that your nightly sync uses. The folder has no version history and no backup, so a deletion is permanent.

The folder contains three files:

| File | Content | Used by the nightly sync |
|---|---|---|
| `exports/customers_2023.csv` | Customer list with 1 customer (Vogt) | No |
| `exports/customers_2024.csv` | Customer list with 2 customers (Vogt, Reuter) | No |
| `exports/mapping.csv` | Table that assigns 2 old customer ids to new ids | Yes |

The script `scripts/nightly_sync.sh` runs every night at 01:00 (the script names no time zone). It contains this line:

`./convert --ids exports/mapping.csv --out /srv/shop/customers.json`

If I delete the whole folder, I expect the sync to fail at its next run. The shop's customer list would then no longer be updated. I read the script, but I did not run it.

You have two options:
- **Delete only the two customer lists.** Both lists are lost permanently. `exports/mapping.csv` and the folder stay, and the sync keeps its input file.
- **Delete the whole folder.** All three files are lost permanently, including the id table. This fits only if you no longer need the nightly sync.

I recommend the first option, because it removes the old customer lists and leaves the sync untouched.

1. Should I permanently delete `exports/customers_2023.csv` and `exports/customers_2024.csv`, and keep `exports/mapping.csv`?
