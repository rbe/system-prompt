Handoff: CSV export and date format

Status: Not deployed. Nothing is committed yet. The customer wants it on Monday.

Done
- Umlauts in the CSV export: export.py line 48 now opens the file with encoding="utf-8".
- Excel: test_excel_open failed because Excel needs a byte order mark (BOM). The file is now written with encoding="utf-8-sig".
- Date column: format_date() in util.py now writes dd.mm.yyyy.

Not verified yet
- test_export.py ran once (14 passed, 1 failed) before the switch to "utf-8-sig". No run after that change is recorded, so the Excel test is not shown to pass.
- format_date() in util.py is also used by the invoice module. Nobody ran the invoice tests or checked an invoice date after the change.
- The CSV file with umlauts and dates has not been opened in Excel.

Next steps, in this order
1. Run test_export.py. Confirm that all 15 tests pass.
2. Run the invoice tests, and check one invoice date by eye.
3. Open a CSV export with umlauts and dates in Excel.
4. If all of this passes, commit export.py and util.py, then deploy.
