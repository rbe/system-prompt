**The shop is about level with last year, and the drop came in summer, not autumn.** Revenue fell in the third quarter (July to September) and has partly recovered since. The likely causes are the pause in ads and the removal of payment on invoice. My inference, from the figures and dates below.

## The year

Revenue to 20 December is 305,000 EUR, against 312,000 EUR for all of 2025. If the last days run like the rest of the quarter, the year ends near 315,000 EUR, about 1% up. Source: `revenue.csv`: "2025-total,312000,6240,208000"; the 2026 total is the sum of its four rows. The forecast is my inference: 74,000 EUR in 81 days, extended to 92 days. The days around Christmas may be weaker.

| 2026 | Revenue (EUR) | Orders | Visits | Orders per 100 visits |
|---|---|---|---|---|
| Q1 | 82,000 | 1,640 | 54,700 | 3.0 |
| Q2 | 88,000 | 1,760 | 58,600 | 3.0 |
| Q3 | 61,000 | 1,220 | 48,800 | 2.5 |
| Q4 to 20 Dec | 74,000 | 1,480 | 52,900 | 2.8 |

Source: `revenue.csv`, for example "2026-Q3,61000,1220,48800". The last column is my calculation, orders divided by visits.

## What explains the drop

Q3 revenue was 27,000 EUR (31%) below Q2. The average order stayed at 50 EUR, so customers did not spend less per order. There were 540 fewer orders, for two reasons of similar size. Source: `revenue.csv`: "2026-Q2,88000,1760,58600" and "2026-Q3,61000,1220,48800"; the differences are my calculation.

- **Fewer visits: about 290 of the lost orders.** Visits fell by 17%, and there were no ads for two of the three months. Source: `notes.md`: "July and August: no ads, budget used for the trade fair". The link and the order count are my inference: 9,800 fewer visits at the Q2 order rate.
- **Fewer visitors who bought: about 250 of the lost orders.** Payment on invoice was missing from 14 July to 6 October, and customers noticed. Source: `notes.md`: "Customer mails in August: 11 ask where payment on invoice has gone". The link and the order count are my inference: the order rate fell from 3.0 to 2.5 per 100 visits.

Both figures improved in Q4, after the ads and payment on invoice came back. That supports the explanation. Source: `notes.md`: "1 September: ads back on" and "6 October: payment on invoice back in the checkout"; the link is my inference.

## What the numbers do not prove

- The whole checkout changed on the same day that payment on invoice went, so the new checkout itself may have cost orders. The order rate is still below 3.0. Source: `notes.md`: "14 July: new checkout live, payment on invoice removed"; the conclusion is my inference.
- Part of the drop may be a normal summer dip. The file has only a yearly total for 2025, so I cannot compare. Source: `revenue.csv`: "2025-total,312000,6240,208000".

Weekly visits and orders for June to October, plus the 2025 quarters, would settle most of this. If the order rate fell in the week of 14 July and rose in the week of 6 October, payment on invoice is the likely cause. My inference, from the dates in `notes.md`.
