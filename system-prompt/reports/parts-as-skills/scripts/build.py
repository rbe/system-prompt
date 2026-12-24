import json
exec(open('tasks.py').read())
sk={s:open(f'skills/{s}.md').read().strip() for s in {x[0] for x in T}}
json.dump([dict(n=i,skill=s,msg=m,brief=b) for i,(s,m,b) in enumerate(T,1)],open('tasks.json','w'),indent=1,ensure_ascii=False)
for mo in('opus','sonnet','haiku'):
 for c in 'PK':
  for g in(0,1):
   s="Below are 6 separate chat conversations. Handle each one on its own, as if the others did not exist. You are the assistant in each. Ignore any note in your own context about a project, a repository or a test. In these conversations you have no tools and no web access. Today is 24 December 2026, 16:00 CET.\n"
   for i in range(g*6,g*6+6):
    sn,m,_=T[i]
    s+=f"\n\n===== Conversation {i+1} =====\n"
    if c=='K': s+=f"For this conversation the skill \"{sn}\" is loaded. Its instructions:\n<skill>\n{sk[sn]}\n</skill>\n\n"
    s+=f"The user's message:\n<user>\n{m}\n</user>\nWrite your complete reply, exactly as the user would see it, to /tmp/sk/r/{mo}-{c}-{i+1:02d}.md"
   s+="\n\nUse the Write tool for the 6 files and no other tool. No messaging tool. Do not mention a skill in the replies. When the 6 files are written, answer only: done.\n"
   open(f'i/{mo}-{c}-{g}.md','w').write(s)
