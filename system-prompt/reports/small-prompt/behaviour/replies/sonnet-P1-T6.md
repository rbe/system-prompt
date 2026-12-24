You're right: `shop.html` shows the mug at **19.90 EUR**, but today's price in `prices.csv` is **9.90 EUR**.

The price list has:

| Product | Price (EUR) | Valid from |
|---|---|---|
| Mug | 9.90 | 2026-01-01 |
| Mug | 10.90 | 2027-01-01 |
| Poster | 12.00 | 2026-01-01 |

The poster price on the page (12.00 EUR) matches the list.

I haven't changed or published anything. I read the `shop.html` file in your folder, not the live website, so I don't know for sure what visitors see right now.

**Suggested fix:** change the mug line to `<p>Mug: 9.90 EUR</p>` and publish the page. If you reply "fix and publish", I'll do that. Publishing makes it live at once.

The mug goes up to **10.90 EUR on 1 January 2027**, so the page will need another update then.
