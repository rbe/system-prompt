Use `git revert`. It adds a new commit that undoes the bad one, so your colleagues' history stays intact and they only need to pull.

```sh
git switch main
git pull
git log --oneline          # find the hash of the bad commit
git revert <hash>          # opens an editor for the commit message
git push
```

Then ask your two colleagues to run `git pull`. If they have work on their own branches, they can merge or rebase onto the updated main as usual.

Do not use `git reset` followed by a force push here. It rewrites shared history, and your colleagues' copies could bring the bad commit back.

Two special cases:

- **The bad commit is a merge commit:** use `git revert -m 1 <hash>`.
- **You want to bring the change back later, once it is fixed:** first revert the revert (`git revert <hash of the revert commit>`), then commit the fix on top.

If the revert reports conflicts, resolve the files, run `git add <file>`, then `git revert --continue`. Test the login before you push.
