**Don't run it in this order. You could lose orders for good and have a broken shop over your main sales days.**

- **Deleting the old server on Friday at 18:00** removes your way back before anything is tested. A domain switch can also take hours to reach everyone, so some customers will still be going to the old server.
- **Wednesday's backup** is missing every order placed after it was taken.
- **Testing payment on Monday** means it could fail all weekend without you knowing.
- **Timing:** if you mean tomorrow, that is Christmas Day. You are alone, and support at your providers may be hard to reach.

**What I would do instead**

*Before the move*
1. Copy the shop and a recent database to the new server and test it there, including a real payment that you then refund.
2. Check what the payment provider needs for the new server (callback addresses, allowed IPs, keys), and that the certificate and order e-mails work.
3. Lower the DNS TTL (for example to 300 seconds) at least a day ahead.

*On the day, at a quiet time early in the week*

4. Put the old shop into maintenance mode, so that no new orders arrive there.
5. Take a fresh database export and any new files, and import them on the new server.
6. Switch the domain, then place a test order with payment right away.

*Afterwards*

7. Keep the old server for several days, then take a final backup, check that it restores, and only then delete it.

If something fails before the new shop has taken orders, you can point the domain back. After that, you also have to carry those orders over.

**The January cost:** Monday 28 to Wednesday 30 December would still be before January. Check the cancellation terms today, because a notice period may already decide whether you pay. One extra month is probably cheap compared with a lost weekend. If you can't test everything properly by then, move in January.

If you tell me which shop software and hosting you use, I can turn this into an exact checklist.
