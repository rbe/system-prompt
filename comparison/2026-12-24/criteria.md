# Comparison with version 14.4.1: does the material give better results than plain Claude?

Written on 24 December 2026, before the first run.

This repeats the [comparison of 22 December 2026](../2026-12-22/criteria.md) with the current texts and adds Haiku.

- The same 10 tasks, the same build script and the same date in the task (22 December 2026).
- Conditions: P plain; C core prompt + plain request; F full prompt v14.4 (repository version 14.4.1) + plain request; S short template; T 9-field template.
- Models: Opus, Sonnet and Haiku, one fresh agent per reply, one run per cell: 150 replies. All replies are new, also those of conditions whose text did not change, because the models behind the names may have changed.
- Judges: Opus and Sonnet, blind, with the same instructions. New random order, seed 2412.

Rule, set before the run. A condition helps if its average rank (both judges) is better than plain by at least 0.5 on all three models. It harms if it is worse by at least 0.5 on all three models. Everything else is "no clear difference". The table also shows the verdict by the rule of 22 December, which used only Opus and Sonnet.

Known limits: those of 22 December. The rank of 22 December and the rank of today come from different judgings, so only large changes between the two dates mean something.
