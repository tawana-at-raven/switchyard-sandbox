# switchyard-sandbox

A toy app that Switchyard works on during testing. It has just enough code for agents to make real changes, and tests that pass or fail.

- `./check` runs every check in a pinned container image. CI and the pre-push hook run the same command.
- `app/health.py` is the health check that the fake deploy target runs.
- `migrations/` holds SQLite migrations, applied by `migrate.py`.
- After cloning, run `git config core.hooksPath .githooks` to enable the pre-push check.
# probe
