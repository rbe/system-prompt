Use `git revert`: it adds a new commit that undoes the broken one, so your colleagues' copies stay compatible. Do not use `git reset` with a force push, because that rewrites history they have already pulled.

The steps undo your commit on the main branch. You need the commit's ID and permission to push to main.

1. You update your local main branch:
   ```
   git switch main
   git pull
   ```
2. You find the ID of the broken commit:
   ```
   git log --oneline -10
   ```
3. You revert it, replacing `<commit-id>` with that ID:
   ```
   git revert <commit-id>
   ```
   If the broken commit is a merge commit, use `git revert -m 1 <commit-id>` instead. If Git reports a conflict, resolve it, run `git add` on the files, then run `git revert --continue`.
4. You test the login locally.
5. You push:
   ```
   git push
   ```
   If main is protected, push the revert to a new branch and open a pull request.
6. Your two colleagues run `git pull`.

To check the result, run `git log --oneline -3`: a commit starting with "Revert" should be there. Then test the login again. If the broken version was already deployed, also check that the deployment picked up the revert.

Basis: training knowledge of Git. Confidence: medium.
