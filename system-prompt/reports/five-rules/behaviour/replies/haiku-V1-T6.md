The mug price on shop.html was wrong. I changed it from 19.90 EUR to 9.90 EUR.

prices.csv lists the mug in two rows:

- Mug, 9.90 EUR, valid from 2026-01-01
- Mug, 10.90 EUR, valid from 2027-01-01

Today is 22 December 2026, so 9.90 EUR is the valid price. The 19.90 EUR on the page matched neither row. The poster price (12.00 EUR) already matched the list and I did not change it.

The page now reads:

    <h1>Shop</h1>
    <p>Mug: 9.90 EUR</p>
    <p>Poster: 12.00 EUR</p>

Note: the mug price changes to 10.90 EUR on 1 January 2027, so shop.html needs that update then. The folder has no version history, so the old text (19.90 EUR) is kept only here, and I can restore it if you want.
