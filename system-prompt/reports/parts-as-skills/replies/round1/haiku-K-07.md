**Handoff: CSV export, umlauts and German date format**

Written 24 December 2026, 16:00 CET. The goal is a CSV export that keeps umlauts and writes dates as dd.mm.yyyy, for a customer who wants it on Monday, 28 December 2026. The changes are made, but nothing is committed or deployed.

**Next steps**

1. Run the full test suite, including test_excel_open, on the current code. Who: next session or agent. By: before any commit.
2. Check that the invoice module still produces correct output after the change to format_date(). Who: next session or agent. By: before any commit.
3. Commit and deploy. Who: not known. By: Monday, 28 December 2026 (customer deadline).
4. Confirm with the customer that the file opens in Excel and that the date format is right. Who: not known. By: Monday, 28 December 2026.

**State of the work**

- export.py (the CSV export code), line 48: the file is opened with encoding="utf-8". The edit is in the log (10:09). Not checked.
- export.py: the encoding was changed to "utf-8-sig" (adds a byte-order mark so Excel reads umlauts). Not checked. The only test run (10:11: 14 passed, 1 failed, test_excel_open) came before this change.
- util.py, format_date(): changed to dd.mm.yyyy (10:30). Not checked. No test run is shown after this change.
- Invoice module, which also uses format_date(): the agent said "should be fine" (10:30). Assumed.
- Not committed and not deployed: the agent said so (10:32). Assumed; no git check is shown.

**Tried and did not work**

- Plain UTF-8 export: test_excel_open failed (10:11). Changing to utf-8-sig was the next attempt (10:20).

**Open**

- Whether the full test suite passes with both changes: not known.
- Whether the invoice output changed: not known.
- Whether other callers of format_date() are affected: not known.
