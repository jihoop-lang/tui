# Troubleshooting

## A label leaves an empty cell

`ui.label` keeps glyphs intact. In four cells `한글판` becomes `한…` and occupies three. Call `ui.fill` before drawing to give the padding the same background.

## External output breaks the frame

Call `invalidate` after external writes, then draw and present a fresh frame. For a resize, handle `RESIZE` using the new rows and columns. Close the session on every exit path.

[Try the gallery and resize labels](start.md) · [Reference](https://github.com/jihoop-lang/tui/blob/main/README.md)
