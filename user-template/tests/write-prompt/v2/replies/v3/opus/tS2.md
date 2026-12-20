Gladly. I'll build the prompt with the user prompt template. First I need a few facts that only you know. Under each question I've put a proposed answer. Reply "yes" to accept it, or correct it. Questions 1 and 2 matter most, because a prompt without a goal and a check is the most frequent problem.

1. **Goal:** What is the job ad for, who reads it, and what should they do?
   *Proposal:* "We publish this ad on our careers page and on job boards. Junior developers read it and decide whether to apply."
   Is there a second reader, for example the hiring manager who must approve the text?

2. **Done when:** Which check says the ad is finished?
   *Proposal:*
   1. The ad names the role, the tasks, the requirements, what the company offers, and how to apply.
   2. It names no requirement that a junior cannot meet (for example, no "5 years of experience").
   3. It has at most [number] words.
   4. Each fact in the ad comes from the material, and each gap is a visible placeholder.

3. **Task:** What exactly should Claude produce?
   *Proposal:* "One job ad in [language], at most 400 words, in Markdown with headings: About us, Your tasks, What you bring, What we offer, How to apply."
   Which language? Do you want one version or two variants to choose from?

4. **Material:** Please paste the real facts. Don't describe them. I won't fill in anything here myself. Anything you can't give yet will appear in the prompt as "missing: [what]".
   - Company name and 2 or 3 sentences about what the company does
   - Job title, team, and the tech stack (languages, frameworks, tools)
   - The main tasks in the first months
   - Must-have and nice-to-have skills
   - Location, remote or office days, full-time or part-time, start date
   - Salary or salary range, if you want to publish it
   - Benefits: mentoring, training budget, equipment, and so on
   - How to apply: the link or email address, the deadline, and the contact person

5. **Situation, good example, and rules (optional):**
   - *Situation:* Is there anything the rules can't cover? For example: "Our last ad got few applications because it read like a senior role."
   - *Good example:* Do you have an earlier ad of yours, or another ad you like? If you paste it, Claude will copy its format and level of detail more closely than it follows a description.
   - *Rules, each with its reason:* For example, "Use 'du', because our company culture is informal" or "Use gender-neutral wording, because the law requires it in our country." Which rules apply for you?

Once I have your answers, I'll write the finished prompt as one code block in the template's field order. Then I'll check it with the template's 8 check questions and list each gap with its fix.
