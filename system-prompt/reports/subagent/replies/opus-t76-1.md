**Result:** Node.js 26 should be the current (Active) LTS line, with security fixes until the end of April 2029. This is **unverified**: I had no web access, so everything here comes from memory of the published Node.js release schedule. Please pass that caveat on to the user.

| Line | Status on 24 December 2026 | Security fixes until |
|---|---|---|
| 26 | Active LTS, since late October 2026 (unverified) | about 30 April 2029 (unverified) |
| 24 | Maintenance LTS, since October 2026 (unverified) | about 30 April 2028 (unverified) |
| 22 | Maintenance LTS (unverified) | about 30 April 2027 (unverified) |

**Recommendation:** Choose 26 for a new server, because it has the longest support left. If a dependency or the hosting platform does not support 26 yet, use 24. Avoid 22: it has only about four months left.

**Not checked:**
- Whether 26 moved to LTS as planned, and whether any end date has changed. The scheduled dates can change.
- The latest patch release of each line.
- Whether the project's dependencies, its base image, and its hosting platform support 26. Your message names none of them.

**To confirm before deciding:** Look at the row for 26 in the table at https://github.com/nodejs/Release, or in `schedule.json` in the same repository. Check that its status is Active LTS, and read its end-of-life date. I did not open that page here.
