# 私有导出存储

<!-- generated:languages -->
[English](DATA.md) | **简体中文**
<!-- /generated:languages -->

拉下来的数据库、密钥还原证据包和导出结果，都是真实的聊天数据。它们只放在一个单独克隆的私有伴生仓里，绝不进这个工具仓库。每个文件放在哪，统一在 [layout.json](layout.json) 里用一棵带说明的树声明，下面列出了这棵树。

## 初始化伴生仓

1. 在有任何真实数据之前，先在 Git 托管平台上建好私有仓库，克隆到这个检出之外。
2. 把 `QQ_HISTORY_EXPORT_CONFIG` 指向克隆目录的根，运行 `python skills/qq-history-export/scripts/config_cli.py init`。它会写入 `.companion` 标记、`.skill-config.json` 印记和 `.gitignore`，在伴生仓里提交它们。不设这个变量时，会用旁边能证明身份的 `qq-history-export-config` 克隆。
3. 需要的话，把本机的选择存下来，比如 `config_cli.py set settings /device/serial <serial>`。所有设置和默认值见 [CONFIG.md](CONFIG.md)。
4. 在 `skills/qq-history-export` 下运行 `python scripts/qq_doctor.py`。它的 `configuration` 和 `private-storage` 两项检查会告诉你设置是否加载成功、伴生仓是否解析到位，过程中不写任何东西。

做完这几步之前，伴生仓处于未初始化状态：doctor 报 `not_ready`，所有写入命令在连接设备或创建输出之前就报错退出。没有任何备用位置。旧版伴生仓先运行 `config_cli.py migrate`，再运行 `migrate --apply`，然后提交。`QQ_HISTORY_EXPORT_DATA_DIR` 已经停用，设了会被拒绝；改成 `QQ_HISTORY_EXPORT_CONFIG`，指向伴生仓的根。

## 采集

每次拉取建一个采集目录 `data/captures/<账号>-<UTC yyyymmdd>-<hhmmss>/`，后面的步骤用 `--capture` 指定它。目录里用固定文件名放三样东西：原样拷下来的数据库、绑定它哈希的密钥证据，以及用这两者解出来的导出结果。每次拉取都是新采集，所以旧数据库永远不会被覆盖。还原和解码时用到的冻结副本放在本机目录里，这一步结束就删掉。

导出还有人要、或者答应过能重建时，采集就留着；被取代的采集，等替代的导出验收通过之后就可以删。导出能用数据库和证据重建，证据却离不开正在运行的客户端，没法重新采。要留的采集提交到伴生仓，伴生仓的历史就是归档的历史。

## 写入检查管什么

每个写入方在创建文件前、以及把文件转正前，都会确认伴生仓在这棵源码树之外，并拒绝链接、reparse 别名、硬链接文件和任何带 `.git` 的路径段。这项检查只看路径，写入时不调用 Git 或 GitHub。所以伴生仓是不是私有，要你在建仓时自己保证；DATA 不进公开仓库，则由提交和推送钩子把关。

## 中断的事务

正常运行会自己清掉暂存文件。崩溃之后，采集目录里可能留下 `.lock` 或 `.partial` 文件：删之前先确认写入方是否还在运行，以及上一次运行有没有返回 `committed` 回执。完整恢复步骤见 [workflow.md](skills/qq-history-export/reference/workflow.md)。

## 搬迁伴生仓

把伴生仓挪到或重新克隆到这个检出之外的任何位置，再更新选择变量即可。还原证据包绑定的是数据库哈希，不是路径，所以搬迁后照样有效。

## 目录结构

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
