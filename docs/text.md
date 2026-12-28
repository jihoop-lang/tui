# Fit text into a fixed width

`ui.label(frame, x, y, width, text, alignment, style)` aligns text in
the visible part of a field. Choose `ui.ALIGN_LEFT`, `ui.ALIGN_CENTER`
or `ui.ALIGN_RIGHT`. A long label ends in `…` at a glyph boundary.
For example, `한글판` in four cells becomes `한…` and uses three cells.
The function returns the cells used and leaves the remaining padding
untouched. Use `ui.fill` first to color the whole field.

## Compare widths

Each Korean syllable below takes two cells. The ellipsis takes one. With four cells, drawing two syllables would leave no room for the ellipsis.

| Width | Result | Cells used |
| --- | --- | --- |
| 4 | 한… | 3 |
| 5 | 한글… | 5 |
| 6 | 한글판 | 6 |

## Move by glyph

`👩‍⚕️` contains a woman, a joiner, a medical symbol and a variation
selector. Together they occupy two cells. A three-cell field displays
`👩‍⚕️AB` as `👩‍⚕️…`. Flags and emoji with skin tone modifiers also take
two cells.

Use `ui.glyph(s, n).bytes` to advance over the first glyph in a UTF-8
slice. To move backward from byte offset `end`, use `ui.previous(s, end)`.
Both follow the same boundaries as `ui.label`, so Backspace can delete the
entire emoji in one step.

When reading terminal output one Unicode scalar at a time, append the
next scalar to the last cell and call `ui.glyph_prefix(s, n)`. If
`.bytes == n`, keep the bytes together and update the width from
`.cells`. For example, `❤` stays one cell wide when the joiner arrives.
The following `🔥` completes `❤‍🔥` and widens it to two cells.
