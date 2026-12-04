# Classic QQ Export Workflow

Storage selection and the path-only write check are the third invariant in
[SKILL.md](../SKILL.md). The commands name a capture by its id, never a path: `qq_pull.py` creates
`data/captures/<account>-<utc yyyymmdd>-<hhmmss>/` and prints the id, and the later stages read and
write that folder's `database.db`, `evidence.json` and `messages.jsonl`.

## Commands and Device Selection

Run from this skill's directory (`skills/qq-history-export`). The account 10000 below is generated synthetic data, not an actual account.

```bash
python scripts/qq_doctor.py
python scripts/qq_pull.py --uin 10000                     # prints "capture": "10000-20260101-120000"
python scripts/qq_keyfind.py --capture 10000-20260101-120000
python scripts/qq_decode.py --capture 10000-20260101-120000
```

`--serial`, `--server-binary`, `--host` and `--seconds` override, for one run, the companion
settings `/device/serial`, `/frida/server_binary`, `/frida/host` and `/keyfind/seconds`; their
defaults and the `config_cli.py set` commands are in [CONFIG.md](../../../CONFIG.md). `--uin`,
`--pid`, `--capture` and `--owner` (default: the capture's account) name one run's inputs and are
never saved.

Doctor defaults to configuration, local dependency and private-storage checks without contacting
a device or writing a probe file. For the authorized export, add `--device` (and `--serial
<selected-device>` unless the setting already names it) to check existing root, classic-client
version, account files and an exact Frida Python/server version match. Set `--server-binary` or
the setting if the device's server executable has a different path. Readiness does not claim that
an actual export was tested.

For multiple devices, set `/device/serial` or add `--serial` to pull. Multiple accounts require `--uin`; discovery never
chooses an arbitrary first account. Root must already be available through adb shell. A snapshot
with an active WAL/journal is rejected. Obtain a stable snapshot yourself before retrying; this
tool does not stop the application to force one.

## Snapshot and Recovery

Pull uses a unique `/data/local/tmp/qq-export-<random>.db` staging file, restrictive umask 077
before copying, and mode 600. It checks copy, chmod, pull and removal. Device staging cleanup is
attempted even after a failed transfer; failure names the path and prevents promotion. Existing local candidates are
never treated as the new transfer. The source filename selects an account, but ownership remains
unverified until the obfuscated selfuin/sender fields can be checked after key recovery.

Recovery attaches to an already running QQ client. Open two distinct longer messages that also
exist in the snapshot; do not spawn or patch the app. The default Frida endpoint is loopback port
27044; change `/frida/host` (or `--host`) or `--pid` for the selected device. Python/server Frida 16.x must match and
provide Java. `--seconds` is bounded to 1..120. Incomplete scans and ambiguous message identities
fail. The private evidence bundle records key bytes, distinct plaintext observations, exact row
identities, period, database hash and a separate UTF-8 decoding rate.

Decode requires that bundle, never just an unverified key string. It checks complete known pairs,
account fields, schema and the stable database hash. Recovery and decoding each use one frozen
copy in the machine-local `snapshots` node, read with SQLite immutable mode. All stages reuse the same bytes;
the source hash and live-journal checks run again before promotion. Temporary snapshot cleanup
also completes before export promotion. Valid UTF-8 alone proves nothing about the key.
Every supported text row must decode before the temporary JSONL replaces an old archive.
Whitespace-only text is preserved exactly, and its timestamp is validated like every other row.
NULL/non-numeric message identities fail; signed 64-bit identities are canonicalized and checked
for uniqueness. The database, evidence and export have fixed, distinct names inside the capture.
Empty exports, malformed timestamps, source changes and pre-promotion failures preserve old bytes.

## Interrupted Transactions

Transaction locks prevent overlapping writers. Do not overwrite an earlier raw capture, and
reuse a recovery bundle only when its full database hash still matches. A crash may leave a lock or partial file; inspect
what the previous operation completed before deleting it. After replacement, cleanup failure
returns nonzero with `status=committed_cleanup_required`, `committed=true`, the output path and
remaining cleanup paths. The new output already exists. Before replacement, cleanup failure
returns `failed_cleanup_required` with `committed=false`. Do not describe either as a clean run,
or describe a committed output as an unchanged old archive. Real artifacts and evidence are
versioned in the PRIVATE companion. Do not publish examples copied from a real run.

## Evidence Limits

The CLI evidence is local and unsigned, not proof supplied by QQ. It cannot authenticate a bundle
forged by someone who can modify both the database and evidence. Real Android/QQ/Frida compatibility and archive completeness require their own
measured evidence.
