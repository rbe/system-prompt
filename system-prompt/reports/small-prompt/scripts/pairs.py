"""Count in how many pairs one condition ranks above another. Usage: python3 -I pairs.py <key.json> <grades folder> <A> <B> ..."""
import json,sys
key=json.load(open(sys.argv[1])); g=sys.argv[2]
for a,b in zip(sys.argv[3::2],sys.argv[4::2]):
    w={}
    for case,o in key.items():
        name,n=case.split('-'); inv={c:l for l,c in o.items()}
        for j in('opus','sonnet'):
            d=json.load(open(f'{g}/{name}-{j}.json'))[n]; s=w.setdefault({'x':'opus','y':'sonnet','z':'haiku'}[name[0]],[0,0]); s[0]+=d[inv[a]]['r']<d[inv[b]]['r']; s[1]+=1
    print(f'{a} above {b}:',sum(v[0] for v in w.values()),'of',sum(v[1] for v in w.values()),w)
