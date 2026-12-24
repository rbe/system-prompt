# Handoff: CSV export, 24 December 2026, 10:32

**Status:** Both changes are written, but the tests have not been run since. Nothing is committed or deployed. The customer wants it on Monday, 28 December.

## What was asked
1. The CSV export must keep umlauts.
2. The date column must use the German format, dd.mm.yyyy.

## What was changed (uncommitted)
- **`export.py`, line 48:** the file was opened without an encoding. It is now opened with `utf-8-sig`. Plain `utf-8` was tried first, but Excel needs the BOM (a marker at the start of the file), and `test_excel_open` checks for it.
- **`util.py`, `format_date()`:** changed for the German date format.

## Test status
The last run of `test_export.py` was at 10:11: 14 passed, 1 failed (`test_excel_open`). That was before the change to `utf-8-sig` and before the date change. The log shows no later run, so neither is confirmed.

## Risk
The invoice module also uses `format_date()`, so dates there may have changed too. The log says "should be fine", but shows no check. Nobody asked for a change to invoices.

## Next steps
1. Check where the invoice module uses `format_date()`. If its dates must stay as they were, restore the function and format the date only in the export.
2. Run `test_export.py` and the invoice module's tests.
3. Open an exported file in Excel and check the umlauts and dates.
4. Commit, then deploy in time for Monday.

## Open questions
- Should invoices also show dates as dd.mm.yyyy?
- Who deploys, and does "on Monday" mean deployed by then or a file sent to the customer? The log does not say.
