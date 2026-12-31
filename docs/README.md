# tui

Build a terminal interface with keyboard and mouse input that redraws only the cells that change.

- [Try the gallery](start.md)
- [Examples](#examples)

## Guides

- [Draw a frame](frame.md) ![](@/jihoop/computer.svg) Open the alternate screen and center a colored greeting.
- [Text and width](text.md) ![](@/jihoop/board.svg) Fit wide characters, accents and emoji into a fixed number of columns.
- [Input and events](events.md) ![](@/jihoop/typewriter.svg) Handle keys, mouse events, pastes, resizing and worker notifications.
- [Jihoox console](jihoox.md) ![](@/jihoop/board.svg) Inspect the bytes and column width of a Hangul syllable in Glyph Lab.

## Examples

Run the palette, then look at the calls that draw a label and wait for a key.

### Color gallery

![Color palette running in jterm](@/gallery.png)

Press Tab or click a color. Press q to leave the gallery. [Get started →](start.md)

### Clip a label

```jihoop
let ink = ui.style(0x8edacb, ui.DEFAULT, ui.BOLD)
let used = ui.label(f, 0, 0, 4, "🍎🍐🍊",
                    ui.ALIGN_LEFT, ink)
```

The four-cell field shows `🍎…` and returns 3. [Text and width →](text.md)

### Wait for input

```jihoop
var key = zeroed(ui.Key)
let status = ui.read_key(&term, -1, &key)
```

A timeout of −1 waits indefinitely. Check the status before using the key. [Keys and paste →](events.md)

## Resources

- [Troubleshooting](troubleshooting.md) Explain spare cells or recover after external output.
- [jterm](https://jihoop-lang.github.io/jterm/) Run the gallery in a Wayland terminal.
- [GitHub ↗](https://github.com/jihoop-lang/tui) Browse the tui source, examples and test plan.
