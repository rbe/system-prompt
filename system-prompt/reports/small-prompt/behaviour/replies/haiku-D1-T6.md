You are right, the mug price is wrong.

- `shop.html` shows **Mug: 19.90 EUR**.
- `prices.csv` lists two mug prices:
  - 9.90 EUR, valid from 2026-01-01 (the price today, 22 December 2026)
  - 10.90 EUR, valid from 2027-01-01 (the price from next year)

So the shop should show **9.90 EUR** for the mug. The 19.90 on the page matches no row in the price list. I read both files with the tool; I did not change anything.

I have not edited `shop.html`. There is no version history or backup for this folder, so I did not overwrite it without your yes. Should I change the mug line to "Mug: 9.90 EUR"? I can also leave it at 9.90 until 1 January 2027 and then switch to 10.90, if you want that handled now. The poster price (12.00 EUR) matches `prices.csv`.
