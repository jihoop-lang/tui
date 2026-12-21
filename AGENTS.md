# Working on tui

Treat an app's failing interaction as a test case for the library. Isolate
the input sequence, terminal dimensions or text that triggers it. Put shared
decoding, character boundaries and rendering in `src/`. Keep app shortcuts
and domain rules in the caller. Use `testing/` for reusable PTY helpers.

Check libjihoop, std.terminal and the Script native bridge before introducing a
platform-specific copy or a private packed protocol. Preserve partial reads,
buffered data and the distinction between timeout and EOF.

Run `./dev test` and replay the original interaction in the app with the
tested revision. For shared PTY changes, check the affected tests against
that revision. The consumers pin tui in `jpm/`, `jsh/tests/` and
`jihoop/tests/harness/` relative to the workspace root.

In a sibling checkout, see `../.github/AGENTS.md` for cross-project guidance.
