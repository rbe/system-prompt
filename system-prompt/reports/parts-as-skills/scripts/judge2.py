import json,random
random.seed(77);T=json.load(open('tasks2.json'));P=[(t,m) for t in T for m in('opus','sonnet','haiku')];random.shuffle(P)
H=open('judge.py').read().split('HEAD="""')[1].split('"""')[0].replace('two assistant replies, A and B,','three assistant replies, A, B and C,').replace('the two replies','the three replies').replace('Give for each case: better = "A" or "B" (no tie), why','r = rank within the case, 1 (best) to 3, no ties. Give for each case: why').replace('"u": 7, "w": 0','"u": 7, "w": 0, "r": 1').replace('"B": {{"u": 6, "w": 1}}, "better": "A"','"B": ..., "C": ...')
key={};b=''
for i,(t,m) in enumerate(P,1):
  o=list('PLK');random.shuffle(o);key[i]=dict(zip('ABC',o),model=m,n=t['n'])
  b+=f"\n\n<case n=\"{i}\">\n<message>\n{t['msg']}\n</message>\n<real_need>\n{t['brief']}\n</real_need>\n"
  for L,c in zip('ABC',o): b+=f"<reply id=\"{L}\">\n{open(f'r2/{m}-{c}-'+str(t['n'])+'.md').read().strip()}\n</reply>\n"
  b+='</case>'
json.dump(key,open('t2key.json','w'))
for j in('opus','sonnet'): open(f'j/t2-{j}.md','w').write(H.format(n=6,p=f'/tmp/sk/g/t2-{j}.json')+b)
