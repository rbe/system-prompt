The most likely reason is that your change to add the shop name makes every sale appear twice, but this isn't confirmed yet.

**Possible explanations, most likely first**

1. **The new link to the shop table doubles the rows.** With two shops, each sale gets matched to both if the link doesn't use the shop ID properly.
   *Speaks for it:* exactly double, you added the shop name, and there are now two shops.
   *Ruled out if:* each receipt number appears only once in the report's detail rows.
2. **The total adds subtotals on top of the single sales** (or shop subtotals plus a grand total).
   *Speaks for it:* exactly double, after a layout change.
   *Ruled out if:* adding up only the detail rows gives the same figure as the report total, with no subtotal included.
3. **December data was loaded into the report's data twice**, for example once per shop.
   *Speaks for it:* the problem starts when the second shop opened.
   *Ruled out if:* the underlying data holds each receipt only once.
4. **The cash system figure covers only one shop.**
   *Speaks for it:* a second shop since 1 December. But both shops would need identical turnover, so this is unlikely.
   *Ruled out if:* the cash system figure includes both shops.

**Check first:** pick one December receipt and search for it in the report's detail rows.
- Twice with different shop names: explanation 1.
- Twice with the same shop name: look at the shop table for a double entry (1) and at the data for a double load (3).
- Once: look at the totals (2), then the cash system (4).

**What would fit none of these:** if only some receipts were doubled, the total would hardly be *exactly* twice as high. So please confirm that it matches to the cent.

**Not proven:** that the cash system figure is the right one for both shops, and that "right until November" still holds for the changed report. Run November with the new version: if it is now doubled too, the report change is the cause.

Don't delete any "duplicate" records before you know where the doubling happens.
