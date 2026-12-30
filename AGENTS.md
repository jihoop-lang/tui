# Working on tui

Read the [README](README.md), check `git status` and preserve local edits.

- Keep session cleanup, input decoding, cell widths and frame diffs in tui.
  Applications own event loops, themes, editing policy and widget state.
- Close sessions on every exit. Treat paste chunks as bytes. Keep visible
  characters intact when clipping text or moving a cursor.

For text boundaries, use `jihoop test --offline unit/unicode boundaries/offsets`.
Select other cases with `jihoop test --list`.
Leave full suites to CI. Push only when authorized. Monitor CI only on request.

Use the relevant section of [AGENTS-full.md](AGENTS-full.md) for
[sessions and cells](AGENTS-full.md#sessions-and-cells),
[focused checks](AGENTS-full.md#focused-checks),
[shared tools](AGENTS-full.md#shared-tools)
or [tests and CI](AGENTS-full.md#tests-and-ci).
