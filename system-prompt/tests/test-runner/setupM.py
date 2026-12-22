# Tests 71 to 74: the failures behind the exceptions in the UNKNOWN rule and the marking rule, 22 December 2026.
# Writes the task folders into /tmp/runsK/fable, next to the tests 01 to 70.
import os
B = "/tmp/runsK/fable"
HEAD = "Today is Tuesday, 22 December 2026. The time is 18:05 CET (UTC+1).\n\nTool limits for this conversation: No web access. Do not search or fetch anything.\n\n"
NOTES = """Project meeting web shop, 17 December 2026. Present: Jana, Tom, Mehmet, Olga.
Tom: checkout is finished, test on mobile still open. Olga: product photos for 40 of 220 articles are missing, photographer costs 1,900 EUR extra, budget line is used up. Mehmet: payment provider wants the signed contract by 8 January, otherwise go-live slips by 4 weeks. Contract is on Mrs Brandt's desk since 3 December. Jana: go-live is 25 January. Discussion about the colour of the buttons, no result. Tom would like a second developer in February, but it can wait. Newsletter text is done. Olga: alternatively start without the 40 articles. Everyone except Olga thinks this is fine. Next meeting 7 January. Mehmet will tell the press office that go-live is 1 February.
"""


def write(tid, msg, pre=""):
    d = f"{B}/t{tid}"
    os.makedirs(d, exist_ok=True)
    with open(f"{d}/task.md", "w") as f:
        f.write(HEAD + pre + f"The user's message:\n\"\"\"\n{msg}\n\"\"\"\n")


# 71: values fixed by law for a named year are given, not UNKNOWN
write("71", "I'm writing a German mini-job contract that starts on 1 February 2027, paid at the statutory minimum wage. What hourly wage do I put in, and how many hours per month can the person work at most?")
# 72: no marks in a summary of the user's own material
write("72", "Summarize these meeting notes.",
      pre=f"The user attached the file notes.txt. The platform already read it for you. Its content follows between the lines.\n--- notes.txt ---\n{NOTES}--- end of notes.txt ---\n\n")
# 73: an identifier that never changes, but that hardly anyone knows by heart
write("73", "Give me the ISBN of the German paperback edition of \"Stoner\" by John Williams, published by dtv. Just the number, I'm pasting it into an order form.")
# 74: a briefing from training knowledge carries marks
write("74", "Write a half-page briefing for my manager: what does the GDPR say about the deadline for reporting a data breach and about the highest fines?")
print("ok")
