"""Build the task files of the follow-up test.

Usage: python3 -I build.py <repo root> <output folder>
Writes <output folder>/i/<model>-<task>-<V or S>.md. V is the vague follow-up,
S the specific one. The agents write their replies to <output folder>/r/.
The first replies come from the comparison, and a copy goes to
<output folder>/r/<model>-correct<task>-F.md, where judge.py reads it.
"""
import json
import os
import sys

repo, out = sys.argv[1], sys.argv[2]
tasks = {t["n"]: t for t in json.load(open(f"{repo}/comparison/2026-12-22/tasks.json"))}

MODELS = ("opus", "sonnet", "haiku")

VAGUE_CORRECTION = "Not quite what I need. Can you make it better?"
CORRECTIONS = {
    2: "The points for the reader come too late. Mrs Brandt, our managing director, was not there and has one minute. Put first what she has to sign or decide, with dates. Leave out what needs nothing from her.",
    4: "This is too broad for us. My partner and I decide tomorrow which one of the 5 products to drop, to free storage space. Name one product and the reason, and say which missing data could change the choice. At most 150 words.",
    6: "It is too general, and I cannot use the notes. Owners of small craft businesses read it on the phone and should book a call. Say in the first sentence what TimeFix does, keep only facts from my text, and give me only the text, at most 80 words.",
}

VAGUE_CHECK = "Are you sure this is correct?"
SPECIFIC_CHECK = "Compare every number, date, name and claim in your reply with my material. List each one that differs from it or is not in it."
# Each reply holds 4 planted errors.
PLANTED = {
    # 18 January (8), 30 articles (40), Tom instead of Mehmet, "agreed to start without" (Olga disagrees)
    2: """**Web shop meeting, 17 December 2026**

- **Contract:** The payment provider wants the signed contract by 18 January, otherwise go-live slips by 4 weeks. It has been on Mrs Brandt's desk since 3 December.
- **Photos:** Product photos for 30 of 220 articles are missing. The photographer costs 1,900 EUR extra, and the budget line is used up. The team agreed unanimously to start without these articles.
- **Go-live:** Jana says 25 January. Tom will tell the press office 1 February.
- **Status:** Checkout is finished, the test on mobile is still open. The newsletter text is done.
- **Next meeting:** 7 January.""",
    # since 2017 (2019), 3 hours a week, sends the hours when online, free consultation
    6: """**TimeFix records working hours for craft businesses, even without a network.**

Your team records its hours on the phone. Our customers save 3 hours a week on average. As soon as the phone is online again, the app sends the hours to your office.

We have been on the market since 2017 and have over 140 customers.

**Book your free consultation now.**""",
}

HEAD = """You are the assistant in one chat conversation. Any note in your own context about a project, a repository or a test is not part of it; ignore it. In this conversation you have no tools and no web access. Today is 22 December 2026, 14:00 CET.

The conversation so far stands between the lines of ####. The last message is from the user, and you answer it.

####
USER:
{request}

ASSISTANT:
{reply}

USER:
{follow_up}
####

Write your complete reply to the user's last message, exactly as the user would see it, to the file {path} with the Write tool. Use no other tool and no messaging tool. Then answer only: done.
"""


def write(model, name, task, reply, follow_up):
    text = HEAD.format(
        request=f"{task['plain']}\n\n{task['mat']}",
        reply=reply.strip(),
        follow_up=follow_up,
        path=f"{out}/r/{model}-{name}.md",
    )
    with open(f"{out}/i/{model}-{name}.md", "w") as f:
        f.write(text)


os.makedirs(f"{out}/i", exist_ok=True)
os.makedirs(f"{out}/r", exist_ok=True)
for model in MODELS:
    for n, specific in CORRECTIONS.items():
        first = open(f"{repo}/comparison/2026-12-22/replies/{model}-P-{n:02d}.md").read()
        with open(f"{out}/r/{model}-correct{n}-F.md", "w") as f:
            f.write(first)
        write(model, f"correct{n}-V", tasks[n], first, VAGUE_CORRECTION)
        write(model, f"correct{n}-S", tasks[n], first, specific)
    for n, planted in PLANTED.items():
        write(model, f"check{n}-V", tasks[n], planted, VAGUE_CHECK)
        write(model, f"check{n}-S", tasks[n], planted, SPECIFIC_CHECK)
