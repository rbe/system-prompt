import json
from collections import defaultdict
G={tuple(k):v for k,v in json.load(open('/tmp/r4/out/all.json'))}
M=['fable','opus','sonnet','haiku']
import sys
el=sys.argv[1]
tests=sorted({k[3] for k in G if k[0]==el}, key=lambda x:(len(x),x))
nonpass=[t for t in tests if any(G.get((el,m,1,t),('PASS',))[0]!='PASS' for m in M)]
ab={'PASS':'P','PARTIAL':'p','FAIL':'F'}
print('| Test | '+' | '.join(m.capitalize() for m in M)+' |'); print('|---|'+'---|'*len(M))
for t in nonpass:
    cells=[]
    for m in M:
        rs=[G.get((el,m,r,t)) for r in (1,2,3)]
        if rs[0] is None: cells.append('not run'); continue
        if rs[0][0]=='PASS': cells.append('PASS (1 run)'); continue
        gs=[x[0] for x in rs if x]
        cells.append(f"{gs.count('PASS')} of {len(gs)} PASS ({', '.join(ab[g] for g in gs)})")
    print(f'| {t} | '+' | '.join(cells)+' |')
print()
for m in M:
    n=[t for t in tests if (el,m,1,t) in G]
    p1=sum(G[(el,m,1,t)][0]=='PASS' for t in n)
    flaky=[t for t in n if G[(el,m,1,t)][0]!='PASS' and any(G.get((el,m,r,t),('',))[0]=='PASS' for r in (2,3))]
    never=[t for t in n if G[(el,m,1,t)][0]!='PASS' and t not in flaky]
    print(f"{m}: {len(n)} tests, first run PASS {p1}; non-PASS later passed at least once: {len(flaky)} {flaky}; never passed in 3 runs: {len(never)} {never}")
