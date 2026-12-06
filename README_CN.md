# qq-history-export

<!-- generated:languages -->
[English](README.md) | **简体中文**
<!-- /generated:languages -->

用这个 Claude Code 技能，可以把自己已 root 的安卓手机上的经典版 QQ 文字消息导出成 JSONL 文件，存进私有仓库。

<!-- generated:badges -->
[![Claude Code: Skill](https://img.shields.io/badge/Claude%20Code-Skill-D97757)](https://docs.claude.com/en/docs/claude-code/skills)
[![Version: v2.1.0](https://img.shields.io/badge/Version-v2.1.0-blue)](CHANGELOG.md)
[![License: MIT](https://img.shields.io/badge/License-MIT-green)](LICENSE)
[![Config Schema: v2](https://img.shields.io/badge/Config%20Schema-v2-informational)](CONFIG.md)
[![Built with: skill-smith](https://img.shields.io/badge/Built%20with-skill--smith-blueviolet)](https://github.com/DaizeDong/skill-smith)
<!-- /generated:badges -->

## 能导出哪些记录

这个技能适合聊天记录还存在经典版 QQ 8.x（QQ NT 之前的版本）里的用户。它能导出私聊和群聊里的纯文字消息，每行一条，带有发送者、时间和会话编号。工具会用同一份数据库快照核对账号和两条已知消息，通过后才替换私有仓库里的旧归档。

为什么非要密钥证据和冻结快照，见 [PHILOSOPHY.md](PHILOSOPHY.md)。私有存储怎么建、怎么维护，见 [DATA_CN.md](DATA_CN.md)。每项设置的默认值和覆盖方式见 [CONFIG.md](CONFIG.md)。具体命令和出错后的恢复步骤在 [workflow.md](skills/qq-history-export/reference/workflow.md)，数据库结构和加密方式在 [reverse-engineering.md](skills/qq-history-export/reference/reverse-engineering.md)。

## 同类项目

<!-- generated:comparison -->
| 项目 | 手头有什么 | 能导出什么 |
|---|---|---|
| **[qq-history-export](skills/qq-history-export/SKILL.md)** | 已 root 的安卓设备，正在运行 QQ NT 之前的经典版 QQ 8.x | 私有仓库中的 JSONL，每行一条私聊或群聊文字消息 |
| [QQ-History-Backup](https://github.com/Yiyiyimu/QQ-History-Backup#readme) | 从安卓手机复制或从手机备份中解出的 QQ 数据目录 | HTML 聊天记录，可显示 QQ 表情和本地已有的聊天图片，也可将图片嵌入文件 |
| [qq-chat-exporter](https://github.com/shuakami/qq-chat-exporter#readme) | 在电脑上扫码登录 QQ，在本地网页选择会话 | HTML、JSON、TXT 或 Excel，也可下载图片、视频和表情 |
| [qq-bak-chat-history-export](https://github.com/zywstudy123/qq-bak-chat-history-export#readme) | 已解密的 NTQQ 数据库，也可以先在 QQ 中导入 .bak 备份再处理数据库 | 选定会话的 TXT、JSON 和 CSV，可按日期或关键词筛选 |

资料核对日期为 2026-12-06，项目链接指向各自的说明。

- 在全新的配置中，Claude Code 2.1.337 成功安装并启用了插件。可在仓库根目录运行 `claude plugin install qq-history-export --marketplace ./` 复现。 (2026-12-06, [marketplace.json](.claude-plugin/marketplace.json))
<!-- /generated:comparison -->

## 安装

第一条命令在 Claude Code 2.1.275 或更高版本中使用，第二条在终端运行。任选其一。

<!-- generated:install -->
```text
/plugin install qq-history-export --marketplace DaizeDong/qq-history-export
```

```bash
npx skills add DaizeDong/qq-history-export
```
<!-- /generated:install -->

导出脚本需要完整仓库里的 `layout.json` 和 `config.schema.json`。如果安装工具只复制了技能目录，请克隆完整仓库，从仓库里运行脚本。以下命令假定 `git config fleet.guards` 指向本机的 [fleet-guards](https://github.com/DaizeDong/fleet-guards) 仓库。

```bash
git clone https://github.com/DaizeDong/qq-history-export.git
cd qq-history-export && git config core.hooksPath .githooks
pip install -e "$(git config --get fleet.guards)"
pip install -r requirements.txt
```

接着建一个空的私有仓库，克隆到这个检出之外，把 `QQ_HISTORY_EXPORT_CONFIG` 指向克隆目录，然后运行 `python skills/qq-history-export/scripts/config_cli.py init`。完整步骤见 [DATA_CN.md](DATA_CN.md)；目录布局声明在 [layout.json](layout.json)，设置项声明在 [config.schema.json](config.schema.json)。

运行环境：Python 3.11 及以上、`jsonschema>=4.17`、adb、一台已经 root 且带 `sha256sum` 的 Android 设备或模拟器、正在运行的经典版 QQ 客户端，以及版本一致、带 Java bridge 的 Frida 16.x Python 端和 server 端。

## 使用限制

- 只导出文档里写明的经典版数据库结构中的纯文本消息。附件和其他消息类型会跳过，遇到 QQ NT 直接拒绝。
- 数据库还有活跃的 SQLite WAL 或回滚日志时，拉取会被拦下，需要你自己先拿到一份稳定快照。
- 还原密钥时，客户端里要能打开两条较长的消息。拿不到这份证据，导出会被拒绝。
- 证据包是本机记录下来的观察结果，没有签名，不能当作 QQ 官方的证明。
- 一份快照全部解码成功，不代表整个账号的记录完整。在某台设备、某个客户端或某个 Frida 版本上能不能用，要在那台设备上实际检查。

## 文档

<!-- generated:docs -->
- [CONFIG.md](CONFIG.md)（英文）
- [DATA_CN.md](DATA_CN.md)
- [PHILOSOPHY.md](PHILOSOPHY.md)（英文）
- [ROADMAP.md](ROADMAP.md)（英文）
<!-- /generated:docs -->

## 致谢与引用

本仓库用 [skill-smith](https://github.com/DaizeDong/skill-smith)（MIT）构建，qq-history-export 使用自己的 [LICENSE](LICENSE)。引用 qq-history-export 请用 [CITATION.cff](CITATION.cff)（GitHub 上的 "Cite this repository"）。

## 许可

MIT 许可，见 [LICENSE](LICENSE)。版本说明见 [CHANGELOG.md](CHANGELOG.md)。
