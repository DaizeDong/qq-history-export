# qq-history-export

<!-- generated:languages -->
[English](README.md) | **简体中文**
<!-- /generated:languages -->

把经典移动版 QQ 的文本聊天记录从已 root 的 Android 设备导出成私有 JSONL。解码用的密钥先拿独立证据验证，验证通过才会替换旧归档。

<!-- generated:badges -->
[![Claude Code: Skill](https://img.shields.io/badge/Claude%20Code-Skill-D97757)](https://docs.claude.com/en/docs/claude-code/skills)
[![Version: v1.1.2](https://img.shields.io/badge/Version-v1.1.2-blue)](CHANGELOG.md)
[![License: MIT](https://img.shields.io/badge/License-MIT-green)](LICENSE)
[![Config Schema: v1](https://img.shields.io/badge/Config%20Schema-v1-informational)](CONFIG.md)
[![Built with: skill-smith](https://img.shields.io/badge/Built%20with-skill--smith-blueviolet)](https://github.com/DaizeDong/skill-smith)
<!-- /generated:badges -->

## 它是什么

一个 Claude Code skill，只处理你自己账号下的经典移动版 QQ（`com.tencent.mobileqq`，NT 之前的 8.x 系列）。它通过 adb 拉取一份稳定的 SQLite 快照，用 Frida 16 观察正在运行的客户端里已经解码好的消息，借此还原按周期重复的 XOR 字段密钥，再离线把支持的文本消息解码成 JSONL，一条消息一行（字段为 `text`、`is_me`、`ctx`、`ts`、`sender`、`conv`、`uniseq`）。数据库、密钥证据和导出结果只写进一个单独克隆的私有伴生仓。

它不导出 QQ NT，不负责 root，也不下载附件。它不会给设备装 root、不改 QQ，也不会替你启动或关闭应用。

为什么非要密钥证据和冻结快照，见 [PHILOSOPHY.md](PHILOSOPHY.md)。私有存储怎么建、怎么维护，见 [DATA_CN.md](DATA_CN.md)。每项设置的默认值和覆盖方式见 [CONFIG.md](CONFIG.md)。具体命令和出错后的恢复步骤在 [workflow.md](skills/qq-history-export/reference/workflow.md)，数据库结构和加密方式在 [reverse-engineering.md](skills/qq-history-export/reference/reverse-engineering.md)。

## 安装

<!-- generated:install -->
```text
/plugin install github:DaizeDong/qq-history-export
```
<!-- /generated:install -->

想用源码的话，先确认 `git config fleet.guards` 指向本机的 fleet-guards 检出，再执行：

```bash
git clone https://github.com/DaizeDong/qq-history-export.git
cd qq-history-export && git config core.hooksPath .githooks
pip install -e "$(git config --get fleet.guards)"
pip install -r requirements.txt
```

接着建一个空的私有仓库，克隆到这个检出之外，把 `QQ_HISTORY_EXPORT_CONFIG` 指向克隆目录，然后运行 `python skills/qq-history-export/scripts/config_cli.py init`。完整步骤见 [DATA_CN.md](DATA_CN.md)；目录布局声明在 [storage.contract.json](storage.contract.json)，设置项声明在 [config.schema.json](config.schema.json)。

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
