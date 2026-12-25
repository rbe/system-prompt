Undo it with `git revert`: it adds a new commit that reverses the bad one, and you push that commit. Do not rewrite main, because your colleagues already pulled the bad commit.

Steps, all done by you:

1. Run `git log --oneline -5` and copy the hash of the commit that breaks the login.
2. Run `git pull` so that your main branch is current.
3. Run `git revert <hash>`. Git opens a message; save it and close the editor.
4. Test the login on your machine.
5. Run `git push origin main`.
6. Tell the two colleagues to run `git pull`. They need no reset and no rebase.

Do not run `git reset --hard` followed by `git push --force`. That rewrites main, and your colleagues then get conflicts or lose local work.

Side effects to check: if your project deploys main automatically, the revert deploys too, so watch that deployment. If main is protected, the push is refused; then run `git switch -c revert-login`, push that branch, and open a pull request for it.

Check the result: `git log --oneline -3` shows your revert commit on top, and after the colleagues pull, the login works for them.

Basis: training knowledge of how `git revert` and force pushes work; I did not check your repository. Confidence: medium.
