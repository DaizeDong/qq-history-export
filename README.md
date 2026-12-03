# qq-history-export

<!-- generated:languages -->
**English** | [简体中文](README_CN.md)
<!-- /generated:languages -->

Export your classic mobile QQ text history from a rooted Android device into private JSONL, with
the decoding key verified against independent evidence before any archive is replaced.

<!-- generated:badges -->
[![Claude Code: Skill](https://img.shields.io/badge/Claude%20Code-Skill-D97757)](https://docs.claude.com/en/docs/claude-code/skills)
[![Version: v1.1.2](https://img.shields.io/badge/Version-v1.1.2-blue)](CHANGELOG.md)
[![License: MIT](https://img.shields.io/badge/License-MIT-green)](LICENSE)
[![Config Schema: v1](https://img.shields.io/badge/Config%20Schema-v1-informational)](CONFIG.md)
[![Built with: skill-smith](https://img.shields.io/badge/Built%20with-skill--smith-blueviolet)](https://github.com/DaizeDong/skill-smith)
<!-- /generated:badges -->

## What It Is

A Claude Code skill for the user's own account on classic mobile QQ (`com.tencent.mobileqq`, the
pre-NT 8.x line). It pulls a stable SQLite snapshot over adb, recovers the repeating XOR field key
by observing already decoded messages in the running client with Frida 16, and decodes supported
text messages offline into one JSONL record per message (`text`, `is_me`, `ctx`, `ts`, `sender`,
`conv`, `uniseq`). Databases, key evidence and exports are written only to a separately cloned
PRIVATE companion repository.

It is not a QQ NT exporter, a rooting tool or an attachment downloader. It does not install root,
patch QQ, or start or stop the application.

Why it demands key evidence and a frozen snapshot is in [PHILOSOPHY.md](PHILOSOPHY.md); how to
set up and keep the private storage is in [DATA.md](DATA.md); every setting it reads, with its
default and override, is in [CONFIG.md](CONFIG.md). Commands and failure recovery are in
[workflow.md](skills/qq-history-export/reference/workflow.md); the schema and cipher are in
[reverse-engineering.md](skills/qq-history-export/reference/reverse-engineering.md).

## Install

<!-- generated:install -->
```text
/plugin install github:DaizeDong/qq-history-export
```
<!-- /generated:install -->

For a source checkout, with the local fleet-guards checkout named by `git config fleet.guards`:

```bash
git clone https://github.com/DaizeDong/qq-history-export.git
cd qq-history-export && git config core.hooksPath .githooks
pip install -e "$(git config --get fleet.guards)"
pip install -r requirements.txt
```

Then create an empty private repository, clone it outside this checkout, point
`QQ_HISTORY_EXPORT_CONFIG` at the clone and run
`python skills/qq-history-export/scripts/config_cli.py init`. [DATA.md](DATA.md) walks through it;
the layout is declared in [storage.contract.json](storage.contract.json) and the settings in
[config.schema.json](config.schema.json).

Requirements: Python 3.11 or newer, `jsonschema>=4.17`, adb, an already rooted Android device or emulator with
`sha256sum`, a running classic QQ client, and matching Frida 16.x Python and server builds with
the Java bridge.

## Limits

- Only plain text rows in the documented classic schema are exported; attachments and other
  message types are skipped, and QQ NT is rejected.
- A live SQLite WAL or rollback journal blocks the pull; you must provide a stable snapshot.
- Key recovery needs two longer messages open in the running client; without that evidence the
  export is refused.
- The evidence bundle is an unsigned local observation record, not a proof from QQ.
- Full decoding coverage of one snapshot does not establish whole-account completeness, and
  compatibility with a given device, client or Frida build must be checked on that device.

## Documents

<!-- generated:docs -->
- [CONFIG.md](CONFIG.md)
- [DATA.md](DATA.md)
- [PHILOSOPHY.md](PHILOSOPHY.md)
- [ROADMAP.md](ROADMAP.md)
<!-- /generated:docs -->

## Acknowledgements and Citation

Built with [skill-smith](https://github.com/DaizeDong/skill-smith) (MIT); qq-history-export keeps its own [LICENSE](LICENSE). To cite qq-history-export, use [CITATION.cff](CITATION.cff) ("Cite this repository" on GitHub).

## License

MIT, see [LICENSE](LICENSE). Release notes are in [CHANGELOG.md](CHANGELOG.md).
