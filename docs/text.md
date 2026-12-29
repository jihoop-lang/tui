# Fit text into a fixed width

`ui.label(frame, x, y, width, text, alignment, style)` aligns text in
the visible part of a field. Choose `ui.ALIGN_LEFT`, `ui.ALIGN_CENTER`
or `ui.ALIGN_RIGHT`. A long label ends in `…` at a glyph boundary.
For example, `🍎🍐🍊` in four cells becomes `🍎…` and uses three cells.
The function returns the cells used and leaves the remaining padding
untouched. Use `ui.fill` first to color the whole field.

## Compare widths

Each fruit emoji takes two cells. The ellipsis takes one. With four cells,
drawing two emoji would leave no room for the ellipsis.

| Width | Result | Cells used |
| --- | --- | --- |
| 4 | 🍎… | 3 |
| 5 | 🍎🍐… | 5 |
| 6 | 🍎🍐🍊 | 6 |

## Keep marks with their base

The Thai tone mark in `ก่` and the Hebrew points in `שָׁ` share a cell with
their base letter. For example, a three-cell label displays `ก่क़XY` as
`ก่क़…`. Backspace using `ui.previous` removes the base and all its marks
in one step. A mark at the start of a line appears as a question mark.

This rule covers Unicode 18 nonspacing marks (`Mn`) and enclosing marks
(`Me`). The library measures cells in input order. Text shaping and
bidirectional layout depend on the terminal.

## Move by glyph

`👩‍⚕️` contains a woman, a joiner, a medical symbol and a variation
selector. Together they occupy two cells. A three-cell field displays
`👩‍⚕️AB` as `👩‍⚕️…`. Flags and emoji with skin tone modifiers also take
two cells.

Use `ui.glyph(s, n).bytes` to advance over the first glyph in a UTF-8
slice. To move backward from byte offset `end`, use `ui.previous(s, end)`.
Both follow the same boundaries as `ui.label`, so Backspace can delete the
entire emoji in one step.

Hangul jamo follow the Unicode syllable boundaries, including the
extended jamo used in old Korean. `각`, `각` and `각` all occupy two
cells. The original bytes stay intact. A stray vowel or final consonant
after a Latin letter starts a separate glyph, so Backspace leaves the
letter in place. The screen draws a question mark for this orphan glyph.

Combining tone marks in `한〮` and voicing marks in `が` stay with their
bases. A three-cell label shortens `がAB` to `が…`.

## Align a selection to whole glyphs

A search can report a byte offset inside a UTF-8 scalar or between
characters of a joined emoji. Pass the full text and its byte length.
For a selection, round the start down and the exclusive end up.

```jihoop
import tui as ui

let s: *u8 = "A한B"
println(ui.boundary_at_or_before(s, 11, 4))  // 1
println(ui.boundary_at_or_after(s, 11, 5))   // 10
println(ui.boundary_at_or_after(s, 11, 1))   // 1
```

Each jamo in `한` takes three bytes. Offset 4 starts a vowel and
offset 5 lies inside it. The range from byte 1 up to byte 10 now covers
the whole syllable. For an exact search, skip a hit if either endpoint
would change. To move one glyph left from an existing boundary, use
`ui.previous`.

Both functions clamp the offset to the range from 0 to `n`, inclusive.
Every malformed byte is a separate glyph. Line endings are up to the
application. For example, the two bytes of CRLF remain separate in tui.

## Extend a terminal cell

When reading terminal output one Unicode scalar at a time, append the
next scalar to the last cell and call `ui.glyph_prefix(s, n)`. If
`.bytes == n`, keep the bytes together and update the width from
`.cells`. For example, `❤` stays one cell wide when the joiner arrives.
The following `🔥` completes `❤‍🔥` and widens it to two cells.
