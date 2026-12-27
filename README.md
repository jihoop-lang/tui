# tui 0.2.1

[Manual](https://jihoop-lang.github.io/tui/) · [The Jihoop Project](https://jihoop-lang.github.io/) · [Contributing](https://github.com/jihoop-lang/.github/blob/main/CONTRIBUTING.md)

[한국어](README.ko.md) · [Gallery source](examples/gallery.jhp) · [jihoop](https://github.com/jihoop-lang/jihoop)

A small terminal UI library written in jihoop. It owns the alternate
screen, decodes a stream of keys and pastes, and sends only changed runs
of cells to the terminal. The gallery uses 24-bit color, with no font
or third-party runtime dependency.

## Try the gallery

`jpm install tui` installs the gallery from a matching GitHub release or
builds it with jbuild. To install the 0.2.1 binary for your host, run
`jpm install tui --tag v0.2.1 --binary`. For the source checkout at
`jpm path tui`, use `jpm install tui --source` with jbuild 0.2.0 or later.

Use a UTF-8 terminal on Linux x86-64 or AArch64, Apple Silicon macOS
or Windows x64. On Windows use a VT-capable console such as Windows
Terminal and run `out/tui.exe`. Use [Jihoop 0.16.0](https://github.com/jihoop-lang/jihoop)
or later and the matching libraries for `std.terminal.read_input`, `std.time`
and `libjihoop.platform.os_retryable_io`.

Use [jbuild 0.2.0](https://github.com/jihoop-lang/jbuild) or later for builds and tests.

```sh
git clone https://github.com/jihoop-lang/tui.git
cd tui
jbuild build
out/tui --version
out/tui
```

Select a color with **←** and **→** or **Shift+Tab** and **Tab**. Resize
the terminal down to 24 × 13 to see labels shorten. Quit with **q**.
jbuild uses `JIHOOP` if set to an absolute compiler path, then checks
`../jihoop/out/jihoop` and finally `jihoop` on PATH. Run `jbuild test unit hosts` on any native host.
On Linux `jbuild test` also runs PTY tests with [Jihoop Script](https://github.com/jihoop-lang/jihoop-script) at `-O0` and `-O3`.

Use `jbuild test --list` to see every case and its location in the [test plan](build.jbuild).
Read the setup and expectations with `jbuild test --show unit/unicode`.
Run `jbuild test unit/unicode` for just that case or `jbuild test unit` for the group.

The [terminal test helpers](testing/terminal.jhps) use a Script runtime with
record results, `read_fd` and `write_fd`. Create `let take = frame_reader(fd)`
once per connection, then call `take(b"ready")` to read through a marker.
The next call starts with the remaining bytes. `pipe_ends()` returns the
read and write descriptors in that order.

`session(cols, rows, interact, argv=["./tool", "a b"])` runs a command and
checks that it restores the terminal. Supply an explicit executable path,
a list of arguments and optional `env` and `cwd` values. The default command
is `./pty-program` with an empty environment. Arguments go directly to
`execve` through Script's `CString` and `Argv` types. No shell is involved.

For custom sessions, import `with_cleanup` from
`@std/testing.jhps`. Inside its callback, `terminal_pair(defer, cols, rows)`
returns the master, slave and a function to close the slave early.
`start_child(defer, argv, slave, slave, slave, controlling=true)` starts a
session leader and returns its PID. For pipes, `piped_child(defer, argv)`
returns the PID, reader, writer and a function to send EOF. Pass
`diagnostic=true` to read stderr and discard stdout.
`wait_child(pid)` returns the raw wait status.
If the callback fails, cleanup reaps the child and closes the descriptors.

## Draw a frame

In a jihoop project, add the library with
`jihoop add tui git https://github.com/jihoop-lang/tui.git tag v0.2.1`.
Commit the generated lockfile. For a sibling checkout, use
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

## Fit a label to a column

`ui.label(frame, x, y, width, text, alignment, style)` aligns text in
the visible part of a field. Choose `ui.ALIGN_LEFT`, `ui.ALIGN_CENTER`
or `ui.ALIGN_RIGHT`. A long label ends in `…` at a glyph boundary.
For example, `한글판` in four cells becomes `한…` and uses three cells.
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
- [Screen](src/screen.jhp) uses zero-based column and row coordinates.
  Draw into a fresh `begin` frame with `fill`, `text`, `label`, `write`, `box` and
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
paste. It uses `std.terminal` for raw input on each native host.
Applications own the event loop, theme and widget state.

Licensed under [Apache-2.0](LICENSE).
