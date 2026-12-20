# Trying this out for someone

Thank you. You are testing the instructions, not being tested. Where you get stuck, the page is wrong.

## Before you start

- You need a computer you can install software on, and a paid Claude plan ([costs](costs.md)).
- Scan only a network you own or run. Skipping the scan is fine; write down that you did.
- Set aside an evening. Stopping partway and coming back is fine: type `/setup` again.

## What to do

1. Follow the page for your system: [Linux](linux.md), [macOS](macos.md) or [Windows](windows.md).
2. Type `/setup` in Claude and go as far as you can.
3. Don't ask the person who sent you this for help. Asking Claude is fine.

## What to write down

Keep notes as you go, outside this folder. Short is fine:

- the page and step where you paused, guessed or gave up
- what you expected, and what happened
- words you had to look up
- anything you skipped, and why
- how far you got, and roughly how long it took

If a step failed, add the output of `python3 scripts/doctor.py --report` (Windows: `py scripts\doctor.py --report`). Read it before you send it.

## Send it back

Give your notes to the person who asked you. "I finished and nothing went wrong" is worth sending too.

For a step that's broken, you can also open an **I got stuck here** issue on the project's GitHub page. Issues are **public**: no passwords, codes or keys, no IP or MAC addresses, serial numbers, Wi-Fi or device names, no user name (also in a prompt like `name@computer`), nothing from a scan. Check screenshots too.
