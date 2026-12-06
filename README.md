# qq-history-export

<!-- generated:languages -->
**English** | [简体中文](README_CN.md)
<!-- /generated:languages -->

Use this Claude Code skill to export text messages from your own classic QQ chats from a rooted Android phone to a private JSONL file.

<!-- generated:badges -->
[![Claude Code: Skill](https://img.shields.io/badge/Claude%20Code-Skill-D97757)](https://docs.claude.com/en/docs/claude-code/skills)
[![Version: v2.1.0](https://img.shields.io/badge/Version-v2.1.0-blue)](CHANGELOG.md)
[![License: MIT](https://img.shields.io/badge/License-MIT-green)](LICENSE)
[![Config Schema: v2](https://img.shields.io/badge/Config%20Schema-v2-informational)](CONFIG.md)
[![Built with: skill-smith](https://img.shields.io/badge/Built%20with-skill--smith-blueviolet)](https://github.com/DaizeDong/skill-smith)
<!-- /generated:badges -->

## What You Can Export

If your messages are still on a phone running classic QQ 8.x (before QQ NT), you can archive
plain text from both private and group chats. Each line contains one message with its sender,
timestamp and conversation ID. The exporter checks the account and two known messages against
the same database snapshot before replacing the archive in your private repository.

Why it demands key evidence and a frozen snapshot is in [PHILOSOPHY.md](PHILOSOPHY.md); how to
set up and keep the private storage is in [DATA.md](DATA.md); every setting it reads, with its
default and override, is in [CONFIG.md](CONFIG.md). Commands and failure recovery are in
[workflow.md](skills/qq-history-export/reference/workflow.md); the schema and cipher are in
[reverse-engineering.md](skills/qq-history-export/reference/reverse-engineering.md).

## Alternatives

<!-- generated:comparison -->
| Project | Starting Point | Exported Files |
|---|---|---|
| **[qq-history-export](skills/qq-history-export/SKILL.md)** | Your running classic QQ 8.x client (pre-NT) on rooted Android | Private JSONL with one record per plain text message from private or group chats |
| [QQ-History-Backup](https://github.com/Yiyiyimu/QQ-History-Backup#readme) | An Android QQ data folder copied from the phone or extracted from a phone backup | HTML with QQ emoji and locally available chat images, optionally embedded |
| [qq-chat-exporter](https://github.com/shuakami/qq-chat-exporter#readme) | Sign in to QQ by QR code on a computer and select chats in the local web interface | HTML, JSON, TXT or Excel, with downloads for images, videos and emoji |
| [qq-bak-chat-history-export](https://github.com/zywstudy123/qq-bak-chat-history-export#readme) | A decrypted NTQQ database, including history first imported into QQ from a .bak backup | TXT, JSON and CSV for a selected chat, with optional date and keyword filters |

Project documentation checked on 2026-12-06.

- Claude Code 2.1.337 installed and enabled the plugin in a fresh configuration. To reproduce from this checkout, run `claude plugin install qq-history-export --marketplace ./`. (2026-12-06, [marketplace.json](.claude-plugin/marketplace.json))
<!-- /generated:comparison -->

## Install

Use the first command in Claude Code 2.1.275 or later, or run the second in a terminal.

<!-- generated:install -->
```text
/plugin install qq-history-export --marketplace DaizeDong/qq-history-export
```

```bash
npx skills add DaizeDong/qq-history-export
```
<!-- /generated:install -->

The export scripts need the full repository, including `layout.json` and `config.schema.json`.
If your installer copied only the skill folder, run the scripts from a full checkout. The commands
below assume `git config fleet.guards` points to a local [fleet-guards](https://github.com/DaizeDong/fleet-guards) checkout.

```bash
git clone https://github.com/DaizeDong/qq-history-export.git
cd qq-history-export && git config core.hooksPath .githooks
pip install -e "$(git config --get fleet.guards)"
pip install -r requirements.txt
```

Then create an empty private repository, clone it outside this checkout, point
`QQ_HISTORY_EXPORT_CONFIG` at the clone and run
`python skills/qq-history-export/scripts/config_cli.py init`. [DATA.md](DATA.md) walks through it;
the layout is declared in [layout.json](layout.json) and the settings in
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
