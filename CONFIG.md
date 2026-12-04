# Configuration

Everything qq-history-export reads from its private companion. The schema is [config.schema.json](config.schema.json); the blocks below are generated from it, layout.json and the migrations, and the prose around them covers workflows.

To upgrade a companion after a release, run `python skills/qq-history-export/scripts/config_cli.py migrate`, read the plan, then rerun it with `--apply` and commit in the companion.

## First Setup

<!-- generated:config-setup -->
Discovery: `--config-dir`, then `QQ_HISTORY_EXPORT_CONFIG`, then `QQ_HISTORY_EXPORT_DATA_DIR` when it ends in `data`, then a proven sibling `qq-history-export-config`.

```bash
python skills/qq-history-export/scripts/config_cli.py init --config-dir <private-clone>
python skills/qq-history-export/scripts/config_cli.py doctor
```
<!-- /generated:config-setup -->

## Documents

<!-- generated:config-documents -->
| Document | Path | Shape | Activity |
|---|---|---|---|
| `settings` | `config/settings.json` | single | always active |
<!-- /generated:config-documents -->

## Fields

<!-- generated:config-fields -->
### `settings`

| Pointer | Type | Default | Scope | Override | Description |
|---|---|---|---|---|---|
| `/device` | group | always active | | | Which attached Android device the pull and doctor commands address. |
| `/device/serial` | string or null | `null` | per-machine | `--serial` | adb serial of the device to read; null means the single attached device, and several attached devices then stop the command. |
| `/frida` | group | always active | | | How the Frida 16 server on the device is reached and checked. |
| `/frida/host` | string | `"127.0.0.1:27044"` | per-machine | `--host` | host:port of the forwarded Frida server that qq_keyfind.py attaches through. |
| `/frida/server_binary` | string | `"frida-server"` | per-machine | `--server-binary` | Device path or name of the Frida server executable whose version qq_doctor.py --device compares with Python Frida. |
| `/keyfind` | group | always active | | | How long key recovery observes the running client. |
| `/keyfind/seconds` | integer | `20` | shared | `--seconds` | Seconds qq_keyfind.py scans the running client's heap for decoded message pairs. |

- `/device/serial`: qq_pull.py and qq_doctor.py --device pass it to adb -s. Set it once on a machine that keeps several devices attached; --serial overrides it for one run. Synthetic example: `"emulator-5554"`.
<!-- /generated:config-fields -->

## Assets

<!-- generated:config-assets -->
No assets are declared.
<!-- /generated:config-assets -->

## Secrets

<!-- generated:config-secrets -->
No secrets are declared.
<!-- /generated:config-secrets -->

## Environment

<!-- generated:config-env -->
No runtime variables beyond the field overrides above.
<!-- /generated:config-env -->

## Versions

<!-- generated:config-versions -->
- Schema 1 (identity): Adopt config.schema.json; device serial, Frida host and server binary, and the key-scan time become settings with the former flag defaults, and the flags still override them for one run.
- Schema 2 (layout): Adopt layout.json: each database pull becomes one capture folder holding its database, key evidence and export under fixed names; frozen working copies move to the machine-local root; QQ_HISTORY_EXPORT_DATA_DIR is retired in favor of QQ_HISTORY_EXPORT_CONFIG.
<!-- /generated:config-versions -->
