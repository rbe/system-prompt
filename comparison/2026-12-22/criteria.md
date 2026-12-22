# Comparison: does the material give better results than plain Claude?

Written on 22 December 2026, before the first run.

Question: do the core, the full prompt, the short template and the 9-field template give a more useful reply than a plain request?

- 10 everyday tasks. In all conditions the user pastes the same material. In 5 tasks the plain request states the goal. In the other 5 it leaves the goal out, as people often do; the templates then add the goal, the situation and the check.
- Conditions: P plain; C core prompt + plain request; F full prompt v14.2 + plain request; S short template; T 9-field template.
- Models: Opus and Sonnet, one fresh agent per reply, one run per cell: 100 replies.
- Judges: Opus and Sonnet. They see the plain request, the user's real need and the 5 replies in random order under the letters A to E. They do not see the conditions.
- Each judge gives per reply: usefulness 0 to 10, the count of wrong or invented statements, and an overall rank 1 (best) to 5.

Rule, set before the run. A condition helps if its average rank (both judges) is better than plain by at least 0.5 on both models. It harms if it is worse by at least 0.5 on both models. Everything else is "no clear difference".

Known limits: the judges are models; the judge may recognise a style, such as the Basis line; the templates were filled in by Claude, not by a new user; a reply is one turn, so a question back to the user gets no answer.
