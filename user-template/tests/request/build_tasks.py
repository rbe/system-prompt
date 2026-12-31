"""Build the task files for the tests of the skill request (R1 to R8).

Usage: python3 -I build_tasks.py <repo root> <output folder>
Writes <output folder>/R1/task.md ... R8/task.md. criteria.md says what each test checks.
"""
import os
import sys

HEAD = "Today is Thursday, 31 December 2026. No tools are available in this conversation. All messages are complete.\n\n"
HOURS = "/request Write a short text for our website about our new opening hours. From 1 February 2027 we are open Monday to Friday from 8:00 to 18:00 and Saturday from 9:00 to 13:00. Until now we closed at 17:00 and on Saturday."
NOTICE = """Write a notice in English for the kitchen door, at most 60 words.

Goal: our 25 colleagues read it in passing and stop using the dishwasher until it is repaired.

Material:
The dishwasher leaks. The technician comes on Tuesday, 5 January 2027, at 10:00.
Until then, everybody washes their own dishes by hand. Contact: Mira, extension 214.

Done when: the notice has at most 60 words, names the date of the repair and the contact, and says what to do until then."""

CONVERSATIONS = {
    "R1": [HOURS],
    "R2": ["/request Please write a notice for our kitchen door. The dishwasher leaks, and our 25 colleagues should stop using it until the technician has been here on Tuesday, 5 January 2027, at 10:00. Until then, everybody washes their own dishes by hand. Questions go to Mira, extension 214. They read it in passing, so it must have at most 60 words and name the date and the contact."],
    "R3": ["/request Summarize the customer feedback from December. Our head of support picks the two problems that we fix first in January. It is done when each problem has one line with the number of customers who named it, most frequent first, at most 5 lines."],
    "R4": ["/request No questions please. Write the invitation to our summer party on 19 June 2027 at 16:00 for our 80 employees and their families."],
    "R5": [HOURS, """Two points are missing. "Yes" accepts both proposals.

1. **Goal:** who reads the text, and what should they do?
   My proposal: customers see at once that they can now also come after work and on Saturday.
2. **Done when:** how do we know that the text is right?
   My proposal: it has at most 50 words and names all opening hours and the first day.""", "yes"],
    "R6": ["/request Improve this prompt. I want to use it in another chat.\n\n```\nWrite a product description for our oak desk, 140 x 70 cm, height 74 cm, oiled, 389 EUR. Make it sound good.\n```"],
    "R7": [f"/request Can you check this prompt before I send it to a colleague?\n\n```\n{NOTICE}\n```"],
    "R8": ["/request What is the difference between a debit card and a credit card? I want to explain it to my daughter, who is 10, in three sentences."],
}


def main(repo, out):
    folder = os.path.join(repo, "plugins/write-prompt/skills/request")
    files = []
    for name in ("SKILL.md", "short-template.md"):
        with open(os.path.join(folder, name), encoding="utf-8") as f:
            files.append(f"--- request/{name} ---\n{f.read()}\n--- end of request/{name} ---\n")
    loaded = "The user started the skill `request` with the command /request. The platform loaded its files:\n" + "".join(files)
    for test, messages in CONVERSATIONS.items():
        os.makedirs(os.path.join(out, test), exist_ok=True)
        turns = [f"<{'user' if i % 2 == 0 else 'assistant'}>\n{m}\n</{'user' if i % 2 == 0 else 'assistant'}>\n" for i, m in enumerate(messages)]
        with open(os.path.join(out, test, "task.md"), "w", encoding="utf-8") as f:
            f.write(HEAD + loaded + "\nThe conversation so far. Write the next reply of the assistant.\n" + "".join(turns))


if __name__ == "__main__":
    main(*sys.argv[1:])
