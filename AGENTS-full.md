# tui development guide

## Sessions and cells

Keep [mod.jhp](mod.jhp) and the [existing import path](tui.jhp) usable.
The gallery in [examples/gallery.jhp](examples/gallery.jhp) exercises the
public API. The library needs a VT terminal and no font installation.

- Open a [session](src/session.jhp) before starting threads. On Unix clear
  the inherited signal mask for children. Handle resize and close events,
  restore modes on every exit and release screen storage.
- The [input decoder](src/input.jhp) returns an event, timeout or negative
  error. Preserve partial input and the remaining timeout. Copy borrowed
  key text before the next read. A paste can split a UTF-8 sequence.
  Drain a wake descriptor or stop watching it on EOF or error.
- Draw a full [frame](src/screen.jhp) in zero-based cells. An unchanged
  frame emits zero bytes. Invalidate the screen after external output.
  Keep mouse tracking opt-in and turn it off when closing the session.
- Use [unicode.jhp](src/unicode.jhp) for widths and glyph boundaries.
  Preserve exact boundaries in both directions. Check combining marks,
  decomposed Hangul, joined emoji and malformed bytes. Regenerate mark
  data only through [the documented procedure](README.md#checking-the-mark-table).

## Focused checks

| Change | Cases |
| --- | --- |
| Clipping and glyph motion | `unit/labels`, `unit/hangul`, `unit/joined`, `boundaries/emoji`, `boundaries/invalid` |
| Fragmented input | `unit/interrupted_sequences`, `unit/paste_begin`, `unit/paste_end`, `unit/mouse_stream` |
| Drawing and host behavior | `unit/frames`, `hosts/desktop`, `hosts/redirected` |
| Linux pipes and terminals | `pipes/argv`, `terminal/wake`, `terminal/cleanup`, `terminal/gallery` |

Use the [terminal fixture](testing/terminal.jhp) on Linux. Isolate the child
environment, wait for markers, finish to verify status and restored modes,
and close incomplete sessions. See [the examples](README.md#test-the-library).
The desktop job selects the portable `unit` and `hosts` groups.

## Shared tools

Look for problems in dependencies even when only this project shows them.
When you copy a helper, rely on a private API, pack typed values into an
integer or rebuild arguments as text, reduce the problem to a small example.
Check the public API, the revision in use and other callers. Prefer an
existing operation and improve its examples if it was hard to find.

For an editing problem, test the boundary here and the actual edit in
the consumer. After confirming the pinned tui revision, run
`jihoop test --offline terminal/editing` in jsh or `editor/unicode` in Jem.
Leave cursor placement and undo policy with each editor.

Fix shared behavior in the component that owns it. Use the smallest useful
change here and test both the owner and the original workflow, including
boundaries and failures. Remove obsolete workarounds. If an upstream fix
is out of scope or its source is unavailable, report the reproducer, impact,
paths, proposed fix and when any remaining workaround can go.

## Tests and CI

Keep the entry, dependencies and resources in [project.jhp](project.jhp),
targets in [build.jhp](build.jhp) and repeatable jobs in [ci.jhp](ci.jhp).
Write scripts and helpers in Jihoop. Use `std.task` with separate arguments.
Register one file per topic with `pub import` in `tests/main.jhp` or use
`tests/optional.jhp` for groups that need extra tools. Use `std.testing` and
put shared helpers under `testing/`. Do not add private runners.

Give each `pub fn test_name` a stable ID, a short behavior description and
an observable expectation. Use `jihoop test --groups`, `jihoop test --list`
and `jihoop test --show GROUP/CASE` to choose cases. Run each new case by
ID and its group when relevant. Check affected script modes and arguments.
Write guides, default docs and examples in English. Put Korean translations
in `*.ko.md` or `docs/ko/`. Test behavior independently of each edition's
examples. Check changed links, examples and workflow commands.

In each checkout, read the README and local instructions, check Git status
and preserve local work. Reuse valid caches. Leave full suites,
installation sweeps and unrelated optional checks to CI unless requested
or needed to reproduce a failure. Push commits or tags only when authorized.
Report the commit or tag, local results and an Actions link. Leave CI,
deployments and releases running unless asked to monitor them.
