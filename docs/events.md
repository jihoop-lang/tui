# Read events and restore the terminal

## Wait for a key

Call `ui.open` before starting threads. `ui.read_key(&term, timeout_ms, &key)` returns 1 for an event, 0 on timeout and a negative error code on failure. A key carries a Unicode scalar or special code and modifier bits for CTRL, ALT and SHIFT. Copy `key.text` before reading again.

## Paste and resize

Accumulate bytes between `PASTE_BEGIN` and `PASTE_END` before decoding UTF-8. A chunk can end in the middle of a multibyte character. On `RESIZE`, read the new dimensions and begin another frame. On `CLOSE`, leave the loop.

## Mouse input

After `ui.open`, call `ui.set_mouse(&term, true)` to request button, drag
and wheel reports. Tracking is off by default. Pass `false` to stop it
early. `ui.close` also stops tracking before it restores the screen.
Check the return value of both calls for output errors.

When `key.code == ui.MOUSE`, `key.mouse.x` is the column and `key.mouse.y`
is the row. Both start at zero, as in `ui.Frame`. Use `key.mods` for
modifiers. Check coordinates against the current layout after a resize.

```jihoop
import tui as ui

fn clicked(key: *ui.Key, x: i64, y: i64) -> bool {
    if key.code != ui.MOUSE || key.mouse.x != x || key.mouse.y != y { return false }
    match key.mouse.action {
        ui.MousePress(button) => { return button == ui.LeftButton }
        _ => { return false }
    }
}
```

- `MousePress`, `MouseDrag` and `MouseRelease` identify the button as
  `LeftButton`, `MiddleButton` or `RightButton`. Older terminals that ignore
  SGR mode may report `UnknownButton` on release.
- `MouseWheel(dx, dy)` moves one step. Left and up are negative. Right
  and down are positive. For example, scrolling up gives `(0, -1)`.
- `MouseMove` means motion without a button. The decoder accepts it
  from streams with all-motion tracking. `set_mouse` requests drags only.

## Wake up and exit

Use `ui.read_event(&term, timeout_ms, fd, &key)` to watch a worker descriptor as well. On `ui.WAKE`, drain the descriptor. For a pipe, import `libjihoop.platform as os` and check that `os.os_nonblocking(fd, true)` succeeds before draining it in a loop. When `os.os_retryable_io(n)` is true for the result of `os.os_read`, resume waiting for events. Stop watching the descriptor on EOF or any other error.

Call `ui.close` on every exit path to restore the shell. SIGKILL cannot run cleanup.
