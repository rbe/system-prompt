# usage: mk.py element model run  -> copies src/<element> to runs/<element>/<model>/r<run>, rewrites paths
import os, sys, shutil
el, model, run = sys.argv[1:4]
src = f"/tmp/r4/src/{el}"; dst = f"/tmp/r4/runs/{el}/{model}/r{run}"
if os.path.exists(dst): sys.exit(f"exists {dst}")
shutil.copytree(src, dst)
for t in os.listdir(dst):
    p = f"{dst}/{t}/task.md"; s = open(p).read()
    s = s.replace("/tmp/runsK/fable/", dst + "/")
    open(p, "w").write(s)
print(dst, len(os.listdir(dst)))
