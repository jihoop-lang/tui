# Working on tui

Check libjihoop, std.terminal and the Script native bridge before introducing a
platform-specific copy or a private packed protocol. Preserve partial reads,
buffered data and the distinction between timeout and EOF.

Run `./dev test` and exercise jsh and jpm with the tested tui revision when a
shared PTY helper changes.

In a sibling checkout, see `../.github/AGENTS.md` for cross-project guidance.
