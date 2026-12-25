Use `git revert`. It adds a new commit that undoes the bad one, so your colleagues only need a normal `git pull`. Do not use `git reset` and a force push: that rewrites the history your colleagues already have, and the bad commit can easily come back with their next push.

1. Get the current state and find the commit:

   ```
   git switch main
   git pull
   git log --oneline
   ```

2. Undo it, with the hash from the log:

   ```
   git revert <hash>
   ```

   Git opens an editor for the commit message. Save and close it.

3. Check that the login works again, then push:

   ```
   git push
   ```

   If your main branch does not accept direct pushes, put the revert on a branch and open a pull request.

4. If your main branch deploys automatically, check that the revert has been deployed too.

**Message to your two colleagues:**

> My last commit on main broke the login. I have reverted it. Please run `git pull` on main. If you have started a branch since then, merge main into it as well.

**Special cases**

- **The commit is a merge commit:** use `git revert -m 1 <hash>`. This keeps the state of main before the merge.
- **Git reports a conflict:** someone has since changed the same lines. Fix the files, run `git add <file>`, then `git revert --continue`. `git revert --abort` takes you back to the start.
- **The commit contains a password or key:** a revert is not enough, because it stays in the history. Replace the password or key right away.

**When you have the fix:** the original commit counts as already merged, so merging its branch again will not bring the change back. Start a new branch from main, run `git revert <hash of the revert commit>` there, and add your fix on top.
