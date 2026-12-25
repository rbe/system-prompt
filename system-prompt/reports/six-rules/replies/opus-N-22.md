Undo the commit with `git revert`. This adds a new commit that reverses the change, so the history stays intact and your colleagues only have to pull.

1. Commit or stash your local changes, then get the current state of the branch:
   ```
   git switch main
   git pull
   ```
2. Find the hash of the broken commit:
   ```
   git log --oneline
   ```
3. Revert it:
   ```
   git revert <hash>
   ```
   If it is a merge commit, use `git revert -m 1 <hash>` instead. If Git reports a conflict, resolve it, run `git add` on the files, and then run `git revert --continue`.
4. Test the login, then push:
   ```
   git push
   ```
   If direct pushes to main are blocked, push the revert on a branch and open a pull request.
5. Tell your two colleagues to run `git pull` on main, and to merge main into any branch that they started from the broken state.

Do not use `git reset` with a force push here. Your colleagues still have the broken commit, so it could easily come back with their next push, and you could overwrite newer work.

When you want to bring the change back later, revert the revert commit first and add your fix on top. If you only merge the old branch again, Git treats the commit as already merged and leaves its changes out.
