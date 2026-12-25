Do not force-push. A force push rewrites the history, and your colleagues would then have to repair their copies. Instead, undo the commit with a new commit:

1. Find the ID of the bad commit: `git log --oneline -5`
2. Create the undo commit: `git revert <commit-id>`
   If the breaking change covers several commits, run `git revert --no-edit <oldest-id>^..<newest-id>` to undo them all in one step.
3. Push the revert: `git push origin main`
4. Tell your colleagues to run `git pull`. Their copies then get the revert as a normal commit.

Test the login locally before you push, if you can. If the push is refused, for example because branch protection blocks direct pushes to main, open a pull request with the revert instead.

If the bad commit also contained a password or a key, the revert does not remove it from the history. Change that secret as well.
