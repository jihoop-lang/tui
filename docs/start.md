# Try the gallery and resize labels

Use a UTF-8 terminal on Linux x86-64 or AArch64, Apple Silicon macOS or Windows x64 with jpm installed. The gallery uses 24-bit color. On Windows choose a VT-capable console such as Windows Terminal.

## Resize the gallery

```sh
jpm install tui --tag v0.2.0 --binary
tui --version
tui
```

Press Tab or the arrow keys to change color. Shrink the terminal to 24 columns and 13 rows and watch the labels shorten. Press q to return to the shell.

![A 74-column palette in jterm](@/gallery.png)

[Troubleshooting](troubleshooting.md)
