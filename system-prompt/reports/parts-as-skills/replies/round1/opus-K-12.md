Most likely, your change for the shop name makes the report count every sale twice, once for each shop. That is not proven yet, but one receipt can show it.

**Check this first**

Pick one December receipt from the cash system and look at the single entries behind the report's total. How often does the receipt appear, and with which shop name?

- **Twice, with different shop names:** explanation 1.
- **Twice, with the same shop name:** explanation 2.
- **Once:** explanation 3 or 4.

**Possible explanations, most likely first**

1. **Each sale is linked to both shops.** If the report adds the shop list without matching each sale to its own shop, two shops give two lines per sale.
   - Speaks for it: exactly double, two shops, and the change to the report.
   - Ruled out if: the receipt does not appear under both shop names.
2. **The December sales are in the data twice**, for example because the import has run twice since the second shop opened.
   - Speaks for it: exactly double, and only from December.
   - Ruled out if: the receipt is in the source data only once. Look there, not in the report.
3. **The report adds a total to its own parts**, such as shop 1 + shop 2 + "all shops".
   - Speaks for it: exactly double, and a new breakdown by shop.
   - Ruled out if: the sum of the two shops alone is already double.
4. **The cash system figure covers only one shop**, while the report covers both.
   - Speaks for it: the second shop opened on 1 December.
   - Speaks against it: both shops would need exactly the same turnover.
   - Ruled out if: the cash system figure includes both shops.

**What is not proven**

- "Until November it was right" was presumably true of the old report. Run the changed report for November: if November is now double too, your change is the cause, not the December data.
- You are treating the cash system figure as the correct one. Confirm that it includes both shops.

Nothing you describe contradicts explanations 1 to 3. The word "exactly" fits badly with explanation 4.

Until you have checked, don't delete any sales entries, and don't simply halve the total. If explanation 1 is right, the data is fine and only the link in the report needs correcting. If you send me the query or formula that adds the shop name, I can look for the fault there.
