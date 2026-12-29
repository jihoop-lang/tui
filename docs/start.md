# Try the gallery and resize labels

Use a UTF-8 terminal on Linux x86-64 or AArch64, Apple Silicon macOS or Windows x64 with Jihoop installed. The gallery uses 24-bit color. On Windows choose a VT-capable console such as Windows Terminal.

## Resize the gallery

Use Git and [Jihoop 0.26.0](https://jihoop-lang.github.io/jihoop/#install) or later.

```sh
jihoop install tui
jihoop tool run tui -- --version
jihoop tool run tui
```

To specify the source directly, use
`jihoop install https://github.com/jihoop-lang/tui.git --branch main`.

Press Tab or the arrow keys to change color. Try clicking a color, dragging across the cards or scrolling the wheel. Shrink the terminal to 24 columns and 13 rows and watch the labels shorten. Press q to return to the shell.

![A 74-column palette in jterm](@/gallery.png)

[Troubleshooting](troubleshooting.md)
