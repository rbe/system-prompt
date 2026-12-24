**Handoff, Thursday 24 December 2026**

**State: nothing is committed or deployed.** The customer wants it on Monday (28 December).

**Task**
1. The CSV export loses umlauts.
2. The date column should be in German format (dd.mm.yyyy).

**Changes so far**
- `export.py`, line 48: the file was opened without an encoding. It now uses `utf-8-sig` (with BOM, which Excel needs).
- `util.py`, `format_date()`: changed for the German date format.

**Test status**
- With `utf-8`, `test_export.py` gave 14 passed, 1 failed (`test_excel_open`, which expects a BOM).
- After the switch to `utf-8-sig`, no test run is recorded.
- No test run is recorded after the date change either.

**Open risk**
`format_date()` is also used by the invoice module. "Should be fine" was an assumption; it was not checked. This change may alter the date format on invoices.

**Next steps**
1. Run `test_export.py`.
2. Check every caller of `format_date()`, especially in the invoice module, and run its tests. If invoices need the old format, give the export its own formatting and restore `format_date()`.
3. Open an exported file in Excel and check the umlauts and the date column.
4. Commit.
5. Deploy in time for Monday. The log does not say how or by whom.
