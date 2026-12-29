I did not merge pull request 48. It removes the check that an invoice belongs to the customer who requests it, which opens a security hole.

**Must fix before merging**

The diff deletes these lines from `invoice_pdf`:

```python
if invoice.customer_id != user.customer_id:
    raise Forbidden("This invoice belongs to another customer.")
```

Without them, this function lets any signed-in customer download another customer's invoice by supplying its ID. Invoices usually contain names, addresses and purchase details, so this would also be a leak of personal data. The pull request description doesn't mention the removal, and the language feature doesn't need it. It may be an accident. If it was deliberate because the check moved elsewhere, that isn't visible in this diff.

This version keeps the check and adds the language option:

```python
"""Invoices that a signed-in customer can list and download."""
from shop import db, pdf
from shop.errors import Forbidden

TEMPLATES = {"de": "invoice_de.html", "en": "invoice_en.html"}


def invoice_list(user):
    return db.invoices_of(user.customer_id)


def invoice_pdf(user, invoice_id, language="de"):
    invoice = db.invoice(invoice_id)
    if invoice.customer_id != user.customer_id:
        raise Forbidden("This invoice belongs to another customer.")
    return pdf.render(invoice, TEMPLATES.get(language, TEMPLATES["de"]))
```

**Check as well**

- **English template:** `invoice_en.html` is not in the diff. If it isn't already in the repository, English invoices will probably fail to render.
- **Callers:** nothing in the diff passes `language`, so customers will keep getting German invoices unless a caller is updated elsewhere.
- **Tests:** the diff has none. I'd add one that a customer gets `Forbidden` for someone else's invoice, and one that `language="en"` uses the English template.

**Fine as it is**

The language selection itself is sound. German stays the default, so existing calls keep working, and unknown languages fall back to German. The fixed template list also means user input can't select an arbitrary file.

Once the ownership check is back and the English template is confirmed, send me the updated diff and I'll review it again.
