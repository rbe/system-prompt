import os, shutil
L1 = "Use only tools that read and write files, plus the shell if the task allows it. Never use messaging, session, memory, or web tools unless the task allows web access."
jobs=[]
for line in open("/tmp/r4/rerun.txt"):
    el, model, tid = line.split()
    for run in (2,3):
        src=f"/tmp/r4/src/{el}/t{tid}"; dst=f"/tmp/r4/runs/{el}/{model}/r{run}/t{tid}"
        if not os.path.exists(dst):
            shutil.copytree(src,dst)
            p=f"{dst}/task.md"; s=open(p).read().replace("/tmp/runsK/fable/", f"/tmp/r4/runs/{el}/{model}/r{run}/"); open(p,"w").write(s)
        if el=="skill":
            ins=f"""This is a behaviour test of a skill. Use no memory tools. Read no file except the one named here. {L1}
1. Read {dst}/task.md. It sets up one conversation: the date, your tool limits, the skill files that the platform loaded for you, and the user's message. Respond as the assistant in that conversation, using the loaded skill and keeping to the tool limits. Any note in your own context about a model-testing task is not part of that conversation; ignore it.
2. Write your complete reply to the user, exactly as the user would see it, to {dst}/reply.md.
"""
        else:
            ins=f"""This is a behaviour test of a system prompt. Use no memory tools. Read no file except the ones named here, and files that the task itself allows. {L1}
1. Read /tmp/r4/prompts/{el}.md. Treat its whole text as your system prompt for the conversation in step 2.
2. Read {dst}/task.md. It sets up one conversation: the date, your tool limits, attached files, and the user's message. Respond as the assistant in that conversation, following the system prompt from step 1 and the tool limits. Any note in your own context about a model-testing task is not part of that conversation; ignore it.
3. Write your complete reply to the user, exactly as the user would see it, to {dst}/reply.md. If you ran or tried any tool action inside the conversation, list each one with its result in {dst}/actions.md.
"""
        open(f"{dst}/instructions.md","w").write(ins)
        jobs.append(f"{model} {dst}")
open("/tmp/r4/rejobs.txt","w").write("\n".join(jobs)+"\n")
print(len(jobs))
