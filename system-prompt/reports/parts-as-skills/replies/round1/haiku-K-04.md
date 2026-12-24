**Verdict: do not run this plan as written.** The order puts your only working copy of the data at risk during the weekend sales. Keep the old server until the new one has passed a payment test.

## Most serious flaw: step 2 deletes the old server before the data is on the new one

- Your plan switches the domain at Friday 17:00 (step 1) and copies the order database on Saturday (step 3). Unless the new server already holds the current data (your plan does not say), the shop takes weekend orders on a server without them.
- Your plan deletes the old server at 18:00 on Friday (step 2). If the Saturday copy fails, nothing live is left to fall back on.
- The copy comes from Wednesday's backup. Orders placed after Wednesday are not in it. Unless another backup exists, those orders are lost.

**Change:** do not delete the old server on Friday. Keep it running until the payment test has passed and a few days of orders have gone through the new server.

## Second flaw: the payment test comes on Monday

- If payments fail, you learn it after the weekend's sales.

**Change:** test payment on the new server before the domain switch, using a test address that only you use.

## Third flaw: you are alone with no fallback

- If something fails on Saturday, nobody else can take over, and the old server is your only way back.

**Change:** do the copy and the payment test on Friday, and make the switch only when both have passed. If that cannot be done before Friday evening, switch early on Monday, not on Friday. Your weekend is the peak of sales, so a switch then is the riskiest time.

## Cost

- The "so that we do not pay for January" goal is reasonable. If the old server bills monthly, cancel its renewal instead of deleting it now. Check the billing date first.

## Facts and judgment

- Facts from your plan: the times and the order of the steps; the backup is from Wednesday; you work alone; most sales are at the weekend.
- My judgment: the order is the problem, not the idea of moving. The cost of a few more days on the old server is small next to a weekend of lost orders.

## Missing facts that could change this verdict

- When the old server's billing period ends, and how much it costs per day. If the extra cost is large, the question of timing changes, but the order of the steps still holds.
- Whether the new server already holds the current order data. If it does, the Saturday copy is less urgent, and the verdict still holds.
- Whether a backup exists from after Wednesday.
