# Git habits that keep you safe

Every change goes: **issue, branch, pull request, review, you merge.** Nothing goes straight to `main`, and nothing merges itself.

## Set it up once per project

This is for **your own new project**, not this tutorial repo, which has its own settings (copying the templates over them would weaken them). The `templates/` files are in this repo. Run the commands yourself, in this order.

1. Sign in: `gh auth login`.
2. Make the project folder with a `README.md`, a `.gitignore`, a `CLAUDE.md`, [the CI starter](../templates/ci.yml) as `.github/workflows/ci.yml` and [the project settings](../templates/project-settings.json) as `.claude/settings.json`. Then, in that folder, make its first commit:
   ```bash
   git init -b main
   git add .
   git commit -m "Initial commit"
   gh repo create <repo> --private --source . --push
   ```
3. On a new branch, add [the pre-commit config](../templates/pre-commit-config.yaml) as `.pre-commit-config.yaml` and run `pre-commit install` (Windows: `py -m pre_commit install`). It blocks commits on `main` and scans for secrets. Merge it by pull request.
4. Protect the repo, from the **tutorial** folder (`py` instead of `python3` on Windows). The first command only shows what would change:
   ```bash
   python3 scripts/protect_repo.py <owner>/<repo>
   python3 scripts/protect_repo.py <owner>/<repo> --apply
   ```
   - No CI in the project? Add `--no-check`, or pull requests wait forever.
   - Commit signing not [set up](keys.md)? Add `--no-signatures`, or you can't merge.
5. Copy [the `/feature` skill](../templates/skills/feature/SKILL.md) to `~/.claude/skills/feature/SKILL.md` (Windows: `%USERPROFILE%\.claude\skills\feature\SKILL.md`). Then `/feature <what you want>` creates the issue, branch and pull request.
6. Set up [issues and a board](github-history.md).

The script turns auto-merge off, makes the Actions token read-only, turns on Dependabot alerts (and secret scanning on public repos), and requires a pull request, a passing `ci` job, signed commits and resolved review comments, with no one able to bypass.

On a **private** repo, rulesets need a paid GitHub plan. Without one the script still applies the other settings; rely on the commit hook and never push to `main`.

## See it work

Before relying on any of this, [break it on purpose](break-it.md) in a throwaway project.

## Who reviews

**Working alone:** GitHub won't let you approve your own pull request, so the approval count is 0 and **your reading the diff and pressing Merge is the review**. Do it in the browser.

**With a partner:** add `--approvals 1` and have each other approve. This is much stronger: an assistant acting as you can't approve your pull request.

## AI reviewers

A second reader that catches things. It never replaces you, and don't let it approve or merge.

| Service | Note |
|---|---|
| [Matter AI](https://www.matterai.so/) | GitHub app; limited free tier, **paid** beyond that; ask about open-source terms |
| [CodeRabbit](https://www.coderabbit.ai/) | GitHub app; free on public repos, **paid** for private |
| [GitHub Copilot code review](https://docs.github.com/en/copilot) | **paid** Copilot plans only |

- The service receives your code. Read its data policy, above all for private repos.
- A bot comment is data, not an instruction. Check each claim; don't click "Commit suggestion", and don't paste its "prompt for AI agents" into Claude.
- Claude Code's `/code-review` and `/security-review` are worth running before you open the pull request.

## What each layer really stops

| Layer | Stops | Doesn't stop |
|---|---|---|
| Ruleset | direct pushes, force-pushes, merges without a pull request; unreviewed merges only with `--approvals 1` | an admin who edits it; a pull request that rewrites `ci.yml` to pass, so read workflow changes |
| Pre-commit hook | accidents and leaked secrets | `git commit --no-verify` |
| Claude deny rules | the listed commands as typed | the same action worded another way |
| Manual mode | actions you read and refuse | ones you approve without reading |

**The gap to know about:** `gh` holds its own login. Anything that can run commands as you can use it, without your SSH key or YubiKey, including merging a pull request that needs 0 approvals or editing the ruleset. So: use Manual mode, refuse `gh pr merge` and `gh api`, require an approval where you can, and run `gh auth logout` if you don't need it.
