Do not reset the branch or force-push. Your colleagues already pulled the commit, and a force-push would rewrite main under them. Instead, add a new commit that undoes the bad one.

1. Find the bad commit: `git log --oneline -5`. Copy its hash.
2. Create the undo commit: `git revert <hash>`. If you pushed more than one bad commit, revert each one, newest first. If the bad commit is a merge commit, use `git revert -m 1 <hash>`.
3. Check that login works locally before you push, by running the app or the tests.
4. Push: `git push origin main`. If the push is rejected because someone pushed in the meantime, run `git pull --rebase origin main` and push again.
5. Tell your two colleagues to run `git pull`. Their clones receive the revert as a normal commit, so they lose nothing.
6. Fix the login bug on a separate branch, and merge it to main once it works.

I cannot see your repository, so check two things before you push: whether a push to main deploys automatically, in which case the broken login may already be live and the revert deploys too, and whether branch protection blocks direct pushes to main.
