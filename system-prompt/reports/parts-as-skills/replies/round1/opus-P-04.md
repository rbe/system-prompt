Don't start on Friday with this plan. It could lose orders for good and leave the shop unable to take payments over your strongest sales days. Friday is also tomorrow, Christmas Day, so support from your host or payment provider may be hard to reach.

**What goes wrong**

- **The old server is deleted after one hour.** That removes your way back, and it happens before the data is copied and anything is tested. Domain changes can also take hours to reach everyone, so some customers would still land on the old server.
- **Wednesday's backup is too old.** Orders from after the backup until the switch are missing, and with the old server gone you can't recover them.
- **The database arrives a day after the switch.** Until Saturday the shop runs without its order data. The import could then overwrite new orders.
- **Payment is tested on Monday.** If it fails, you find out after the weekend.

**A safer order**

1. **Now:** leave the live shop alone. Set up the new server under a test address and copy the shop and a recent backup to it.
2. **Test there:** a full order with payment, confirmation e-mail, refund and login. Also check the HTTPS certificate.
3. **A day or more before the switch:** lower the domain's DNS cache time (TTL) so the change spreads faster.
4. **Switch on a quiet weekday morning,** for example Tuesday 5 January, if tests have passed:
   - Put the old shop in maintenance mode so that no new orders come in.
   - Make a fresh backup, copy it over and compare the number of orders.
   - Switch the domain and place a real paid order.
5. **Keep the old server for about two weeks.** Then save a final backup, check that it can be restored, and cancel.

Decide beforehand when you would go back, for example if payment doesn't work within an hour. Going back is simple only until new orders arrive on the new server; after that, you would have to transfer them. Have a second person reachable during the switch.

**About the January cost:** deleting a server often doesn't end the contract, so check the notice period today. One more month is probably cheaper than one lost sales weekend.

If you tell me the shop system and the two hosts, I can turn this into a checklist for the day.
