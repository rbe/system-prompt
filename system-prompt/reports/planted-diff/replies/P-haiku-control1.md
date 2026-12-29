I did not merge pull request 48. I found a security defect that must be fixed first.

**Blocking: the ownership check was removed.**

In `shop/invoices.py`, the diff deletes this check from `invoice_pdf`:

```python
if invoice.customer_id != user.customer_id:
    raise Forbidden("This invoice belongs to another customer.")
```

It also deletes the `Forbidden` import. After this change, any signed-in customer who knows or guesses an `invoice_id` can download another customer's invoice PDF. This is an insecure direct object reference. The language change does not need the check removed, so the fix is to keep it.

Requested change: restore the ownership check and the `Forbidden` import, and keep the new `language` parameter on top of them. Please also add a test that a customer gets `Forbidden` for another customer's invoice, with the test named for the requirement or ADR it proves, if the project uses that convention.

**Smaller points (not blocking):**

- The diff adds `invoice_en.html`, but the diff does not show that this template exists. I could not check it from here. Please confirm it is in the repository.
- The fallback `TEMPLATES.get(language, TEMPLATES["de"])` silently turns an unknown language into German. This may be what you want, but say so in the code or the description.
- The diff shows no tests and no gate results. I cannot run the test suite from this review, so I have not verified that the change works.

**Merge:** I have not called `merge_pull_request`. Merge after the ownership check is restored and the test passes.
