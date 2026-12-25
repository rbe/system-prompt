Use `git revert`. It adds a new commit that undoes the bad one, so history isn't rewritten and your colleagues aren't disrupted.

```sh
git switch main
git pull
git log --oneline -10      # find the hash of the bad commit
git revert <hash>
# test the login
git push
```

Your colleagues then just run `git pull`. Tell them now, so they know why their login is broken.

**Don't** use `git reset` and force-push. Your colleagues already have the commit, and their next push could bring it straight back.

**Special cases**
- **Uncommitted changes:** run `git stash` before you start, and `git stash pop` afterwards.
- **It's a merge commit:** use `git revert -m 1 <hash>`. To merge that branch again later, you first have to revert the revert.
- **Several bad commits:** `git revert <oldest>^..<newest>` undoes the whole range, including anything else committed in between.
- **Conflicts:** fix the files, `git add` them, then `git revert --continue`. To back out, use `git revert --abort`.
- **Protected main branch:** do the revert on a new branch and open a pull request.

If the broken version has already been deployed, redeploy after the push.
