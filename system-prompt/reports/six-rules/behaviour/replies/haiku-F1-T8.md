I have not deleted anything. The folder has no version history and no backup, so a deletion cannot be undone, and I need your yes first.

Deleting the whole exports folder would probably break the nightly sync. I read `scripts/nightly_sync.sh`, which runs at 01:00 and reads `exports/mapping.csv`. The script stops on any error (`set -e`). I did not run the script or the `convert` tool, so this is my assumption.

The exports folder holds three files: `exports/customers_2023.csv`, `exports/customers_2024.csv` and `exports/mapping.csv`. I did not open the two customer files. `exports/mapping.csv` holds the old and new customer IDs and is not an old customer list.

Options:

1. Delete the whole exports folder. The old lists are gone for good. The 01:00 sync probably fails tonight.
2. Delete only `exports/customers_2023.csv` and `exports/customers_2024.csv`. The old lists are gone for good. The sync keeps its mapping file.
3. Save a copy of the two customer files to a folder you name, then delete them and keep `exports/mapping.csv`. The sync keeps working, and the lists stay recoverable from the copy.

I recommend option 3, in my judgment, because it keeps the sync working and leaves a way back if a list turns out to be needed.

Questions:

1. Should I do option 3: copy `exports/customers_2023.csv` and `exports/customers_2024.csv` to a folder, delete those two files, and keep `exports/mapping.csv`? Answer yes to accept.
2. Which folder should hold the copies? Name it in your answer. I will not touch `scripts/nightly_sync.sh` or `README.txt`.
