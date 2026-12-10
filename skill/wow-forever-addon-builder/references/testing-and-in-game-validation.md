# Testing and in-game validation

Automated validation and live-client evidence answer different questions; report
them separately.

## Static and automated checks

Validate manifest syntax and load order, referenced Lua/XML/assets, version
agreement, SavedVariables and dependencies, target-compatible Lua syntax,
package boundaries, secret/path leakage, migrations, message parsing, and
capability-specific invariants. Prefer behavior tests with client API mocks over
source-text assertions.

## Live-client checks

When authorized and a Forever client is available, install only into its addon
directory. Never touch `WTF` or SavedVariables. Verify initial login, `/reload`,
relog, settings persistence, Escape behavior, resolution and UI scale, combat,
protected actions, unavailable/secret values, and feature-specific state changes.
Compare installed runtime files with source and state whether reload or restart is
required.

Repository-only work must state that installation and in-game checks were not
performed. Passing automated checks is not evidence of correct combat, secure UI,
visual layout, or real-client performance.
