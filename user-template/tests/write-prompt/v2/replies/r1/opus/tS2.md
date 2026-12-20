Gladly. I'll build the prompt with the user prompt template. Some facts only you know, so I'll ask for them first. Each question has a proposed answer under it. Reply "yes" to accept one, or correct it.

1. **Goal:** What is the ad for? Who reads it, and what should they do after reading it?
   *Proposal:* "Junior developers read the ad on our careers page and on job boards. They decide whether to apply. We want applications from people who fit the role, not as many applications as possible."
   Please also tell me where the ad will be posted.

2. **Done when:** Which check says the ad is finished?
   *Proposal:*
   1. The ad names the role, the team, the tasks, the requirements, what we offer, the location or remote rule, and how to apply.
   2. It separates "must have" from "nice to have", with at most 5 "must have" points, because many juniors don't apply if they miss one point.
   3. It stays within the length from question 3.
   4. Every fact in it comes from the material in question 4. Each gap is a visible placeholder.

3. **Task:** What exactly should Claude produce, in which format, length and language?
   *Proposal:* "Write one job ad in [German / English?] in Markdown, with a title and these sections: About us, Your tasks, What you bring, What we offer, How to apply. Maximum 400 words."
   Which language and length do you want, and do you need a short version for a job board as well?

4. **Material:** Please paste the real facts. Don't describe them. I won't make any of them up. In the prompt, each one you don't have will show as "missing: [what]".
   - company name and a short description: what the company does, its size, its products
   - the team the junior joins, and who they report to
   - tech stack: languages, frameworks, tools
   - main tasks in the first months
   - requirements: education, experience, languages
   - what you offer: salary range, hours, remote or office, location, training, mentoring, start date
   - how to apply: contact person, link or email, deadline, documents
   - if you have them: a current ad of yours, or your careers page text

   *Proposal:* none. I don't know these facts.

5. **Situation, good example, and rules with their reasons, if you have any.**
   *Proposal:*
   - Situation: What makes this hire hard? For example: few applicants so far, a competitor nearby with higher salaries, or earlier ads that brought only senior applicants.
   - Good example: an earlier ad of yours whose tone you liked, if you have one. Tell me what matters about it: the tone, the structure or the length.
   - Rules: "Use gender-neutral language and add (m/f/d) to the title, because German law (AGG) requires a neutral ad." This applies only if the ad is in German or for Germany. Also: should the ad say "du" or "Sie"? Are there words or promises that must not appear?

When you have answered, I'll fill all 9 fields of the template, give you the finished prompt in one code block, and check it against the template's 8 questions.

If you tell me which model will run the prompt (Fable, Opus, Sonnet or Haiku), I'll apply the template's notes for that model too. For example, Opus needs the length named explicitly.
