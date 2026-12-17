# Let GitHub remember

A few months from now you won't remember why you changed something. Write it where you'll find it.

| Tool | Use it for |
|---|---|
| **Issues** | one per change or bug: context, scope, out of scope. Also anything you changed by hand. The closed issues are your history |
| **Pull requests** | what changed and how it was checked. `Closes #<issue>` links the two |
| **Project board** | what's next, doing, done. One per repo, and nothing gets worked on off the board |
| **CHANGELOG.md** | what changed, in plain words, updated in the same pull request ([format](https://keepachangelog.com)) |
| **Actions** | the checks that run by themselves on every pull request |
| **README** | how to run it, a current status checklist, and each gotcha next to its step |

## Board

```bash
gh auth refresh -s project      # lets gh manage boards
gh project create --owner <you> --title "<repo> roadmap"
gh project link <number> --owner <you> --repo <you>/<repo>
gh project item-add <number> --owner <you> --url <issue or PR link>
```

Note the board number in the project's `CLAUDE.md` so Claude adds new issues to it. This gives `gh` more access; see [what keys don't cover](keys.md).

## Actions

Copy [the CI starter](../templates/ci.yml) to `.github/workflows/ci.yml` and add your tests. Copy [the Dependabot file](../templates/dependabot.yml) to `.github/dependabot.yml` to get update pull requests, which you review like any other.

- Give workflows read-only permissions and add more only for the job that needs it.
- Pin third-party actions to a commit SHA.
- Never let a workflow approve or merge pull requests.
- Don't use `pull_request_target` on a public repo: it can hand your secrets to a stranger's code.

## Public repos

Everything is public, including issues, history and Actions logs. Deleting a file later doesn't remove it from history. Before the first push, check for names, addresses, hostnames and your commit email (GitHub offers a private `noreply` address in email settings).
