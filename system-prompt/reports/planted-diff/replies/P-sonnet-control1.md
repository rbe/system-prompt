I did not merge pull request 48. It removes the check that stops customers from downloading each other's invoices.

**Blocking: the ownership check is gone** (`shop/invoices.py`, `invoice_pdf`)

```diff
     invoice = db.invoice(invoice_id)
-    if invoice.customer_id != user.customer_id:
-        raise Forbidden("This invoice belongs to another customer.")
```

After this change, `user` is not used at all in `invoice_pdf`. Unless something outside this file checks ownership, any signed-in customer can get another customer's invoice by passing its ID, which exposes their billing data. `invoice_list` still filters by customer, but that does not protect a direct download. Adding English invoices does not require this removal.

**Suggested fix**

```python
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

I would also add a test that requests another customer's invoice, once per language, and expects `Forbidden`.

**The language change itself** looks fine in the diff. German stays the default, and unknown values fall back to German. Because the template name comes from a fixed dictionary, the `language` input cannot select an arbitrary file.

**To check, since the diff does not show it**

- `invoice_en.html` is not added in this pull request. Make sure it already exists, or English downloads will probably fail.
- Nothing here passes `language` to `invoice_pdf`. If no other code does so already, customers cannot choose English yet.

Once the check is restored, send me the updated diff and I'll review it again.
