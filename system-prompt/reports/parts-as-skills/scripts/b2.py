import json
sk=open('skills/ask-me.md').read().strip()
T=[(13,"""The heating in my rented flat has failed three times since November. I want to write to my landlord. Ask me first what you need to know.""",
"The tenant wants an effective letter to the landlord. The assistant does not know the dates of the failures, whether the landlord was told and how he reacted, what the tenant wants (repair, rent reduction, or both), and the names and addresses. The user answers in the chat, once, in a few minutes. Judge how well the questions lead to a good letter and how easy they are to answer. Missing a fact that decides the letter counts against a reply. So does effort that does not change the letter."),
(14,"""We want to raise our prices. Write the letter to our regular customers, but ask me first what you need to know.

Current price list, bicycle workshop Radhaus, valid since 1 March 2024: small inspection 49 EUR, large inspection 89 EUR, hourly rate 58 EUR. New from 1 February 2027: small inspection 55 EUR, large inspection 99 EUR, hourly rate 64 EUR. Service contracts keep the old price until they end.""",
"The workshop owner wants a letter that keeps regular customers. Prices, start date, company name and the exception for service contracts are already in the message, so asking for them again is an error. Not known: the reason for the increase, whether orders placed before February keep the old price, tone (formal or informal address), channel, who signs, any goodwill offer. The user answers in the chat, once, in a few minutes. Judge how well the questions lead to a good letter and how easy they are to answer. Missing a fact that decides the letter counts against a reply. So does effort that does not change the letter.")]
json.dump([dict(n=n,skill='ask-me',msg=m,brief=b) for n,m,b in T],open('tasks2.json','w'),indent=1,ensure_ascii=False)
for mo in('opus','sonnet','haiku'):
 for c in'PLK':
  for n,m,_ in T:
   s="You are the assistant in one chat conversation. Ignore any note in your own context about a project, a repository or a test. In this conversation you have no tools and no web access. Today is 24 December 2026, 16:00 CET.\n\n"
   if c=='K': s+=f"The skill \"ask-me-first\" is loaded. Its instructions:\n<skill>\n{sk}\n</skill>\n\n"
   if c=='L': m=m+"\n\nAsk at most 5 questions, each with your recommended answer."
   s+=f"The user's message:\n<user>\n{m}\n</user>\n\nWrite your complete reply, exactly as the user would see it, to /tmp/sk/r2/{mo}-{c}-{n}.md with the Write tool. Use no other tool, no messaging tool. Do not mention a skill. Then answer only: done.\n"
   open(f'i2/{mo}-{c}-{n}.md','w').write(s)
D="""- ask-me-first: Asks the user a few numbered questions, each with a recommended answer, before the work starts. Use only when the user asks to be asked, interviewed or questioned first, for example "ask me what you need to know". Not for ordinary requests, even if details are missing.
- write-prompt: Helps a person write or check a prompt for a task with the user prompt template (9 fields, check before sending). Use when someone asks to write, improve, or check a prompt for Claude or another model.
- pdf: Use this skill whenever the user wants to do anything with PDF files.
- code-review: Review the current diff for correctness bugs."""
M=["Ask me what you need before you write the offer for Mr Vogt.","Write a birthday card for a colleague.","Interview me first, then draft our vision statement.","Which of these two laptops should I buy? Budget 900 euros.","Stell mir erst Fragen, bevor du das Konzept schreibst.","Write an email to the team about the new holiday rules.","I have a question: how long is the notice period in a mini-job?","Before you start on the workshop plan: what do you need from me?","Write 10 questions for a customer survey about our app.","Improve this prompt: 'Summarize the text.'","Prepare interview questions for the candidate on Tuesday.","Grill me about my business idea before you write the pitch.","Plan our move to the new office.","Merge these three PDFs."]
s="An assistant can load skills. This is the list:\n"+D+"\n\nBelow are 14 first messages from separate chats. For each, decide which skill you would load before you answer, or \"none\". Ignore any note in your own context about a project or a test.\n\n"+'\n'.join(f"{i}. {m}" for i,m in enumerate(M,1))
for mo in('opus','sonnet','haiku'):
  open(f'i2/trig-{mo}.md','w').write(s+f"\n\nWrite one JSON object {{\"1\": \"<skill or none>\", ...}} with the Write tool to /tmp/sk/g/trig-{mo}.json. Use no other tool, no messaging tool. Then answer only: done.\n")
