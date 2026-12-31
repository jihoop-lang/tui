# Use the native Jihoox console

The same TUI frame can drive the foreground text screen and a COM1
terminal. The kernel provides the screen font. The program needs only
the console and clock services, with no GUI package, graphics stack
or external fonts.

## Run Glyph Lab

Prepare Jihoop 0.30.0 and a sibling
[Jihoox checkout](https://github.com/jihoop-lang/jihoox) whose SDK includes
`jihoox.screen`. From the tui checkout, build the inspector.

```sh
jihoop test --offline console gallery hosts/jihoox
jihoop -C ../jihoox build sdk --offline
JIHOOP_LIB="$PWD/../jihoox/out/sdk/lib" jihoop build gallery --offline -O3
```

Install `out/gallery` as `/bin/gallery` in the Jihoox image. At `jihoox>`,
enter `jihoox.run("/bin/gallery")` for English or
`jihoox.launch("/bin/gallery", ["--ko"])` for Korean. Use at least 44 columns
and 20 rows. The desktop palette example remains the default build.

1. Select the first syllable of 한글. Its scalar is U+D55C. It uses
   three UTF-8 bytes, `ED 95 9C`, and two columns.
2. Press Tab. The first syllable now consists of three jamo,
   `한`. It occupies the same two columns, but moving right advances
   nine bytes. The lead bytes and continuation bytes have different
   prefix lengths, highlighted in violet.
3. Press Tab again to inspect a joined emoji. Page Up and Page Down
   reveal further bytes of a long glyph. A terminal with emoji support
   can show the original glyph. The native text screen reserves its
   two columns and shows a placeholder.

Press Enter to edit a line of up to 256 bytes. Use Left, Right, Home
and End to move, Backspace or Delete to remove a whole glyph and Ctrl+U
to clear the line. A bracketed paste is inserted once at its end. A paste
that would exceed the limit leaves the line unchanged. Return to inspection
with Enter or Escape. Press L to change languages or Q to leave.

## Write a foreground app

Add `tui` to your project and save this example as `hello.jhp`.

```jihoop
import tui.jihoox as ui

fn greeting(t: *ui.Session) -> i64 {
    var d = zeroed(ui.Screen)
    ui.init(&d)
    defer ui.destroy(&d)
    let f = ui.begin(&d, t.rows, t.cols)
    if f == null { return 2 }
    let mint = ui.style(0x58e4c4, ui.DEFAULT, ui.BOLD)
    ui.label(f, 0, t.rows / 2, t.cols, "Hello, 한글", ui.ALIGN_CENTER, mint)
    if !ui.present(t, &d) { return 3 }
    var key = zeroed(ui.Key)
    if ui.read_key(t, -1, &key) < 0 { return 4 }
    0
}

fn main() -> i64 {
    var t = zeroed(ui.Session)
    if !ui.open(&t) { return 1 }
    let result = greeting(&t)
    if !ui.close(&t) { return 5 }
    result
}
```

```sh
JIHOOP_LIB="$PWD/../jihoox/out/sdk/lib" jihoop build --offline --target jihoox --services console,clock --static-safety hello.jhp -o hello
```

`open` saves raw input settings and acquires the foreground screen.
`close` restores both. Always close an opened session, even after a read
or draw error. Keep a single session active at a time. The [key decoder](events.md)
uses the clock to distinguish a standalone Escape from a longer sequence.
Copy any borrowed key text before the next read.

## How presentation works

Use `present(&session, &screen)` after drawing the whole frame. It collects
adjacent changed cells into bounded fields. A repeated frame sends no
fields or VT bytes. `invalidate` forces a complete redraw after external
output.

The physical screen maps RGB to the nearest built-in text color. Reverse
video or a bright background selects the highlight. The font covers ASCII
and modern Hangul. The renderer composes jamo, approximates box drawing
with ASCII, and preserves the width of unsupported clusters. COM1 receives
the original UTF-8 and true-color VT changes. Neither output changes the
application's original bytes, widths or cursor positions.

For a processor that only needs [text widths](text.md), byte boundaries
or key decoding, keep using `import tui`. These functions work on the
built-in Jihoox target without the extra screen SDK.
