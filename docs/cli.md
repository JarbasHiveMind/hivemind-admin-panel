# Command line
<!-- agent-hint
covers: the flags of the hivemind-admin-panel command, its run modes and exit codes
source: hivemind_admin_panel/__main__.py, hivemind_admin_panel/__init__.py
generated: no
verify: python3 docs/check_examples.py
see: security.md, deployment.md
-->

The package installs one command, `hivemind-admin-panel`. This page lists its flags and what each run mode does.

## Flags

| Flag | Default | Effect |
| :--- | :--- | :--- |
| `--host` | `127.0.0.1` | The address that the panel listens on |
| `--port` | `8100` | The port that the panel listens on |
| `--no-core` | off | Serve the panel only and do not start hivemind-core |
| `--reload` | off | Reload on source changes, for development. It also turns on `--no-core` |
| `--log-level` | `INFO` | The log level of the hivemind-core that the panel starts |
| `--i-know-what-im-doing` | off | Permit a non-loopback `--host` while the credentials are `admin` / `admin` |
| `--version` |  | Show the version and stop |

`--host` and `--port` apply to the panel only. hivemind-core takes its own addresses from `network_protocol` in `server.json`.

## Run modes

**In-process** is the default. The command starts hivemind-core and the panel in one process. hivemind-core runs on the main thread, so `Ctrl+C` stops both. The panel shows live connections and the service status. `GET /api/messages/recent` returns the type, peer and time of recent messages.

**Panel only** starts with `--no-core`. The panel reads and writes the configuration and the client database. It has no live view of connections. Use it to prepare clients, or to manage a hivemind-core that another process runs on the same host.

**Diagnostics** starts by itself when hivemind-core cannot start or stops with an error. The panel stays up. `GET /api/startup-error` returns the error, and an admin also gets the traceback.

## Refusals and exit codes

| Condition | Result |
| :--- | :--- |
| `server.json` exists but is not valid JSON | The command prints `Refusing to start` with the parse error and stops. It does not change the file |
| `--host` is not loopback and the credentials are `admin` / `admin` | The command prints `REFUSING TO START` and stops with exit code `2` |

Loopback means `127.0.0.1`, `localhost` or `::1`.

## Examples

Serve on the address of a private network after you set a password.

```bash
hivemind-admin-panel --host 100.64.0.10
```

Manage clients without a running server.

```bash
hivemind-admin-panel --no-core
```

---
[← Prev](getting-started.md) · [Home](index.md) · [Next →](web-ui.md)
