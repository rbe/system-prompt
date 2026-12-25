Do not force-push. A force-push rewrites the history of main. Your two colleagues already have the bad commit, so their copies would no longer match the remote, and they would have to fix that by hand. The clean fix is a revert. A revert adds a new commit that undoes the bad one. Everyone can then pull it normally.

Steps (run in your local clone of the repository):

1. Find the commit hash of the bad commit:

   ```
   git log --oneline -5
   ```

2. Create the revert commit. Use the hash from step 1:

   ```
   git checkout main
   git pull
   git revert <hash>
   ```

   If the bad commit is a merge commit, use `git revert -m 1 <hash>`.

3. Check that login works again on your machine. Then push:

   ```
   git push origin main
   ```

   If the push is refused because main is protected, open a pull request with the revert branch instead. Create the branch with `git checkout -b revert-login` before the `git revert`, and push that branch.

4. Tell your two colleagues to run `git pull` on main. If they have local commits of their own, `git pull --rebase` keeps the history clean.

5. If your pipeline deploys main automatically, the revert deploys with it. Check that the login works in the deployed version.

Afterwards, fix the bug on a separate branch, test it, and merge it through a pull request. Do not commit to main directly.
