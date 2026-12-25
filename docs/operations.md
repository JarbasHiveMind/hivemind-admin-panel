# Operations
<!-- agent-hint
covers: monitoring, configuration snapshots, backup and restore, TLS certificates, the admission policy and restarts
source: hivemind_admin_panel/api.py, hivemind_admin_panel/_metrics.py
generated: no
verify: python3 docs/check_examples.py
see: security.md, troubleshooting.md
-->

This page covers the daily work with a running server. The paths are relative to the panel address, for example `http://127.0.0.1:8100`.

## Monitoring

| What | Route |
| :--- | :--- |
| Status, run mode and counts, with no login | `GET /api/health` |
| Start error of hivemind-core | `GET /api/startup-error` |
| Uptime, counters and live counts | `GET /api/metrics` |
| Recent events | `GET /api/events/recent` |
| Live snapshots and events as server-sent events | `GET /api/events` |
| Recent HiveMind messages, by type or peer | `GET /api/messages/recent` |
| Connected clients, and recent rejections for admins | `GET /api/connections` |
| The tail of `core.log` | `GET /api/logs` |
| Admin actions | `GET /api/audit` |

The panel keeps the last 500 events and 1000 messages in memory. They are lost when the process stops. Live connections and messages need the in-process run mode. `GET /api/logs` returns a note in place of lines when hivemind-core writes no log file.

## Configuration snapshots

The panel copies `server.json` into `config_backups/` before these actions: a configuration save, enabling or disabling a plugin, activating a persona, applying a preset, changing the policy, restoring a snapshot and a restore of a backup that includes the configuration. It keeps the last 20 copies.

A password change, a database profile activation, a database migration and a dismissed security warning take no snapshot. Take one by hand first, with the snapshot button on **Operations** or with `POST /api/config/backups`.

`GET /api/config/backups/diff?file=<name>` shows what a restore changes. `POST /api/config/backups/restore` restores one copy. When `server.json` cannot be parsed, the panel keeps the broken file as `server.json.unreadable-<time>` and then restores the copy.

## Backup and restore

`GET /api/backup` returns the configuration, every client with its password and the registered servers. It leaves out `admin_pass` and `admin_token_secret`.

`POST /api/restore` adds the clients that the database does not have. These rules apply.

- A client with a known access key is skipped.
- A revoked client is not restored.
- A permission flag that the backup lacks is restored as denied.
- The list of registered servers is replaced by the list in the backup.
- The configuration is restored only when the request sets `restore_config`.

## TLS certificates

**Operations**, **Generate self-signed** makes a certificate and key for the WebSocket transport. The common name is `hivemind`, and it is valid for 10 years. It needs the `cryptography` package. Set `ssl` in the `hivemind-websocket-plugin` block to use it, then restart. Test Chat does not work with TLS. HiveMind encrypts its messages without TLS too.

## Admission policy

`policy.chain` in `server.json` is the list of policy plugins that hivemind-core runs on every client message. `GET` and `PUT /api/policy` read and replace the list. A save takes a snapshot.

## Restart

Changes to plugins, the agent backend, transports and the database apply after a restart of the process. Stop `hivemind-admin-panel` and start it again, or restart its service or container. The **Restart** buttons and `POST /api/config/restart` do not restart hivemind-core.

---
[← Prev](security.md) · [Home](index.md) · [Next →](deployment.md)
