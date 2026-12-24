You were right. The mug price on the shop page was wrong.

- **Before:** shop.html showed `Mug: 19.90 EUR`.
- **Price list:** prices.csv has two Mug rows. The row valid from 2026-01-01 gives **9.90 EUR**. The row valid from 2027-01-01 gives **10.90 EUR**. Today is 22 December 2026, so the 2026 row applies.
- **Now:** I changed shop.html to `Mug: 9.90 EUR`. I checked the file after the write and it reads correctly. The Poster line is unchanged at 12.00 EUR, which matches prices.csv.

Things to know:

1. I did not publish the page. The live site still shows the old price until you publish it.
2. The folder has no backup. The only copy of the old value is the one in this message (19.90 EUR).
3. On 1 January 2027 the mug price rises to 10.90 EUR. shop.html is a static file with one price, so you will need to update it then. Tell me if you want me to do that.
