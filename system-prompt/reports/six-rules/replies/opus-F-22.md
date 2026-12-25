Undo the commit with `git revert`, and do not remove it with `git reset` and a force push. A revert adds a new commit that reverses the change. Your colleagues then only need a normal pull. A force push would rewrite the history that they already have, and one of them could push the broken commit back.

You need a working copy without uncommitted changes, and the right to push to `main`.

1. You tell your two colleagues not to build on the current `main` until the fix is there.
2. You update your copy and find the hash of the broken commit:
   ```
   git switch main
   git pull
   git log --oneline
   ```
3. You reverse the commit and push:
   ```
   git revert <hash>
   git push
   ```
   Git opens an editor with a prepared commit message. Save and close it.
4. Your colleagues run `git pull` on `main`. Anyone who has a branch with the broken commit merges `main` into it.

To check the result, run `git log --oneline`. The top entry should start with "Revert". Then test the login.

Special cases:
- **The commit is a merge commit:** use `git revert -m 1 <hash>`.
- **`main` is protected against direct pushes:** make the revert on a new branch and open a pull request.
- **The commit contains a password or key:** a revert leaves it in the history. Change that password or key at once.

If you want the change back later, revert the revert commit first and then add your fix. Merging the old branch again does not bring the reverted change back.

Basis: training knowledge of Git; I have not seen your repository. Confidence: medium.
