I'll build the prompt with the user prompt template. A few facts only you know come first. I put a proposed answer under each question. Reply "yes" to accept it, or correct it.

1. **Goal:** What is the job ad for, who reads it, and what should they do after reading it?
   *Proposal:* "Junior developers read the ad on our careers page and on job boards. They decide whether to apply. The ad should bring in applications from people who fit the role, not as many applications as possible."

2. **Done when:** Which check says the ad is finished?
   *Proposal:*
   1. The ad names the role, the team, the tasks, the requirements, what we offer, and how to apply.
   2. It separates must-have skills from nice-to-have skills.
   3. It contains no fact that is not in the material. Each gap is a visible placeholder.
   4. It stays within the length from question 3.

3. **Task:** What exactly should Claude produce, in which format, length, and language?
   *Proposal:* "One job ad in English, 300 to 400 words, in Markdown with short headings. One title line." Should it be in another language, for example German? And do you want one version or two to choose from?

4. **Material:** Please paste the real facts. Do not describe them. I need:
   - company name, and what the company does (2 or 3 sentences)
   - job title, team, and tech stack
   - the main tasks in the first months
   - required skills and nice-to-have skills
   - location, remote or office, working hours, contract type
   - salary range and benefits, if you want to publish them
   - start date, contact person, and how to apply (link or email)
   
   *Proposal:* If you do not have something yet, I'll write "missing: [what]" in the prompt, and Claude will leave a placeholder there. I will not make up any of these facts.

5. **Situation, a good example, and rules, if any:**
   - *Situation:* Is there something the facts don't show? For example: earlier ads got few or wrong applicants, or the role is hard to fill because of the location.
     *Proposal:* none, unless you name one.
   - *Good example:* Do you have an earlier job ad from your company, or one from another company, that you like? Paste it and tell me what you like about it (tone, structure, length).
     *Proposal:* none. Then the format comes from the task and the "Done when" list.
   - *Rules, each with its reason:*
     *Proposal:* "Use gender-neutral wording, because the ad must address all applicants equally." and "Ask for at most 5 must-have skills, because long lists stop junior candidates from applying." Add your own, for example a fixed tone (formal or informal "you") or sentences that legal or HR require.

The fields "Questions and uncertainty" and "Report" I'll take from the template as they are. Then Claude may ask before it guesses, and it will list at the end every placeholder and every point it assumed.

If you tell me which model will run the prompt (Opus, Sonnet, Haiku or Fable), I'll adjust it for that model.

When I have your answers, you get the finished prompt in one code block and the check with the 8 questions of the template.
