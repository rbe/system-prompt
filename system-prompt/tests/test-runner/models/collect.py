import re, glob, json, os
G={}
def rows(f):
    for l in open(f):
        if l.startswith('| ') and not l.startswith('| Test') :
            c=[x.strip() for x in l.strip().strip('|').split('|')]
            if len(c)>=3 and c[1] in('PASS','PARTIAL','FAIL'): yield c[0],c[1],'|'.join(c[2:]).strip()
def norm(t): return t.lstrip('t')
# first runs
for f in glob.glob('/tmp/r4/grades/v14-*-?.md'):
    m=os.path.basename(f).split('-')[1]
    for t,g,n in rows(f): G[('v14',m,1,norm(t))]=(g,n)
for t,g,n in rows('/home/user/system-prompt/system-prompt/reports/general-system-prompt-v14-fable-grades.md'):
    G[('v14','fable',1,norm(t))]=(g,n)
for f in glob.glob('/tmp/r4/grades/core-*.md'):
    m=os.path.basename(f)[5:-3]
    for t,g,n in rows(f): G[('core',m,1,norm(t))]=(g,n)
for t,g,n in rows('/tmp/r4/grades/skill.md'):
    m,tt=t.split(); G[('skill',m,1,tt)]=(g,n)
for t,g,n in rows('/tmp/r4/grades/t67.md'):
    m,r=t.split(); G[('t67',m,int(r[1]),'67')]=(g,n)
# reruns
for f in glob.glob('/tmp/r4/grades2/*.md'):
    b=os.path.basename(f)[:-3]; el=b.split('-')[0]
    for t,g,n in rows(f):
        parts=t.split('/')
        if el=='skill': m,r,tt=parts
        else: m=b.split('-')[1]; r,tt=parts
        G[(el,m,int(r[1]),norm(tt))]=(g,n)
json.dump([[list(k),v] for k,v in G.items()],open('/tmp/r4/out/all.json','w'))
from collections import Counter
for el in ['v14','core','skill','t67']:
  for m in ['fable','opus','sonnet','haiku']:
    first=Counter(g for (e,mm,r,t),(g,n) in G.items() if e==el and mm==m and r==1)
    print(el,m,dict(first))
