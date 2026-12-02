# qq-history-export

把经典移动版 QQ 的文本聊天记录从已 root 的 Android 设备导出成私有 JSONL。解码用的密钥先拿独立证据验证，全部消息都解对了才替换旧归档。

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
[![Built with skill-smith](https://img.shields.io/badge/Built%20with-skill--smith-blueviolet?style=flat)](https://github.com/DaizeDong/skill-smith)

[English](README.md) | 中文

本仓库以英文版 [README.md](README.md) 为准，安装方法、依赖和使用限制都看它。

## 为什么这么做

错的 XOR 密钥也可能解出看起来正常的中文，所以“能读”不等于“解对了”。导出前要求两条已知明文和账号字段同时对上，并且整个过程只用同一份冻结的数据库副本。证据不全就拒绝导出，旧归档原样保留。理由详见 [PHILOSOPHY.md](PHILOSOPHY.md)。

## 数据放在哪

数据库、密钥证据和导出结果只写进一个单独克隆的私有伴生仓，不会出现在本仓库里。初始化和保留规则见 [DATA.md](DATA.md)。

## 安装与使用

安装命令见 [README.md](README.md)。装好后对 Claude 说“帮我导出经典 QQ 聊天记录”即可，具体命令和出错后的恢复步骤见 [workflow.md](skills/qq-history-export/reference/workflow.md)。

只支持 NT 之前的经典版（8.x）里的纯文本消息，QQ NT、图片和其他消息类型不在范围内。后续计划见 [ROADMAP.md](ROADMAP.md)。

## 致谢与引用

本仓库用 [skill-smith](https://github.com/DaizeDong/skill-smith)（MIT）构建，qq-history-export 使用自己的 [LICENSE](LICENSE)。引用 qq-history-export 请用 [CITATION.cff](CITATION.cff)（GitHub 上的 "Cite this repository"）。
