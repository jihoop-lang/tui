# tui

[한국어](README.ko.md) · [Gallery source](examples/gallery.jhp) · [jihoop](https://github.com/jihoop-lang/jihoop)

A small terminal UI library written in jihoop. It owns the alternate
screen, decodes a stream of keys and pastes, and sends only changed runs
of cells to the terminal. The gallery uses 24-bit color, with no font
or third-party runtime dependency.

## Try the gallery

Use x86-64 or AArch64 Linux and a UTF-8 terminal. Install the
[current jihoop build](https://jihoop-lang.github.io/jihoop/#install)
with `@std/terminal.jhp` (jihoop commit `03ab3e6` or newer).
The original v0.8.0 tag predates this module.

```sh
git clone https://github.com/jihoop-lang/tui.git
cd tui
./dev
out/tui
```

Select a color with the arrows and quit with **q**. Set `JIHOOP` to an
absolute compiler path for a local build. `./dev test` runs unit and PTY
tests with Python 3 and jihoop at both optimization levels.

## Draw a frame

In a jihoop project, add the library with
`jihoop add tui git https://github.com/jihoop-lang/tui.git branch main`.
Commit the generated lockfile. This program waits for a key after drawing.

```jihoop
import "@tui/tui.jhp" as ui

fn main() -> i64 {
    var term = zeroed(ui.Session)
    if !ui.open(&term) { return 1 }
    var display = zeroed(ui.Screen)
    ui.init(&display)
    let f = ui.begin(&display, term.rows, term.cols)
    if f != null {
        ui.text(f, 0, 0, "Hello, 한글", ui.style(0x8edacb, ui.DEFAULT, ui.BOLD))
        if ui.present(&display, 1) {
            var key = zeroed(ui.Key)
            ui.read_key(&term, -1, &key)
        }
    }
    ui.destroy(&display)
    if !ui.close(&term) { return 1 }
    0
}
```

## Contracts

- [Session](src/session.jhp) uses stdin and stdout. Open it before
  starting threads and close it on every exit path. Handle `RESIZE` by
  drawing at the new size and `CLOSE` by leaving the loop. A forked
  child should call `restore_signals` before exec. A fatal crash or
  SIGKILL cannot run cleanup.
- [Input](src/input.jhp) returns one event for each key, with a Unicode
  scalar or special key code and a bit mask of `CTRL`, `ALT` and `SHIFT`.
  `read_key` returns 1 for an event, 0 for timeout and a negative errno
  on failure. Copy `key.text` before reading again. Paste events occur
  between `PASTE_BEGIN` and `PASTE_END`. Treat the chunks as bytes,
  since a boundary may bisect a UTF-8 sequence.
  To sleep until a key, signal, deadline or worker notification, call
  `read_event(&term, timeout_ms, fd, &key)`. When `key.code == WAKE`,
  drain the supplied descriptor or stop watching it on EOF or error.
- [Screen](src/screen.jhp) uses zero-based column and row coordinates.
  Draw into a fresh `begin` frame with `fill`, `text`, `write`, `box` and
  `cursor`. The cursor defaults to hidden. `begin` rejects dimensions
  outside 1–4096 and grids larger than 1,048,576 cells. Finish with
  `present` or take the bytes with `encode`. A repeated identical frame
  emits zero bytes. Use `invalidate` after external terminal output.
- [Text](src/unicode.jhp) supports wide Hangul and CJK, combining accents
  and common emoji clusters. Ambiguous characters count as one cell.
  Widths can differ across terminals and Unicode versions. Control
  characters and malformed sequences render as question marks. Expand
  tabs and split lines in the application before drawing.

The library targets VT-compatible terminals with true color and bracketed
paste. It uses the Linux raw mode functions in jihoop's standard library.
Applications own the event loop, theme and widget state.

Licensed under [Apache-2.0](LICENSE).
