The most likely cause is that the step that sends the mail lost its access or hit a limit. I cannot see your site, server or mail account, so the ranking below is my judgment. I read "yesterday" as Monday, 14 December 2026.

## Likely causes, most likely first

1. **The mail service rejects the login.** The password or API key (a secret code that grants access) may have expired or been changed. Ruled out if the mail service's log shows no authentication errors on 14 December 2026.
2. **The mail account hit a sending limit or was suspended.** Many providers cap the number of messages per day. Ruled out if the provider's dashboard shows no limit warning and no account notice.
3. **The site or server changed.** A plugin update, a new PHP or Node version, or a server change can break the form handler. Ruled out if no change was installed on 13 or 14 December 2026.
4. **The mail is sent but rejected or filtered.** The Domain Name System (DNS) records that prove your mail is genuine, SPF, DKIM and DMARC, may have changed or expired. Ruled out if test mail arrives in the inbox at two different providers.
5. **The submission never reaches the server.** A CAPTCHA key, an expired certificate for the site, or a JavaScript error can stop the form before it sends. Ruled out if the form handler logs submissions from 14 December 2026.
6. **The recipient address changed.** The mailbox may be closed, full or forwarding to a new address. Ruled out if a test message reaches that mailbox.

## Check order

The site administrator or you can run these steps. I cannot run them from here.

1. Open the form handler's log and look for submissions from 14 December 2026. No submissions point to causes 3 or 5. Submissions present point to step 2.
2. Open the mail service's send log for those times. Authentication or limit errors point to causes 1 or 2. "Sent" without delivery points to causes 4 or 6.
3. Send a test message from the form to a mailbox you own, and check the spam folder.

## What I did not check

I had no web access and opened no file, log or record. Every cause above rests on common failure patterns, not on your setup.

## Questions

1. Does the form handler's log show submissions from 14 December 2026? I recommend checking this first, because "no" points to the form and "yes" points to the mail step.
2. Did anything change on the site, the server or the mail account on 13 or 14 December 2026? I recommend checking the update history, because a change on those days is a common trigger.

Basis: training knowledge of common contact-form and mail failures; no source opened and no tool run. Confidence: medium.
