# Changelog

All notable changes to this project are documented here (Keep a Changelog style).

## [2.1.0] - 2026-12-06

### Added

- Install the plugin from its own Claude Code marketplace. Both READMEs include the Claude Code and skills CLI commands and explain when the export scripts need a full checkout.
- Compare four QQ exporters by the client or backup you already have and the files you want to keep. Both languages use the same source-linked comparison.

### Changed

- The skill and plugin descriptions identify the supported client, rooted Android requirement and private JSONL output for English and Chinese requests.

## [2.0.2] - 2026-12-04

### Fixed

- Refreshed the vendored config loader and CLI from skill-smith v4.2.1: `config_cli.py migrate` accepts a `*` pattern in the last segment of a `data_moves` source, and the loader marks nodes under a pinned data node so a pinned config document passes the config check.

## [2.0.1] - 2026-12-04

### Fixed
- `QQ_HISTORY_EXPORT_DATA_DIR` is refused with a rename instruction to `QQ_HISTORY_EXPORT_CONFIG`, as schema 2 requires; the vendored `skill_config.py` no longer honours it.

### Added
- `config_cli.py migrate --inventory-local` records this machine's untracked companion and machine-local files (path, size, sha256, never values) in `.git/skill-migrate/`; `--apply` also writes `plan.json`, pre-images and a progress log there; `--apply --local-only` moves the recorded files after another machine pulls a migrated companion; `--finish` deletes the workspace.

## [2.0.0] - 2026-12-04

### Changed
- The private companion follows `layout.json`, one described tree, instead of `storage.contract.json`. Each pull creates one capture folder, `data/captures/<account>-<utc yyyymmdd>-<hhmmss>/`, holding `database.db`, `evidence.json` and `messages.jsonl`.
- `qq_pull.py` no longer takes `--out`; it opens a new capture and prints its id. `qq_keyfind.py` and `qq_decode.py` take `--capture ID` instead of `--db`, `--evidence` and `--out`; `--owner` defaults to the capture's account.
- Frozen working copies live in the machine-local `snapshots` node instead of beside the database, so a crash cannot leave a database copy inside the versioned companion.
- `QQ_HISTORY_EXPORT_DATA_DIR` is retired and refused; point `QQ_HISTORY_EXPORT_CONFIG` at the companion root.

### Upgrade
- Run `config_cli.py migrate`, then `migrate --apply`, regenerate the companion README and commit. Captures written by 1.x under `qq_db_pull/`, `qq_keys/` and `qq_json/` carry caller-chosen names and are listed as unowned; move each database, bundle and export into one capture folder by hand.

## [1.1.2] - 2026-12-02

### Added
- README_CN.md is a full Chinese README, and DATA_CN.md is a Chinese copy of DATA.md; both pairs carry a language switcher under the title.

### Changed
- `.skill-profile.json` records `creator_language` zh-CN and pairs DATA.md. The README install command and documents list are generated in both languages.

## [1.1.1] - 2026-12-02

### Fixed
- A secret file that is not valid UTF-8 (such as a random salt) is read losslessly instead of failing the configuration load.
- The undo command printed by `config_cli.py migrate --apply` removes moved directories recursively (`git rm -r`).

## [1.1.0] - 2026-12-02

### Added
- `config.schema.json` declares every setting the skill reads: `/device/serial`, `/frida/host`, `/frida/server_binary` and `/keyfind/seconds`, with the former flag defaults. CONFIG.md is generated from it.
- `scripts/config_cli.py` (`where`, `init`, `set`, `unset`, `show`, `doctor`, `migrate`) and the read-only loader `scripts/skill_config.py`; `requirements.txt` adds `jsonschema>=4.17`.
- `qq_doctor.py` reports a `configuration` check.

### Changed
- `qq_pull.py`, `qq_keyfind.py` and `qq_doctor.py` read those settings from the companion's `config/settings.json`; `--serial`, `--host`, `--server-binary` and `--seconds` now override them for one run.
- The companion must carry the `.skill-config.json` stamp. Initialize a new companion with `config_cli.py init`; for a companion that already holds DATA, run `config_cli.py migrate --apply --previous-release v1.0.1` and commit.
- The selection record is `.skill-profile.json`, and the README badge row is generated.

## [1.0.1] - 2026-12-02

### Added
- PHILOSOPHY.md states what the exporter optimizes for, its boundaries and the reason behind each SKILL.md invariant; SKILL.md links to it.
- DATA.md explains how to initialize, relocate and clean up the private companion.
- ROADMAP.md lists planned HTML output, offline key recovery and richer message types.
- README_CN.md is back as a short Chinese card linking to the English README.

## [1.0.0] - 2026-12-01

Changes since `a2e80a4`; earlier history is in git.

### Changed
- `qq_decode.py` takes `--evidence`, a private recovery bundle that binds the key to the database hash, instead of `--key`. The bundle needs two distinct known plaintext messages, each spanning two key periods, and matching decoded account fields.
- `qq_keyfind.py` detects the XOR key period from 1 to 64 bytes instead of assuming one, and fails on an incomplete heap scan or ambiguous message identities.
- Export reads one frozen database copy, requires complete UTF-8 decoding of the selected text rows, unique signed 64-bit message identities and valid timestamps, and replaces the JSONL atomically. Source changes or new journal activity block replacement and keep the previous archive.
- `qq_pull.py` uses a unique device staging file, rejects an active WAL or journal, compares stable hashes, requires a new destination and leaves ownership unverified until key recovery.
- Every write goes to the `data/` directory of a separately cloned PRIVATE companion selected by `QQ_HISTORY_EXPORT_DATA_DIR` or `QQ_HISTORY_EXPORT_CONFIG`, checked by path only. Without it, commands stop before device access.
- A cleanup failure returns a `committed_cleanup_required` or `failed_cleanup_required` receipt.
- Scripts live in `skills/qq-history-export/scripts/`; the workflow and reverse-engineering notes live in `skills/qq-history-export/reference/`.

### Added
- `qq_doctor.py` reports local readiness; `--device` also checks root, the client version and the Frida build.

### Removed
- The bundled test suite and synthetic fixtures.

## [0.1.0] - 2026-08-30

### Added
- Initial release: local chat history export for the classic mobile QQ client (com.tencent.mobileqq, the 8.x line before QQ NT). Read-only `adb pull` of the per account SQLite message database, frida 16 key bootstrap that recovers the repeating XOR key from the running client's Java heap, fully offline XOR decode into one JSON object per text message, synthetic fixtures plus a round trip test that touch zero real data, and data boundary gates that keep every pulled database and decoded message out of the repository.
