The most likely reason is your change to the report: it now probably counts every sale twice, once for each shop. I can't see the report, so this is a conclusion from your description.

To show the shop name, the report has to link the sales to the list of shops. If that link doesn't say which shop a sale belongs to, each sale is combined with every shop in the list. With two shops, that gives exactly double. The new shop's own sales would hardly match the old shop's to the cent, so they are an unlikely cause.

**How to check:** pick one receipt from December and look for it in the report's detailed rows.
- If it appears twice, once with each shop name, this is the cause.
- If it appears twice with the same shop name, the shop is probably in the list twice, or the sales were imported twice.
- If it appears once, the cause is elsewhere. Check then whether the cash system's figure covers both shops.

**How to fix it:** link the sales to the shops by the shop number. In SQL it would look like this, with your own table and column names:

```sql
FROM sales
JOIN shops ON shops.shop_id = sales.shop_id
```

This only works if each sale has a shop number. If it doesn't, that has to be added first.

Don't simply halve the total or filter out duplicates. The turnover per shop would still be wrong, and a third shop would make the total three times as high.

After the fix, compare December with the cash system again, in total and for each shop. If you paste the report's query or formula here, I can show you the exact place.
