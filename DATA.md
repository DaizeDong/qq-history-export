# Private Export Storage

<!-- generated:languages -->
**English** | [简体中文](DATA_CN.md)
<!-- /generated:languages -->

Every pulled database, recovery bundle and export is real chat data. It lives only in the `data/`
directory of a separately cloned PRIVATE companion repository, never in this tool repository. The
artifacts, their producers, consumers and retention rules are declared once, in
[storage.contract.json](storage.contract.json).

## Initialize the Companion

1. Create a private repository on your Git host first, before any real data exists, and clone it
   outside this checkout.
2. Point `QQ_HISTORY_EXPORT_CONFIG` at the clone's root and run
   `python skills/qq-history-export/scripts/config_cli.py init`. It writes the `.companion`
   marker, the `.skill-config.json` stamp, `.gitignore` and `data/`; commit them in the companion.
   `QQ_HISTORY_EXPORT_DATA_DIR` may instead name the `data/` directory; it takes precedence over
   CONFIG for DATA, so clear an inherited DATA_DIR before switching CONFIG.
3. Optionally save machine choices, for example
   `config_cli.py set settings /device/serial <serial>`; [CONFIG.md](CONFIG.md) lists every
   setting and its default.
4. Run `python scripts/qq_doctor.py` from `skills/qq-history-export`. Its `configuration` and
   `private-storage` checks report whether the settings loaded and the `data/` directory resolved,
   without writing a probe file.

Until this is done, the companion is uninitialized: the doctor reports `not_ready`, and every
writing command stops with an error before it contacts the device or creates an output. There is
no fallback location. A companion that already holds DATA from a release before 1.1.0 has no
stamp; run `config_cli.py migrate`, then `migrate --apply --previous-release <its release>`, and
commit.

## What the Write Check Covers

Command-line output paths are relative to `data/`. Before creating a file and again before
promoting it, each writer resolves the final path, its lock and its partial file inside `data/`,
checks that `data/` sits outside this source tree, and refuses links, reparse aliases, hardlinked
files and any `.git` path component. The check is path-only: no Git or GitHub call runs at write
time, so keeping the companion private is your job when you create it, and keeping DATA out of
public repositories is enforced by the commit and push hooks.

## Layout and Retention

The final files sit in flat directories: candidates in `qq_db_pull/`, recovery bundles in
`qq_keys/`, exports in `qq_json/`. Frozen `.qq-snapshot-*` copies, `.partial` files and `.lock`
files are transaction state beside them. A new filename shape or directory needs a contract entry
before any writer uses it.

The contract's retention rules come down to dependencies: keep a database and its bundle while a
recovery, a verification or a promised rebuild needs them, and keep a selected export while it is
requested or referenced. Superseded attempts can go once their useful result is preserved. Commit
the artifacts you keep to the companion; its history is the archive's history.

The `qq_export/` and `qq_organized/` directories are legacy names with no current producer or
consumer. Review any existing contents one by one before keeping or removing them.

## Interrupted Transactions

A normal run removes its own staging files. After a crash, a lock or partial file can remain:
check whether the writer is still running and whether the previous run returned a `committed`
receipt before removing anything. Locks and SQLite `-wal`, `-shm` and `-journal` sidecars are
protected paths, never routine cleanup. The full recovery procedure is in
[workflow.md](skills/qq-history-export/reference/workflow.md).

## Relocating the Companion

Move or re-clone the companion anywhere outside this checkout and update the selector variable.
Recovery bundles are bound to database hashes, not paths, so they stay valid after a move.
