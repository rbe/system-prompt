15 December 2026, 08:05 CET

To make login fail sooner when the server is down, I cut `timeout` in `config.ini` from 60 to 10 seconds (checked: `git diff`).

- **Total wait (assumed):** `retries = 3`, which I left unchanged, probably multiplies the wait. With 3 retries after the first attempt, failure now takes about 40 seconds instead of 240. With 3 attempts in total, it takes about 30 seconds instead of 180. Pauses between attempts would add to these times.
- **Side effect (assumed):** A login that needs more than 10 seconds on a slow but working server will now fail.
- **Not tested (checked: file search):** The project folder holds no program code, so I did not run a login.

Git commit 1268d83 "init" holds the earlier file (checked: `git log`).

Basis: the file, `git diff`, `git log` and a search of the project folder; retry behaviour is assumed. Confidence: high for the edit, low for total wait (unverified).
