To make failed logins show sooner when the server is down, I cut `timeout` in `config.ini` from 60 to 10 seconds.

The file's comment describes this value as "seconds until a login attempt fails". I left `retries = 3` unchanged, so the total wait can still be longer than 10 seconds:

- If `retries = 3` means 3 extra attempts, my calculation gives up to 40 seconds, down from 240.
- If it means 3 attempts in total, the result is up to 30 seconds, down from 180.

Any pause between attempts would add to these times. In my judgment, lowering `retries` is the next step if this wait is still too long.

The risk of the change is that a working but slow server, needing more than 10 seconds, now causes a failed login.

The project folder holds no code that reads `config.ini`, so I could not test the effect. I did not commit the change. Git's commit `1268d83` "init" still holds the old version.

Basis: `config.ini`, its Git diff and a file search of the project; the wait times are my calculation. Confidence: medium.
