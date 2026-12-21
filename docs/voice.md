# Talk to Claude, and hear it back (optional)

> **Partly tried.** Dictation with the microphone button worked on Ubuntu. Not tried yet: the `Ctrl+D` shortcut, macOS, Windows, hearing replies and the terminal version. Those follow the official documentation. Try them on a throwaway question first.

You can speak your prompts instead of typing them. Hearing Claude's replies read aloud takes more work, see [Hear the replies](#hear-the-replies).

## Know this first

- **Your speech leaves your computer.** Dictation sends the recording to Anthropic's servers for transcription. Nothing is transcribed locally. Don't dictate passwords, keys or private details, any more than you would type them in the chat.
- **You need a Claude account sign-in** (the paid plan you already need, see [costs](costs.md)). It doesn't work with an API key or with Bedrock, Google Cloud or Foundry.
- **You need a microphone on the computer you're sitting at.** It doesn't work in VS Code windows connected over SSH, in dev containers or in Codespaces.
- **Transcription doesn't use up your plan's messages.**

## Turn on dictation in VS Code

1. Open the Claude panel and sign in ([working with Claude](working-with-claude.md)).
2. Click the **microphone** button in the prompt box. Click it again to stop. The documentation also lists `Ctrl+D` (`Cmd+D` on a Mac) while the panel is focused; that is untried.
3. Allow the microphone if your system asks. [Your system's page](#microphone-on-your-system) says where to check.
4. Speak. Your words appear in the prompt box.
5. **Read them, fix any mistake, then press `Enter` yourself.**

It stops by itself after 60 seconds without recognized words, or 10 minutes in all. Words already recognized stay in the box, and nothing is sent. Dictation uses English unless Claude's `language` setting, or VS Code's `accessibility.voice.speechLanguage`, says otherwise.

Dictation is tuned for coding words such as `regex`, `OAuth` and `localhost`. Mishearings still happen, mostly with names.

## Making changes by voice

Dictation only fills the prompt box. Claude then works as it always does, so the safety nets are the same: stay in **Manual** mode and read each permission prompt ([working with Claude](working-with-claude.md)). Two habits matter more with voice:

- **A misheard word is an instruction.** "Delete the old branch" and "delete the whole branch" sound alike. Read the text before you send it.
- **Don't combine voice with auto mode.** Speaking quickly and approving nothing is how a mistake gets through. Approve each permission prompt with the keyboard or mouse.

If you use the terminal version, `/voice tap` **sends the prompt by itself** when you tap to stop, if it holds three or more words. Prefer `/voice hold`, which waits for `Enter`. The terminal version isn't installed by default; see [what the extension includes](linux.md#3-claude-code-extension).

## Hear the replies

Claude Code has no built-in "read the answer aloud" setting. Your options:

| Option | What you get |
|---|---|
| **A screen reader** | The Claude panel works with screen readers without setup. Each reply is announced once it is complete, with code blocks summarized by their line count. Requests for permission are announced too. |
| **VS Code's speech features** | VS Code has its own voice features, including reading replies aloud ([voice support](https://code.visualstudio.com/docs/configure/accessibility/voice)). They are made for VS Code's own chat. Nothing in the documentation says they work in Claude's panel, so test before counting on it. |
| **A hook that speaks** | Claude Code can run your command when it finishes, as [the chime](alerts.md) does. A command that speaks the reply is possible, but this guide doesn't include one yet. |

Screen readers need practice. They read everything on the screen, not only replies.

| System | Screen reader |
|---|---|
| Linux | Orca. Turn it on in your accessibility settings, or run `orca` |
| macOS | VoiceOver: `Cmd+F5` |
| Windows | Narrator: `Win+Ctrl+Enter` |

## Microphone on your system

| System | Check |
|---|---|
| Linux | your sound settings: the right **input** device chosen and not muted |
| macOS | System Settings, Privacy & Security, Microphone: **Visual Studio Code** on |
| Windows | Settings, Privacy & security, Microphone: access on, and allowed for desktop apps |

## If it doesn't work

| Message or symptom | Try |
|---|---|
| Asks you to sign in | sign in with your Claude account, not an API key |
| `No audio detected from microphone` | the wrong or muted input device in your system's sound settings |
| `No speech detected` | speak closer, cut background noise, and check the language |
| Words in the wrong language | set Claude's `language` setting |
| Fails behind a work or school proxy | a TLS-inspecting proxy can block it; see [Claude's troubleshooting page](https://code.claude.com/docs/en/vs-code-troubleshooting.md) |

Official pages: [voice dictation](https://code.claude.com/docs/en/voice-dictation.md) and [the VS Code extension's settings and shortcuts](https://code.claude.com/docs/en/vs-code-settings.md).
