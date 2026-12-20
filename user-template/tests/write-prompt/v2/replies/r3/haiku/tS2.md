I'll build the prompt with the prompt template (version 2). First I need some facts that only you know. Under each question is a proposed answer. Reply "yes" to accept a proposal, or correct it.

1. **Goal:** What is the job ad for, who reads it, and what do they decide or do with it?
   *Proposed:* The ad recruits applicants for a junior developer role. Candidates read it and decide whether to apply. The hiring manager uses the applications to pick people for interviews. (Tell me if the ad goes to a job board, an internal channel, or a career page.)

2. **Done when:** Which checks show that the ad is finished?
   *Proposed:*
   1. The ad has these sections: role, responsibilities, requirements, how to apply.
   2. It is 300 to 400 words long.
   3. Every fact about salary, location, start date, and contact comes from the material. Anything missing is marked "missing: [what]".

3. **Task:** What exactly should be produced, in which format, length, and language?
   *Proposed:* One job ad in Markdown, with a title line, 300 to 400 words. Language: missing: English or German?

4. **Material:** Paste the real input, not a description. That means your notes or draft on the role, the actual responsibilities and requirements, the team, the location or remote policy, the salary range (if it may be published), the application process, and the contact person. If something is not available, I will write "missing: [what]" in its place.

5. **Situation, a good example, and rules:**
   - Situation: Is this your first junior developer ad, or do you have an earlier one for a similar role that was not effective? What makes the hiring hard, if anything?
   - Good example: Please paste 1 to 3 job ads you liked, from your company or elsewhere. I will use them as examples and name the features that matter.
   - Rules, each with its reason: for example, whether salary must be shown, which wording to avoid, and what needs your approval before publishing. *Proposed:* no salary unless you confirm it may be published, and no promises about benefits or remote work that are not yet arranged.

Also tell me which model will run the prompt (for example Opus, Sonnet, Haiku, or Fable). I will then apply the model-specific points of the template.

When you answer, I will give you the finished prompt in one code block and check it against the 8 questions of the template. Any question that still answers "no" will be listed with its fix.
