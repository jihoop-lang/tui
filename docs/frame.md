# Draw your first frame

Run `jihoop add tui git https://github.com/jihoop-lang/tui.git tag v0.2.1` beside your manifest. For a sibling checkout use `jihoop add tui path ../tui`. Save the program below as the entry and run `jbuild run` in a UTF-8 terminal. Press a key to return.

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

In Jihoop 0.19, `ui.box` still works as a drawing callback that returns
nothing. Add `ui.box(f, 0, 0, f.cols, 3, ink)` before `ui.label` and put the
label on row `1` to draw a border. A box narrower or shorter than two
cells is skipped.

## Draw the next frame

Keep the screen alive. Call `begin` again, draw everything, then call `present`. An identical frame emits zero bytes. Use `invalidate` if another program wrote to the terminal. Each axis accepts 1–4096 cells, with at most 1,048,576 cells in total.
