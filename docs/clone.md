# How to clone a repo

Cloning copies a repo from GitHub to your computer: all its files and its history. You do it once per repo. After that you update your copy with `git pull`.

## 1. Install Git

Follow the Git step for your system, then close and reopen the terminal:

- **Windows:** [Windows setup](windows.md), section 1 (`winget install --id Git.Git`)
- **macOS:** [macOS setup](macos.md) (running `git --version` offers to install it)
- **Linux:** [Linux setup](linux.md), section 2 (`sudo apt install git`)

Check it worked:

```
git --version
```

## 2. Pick a folder

Keep your repos together in one place, outside OneDrive and other synced folders. [Folder layout](folders.md) suggests one. Make it and go into it:

- **Windows (PowerShell):** `mkdir "$env:USERPROFILE\Repositories" -Force; cd "$env:USERPROFILE\Repositories"`
- **macOS and Linux:** `mkdir -p ~/Repositories && cd ~/Repositories`

## 3. Clone

On the repo's GitHub page, click the green **Code** button and copy the **HTTPS** address. Then run:

```
git clone https://github.com/<owner>/<repo>.git
cd <repo>
```

This makes a folder called `<repo>` with everything in it.

## 4. Check it worked

```
git status
```

It should say `On branch main` and `nothing to commit, working tree clean`.

## If something goes wrong

- **`git: command not found`** (or "not recognized"): Git isn't installed, or the terminal needs reopening.
- **It asks you to sign in:** a private repo, or your first push. Sign in in the browser window it opens. Never paste a password or token into a chat or a file.
- **`destination path '<repo>' already exists`:** you already cloned it. Run `cd <repo>`, then `git pull` to update.
- **`Permission denied (publickey)`:** you used a `git@github.com:` address. Use the HTTPS one, or set up a key first ([keys](keys.md)).
- **`Repository not found`:** check the spelling, and that you are signed in to an account that can see it.

Not tried by a first-time learner yet.
