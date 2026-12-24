I would not run the plan in this order. Steps 1 and 2 put the shop's weekend sales at risk, and the plan has no way back if something fails. I judge this only from your steps. I have not seen your server or your shop.

**The main problems**

1. **Step 2 deletes the old server before the data is on the new one.** Step 3 copies the database on Saturday. If the copy fails, the old server is already gone, and you have only the Wednesday backup.
2. **The Wednesday backup misses two days of orders.** Every order from Wednesday to Friday evening is lost unless you copy it from the old server first. Step 2 removes that option.
3. **Step 1 switches the domain before the database is on the new server.** From 17:00 on Friday, customers reach a shop that does not yet have the order data.
4. **Payment is tested on Monday, after the weekend.** If payment is broken, you lose the weekend's sales and may not know which orders failed.
5. **You do it alone, without a fallback.** If something breaks on Saturday, no one else can take over, and the old server no longer exists.
6. **The saving is small compared with the risk.** Deleting the old server on Friday saves only the fees until the end of the month, at most. Keep it until the new shop has run for a while.

If "I start on Friday" means you begin a new job that day, do not start this migration on your first day.

**A safer order**

1. **Now:** take a fresh backup of the database and the shop files. Check that you can restore it, for example on the new server.
2. **Before the move:** copy the database and files to the new server and restore them there. Test orders, stock, customer accounts and e-mails while the old server still runs. Test payment in the payment provider's test mode. If the provider allows it, also make one small real payment.
3. **One or two days before the switch:** lower the time-to-live (TTL) of the domain's DNS record, so that the change spreads quickly. Put the old TTL back afterwards.
4. **The switch:** choose a quiet time, not Friday evening and not the weekend, for example early on a Tuesday. If the shop has a maintenance mode, use it during the final copy, so that no order is lost. Take a fresh backup just before the switch.
5. **After the switch:** place a test order and a test payment on the live shop, and check that the order appears in the database.
6. **Keep the old server** for at least one or two weeks, as a fallback. Delete it only after you have a verified working backup on the new server.
7. **Have a rollback step ready:** write down what you will do if an order or a payment fails, and who you can call. Ideally, ask someone to be available on the switch day.
