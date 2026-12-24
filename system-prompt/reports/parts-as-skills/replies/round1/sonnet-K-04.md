**Don't run this plan as written.** It deletes your only known current copy of the shop's data before you have restored or tested anything, right before your busiest days.

1. **"Friday 18:00: delete the old server."** This is the worst step. If the old server holds the database, orders since Wednesday's backup are gone for good, and you have nothing to switch back to. Domain changes can also take hours to reach everyone, so some customers will still hit the old server. **Change:** keep the old server until the new one has run through at least one weekend and payments are confirmed. One extra month of fees is cheap compared with this.

2. **"Saturday: copy the order database from the backup of Wednesday."** You lose every order, customer and stock change from Wednesday's backup until the switch. Between Friday 17:00 and the import, the new shop runs without the data, and importing on Saturday may overwrite orders that came in overnight. **Change:** before switching, put the old shop into maintenance mode, take a fresh export, import it into the new server, and only then switch the domain.

3. **"Monday: test the payment."** If payment is broken, you find out after the weekend's sales are lost. **Change:** test a real order and refund on the new server before the switch (for example via a hosts-file entry). Check that the payment provider's callback address and the SSL certificate work there, along with order e-mails.

4. **"Friday 17:00", alone.** A fault shows up at peak time with nobody to help. **Change:** migrate on a quiet day, such as Monday or Tuesday evening.

**A better order:** set up and test the new server with a copy of the data → lower the DNS TTL a day or more ahead → on a quiet evening, maintenance mode, fresh export, import, check, switch → test payment at once → keep the old server, closed to orders, as a fallback. Note that once the new shop takes orders, switching back means carrying those orders over.

**What could change my verdict:** if the database lives on a separate service that both servers use, the data loss risk in points 1 and 2 would largely fall away. The early deletion and late payment test would still be wrong. Where is the database now?
