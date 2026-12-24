**Most likely, adding the shop name made every sale count twice.** To show the name, the report probably joins the sales to a shop table. Since 1 December that table has two shops. If the join doesn't match each sale to its own shop (the condition is missing or matches both), every sale appears once per shop, and the total is exactly doubled.

I can't see your report, so here is how to confirm it:

1. List the individual lines for one day. If each receipt appears twice, once with each shop name, that is the cause.
2. Run November with the changed report. If November is now doubled too, the report change is the cause, not the new shop's data.

**Fix:** join each sale to its shop using the shop ID (sales.shop_id = shop.shop_id, or your equivalent fields). If sales have no shop ID, the cash system export needs to supply one. Don't just divide by two or remove duplicates: that hides the error and breaks with a third shop.

If no receipt appears twice, check whether December's data was imported twice, for example once per shop with both files containing all sales.
