# Private Export Storage

<!-- generated:languages -->
**English** | [简体中文](DATA_CN.md)
<!-- /generated:languages -->

Every pulled database, recovery bundle and export is real chat data. It lives only in a separately
cloned PRIVATE companion repository, never in this tool repository. Where each file lives is
declared once, as a described tree, in [layout.json](layout.json); the tree is shown below.

## Initialize the Companion

1. Create a private repository on your Git host first, before any real data exists, and clone it
   outside this checkout.
2. Point `QQ_HISTORY_EXPORT_CONFIG` at the clone's root and run
   `python skills/qq-history-export/scripts/config_cli.py init`. It writes the `.companion`
   marker, the `.skill-config.json` stamp and `.gitignore`; commit them in the companion. Without
   the variable, a sibling `qq-history-export-config` clone is used when it proves itself.
3. Optionally save machine choices, for example
   `config_cli.py set settings /device/serial <serial>`; [CONFIG.md](CONFIG.md) lists every
   setting and its default.
4. Run `python scripts/qq_doctor.py` from `skills/qq-history-export`. Its `configuration` and
   `private-storage` checks report whether the settings loaded and the companion resolved, without
   writing anything.

Until this is done, the companion is uninitialized: the doctor reports `not_ready`, and every
writing command stops with an error before it contacts the device or creates an output. There is
no fallback location. An older companion upgrades with `config_cli.py migrate`, then
`migrate --apply`, then a commit; `QQ_HISTORY_EXPORT_DATA_DIR` is retired and refused, so rename it
to `QQ_HISTORY_EXPORT_CONFIG` pointing at the companion root.

## Captures

Each pull creates one capture folder, `data/captures/<account>-<utc yyyymmdd>-<hhmmss>/`, and the
later stages name it with `--capture`. The folder holds the database as copied, the key evidence
bound to its hash, and the export decoded from both, under fixed names. A new pull is always a new
capture, so an earlier database is never overwritten. Frozen working copies used during recovery
and decoding live in the machine-local root and are removed when the stage ends.

Keep a capture while its export is wanted or a rebuild of it is promised; a superseded capture can
go once the replacement export is accepted. The export can be rebuilt from the database and
evidence; the evidence cannot be recollected without the running client. Commit the captures you
keep; the companion history is the archive's history.

## What the Write Check Covers

Before creating a file and again before promoting it, each writer checks that the companion sits
outside this source tree, and refuses links, reparse aliases, hardlinked files and any `.git` path
component. The check is path-only: no Git or GitHub call runs at write time, so keeping the
companion private is your job when you create it, and keeping DATA out of public repositories is
enforced by the commit and push hooks.

## Interrupted Transactions

A normal run removes its own staging files. After a crash, a `.lock` or `.partial` file can remain
in a capture folder: check whether the writer is still running and whether the previous run
returned a `committed` receipt before removing anything. The full recovery procedure is in
[workflow.md](skills/qq-history-export/reference/workflow.md).

## Relocating the Companion

Move or re-clone the companion anywhere outside this checkout and update the selector variable.
Recovery bundles are bound to database hashes, not paths, so they stay valid after a move.

## Layout

<!-- generated:layout -->
Generated from `layout.json`. Code asks for an address; the tree decides the path.

- `config/`: owner-written settings, never written by the skill
  - `settings.json` `settings`: Machine choices for the device commands: device serial, Frida host and server binary, key-scan time; overrides only, absent keys take their defaults (validated by `config.schema.json` document `settings`).
- `data/`: everything else the skill keeps
  - `captures/{capture}/` `captures`: One folder per database pull of one account, named <account>-<utc yyyymmdd>-<hhmmss>: the database, the key evidence bound to its hash and the export decoded from both. A .lock or .partial file here marks an interrupted transaction; follow the workflow before removing it.
    - `database.db` `capture-database`: The account database exactly as copied from the device; its sha256 binds the evidence. A new pull is a new capture, never an overwrite.
    - `evidence.json` `capture-evidence`: Recovered key with its known-plaintext rows and decoded account fields, bound to the database hash. Recollecting it needs the running client, so keep it with its database.
    - `messages.jsonl` `capture-export`: Every supported text message, verified against the evidence and replaced atomically (rebuild: `python skills/qq-history-export/scripts/qq_decode.py --capture {capture}`).
- local, `%LOCALAPPDATA%/skill-local/qq-history-export-<id8>/`: losable caches, logs and scratch
  - `snapshots/` `snapshots`: Frozen working copies of a capture database for one recovery or decode; removed when it ends and losable after a crash.

Skeleton: `.companion`, `.skill-config.json`, `README.md`, `.gitignore`.
<!-- /generated:layout -->
