---
name: qq-history-export
description: Export your classic mobile QQ text history from rooted Android with verified key evidence and private JSONL. Use for 导出 QQ 聊天记录 or archive QQ chat.
---

# QQ History Export

Use for the user's own account on classic mobile QQ, before NT. The supported schema is
plain SQLite with XOR-obfuscated fields. Other clients and QQ NT are unsupported.

## Invariants

Each invariant's reason and the alternative it rejects are in
[PHILOSOPHY.md](../../PHILOSOPHY.md); edit both together.

- **Key evidence is independent of decoding coverage.** A wrong repeating XOR key can still
  yield valid UTF-8, so short readable prefixes and coverage never validate a key. Require two
  distinct exact known plaintext rows, each spanning at least two complete periods, plus matching
  decoded account fields, all bound to the database hash. Never assume a fixed period from an
  earlier installation. Missing evidence is a refusal, not a plausible archive.
- **Validation and replacement use one snapshot.** Recovery and decoding freeze a standalone
  private copy and reuse its exact bytes. Source changes, journal activity, invalid identities or
  incomplete decoding block promotion; atomic replacement keeps the previous archive until the
  new one passes.
- **The archive lives only in the private companion.** Databases, keys, known plaintext and
  output are DATA in a separately cloned PRIVATE versioned companion, never in this repository.
  `QQ_HISTORY_EXPORT_CONFIG` selects the companion root, then the proven sibling clone; the
  retired `QQ_HISTORY_EXPORT_DATA_DIR` is refused. A companion without the `.skill-config.json`
  stamp written by `scripts/config_cli.py init` (or `migrate --apply` for an older companion) is
  uninitialized and stops before device access or output creation. Code reaches files by their
  `layout.json` address: each pull is one capture folder holding `capture-database`,
  `capture-evidence` and `capture-export`. Writers keep these and their lock and partial files
  outside this source tree, on ordinary single-link files with no `.git` component, before
  creation and again before promotion. The check is path-only; commit and push hooks keep DATA
  out of public repositories. There is no in-repository fallback.
- **Observe, do not modify.** Use only an already rooted device with the classic client. Do not
  install root, patch QQ, spawn through Frida or stop applications. The bundled heap agent needs
  the Frida 16.x Java bridge on both sides; a missing bridge or incomplete heap scan is a
  failure, not partial recovery.

## Start With One Request

Resolve this skill's canonical source, then use its `scripts/` paths even from an installed
alias or unrelated working directory. Reuse the selected private companion, device and account.
Ask one combined question only for missing storage, ambiguous devices or accounts, or an unclear
export scope. An explicit export request permits its necessary device reads; a maintenance or
review request alone does not.

For exact commands, flags and failure recovery, read [reference/workflow.md](reference/workflow.md).
Read [CONFIG.md](../../CONFIG.md) before setting up, checking or migrating the companion, or
changing the saved device serial, Frida host, server binary or scan time.
For schema or cipher details, read [reference/reverse-engineering.md](reference/reverse-engineering.md).

## Pipeline

Run `scripts/qq_doctor.py` for local readiness. Add `--device` only within an authorized export
to verify existing root and client and Frida versions; this does not attach to the application.

1. `scripts/qq_pull.py`: choose the account, check bounded adb calls, reject active SQLite
   journals, compare stable hashes, validate SQLite and clean the unique staging file. Each pull
   opens a new capture and prints its id. Report `pulled_candidate`, with ownership still unverified because the account
   fields have not been decoded. This creates temporary device files; it does not modify the
   source DB.
2. `scripts/qq_keyfind.py`: attach to the already running client, require a completed heap scan,
   match unique message identities, validate the plaintext evidence and account fields, and save
   a private recovery bundle bound to the database hash. Never print the key.
3. `scripts/qq_decode.py`: validate the bundle, require complete UTF-8 coverage and decoded
   account agreement against the frozen copy, write the whole export to a temporary file, then
   replace the destination atomically. Numeric message identities must be unique. Inputs and
   SQLite sidecars are reserved against output aliases.

After an interruption or a cleanup receipt, follow the interrupted-transaction section of
[reference/workflow.md](reference/workflow.md) before retrying: never delete a lock blindly or
overwrite an earlier raw candidate. What each node keeps is described in `layout.json`; retention
is in [DATA.md](../../DATA.md).

## Delivery

Return the private artifact path, counts, database hash, owner-verification status and decoding
coverage separately. State that only supported text rows were exported. A recovery bundle is an
unsigned local observation record; forged or externally supplied bundles need provenance review.
Do not claim whole-account completeness or universal device compatibility.
