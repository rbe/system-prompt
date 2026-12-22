"""Average rank, usefulness and wrong statements per condition. Run in the folder with key.json, tasks.json and g/."""
import json
key=json.load(open('key.json'));kind={t['n']:t['kind'] for t in json.load(open('tasks.json'))}
rows=[]
for k,m in key.items():
  name,n=k.split('-');n=int(n)
  for j in('opus','sonnet'):
    g=json.load(open(f'g/{name}-{j}.json'))[str(n)]
    assert sorted(g[l]['r'] for l in 'ABCD')==[1,2,3,4],(k,j)
    for l,c in m.items(): rows.append(dict(mo={'x':'opus','y':'sonnet'}[name[0]],j=j,n=n,c=c,kind=kind[n],**g[l]))
def av(f,x): 
  v=[r[f] for r in rows if x(r)]; return sum(v)/len(v)
def show(t,x):
  print(f"{t:34}",*[f"{c}: {av('r',lambda r:x(r) and r['c']==c):.2f}/{av('u',lambda r:x(r) and r['c']==c):.1f}/{sum(r['w'] for r in rows if x(r) and r['c']==c):2d}" for c in 'PFMS'])
print('average rank / usefulness / sum of wrong statements')
for mo in('opus','sonnet'):
  show(mo,lambda r:r['mo']==mo)
  for j in('opus','sonnet'): show(f'  judge {j}',lambda r:r['mo']==mo and r['j']==j)
  for kd in('goal stated','goal left out'): show(f'  {kd}',lambda r:r['mo']==mo and r['kind']==kd)
show('all',lambda r:1)
for n in range(1,11): show(f'task {n} {kind[n]}',lambda r:r['n']==n)
json.dump(rows,open('rows.json','w'))
