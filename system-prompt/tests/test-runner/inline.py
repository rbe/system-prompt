import re, os, sys
for tid in sys.argv[1:]:
    p=f"/tmp/runsK/fable/t{tid}/task.md"; s=open(p).read()
    m=re.search(r"The user attached these files\. Read them: (.*)\n", s)
    if not m: print(tid,"no attachments"); continue
    blocks=[]
    for path in [x.strip() for x in m.group(1).split(",")]:
        fn=os.path.basename(path); txt=open(path).read()
        blocks.append(f"The user attached the file {fn}. The platform already read it for you. Its content follows between the lines.\n--- {fn} ---\n{txt}{'' if txt.endswith(chr(10)) else chr(10)}--- end of {fn} ---\n")
        os.remove(path)
    s=s.replace(m.group(0), "\n".join(blocks))
    open(p,"w").write(s); print(tid,"inlined")
