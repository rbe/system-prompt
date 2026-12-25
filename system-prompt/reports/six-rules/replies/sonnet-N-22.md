Revert the commit instead of removing it from history. A revert adds a new commit that undoes the change, so your colleagues can simply pull it.

1. Update your local branch: `git switch main`, then `git pull`.
2. Find the hash of the broken commit: `git log --oneline -10`.
3. Undo it: `git revert <hash>`. If it is a merge commit, use `git revert -m 1 <hash>`. If there are conflicts, resolve them, `git add` the files and run `git revert --continue`.
4. Check that login works again.
5. Publish the fix: `git push`.
6. Ask your two colleagues to run `git pull`.

Do not use `git reset` with a force push here. Your colleagues already have the commit and could easily push it back.

When you want to bring your change back with the bug fixed, start by reverting the revert (`git revert <hash of the revert commit>`) and fix the login on top of that.
