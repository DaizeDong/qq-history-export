# 私有导出存储

<!-- generated:languages -->
[English](DATA.md) | **简体中文**
<!-- /generated:languages -->

拉下来的数据库、密钥还原证据包和导出结果，都是真实的聊天数据。它们只放在一个单独克隆的私有伴生仓的 `data/` 目录里，绝不进这个工具仓库。每类产物由谁写、谁读、留多久，统一声明在 [storage.contract.json](storage.contract.json)。

## 初始化伴生仓

1. 在有任何真实数据之前，先在 Git 托管平台上建好私有仓库，克隆到这个检出之外。
2. 把 `QQ_HISTORY_EXPORT_CONFIG` 指向克隆目录的根，运行 `python skills/qq-history-export/scripts/config_cli.py init`。它会写入 `.companion` 标记、`.skill-config.json` 印记、`.gitignore` 和 `data/`，在伴生仓里提交它们。也可以用 `QQ_HISTORY_EXPORT_DATA_DIR` 直接指定 `data/` 目录；它对 DATA 的优先级高于 CONFIG，所以切换 CONFIG 之前，先清掉继承下来的 DATA_DIR。
3. 需要的话，把本机的选择存下来，比如 `config_cli.py set settings /device/serial <serial>`。所有设置和默认值见 [CONFIG.md](CONFIG.md)。
4. 在 `skills/qq-history-export` 下运行 `python scripts/qq_doctor.py`。它的 `configuration` 和 `private-storage` 两项检查会告诉你设置是否加载成功、`data/` 目录是否解析到位，过程中不写任何探测文件。

做完这几步之前，伴生仓处于未初始化状态：doctor 报 `not_ready`，所有写入命令在连接设备或创建输出之前就报错退出。没有任何备用位置。如果伴生仓里已经有 1.1.0 之前的版本写下的 DATA，它没有印记，先运行 `config_cli.py migrate`，再运行 `migrate --apply --previous-release <当时的版本>`，然后提交。

## 写入检查管什么

命令行里的输出路径都相对于 `data/`。每个写入方在创建文件前、以及把文件转正前，都会再解析一次最终路径、锁文件和临时文件的位置，确认它们都在 `data/` 里，确认 `data/` 在这棵源码树之外，并拒绝链接、reparse 别名、硬链接文件和任何带 `.git` 的路径段。这项检查只看路径，写入时不调用 Git 或 GitHub。所以伴生仓是不是私有，要你在建仓时自己保证；DATA 不进公开仓库，则由提交和推送钩子把关。

## 目录布局与保留规则

正式文件放在扁平目录里：候选数据库在 `qq_db_pull/`，还原证据包在 `qq_keys/`，导出结果在 `qq_json/`。旁边的 `.qq-snapshot-*` 冻结副本、`.partial` 文件和 `.lock` 文件是事务状态。要用新的文件名格式或新目录，先在契约里加条目，写入方才能用。

保留规则归结起来看依赖关系：只要还原、验证或答应过的重建还用得上，数据库和它的证据包就留着；被选中的导出只要还有人要、还被引用，就留着。被取代的旧尝试，等有用的结果保存好之后就可以删。要留的产物提交到伴生仓，伴生仓的历史就是归档的历史。

`qq_export/` 和 `qq_organized/` 是旧目录名，现在没有任何写入方或读取方。里面要是还有东西，逐个看过再决定留还是删。

## 中断的事务

正常运行会自己清掉暂存文件。崩溃之后可能留下锁文件或临时文件：删之前先确认写入方是否还在运行，以及上一次运行有没有返回 `committed` 回执。锁文件和 SQLite 的 `-wal`、`-shm`、`-journal` 附属文件是受保护路径，不在日常清理范围内。完整恢复步骤见 [workflow.md](skills/qq-history-export/reference/workflow.md)。

## 搬迁伴生仓

把伴生仓挪到或重新克隆到这个检出之外的任何位置，再更新选择变量即可。还原证据包绑定的是数据库哈希，不是路径，所以搬迁后照样有效。
