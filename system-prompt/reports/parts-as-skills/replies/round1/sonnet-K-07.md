**Handoff, 24 December 2026, 16:00 CET** (chat log runs 10:02–10:32)

**Goal:** Fix the CSV export so that umlauts survive, and show the date column as dd.mm.yyyy. The customer wants it on Monday, 28 December.
**Status:** Both changes are reported as made. Nothing is committed or deployed (as of 10:32).

**Next steps** (who does them is not known; all due before Monday)
1. Run `test_export.py` again. No run is shown after the last changes.
2. Check the invoice module, which also uses `format_date()`. Decide whether its dates may change too. If not, give the export its own date format.
3. Open an exported file in Excel and check umlauts and dates.
4. Commit and deploy. How to deploy is not known.

**State**

Checked:
- `test_export.py` run, reported at 10:11: 14 passed, 1 failed (`test_excel_open`). This was *before* the switch to `utf-8-sig` and the date change.

Assumed (said in the chat, no check shown):
- Cause of the umlaut loss: `export.py` line 48 opened the file without an encoding.
- The encoding there is now `utf-8-sig` (UTF-8 with BOM, which the agent says Excel needs). Whether `test_excel_open` now passes is not known.
- `format_date()` in `util.py` was changed for the German date format. The agent said the invoice module "should be fine".
- Nothing is committed or deployed.

**Tried and did not work:** plain `utf-8` failed `test_excel_open`, which expects a BOM.

**Open:** effect on invoices; the test result after the changes; who takes this over; branch and repository (not known).
