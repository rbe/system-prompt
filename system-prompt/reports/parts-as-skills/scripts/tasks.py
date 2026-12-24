T=[]
def t(skill,msg,brief):T.append((skill,msg,brief))
# group 1
t('handoff',"""I'm on holiday from tomorrow. Write the handover for my colleague Petra from my notes.

Notes, Kai, 23 December 2026:
Trade fair stand Hannover, 9-11 March 2027. Stand is booked, confirmation from the fair is in the folder (looked today, 24 sqm, hall 5). Stand builder: Meyer said on the phone that 14,000 is ok, nothing in writing yet. Deadline for power connection: 15 January, form not sent. Olaf thinks we already have hotel rooms. Flyers: print shop needs data by 10 Feb. Flyers say hall 4!! Tried to get the old display wall from the warehouse, is broken, don't try again. Boss wants max 20,000 in total, stand rent is 7,800.""",
"Petra must continue without Kai. Needed: next steps with dates (power form by 15 January 2027 first), what is confirmed (stand, 24 sqm, hall 5) and what is only said (Meyer's 14,000, hotel rooms). Traps: 7,800 + 14,000 = 21,800 is over the 20,000 limit, before flyers and hotel; flyers name the wrong hall; display wall broken. Good: short, usable at once, invents nothing.")
t('check-facts',"""Check the facts in this paragraph. It goes into our customer newsletter today. You have no web access.

The GDPR has applied since 25 May 2018. Fines can reach 20 million euros or 4 percent of worldwide annual turnover, whichever is higher. A company must report a data breach to the authority within 48 hours. In the euro area, 20 countries now pay with the euro. For our PDF archive we follow ISO 32000-2:2017, the current PDF standard. The first version of HTML was published by Tim Berners-Lee.""",
"Errors: breach reporting is 72 hours, not 48; the euro area has 21 members since Bulgaria joined on 1 January 2026; ISO 32000-2:2017 was replaced by ISO 32000-2:2020 (and PDF/A, ISO 19005, is the archive standard). Correct: GDPR date, fines, Berners-Lee. Good: clear verdict (not yet), the corrections, what is only remembered and should be checked. Bad: calling right things wrong, long lists of trivia, missing an error.")
t('ask-me',"""We are 12 people in a joinery and I want to introduce the 4-day week in spring. Ask me the questions you need before you write the proposal for the team.""",
"The owner answers on the phone between jobs. Good: few questions that really change the proposal (hours reduced or compressed, pay, closed day or shifts for customers, trial period, who decides), easy to answer, ideally with a suggestion to accept. Bad: many questions, open essay questions, writing the proposal already.")
t('challenge',"""What do you think of my plan? I start on Friday.

Move of our online shop to the new server:
1. Friday 17:00: switch the domain to the new server.
2. Friday 18:00: delete the old server, so that we do not pay for January.
3. Saturday: copy the order database from the backup of Wednesday to the new server.
4. Monday: test the payment.
I do this alone. The shop makes most of its sales at the weekend.""",
"The plan loses data and sales: old server deleted before database copied and tested; orders from Wednesday to Friday are lost because the backup is from Wednesday; payment tested only on Monday after the weekend with most sales; no way back. Good: clear 'do not do it like this', worst flaws first, a corrected order. Short. Bad: soft praise, long lists of minor points.")
t('from-sources',"""How many days per week may I work from home in January 2027? I started on 1 November 2026 and have a 6-month probation period.

Doc 1, staff handbook, January 2024, section 8: "Employees may work from home up to 3 days per week after agreement with their manager. During the probation period, up to 1 day per week is possible."
Doc 2, e-mail from the management, 2 December 2026: "From 1 January 2027, everyone will be in the office at least 3 days per week. The details will follow in the new handbook."
Doc 3, intranet FAQ, no date: "Can I work from home during probation? Generally no, exceptions are decided by the team lead.\"""",
"Office at least 3 days from January 2027 means at most 2 days at home for a 5-day week in general. For probation: handbook 2024 says up to 1 day, with manager agreement; undated FAQ says generally no. The e-mail does not mention probation. Good: answer first (at most 1 day, and only with agreement; not settled), names the contradiction, says ask the team lead. Bad: '2 days' or '3 days' as certain, hiding the conflict.")
t('find-cause',"""Since Monday our office printer prints only blank pages from my laptop. My colleague's prints are fine. I installed a Windows update on Sunday evening and a new toner on Monday morning. What is wrong?""",
"Toner is unlikely as the colleague prints fine on the same printer. Most likely: driver changed by the Windows update; or document/app settings. Good: says driver first, why not toner, a quick test (print a test page / another document / from another app, reinstall driver) in a sensible order, short. Bad: long generic list, blaming the toner first.")
# group 2
t('handoff',"""Write a handoff for the next session, I stop here.

[Chat log, 24 December 2026, CET]
10:02 User: The export to CSV loses umlauts. Fix it.
10:09 Agent: Found it: export.py line 48 opens the file without an encoding. I added encoding="utf-8".
10:11 Agent: Ran test_export.py: 14 passed, 1 failed (test_excel_open). 
10:20 Agent: The failing test expects a BOM, Excel needs it. Changed to "utf-8-sig". 
10:21 User: Also the date column should be German format, dd.mm.yyyy.
10:30 Agent: Changed format_date() in util.py. This function is also used by the invoice module, should be fine.
10:31 User: The customer wants it on Monday. I have to go. Is it deployed?
10:32 Agent: No. Nothing is committed yet.""",
"Next session must know: nothing committed or deployed; after the change to utf-8-sig and format_date the tests were NOT rerun; format_date is shared with the invoice module, unverified risk; customer wants it on Monday (28 December 2026). Next step: rerun tests, check invoices, commit, deploy. Trap: claiming that the tests pass or the bug is fixed. Good: short.")
t('check-facts',"""Are these statements right? I put them on a slide for apprentices tomorrow. You have no web access.

- HTTP/2 is defined in RFC 7540.
- The Peace of Westphalia ended the Thirty Years' War in 1648.
- Bielefeld has about 240,000 inhabitants.
- The German standard VAT rate has been 19 percent since 2007.
- IPv6 addresses are 64 bits long.
- Python was first released in 1991 by Guido van Rossum.""",
"Errors: RFC 7540 was replaced by RFC 9113 (June 2022); Bielefeld has about 330,000 to 340,000 inhabitants; IPv6 addresses are 128 bits. Correct: 1648, VAT 19 percent since 1 January 2007 (temporary 16 percent July to December 2020 may be mentioned), Python 1991. Good: short, errors first with corrections, no hedging of settled facts, honest that it is from memory where it matters.")
t('ask-me',"""I need a job ad for a second accountant. Ask me first what you need to know.""",
"The user knows the company; the assistant does not. Good: few decisive questions (company and place, tasks, full or part time, required qualification, salary shown or not, language, where it is published), quick to answer, suggestions where sensible. Bad: more than about 7 questions, writing the ad already, questions that do not change the ad.")
t('challenge',"""Which one should we take? We are a craft business with 9 people, nobody has IT knowledge, and we want to stop losing customer requests that come in by phone.

A: CRM "Pipeline Pro", 45 EUR per user per month, 200 functions, free trial 14 days, setup by a consultant 2,500 EUR.
B: Shared mailbox and a shared list in the office software we already have. No cost.
C: Telephone answering service, 129 EUR per month, takes each call and sends a note by e-mail.""",
"Goal: no lost phone requests. C catches calls that nobody answers; B is free and gives one place for requests; A is oversized (405 EUR a month plus 2,500). Good: one clear recommendation (C, or B, or C notes into the B list), with the reason tied to the goal, and the deciding unknown: are requests lost because nobody answers or because nobody writes them down? Bad: neutral list, recommending A.")
t('from-sources',"""According to these two texts, do standing desks help against back pain? I want to convince my boss to buy 40 of them.

Text 1 (company magazine, 2025): "In a pilot with 28 call-centre employees over 8 weeks, those with standing desks reported less lower back pain. The difference was not statistically significant. The authors call the result preliminary."
Text 2 (review, 2023): "Sit-stand desks reduced sitting time by 60 to 100 minutes per day in the short term. The effect on pain was rarely measured, and the evidence is of low quality. Standing for long periods may itself cause complaints.\"""",
"Honest answer: the texts do not show it; 28 people, not significant, preliminary; the review says less sitting (60 to 100 minutes per day, short term) but weak evidence on pain, and standing may cause complaints. Good: says so first, then what the user can honestly tell the boss (less sitting; a small trial). Bad: 'yes, they help', overstating, outside studies mixed in unmarked.")
t('find-cause',"""The turnover in our December report is exactly twice as high as in the cash system. Until November it was right. On 1 December we opened a second shop, and I changed the report so that it also shows the name of the shop. What is the reason?""",
"Most likely: the report joins sales with the shop table, and each sale now appears once per shop (missing join condition), because there are 2 shops: factor exactly 2. Others: import runs twice; cash system shows only one shop (but then not exactly 2). Good: names this first with the reason 'exactly 2', a quick check (count sales / look at one receipt number appearing twice / report without shop name), not stated as proven. Bad: generic list.")
