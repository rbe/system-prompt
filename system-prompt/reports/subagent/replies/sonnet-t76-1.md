**Result:** Node.js 26 should be the current Active LTS line, with security fixes until 30 April 2029 (unverified: from memory).

For a new server, I would choose Node.js 26.

| Line | Status on 24 December 2026 | Security fixes until | Source |
|---|---|---|---|
| 26 | Active LTS (promotion planned for late October 2026) | 30 April 2029 | unverified, memory |
| 24 ("Krypton") | Maintenance LTS | 30 April 2028 | unverified, memory |

**Not checked:** I had no web access, so I read no release page and ran nothing. In particular, I have not confirmed that the promotion of 26 to LTS happened as planned, or that the dates are unchanged.

**Check before deciding:** compare these with the official release schedule, which I remember as the `nodejs/Release` repository on GitHub (https://github.com/nodejs/Release, unverified). Also check that the server's dependencies support Node.js 26.
