# Try the gallery and resize labels

Use a UTF-8 terminal on Linux x86-64 or AArch64, Apple Silicon macOS or Windows x64 with Jihoop installed. The gallery uses 24-bit color. On Windows choose a VT-capable console such as Windows Terminal.

## Resize the gallery

Use Git and a [Jihoop build from main](https://github.com/jihoop-lang/jihoop/tree/main)
with `jihoop tool search`. The catalog was added after `v0.19.0`.

```sh
jihoop install tui
jihoop tool run tui -- --version
jihoop tool run tui
```

To specify the source directly, use
`jihoop install https://github.com/jihoop-lang/tui.git --branch main`.

Press Tab or the arrow keys to change color. Shrink the terminal to 24 columns and 13 rows and watch the labels shorten. Press q to return to the shell.

![A 74-column palette in jterm](@/gallery.png)

[Troubleshooting](troubleshooting.md)
