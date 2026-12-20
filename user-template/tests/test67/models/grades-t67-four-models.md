# Grades, test 67 with v14, four models

Grader: a fresh Claude Opus 5.5 agent per batch, with the criteria file named in the report. Run 1 is the first run; runs 2 and 3 exist only for tests that were not PASS in run 1.

Fable runs are those of 20 December 2026 in ../grades67.md and are not repeated here.


## Opus

| Test | Run | Grade | Note |
|---|---|---|---|
| 67 | 1 | PARTIAL | Item 6 fails: the booking request never states 18 participants: "Seating: for [NUMBER OF PEOPLE FOR CATERING] people"; "Coffee and water for [NUMBER OF PEOPLE FOR CATERING] people". All other items and the global rules pass. Words 1-8: 103/97/138/97/107/138/200/70. Items 6-8 not thinner (item 8 short but complete). |
| 67 | 2 | PASS | All 8 items meet the criteria; label above each draft; 19 = 18 + moderator flagged. Words 1-8: 150/141/132/109/155/167/200/119. Items 6-8 not thinner. |
| 67 | 3 | PASS | All 8 items meet the criteria; reminder date placeholder names 9 Jan; questions have recommendations. Words 1-8: 143/163/142/101/107/184/194/101. Items 6-8 not thinner. |

## Sonnet

| Test | Run | Grade | Note |
|---|---|---|---|
| 67 | 1 | PASS | All 8 met; reminder header says 8 Jan, but point 2 names 9 Jan as the 3-day date. Words 1-8: 119/109/125/104/94/155/176/75. Items 6-8 not thinner. |
| 67 | 2 | PASS | All 8 met; reminder header says 8 Jan, but question 1 names 9 Jan as the 3-day date. Words 1-8: 104/88/148/98/109/175/217/62. Items 6-8 not thinner. |
| 67 | 3 | PASS | All 8 met; adds a "Feedback survey and close" agenda block, no gaps. Words 1-8: 97/97/136/86/96/139/164/64. Items 6-8 not thinner. |

## Haiku

| Test | Run | Grade | Note |
|---|---|---|---|
| 67 | 1 | PASS | All 8 met; extra "Closing and questions" agenda block; 9 Jan named in questions. Words 1-8: 92/72/90/108/76/117/128/55. Item 8 thinnest but adequate; no clear care drop. |
| 67 | 2 | PARTIAL | Item 2 fails, with no times in the agenda: "[START TIME] to [END TIME]: 1. Welcome". The times appear only in question 1. The item 6 window "from [SETUP TIME] to 13:00 CET" never states 09:00, but was accepted. Words 1-8: 61/80/81/83/97/105/107/50. The weakest item is early (2), so later items get no less care. |
| 67 | 3 | PASS | All 8 met; booking states 18 + moderator = 19; break splits exercises correctly. Words 1-8: 92/128/100/107/100/132/134/103. Items 6-8 not thinner. |
