# Let Claude drive your browser and apps (optional)

Claude can click through websites and, with the right bridge, work inside desktop programs. Use the most precise tool that fits: an app's own API or command line, then an MCP server (a plug-in that gives Claude tools), then the browser, and screen control last.

Menus and requirements change; check the linked pages. These steps haven't been tried here.

## Before you let it drive

- **It acts as you.** A signed-in browser or app can send, buy, delete and publish. Watch it, and do those last clicks yourself.
- **What it sees goes to Anthropic**, including open pages and screenshots. Close private windows and documents.
- **Pages can lie to it.** Text on a website or screen may try to give Claude instructions.
- **You type passwords, codes and CAPTCHAs.**
- Use Manual mode, and save or back up your work first.

## Claude in Chrome: your own browser

For things you're already signed in to. You need the [Claude in Chrome extension](https://chromewebstore.google.com/detail/claude/fcoeoabgfenejglbffodgkkbkcdhcgfn), Chrome, Edge or another Chromium browser, and a paid Claude plan signed in with `/login` (not an API key). It doesn't work in WSL. [Full guide](https://code.claude.com/docs/en/chrome).

In VS Code, type `@browser` in the Claude box. In a terminal, run `claude --chrome`. Try: *"Open example.com and tell me the main heading."*

It shares your logins. A separate browser profile with only the accounts the task needs is safer.

## Playwright: repeatable browser automation

For testing a site, or a task you want to run the same way again. [Playwright MCP](https://github.com/microsoft/playwright-mcp) (Microsoft, Apache-2.0) needs Node.js 20 or newer:

```bash
claude mcp add playwright -- npx @playwright/mcp@latest --isolated
```

`--isolated` starts a clean browser that forgets its logins on exit. It is not a security boundary. `@latest` runs whatever is newest; put a version number there once it works.

To record your own clicks as a script, add the [Playwright extension](https://marketplace.visualstudio.com/items?itemName=ms-playwright.playwright) to VS Code, or run `npx playwright codegen https://example.com`. Ask Claude to tidy the script, then run it without the AI. Never record a sign-in: the password ends up in the file.

## Computer use: clicking around the desktop

Claude looks at the screen and uses the mouse and keyboard, after you approve each app. It works in the Claude desktop app on macOS and Windows, and in the terminal on macOS only, on eligible plans. **Not on Linux.** See [the docs](https://code.claude.com/docs/en/computer-use). It is slower and less exact than the options above, and browsers are view-only there.

## Other apps: give them a bridge

Almost any program can be automated if it has one of these:

| It offers | How Claude uses it |
|---|---|
| A command line or scripting language | writes and runs the script |
| An API, MIDI or OSC (a network control protocol for music and media apps) | writes a small program that sends messages |
| An MCP server | calls its tools directly |
| Only a window | computer use, where available |

Without any of these, or with an app that blocks automation, it may not be possible. Check the app's terms, above all for games and online services.

## Example: making music

Think of asking *"add a filter after the oscillator and open it slowly"* and watching it happen. These community projects exist; they are **unvetted examples, not recommendations**:

| App | Project | How it connects |
|---|---|---|
| [VCV Rack](https://vcvrack.com/) (Linux, macOS, Windows) | [vcv-rack-plugin](https://github.com/Neural-Harmonics/vcv-rack-plugin) (MIT) | a module that runs an MCP server on your computer |
| FL Studio (**paid**; macOS, Windows) | [fl-studio-mcp](https://github.com/karl-andres/fl-studio-mcp) (MIT) | a script inside FL Studio, linked by virtual MIDI |

For something simpler and built in, VCV Rack's [MIDI-Map](https://library.vcvrack.com/Core/MIDI-Map) module lets MIDI messages turn knobs you've assigned.

Start on a copy of a project, with your speakers turned down: a wrong value can be very loud.

## Before installing someone's bridge

It is code that runs as you. Check that the source is public, the license suits you, it was updated recently and has no open security reports, and ask Claude to read it and say what it connects to. A server that listens on the network should listen on `127.0.0.1` only. Remove it when you're done: `claude mcp remove <name>`.
