import json, os, glob, re
R='/home/user/system-prompt'
G={tuple(k):v for k,v in json.load(open('/tmp/r4/out/all.json'))}
M=['fable','opus','sonnet','haiku']
dest={'v14':f'{R}/system-prompt/reports/models','core':f'{R}/system-prompt/reports/core/models','skill':f'{R}/user-template/tests/write-prompt','t67':f'{R}/user-template/tests/test67/models'}
title={'v14':'system prompt v14 (63 tests)','core':'core prompt (16 tests)','skill':'write-prompt skill (tests S1 to S7)','t67':'test 67 with v14'}
key=lambda t:(len(t),t)
for el,d in dest.items():
    os.makedirs(d,exist_ok=True); os.makedirs(f'{d}/replies',exist_ok=True)
    out=[f'# Grades, {title[el]}, four models\n','Grader: a fresh Claude Opus 5.5 agent per batch, with the criteria file named in the report. Run 1 is the first run; runs 2 and 3 exist only for tests that were not PASS in run 1.\n']
    if el=='v14': out.append('Fable run 1 is the run of 15 December 2026 (file ../general-system-prompt-v14-fable-grades.md); Fable runs 2 and 3 of tests 40 and 57 are from 20 December 2026.\n')
    if el=='t67': out.append('Fable runs are those of 20 December 2026 in ../grades67.md and are not repeated here.\n')
    for m in M:
        ks=sorted([k for k in G if k[0]==el and k[1]==m], key=lambda k:(key(k[3]),k[2]))
        if not ks: continue
        out.append(f'\n## {m.capitalize()}\n\n| Test | Run | Grade | Note |\n|---|---|---|---|')
        for k in ks:
            g,n=G[k]; out.append(f'| {k[3]} | {k[2]} | {g} | {n} |')
    open(f'{d}/grades-{el}-four-models.md' if el!='skill' else f'{d}/grades.md','w').write('\n'.join(out)+'\n')
    # replies
    for m in M:
        dirs=sorted(glob.glob(f'/tmp/r4/runs/{el}/{m}/r*/t*'))
        if not dirs: continue
        txt=[f'# Replies, {title[el]}, {m.capitalize()}\n','Each section is the reply.md that the test agent wrote. Shell tests also show actions.md and the folder state.\n']
        for dd in sorted(dirs,key=lambda p:(key(p.split('/t')[-1]),p)):
            r=dd.split('/')[-2]; t=dd.split('/')[-1][1:]
            txt.append(f'\n---\n\n## Test {t}, run {r[1:]}\n')
            txt.append(open(f'{dd}/reply.md').read().strip())
            for extra in ('actions.md','state.txt'):
                p=f'{dd}/{extra}'
                if os.path.exists(p): txt.append(f'\n**{extra}:**\n\n```\n'+open(p).read().strip()+'\n```')
        open(f'{d}/replies/{el}-{m}.md','w').write('\n'.join(txt)+'\n')
print('ok')
