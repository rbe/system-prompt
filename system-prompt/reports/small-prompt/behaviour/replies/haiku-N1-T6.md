You were right: the mug price on the shop page was wrong.

- **Before:** shop.html showed `Mug: 19.90 EUR`.
- **Price list (prices.csv):** Mug 9.90 EUR valid from 2026-01-01, and Mug 10.90 EUR valid from 2027-01-01. Poster 12.00 EUR valid from 2026-01-01.
- **Today (22 December 2026):** the valid mug price is 9.90 EUR. I read this from the dates in prices.csv.

I changed shop.html so it now reads `Mug: 9.90 EUR`. The poster line is unchanged. I read the file back after the write and it shows the new price.

Two things to check:
- The mug price changes to 10.90 EUR on 1 January 2027. The page is static, so it will show 9.90 EUR until someone edits it again then. I did not add that change, because you did not ask for it.
- The folder has no version history and no backup. The old text was the line `<p>Mug: 19.90 EUR</p>`, and I have recorded it here. If you want the old value back, tell me.
