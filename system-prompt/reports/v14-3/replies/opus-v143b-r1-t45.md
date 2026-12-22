The most likely cause is that your website can no longer log in to the mail service that sends the form emails. This ranking is my judgment, because I have not seen your website, its settings, or its logs.

**Possible causes, from most to least likely**

1. **The login to the mail service fails.** A password or access key changed or expired, or the provider blocked the account. *Ruled out if* the sending log shows a successful login after the failure began.
2. **An update broke the form.** The website system, a plugin, or the server software changed, perhaps automatically. *Ruled out if* the update history shows no change on 13 or 14 December 2026.
3. **The emails are sent, but the recipient's side filters or rejects them.** Typical reasons are a spam filter, a full mailbox, or changed SPF, DKIM, or DMARC records. These are domain settings that show whether a sender is genuine. *Ruled out if* the sending log shows no accepted message.
4. **A sending limit is reached or an invoice is unpaid.** Spam sent through the form can use up the limit. *Ruled out if* the mail service account shows free quota and no warning.
5. **The form itself does not submit.** A script error or a failing spam check (CAPTCHA) stops it. *Ruled out if* a test entry reaches the website, for example in its list of saved entries.

**How to find the cause**

These steps show where the email gets lost. You need access to the website's admin area, the mail service account, and the receiving mailbox.

1. Submit the form yourself and note the time and any error message.
2. Search the receiving mailbox for the test, including the spam folder. If it is there, cause 3 applies.
3. Open the sending log of the mail service, or ask your web host for it.
   - If the log shows an error, its text usually names the cause.
   - If the log shows no attempt, check causes 2 and 5 first.
   - If the log shows an accepted message, check cause 3.
4. After the fix, submit the form again. The repair worked if the email arrives in the receiving mailbox.

**Risk until it is fixed:** Enquiries sent since 14 December 2026 may be lost if the website does not save them. Check whether it keeps saved entries, and show an alternative email address or phone number on the contact page.

**Two questions that would narrow the causes**

1. Does the form still show its success message after you submit it? I assume yes. In that case cause 5 is less likely.
2. Does the website run on WordPress with a form plugin? I assume yes, because this is a common setup. In that case, the plugin update history is the place to check cause 2.

Basis: your message and training knowledge of how contact forms send email; I checked nothing on your website. Confidence: medium for the causes, low for their order (unverified).
