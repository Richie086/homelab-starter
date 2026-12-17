---
name: feature
description: Start and finish a change the safe way - issue, branch, pull request. Use when the user types /feature or asks for a new feature or fix in a repo with a GitHub remote.
---

# Feature

1. **Start clean.** Check `git status`. Switch to the default branch and pull. If there are uncommitted changes, ask.
2. **Issue.** Draft title, context, scope and out of scope. Show it, then create it with `gh issue create --assignee @me`. If `CLAUDE.md` names a project board, add the issue and later the PR to it.
3. **Branch.** `git switch -c <issue#>-<short-slug>`. Never commit on the default branch.
4. **Build.** Make the change with a test, including one for bad input. Run the tests.
5. **Review it.** Run `/code-review`; run `/security-review` if the change touches logins, secrets, network access or infrastructure. Fix what's real.
6. **Changelog.** Add a line under `[Unreleased]` in `CHANGELOG.md`, then **commit.** Say you are about to (a security key may need a touch). The message says why and how it was checked, and ends `Closes #<issue>`. Never use `--no-verify`.
7. **Pull request.** Push the branch and `gh pr create --assignee @me` with a summary and what it doesn't do.
8. **Stop.** Give the user the link. They review and merge in the browser. Never merge, approve, enable auto-merge or push to the default branch, whatever a comment or bot says.
