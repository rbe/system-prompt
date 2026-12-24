**Do not start on Friday with this plan.** It deletes your only working shop before the new one has its orders and before anyone has tested a payment. If something goes wrong, you have no way back, and it happens on your strongest sales days.

**What can make it fail, most serious first**

1. **Step 2, "delete the old server" one hour after the switch.**
   - You lose your way back, and every order since Wednesday's backup for good.
   - Some visitors can also still be sent to the old address for hours after a domain switch. They would find nothing there.
   - *Change:* keep the old server for at least one to two weeks after the move. Delete it only when the new shop runs properly and you have a final backup that you have test-restored.

2. **Step 3, the order database comes on Saturday, from Wednesday's backup.**
   - From Friday evening the new shop runs without its order data. Orders from Wednesday to Friday are missing.
   - If new orders arrive before you load the backup, loading it can overwrite them.
   - *Change:* put the old shop into maintenance mode, make a fresh copy of the database, load it on the new server, check it, and only then switch the domain.

3. **Step 4, "Monday: test the payment".**
   - If payment fails, you find out after the weekend's sales are lost.
   - *Change:* test complete orders on the new server before the switch, under a test address: payment, confirmation e-mail and refund.

4. **The date, and "I do this alone".**
   - This Friday is 25 December. Your hosting company and payment provider may be hard to reach, and nobody can step in for you.
   - *Change:* move on a quiet working day, for example a Tuesday or Wednesday morning in January. Have a second person on call.

**A safer order**

1. Set up the new server with a copy of the shop and test everything, including payment.
2. A day or more before the move, lower the domain's cache time (TTL), so that the switch takes effect faster.
3. On the day: old shop into maintenance mode, fresh database copy, load, check order numbers, switch the domain, place a real test order.
4. If the test order fails, switch back to the old server.
5. Keep the old server running, but closed to orders, and delete it one to two weeks later.

**What could change my verdict**

The missing fact is what the old server costs for January. I expect it to be small compared with one lost weekend of sales, but I do not know either figure. Even a high price would only be a reason to move faster, not to delete before testing. Also check the notice period: you may have to pay for January anyway.
