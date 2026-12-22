To make the login fail sooner when the server is down, I cut `timeout` in the `[login]` section of `config.ini` from 60 to 10 seconds. I chose the value of 10 seconds myself, because neither your message nor the file names a target.

- **Total wait:** I left `retries = 3` unchanged. If the program makes 3 attempts and each one waits for the full timeout, the total wait falls from 180 to 30 seconds. If it makes 3 retries after a first attempt, the wait falls from 240 to 40 seconds. The folder holds no program code, so I could not check which case applies.
- **Side effect:** A login that works but takes longer than 10 seconds now fails too. If your server is sometimes that slow, use a higher value.
- **Not tested:** I did not test a login against a server that is down. The program may need a restart before it reads the new value.

The change is not committed. The old value is in the Git commit 1268d83 "init".

Basis: `config.ini`, its Git history, and the diff after my edit; the effect on the login is inferred from the file's comment. Confidence: high for the edit, medium for the effect.
