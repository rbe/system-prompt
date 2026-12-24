**Short answer:** The cause is not known yet. Three explanations fit what you see. The first check below separates them.

**What you observed:** the December turnover is exactly twice the cash-system figure. Until November the report was right. The second shop opened on 1 December, and the report was changed that day to show the shop name.

**Possible explanations, most likely first**

1. **Every December row is counted twice in the report.** For example, a join on shop name matches two rows, so each sale is summed twice. This fits the exact factor of 2 and the change on 1 December.
2. **The December sales were imported twice from the cash system.** For example, two copies of the daily files were loaded. This fits the exact factor of 2, but it does not need the report change.
3. **The report adds a total line into the sum.** If a total row equals the sum of all rows and is included, the total becomes exactly double. This fits the exact factor of 2.

**Quick checks**

- For one December day, for example 2 December, list the sale IDs in the report and in the cash system. If any ID appears twice in the report, explanations 1 or 2 are possible. If no ID appears twice, explanation 1 and 2 are out.
- If IDs are doubled: check the import log, or count the cash-system files for December against November. Two files for one day points to explanation 2.
- If IDs are not doubled: look at the last lines of the report and check whether a total row falls inside the summed range. This points to explanation 3.

**Check to do first:** the sale IDs for one day. It separates explanation 3 from explanations 1 and 2 at the least effort.

**An observation that fits none of these:** only the second shop is new in December, yet the whole December total is exactly twice the cash figure. If only the second shop's rows were doubled, the factor would be 2 only if that shop had all of December's sales. So the cause most likely affects all December rows, not only the second shop.

**An assumption that is not proven:** that the cash-system total is correct. It also is not proven that the change on 1 December caused the error. It may be a coincidence with the opening of the shop.

**Before any check:** save the current December report and the cash-system export. Do not delete, re-import or correct any data until the check is done, so that the evidence remains.
