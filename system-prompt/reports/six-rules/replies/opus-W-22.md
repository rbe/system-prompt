Use `git revert`. It adds a new commit that undoes the broken one, so the history stays intact and your colleagues only need to pull again. Do not use `git reset` with a force push here: your colleagues already have the commit, and it could easily come back through their next push.

1. Update your local main branch and find the commit:

   ```
   git switch main
   git pull
   git log --oneline
   ```

2. Revert it, using the hash from the log:

   ```
   git revert <hash>
   ```

   Git opens an editor with a prepared commit message. Save and close it. If later commits changed the same lines, Git reports a conflict. In that case, fix the files, run `git add <file>`, and then `git revert --continue`.

3. Check that the login works locally, then push:

   ```
   git push
   ```

   If your main branch does not accept direct pushes, put the revert on a new branch and open a pull request.

4. Tell your two colleagues to run `git pull` on main. If they have started a branch from the broken state, they should also merge or rebase onto the new main.

If the broken commit is a merge commit, use `git revert -m 1 <hash>` in step 2.

The revert only changes the code. If your deployment does not run automatically after a push, you also have to deploy again before the login works for your users.

When you want to bring the change back with a fix, first revert the revert commit (`git revert <hash of the revert>`) on a new branch and then add the fix there. If you simply merge the old branch again, Git treats the commit as already included and leaves its changes out.
