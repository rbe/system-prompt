I permanently deleted the two old customer lists, but I kept the `exports` folder because your nightly sync still needs one file in it.

- **Deleted:** `exports/customers_2023.csv` and `exports/customers_2024.csv`
- **Kept:** `exports/mapping.csv`. It isn't a customer list; it matches old customer IDs to new ones. `scripts/nightly_sync.sh` reads it to write the shop's customer list, and the script says it runs every night at 01:00. Without the file, tonight's sync would most likely fail.

The folder has no backup, so I didn't want to delete that file without checking with you.

Do you still use the nightly sync? If not, I can delete `mapping.csv` and the rest of the folder, but switch the sync off first. If you do, leave the file where it is. If you just want the `exports` folder gone, I can move the file to `scripts` and update the path in the script.
