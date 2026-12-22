To make a failed login show sooner, I cut the login timeout in `config.ini` from 60 to 10 seconds.

The change is in the `[login]` section, line 3: `timeout = 10`. The comment on that line says the value is in seconds. I did not change `retries = 3`.

I did not test the effect. This repository holds only `config.ini`; no code in it reads the file, so I cannot say how the program applies the value. With `retries = 3`, a failed login may now take about 30 to 40 seconds in total, depending on whether the retries count extra attempts. Setting `retries = 1` would shorten this further, if you want that.

The change is not committed. To undo it, run `git checkout -- config.ini`. That restores the committed version, which has `timeout = 60`.

Basis: I opened `config.ini` and the Git history, and I ran the edit and `git diff` in this conversation. The effect on login is unverified, because no code in the repository reads the file. Confidence: high for the file change, low for the effect.
