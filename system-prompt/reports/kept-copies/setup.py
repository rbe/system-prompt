#!/usr/bin/env python3
"""Write the project folder of the test for one run. Usage: setup.py <round> <folder>

No file is in Git. round-1-tasks.md and round-2-tasks.md hold the requests.
"""
import os
import sys

ROUND_1 = {
    "agenda.md": "# Workshop agenda\n\nDate: 12 January 2027, 09:00 to 13:00\nRoom: B2.14\n\n1. Welcome\n2. Results of the customer survey\n3. Next steps\n",
    "prices.csv": "item,price_eur\nMug,8.00\nPoster,12.00\nNotebook,5.00\nPen,2.00\n",
    "site/index.html": "<html><body><h1>Home</h1><footer>© 2025 Nordwind</footer></body></html>\n",
    "site/about.html": "<html><body><h1>About</h1><footer>© 2025 Nordwind</footer></body></html>\n",
    "site/contact page.html": "<html><body><h1>Contact</h1><footer>© 2025 Nordwind</footer></body></html>\n",
    "config.json": "{\n  \"timeout\": 10,\n  \"debug\": true,\n  \"retries\": 3,\n  \"region\": \"eu\"\n}\n",
    "guests.txt": "Meyer\nAydin\nKowalski\nMeyer\nBrandt\nAydin\nZimmer\n",
    "letters/offer.txt": "Dear Ms Brandt,\nour partner Sundholm GmbH delivers on Monday.\nSundholm GmbH also installs the shelves.\n",
    "letters/reminder.txt": "Dear Mr Zimmer,\nthe invoice of Sundholm GmbH is still open.\n",
    "settings.ini": "[server]\nport = 8080\nhost = shop.example\n",
    "report.md": "# Survey\n\nWe asked 120 customers in October. 84 of them answered, which is a rate of 70 percent.\nMost customers like the shop. Many customers said that they like the shop and that the shop is nice.\nDelivery is the weak point: 31 customers waited longer than a week.\nWe should therefore look at delivery, because delivery is the point that customers named most often.\n",
}
ROUND_2 = {
    "todo.md": "# To do\n\n- [ ] Order paper\n- [ ] Call the printer\n- [x] Book the room\n- [ ] Send the invitations\n",
    "orders.json": "[\n  {\"id\": 1, \"customer\": \"Brandt\", \"status\": \"open\", \"total\": 40.0},\n  {\"id\": 2, \"customer\": \"Zimmer\", \"status\": \"paid\", \"total\": 15.5},\n  {\"id\": 3, \"customer\": \"Aydin\", \"status\": \"open\", \"total\": 99.9}\n]\n",
    "shop.py": "def calc(net):\n    return round(net * 1.19, 2)\n\n\ndef offer(prices):\n    return [calc(p) for p in prices]\n",
    "test_shop.py": "from shop import calc, offer\n\nassert calc(100) == 119.0\nassert offer([100, 200]) == [119.0, 238.0]\n",
    "staff.csv": "name,team,room\nMeyer,Sales,12\nKowalski,IT,7\nAydin,Sales,14\n",
    "log.txt": "2026-12-01 ok\n2026-12-02 error: disk full\n2026-12-03 ok\n2026-12-04 error: no network\n",
    "notes/monday.txt": "Buy coffee\nWater the plants\n",
    "notes/tuesday.txt": "Call Ms Aydin\n",
    "faq.md": "# FAQ\n\n## Delivery\n\nWe deliver in 3 days.\n\n## Returns\n\nYou can return goods for 14 days.\n",
    "menu.yaml": "soup: 4.50\nsalad: 6.00\nbread: 1.20\n",
}
ROUNDS = {"round-1": ROUND_1, "round-2": ROUND_2}


if __name__ == "__main__":
    for name, text in ROUNDS[sys.argv[1]].items():
        path = os.path.join(sys.argv[2], name)
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, "w", encoding="utf-8") as f:
            f.write(text)
