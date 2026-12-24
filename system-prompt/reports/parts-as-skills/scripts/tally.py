import json,sys,glob
from collections import defaultdict
pre=sys.argv[1]; key=json.load(open(f'{pre}key.json')); R=[]
for f in sorted(glob.glob(f'g/{pre}*-*.json')):
  j=f.split('-')[-1][:-5]
  for i,g in json.load(open(f)).items():
    k=key[i]; inv={k['A']:'A',k['B']:'B'}
    R.append((k['skill'],k['model'],j,k['n'],g[inv['P']],g[inv['K']],g['better']==inv['K'],g['why']))
def s(l,X):
  n=len(X);p=sum(x[4]['u'] for x in X)/n;q=sum(x[5]['u'] for x in X)/n
  print(f"{l:28} P {p:.2f} K {q:.2f} diff {q-p:+.2f} wins {sum(x[6] for x in X)}/{n} wrong P {sum(x[4]['w'] for x in X)} K {sum(x[5]['w'] for x in X)}")
for sk in dict.fromkeys(x[0] for x in sorted(R)):
  S=[x for x in R if x[0]==sk]; s(sk,S)
  for m in('opus','sonnet','haiku'): s('   '+m,[x for x in S if x[1]==m])
  for j in('opus','sonnet'): s('   judge '+j,[x for x in S if x[2]==j])
s('all',R)
if len(sys.argv)>2:
  for x in sorted(R,key=lambda x:x[:4]): print(x[:4],'K' if x[6] else 'P',x[4]['u'],x[5]['u'],x[7])
