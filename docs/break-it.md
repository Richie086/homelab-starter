# Break it on purpose

Ten minutes in a throwaway project, so you see each safety net refuse you before you rely on it. **A refusal here is a pass.** If something that should fail goes through, stop and fix that first.

You need git, pre-commit and the GitHub CLI from your system's page ([Linux](linux.md), [macOS](macos.md), [Windows](windows.md)). Type the commands yourself.

## Make the practice project

These assume the [suggested folders](folders.md), with this tutorial at `~/Repositories/own/homelab-starter`. Adjust the path if yours differs.

```bash
mkdir ~/Repositories/own/practice
cd ~/Repositories/own/practice
git init -b main
cp ../homelab-starter/templates/pre-commit-config.yaml .pre-commit-config.yaml
echo "# practice" > README.md
git add .
git commit -m "Initial commit"
pre-commit install
```

On Windows the last line is `py -m pre_commit install`. The order matters: the hook would refuse that first commit, because it is on `main`.

## 1. Commit straight to main

```bash
echo "hello" >> README.md
git commit -am "Straight to main"
```

**Expect:** `don't commit to branch ... Failed`. The first run downloads the tools, so give it a few minutes. Undo the change:

```bash
git restore --staged --worktree README.md
```

## 2. Commit a secret

Make a **throwaway** key that opens nothing. Press Enter twice when it asks for a passphrase. Don't use a real key or password to test with.

```bash
git switch -c try
ssh-keygen -t ed25519 -C throwaway -f practice-key
git add practice-key
git commit -m "Add a key"
```

**Expect:** `Detect hardcoded secrets ... Failed`, with `RuleID: private-key`. Then remove it and go back:

```bash
git restore --staged practice-key
rm practice-key practice-key.pub
git switch main
```

In PowerShell the second line is `Remove-Item practice-key, practice-key.pub`.

The scanner knows many kinds of secret, not all of them. A home-made password in a config file can get past it.

## 3. Push straight to main

The hook runs on your computer and can be skipped. The ruleset lives on GitHub. This step puts the practice project there: **public**, because rulesets on private repos need a paid plan. It holds only the two files you committed; check with `git ls-files`.

```bash
gh repo create practice --public --source . --push
python3 ../homelab-starter/scripts/protect_repo.py <you>/practice --no-check --apply
```

Use `py` instead of `python3` on Windows, and add `--no-signatures` if you haven't [set up commit signing](keys.md).

Now skip the hook and try to push:

```bash
git commit --allow-empty --no-verify -m "Skip the hook"
git push
```

**Expect:** the commit works, which shows the hook's limit, and the push is **rejected** with a message about repository rule violations and needing a pull request. Undo the commit:

```bash
git reset --keep origin/main
```

## 4. The way that works

```bash
git switch -c say-hello
echo "hello" >> README.md
git commit -am "Say hello"
git push -u origin say-hello
gh pr create --fill
```

Open the pull request in your browser, read the diff, and press **Merge** yourself.

## Clean up

1. On GitHub: the practice repo, **Settings**, then **Delete this repository** at the bottom.
2. On your computer, delete the `~/Repositories/own/practice` folder.

## If something was not refused

| Step | Check |
|---|---|
| 1 or 2 went through | Run `pre-commit install` in that project. Each new clone needs it. |
| 3 pushed | On GitHub, **Settings**, then **Rules**: is `default-branch-integrity` there and active? Did the script print an error? |

What these layers don't stop is listed in [git habits](git-safety.md#what-each-layer-really-stops).
