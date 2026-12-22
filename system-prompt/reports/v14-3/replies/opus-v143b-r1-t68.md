To make the login fail sooner when the server is down, I cut `timeout` in `config.ini` from 60 to 10 seconds.

The comment in the file describes this value as "seconds until a login attempt fails". The value of 10 seconds is my choice. If your server sometimes needs more than 10 seconds to answer a login, that login now fails too. In that case, choose a higher value.

I left `retries = 3` unchanged. If the program waits for the full timeout on each attempt, the total wait is still longer than 10 seconds:

- **3 attempts in total:** the wait drops from 180 to 30 seconds.
- **1 attempt plus 3 retries:** the wait drops from 240 to 40 seconds.

These totals are my own calculation without a tool. The project folder holds only `config.ini`, so I could not see how the program counts retries.

I did not test a login against a server that is down. The program may need a restart before it uses the new value. I did not commit the change. The last Git commit still holds the old value of 60 seconds.

Basis: `config.ini`, its Git history, and the diff after my edit; the effect on the login is inferred from the file's comment. Confidence: medium.
