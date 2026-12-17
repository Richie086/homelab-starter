# Make VS Code comfortable

Optional, and worth ten minutes: you'll be reading a lot.

## Themes

`Ctrl+K Ctrl+T` (Mac: `Cmd+K Cmd+T`) previews installed color themes as you arrow through them. To find more, search `@category:themes` in Extensions.

Some to try:

| Extension ID | What it is |
|---|---|
| `joshumcode.functional-contrast` | contrast-focused color themes |
| `itsvaibhavmishra.chromaleon-theme` | color themes and file icons |
| `ugurdeser.theme-gallery` | a theme browser: look through themes in one place |

A theme can be more than colors: **an extension can run code with your permissions**. Check the publisher, install count, source link and last update, especially for small extensions like a theme browser, and uninstall what you don't keep.

## Fonts and size

[Atkinson Hyperlegible](https://www.brailleinstitute.org/freefont/) (free) keeps look-alike characters such as `0 O` and `1 l I` apart. Install the Mono and Next versions, then add to your user settings (`Ctrl+Shift+P`, "Preferences: Open User Settings (JSON)"):

```json
{
  "editor.fontFamily": "'Atkinson Hyperlegible Mono', monospace",
  "terminal.integrated.fontFamily": "'Atkinson Hyperlegible Mono', monospace",
  "chat.fontFamily": "'Atkinson Hyperlegible Next', sans-serif",
  "markdown.preview.fontFamily": "'Atkinson Hyperlegible Next', sans-serif",
  "editor.fontSize": 18,
  "terminal.integrated.fontSize": 18,
  "chat.fontSize": 18,
  "editor.lineHeight": 1.5,
  "editor.wordWrap": "on"
}
```

## Handy

- Open Markdown as a preview: `"workbench.editorAssociations": { "*.md": "vscode.markdown.preview.editor" }`
- [Sounds and reminders](alerts.md)
