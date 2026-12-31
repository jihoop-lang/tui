# tui 0.4.0

[Manual](https://jihoop-lang.github.io/tui/) · [The Jihoop Project](https://jihoop-lang.github.io/) · [Contributing](https://github.com/jihoop-lang/.github/blob/main/CONTRIBUTING.md)

[Korean](README.ko.md) · [Gallery source](examples/gallery.jhp) · [jihoop](https://github.com/jihoop-lang/jihoop)

A small terminal UI library written in jihoop. It owns the alternate
screen, decodes keys, mouse events and pastes, and sends only changed runs
of cells to the terminal. The gallery uses 24-bit color, with no font
or third-party runtime dependency.

## Try the gallery

Use Git and [Jihoop 0.30.0](https://jihoop-lang.github.io/jihoop/#install) or later.
Find the gallery in the catalog and install it with its license.

```sh
jihoop tool search tui
jihoop install tui
jihoop tool run tui -- --version
jihoop tool run tui
```

The short name selects `main`. The explicit command is
`jihoop install https://github.com/jihoop-lang/tui.git --branch main`.
Use `jihoop tool path tui` to find the installed executable.

For development, run the gallery in a UTF-8 terminal on Linux x86-64 or
AArch64, Apple Silicon macOS or Windows x64. On Windows choose a VT-capable
console such as Windows Terminal and run `out/tui.exe`.

```sh
git clone https://github.com/jihoop-lang/tui.git
cd tui
jihoop build --offline
out/tui --version
out/tui
```

Select a color with **←** and **→** or **Shift+Tab** and **Tab**. You can
also click or drag across the colors and use the wheel. Resize the terminal
down to 24 × 13 to see labels shorten. Quit with **q**.

## Glyph Lab on Jihoox

[Glyph Lab](examples/jihoox.jhp) shows UTF-8 bytes and bits for Hangul
syllables, jamo, combining marks, emoji or your own input. The
[Jihoox console guide](docs/jihoox.md) explains how to send the same
frame to the physical screen and a serial terminal.

```sh
jihoop test --offline console gallery hosts/jihoox
jihoop -C ../jihoox build sdk --offline
JIHOOP_LIB="$PWD/../jihoox/out/sdk/lib" jihoop build gallery --offline -O3
```

Include `out/gallery` as `/bin/gallery` in the guest image. Enter
`jihoox.run("/bin/gallery")` at `jihoox>`. Press Tab to switch samples,
Left or Right to inspect a glyph and Enter to edit. Escape returns to
inspection. Q quits.
`tui.jihoox` needs only the console and clock services. The regular
`import tui` text functions still work without a target SDK.

## Test the library

Use `jihoop test --list` to browse the [groups](tests/main.jhp) and
`jihoop test --show unit/unicode` to see the source. Select a case with
`jihoop test unit/unicode` or a group with `jihoop test unit`. On any
desktop host, `jihoop ci desktop --offline` runs the portable cases at
both optimization levels. On Linux, `jihoop ci --offline` also exercises
real pseudo-terminals and pipes.

The Linux [terminal fixtures](testing/terminal.jhp) accept a task context,
an argument list and a working directory. Use `term.open(ctx, words, dir,
term.Terminal, 89, 29)` to open a session. The child inherits the context's
environment. Use `clear_env` and `set_env` on a copy to isolate it.
Call `term.until(child.frames, "ready")` for each marker. It keeps the
remaining bytes for the next read. Send keys with
`term.send(ctx.mem, child.writer, "q")` and call `term.finish(child)` to
check the exit code and restored modes. Call `term.close(child)` to stop
an unfinished session and release its descriptors.
For startup measurements, `child.started_ns` records `std.time.monotonic_ns()`
immediately before launch, after setting up the terminal or pipes.

Use `term.Pipes` for ordinary streams or `term.Diagnostics` for stderr.
`term.close_input(child)` sends EOF. `term.wait_child(child, 4000)` returns
the raw wait status. See [pipes](tests/pipes.jhp) and
[gallery sessions](tests/terminal.jhp) for working examples.

## Draw a frame

Run `jihoop add tui` inside your project to use the library from `main`.
Commit `project.jhp` and `jihoop.lock`. For a sibling checkout, use
`jihoop add tui path ../tui`. The package entry is [mod.jhp](mod.jhp).
Existing `import "@tui/tui.jhp" as ui` imports continue to work.
This program waits for a key after drawing.

```jihoop
import tui as ui

fn main() -> i64 {
    var term = zeroed(ui.Session)
    if !ui.open(&term) { return 1 }
    var display = zeroed(ui.Screen)
    ui.init(&display)
    let f = ui.begin(&display, term.rows, term.cols)
    if f != null {
        let ink = ui.style(0x8edacb, ui.DEFAULT, ui.BOLD)
        ui.label(f, 0, 0, f.cols, "Hello, Jihoop!", ui.ALIGN_CENTER, ink)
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

## Place a cursor at a byte offset

Use `ui.boundary_at_or_before(s, n, offset)` to move to the start of a
glyph and `ui.boundary_at_or_after(s, n, offset)` to reach its end. Both
keep an existing boundary unchanged. In `A한B`, byte offset 4 is between
two jamo of the same syllable. The two calls return 1 and 10. See
[moving by glyph](docs/text.md) for examples with ranges and invalid bytes.

## Prepare a label in checked Jihoop

[The terminal renderer](src/unicode.jhp) imports the checked `printable`
predicate from [label.jihoop](label.jihoop). The same module's
`labelText` function accepts a complete
byte string and returns `Option(String)` with `Alloc` and `State` effects.
It replaces each malformed byte, C0 or C1 control, DEL, directional
embedding, override or isolate with `?`. A real U+FFFD is preserved.
Each replacement fits in the consumed prefix, so the filter needs only
one mutable copy of its input. Use the existing glyph functions for
cursor motion and clipping after filtering.

The [example](examples/label.jihoop) reads a regular file of up to 16 MiB
and emits the result without a trailing newline. It opens no terminal
session. Combine paste chunks before calling `labelText`, since a chunk
can end inside a valid UTF-8 encoding.

```sh
jihoop build checked_label --offline -O3
printf '안녕\tGori\n' > out/input.txt
out/checked-label out/input.txt
jihoop test --offline -O3 checked
```

The example prints `안녕?Gori?`. The optional tests compare the output
with [the native scalar functions](src/unicode.jhp). Two checked
properties show each selected scalar is printable and a second pass
keeps it unchanged.

```sh
jihoop check --offline --cubical-proof out/label.jcube label.jihoop
jihoop check --offline --cubical-goals out/label.jgoals label.jihoop
jproof out/label.jcube out/label.jgoals
```

## Fit a label to a column

`ui.label(frame, x, y, width, text, alignment, style)` aligns text in
the visible part of a field. Choose `ui.ALIGN_LEFT`, `ui.ALIGN_CENTER`
or `ui.ALIGN_RIGHT`. A long label ends in `…` at a glyph boundary.
For example, `🍎🍐🍊` in four cells becomes `🍎…` and uses three cells.
The function returns the cells used and leaves the remaining padding
untouched. Use `ui.fill` first to color the whole field.

## Contracts

- [Session](src/session.jhp) uses stdin and stdout. Open it before
  starting threads and close it on every exit path. Handle `RESIZE` by
  drawing at the new size and `CLOSE` by leaving the loop. Linux uses
  signalfd. macOS and Windows sample the viewport while waiting for input.
  On Unix set `cmd.clear_signal_mask = true` when launching a worker with
  `std.process` or call `restore_signals` after fork and before exec.
  A fatal crash or forced termination cannot run cleanup.
- [Input](src/input.jhp) returns one event for each key, with a Unicode
  scalar or special key code and a bit mask of `CTRL`, `ALT` and `SHIFT`.
  `read_key` returns 1 for an event, 0 for timeout and a negative errno
  on failure. If a read would block, the session waits again using
  the remaining timeout. Copy `key.text` before reading again. Paste events occur
  between `PASTE_BEGIN` and `PASTE_END`. Treat the chunks as bytes,
  since a boundary may bisect a UTF-8 sequence.
  To sleep until a key, signal, deadline or worker notification, call
  `read_event(&term, timeout_ms, fd, &key)`. When `key.code == WAKE`,
  drain the supplied descriptor or stop watching it on EOF or error.
- [Mouse input](docs/events.md#mouse-input) is off by default. After
  `ui.open`, call `ui.set_mouse(&term, true)` to request clicks, drags
  and wheel events. For `key.code == ui.MOUSE`, use `key.mouse.x` and
  `key.mouse.y` as zero-based cell coordinates. `ui.close` turns tracking off.
- [Screen](src/screen.jhp) uses zero-based column and row coordinates.
  Draw into a fresh `begin` frame with `fill`, `text`, `label`, `write`, `box` and
  `cursor`. The cursor defaults to hidden. `begin` rejects dimensions
  outside 1–4096 and grids larger than 1,048,576 cells. Finish with
  `present` or take the bytes with `encode`. A repeated identical frame
  emits zero bytes. Use `invalidate` after external terminal output.
- [Text](src/unicode.jhp) keeps nonspacing and enclosing marks with
  their base, so `ก่` and `שָׁ` each take one cell. Wide Hangul and CJK
  characters take two cells. Joined emoji such as `👩‍⚕️` and flags such
  as `🇰🇷` each take two cells. Ambiguous characters count as one cell.
  Widths can differ across terminals and Unicode versions. Control
  characters and malformed sequences render as question marks. Expand
  tabs and split lines in the application before drawing.

The library targets VT-compatible terminals with true color and bracketed
paste. It uses `std.terminal` for raw input on each native host.
Applications own the event loop, theme and widget state.

## Checking the mark table

The generated table ships with the library. To verify it, download
[DerivedGeneralCategory.txt](https://www.unicode.org/Public/18.0.0/ucd/extracted/DerivedGeneralCategory.txt)
and the [Unicode license](https://www.unicode.org/license.txt). From the
repository root run `jihoop scripts/marks.jhp DerivedGeneralCategory.txt license.txt --check`.
Omit `--check` to regenerate `src/mark_data.jhp`.

Licensed under [Apache-2.0](LICENSE).
