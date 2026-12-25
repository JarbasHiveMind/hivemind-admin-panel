# Troubleshooting
<!-- agent-hint
covers: faults of login, startup, satellites, Test Chat, restarts and database profiles, with what to do
source: hivemind_admin_panel/api.py, hivemind_admin_panel/__main__.py, hivemind_admin_panel/_chat.py
generated: no
verify: python3 docs/check_examples.py
see: security.md, operations.md
-->

This page lists faults by what you see. Read `GET /api/health` and the **Monitor** page first.

## Login and access

**`401` on login.** The name or password does not match `server.json`. A person with access to the file can set another `admin_pass` in it as plain text.

**`429` on login.** The name had 10 failed logins in 5 minutes. Wait 5 minutes.

**`403` with "Default admin credentials are still in use".** Change the password of the first account. See [Getting started](getting-started.md#3-log-in-and-set-a-password).

**`503` with "server.json is unreadable".** The file is not valid JSON. A session that is already open can restore a snapshot on **Operations**. Otherwise copy a file from `~/.config/hivemind-core/config_backups/` over `server.json`, or repair it by hand. The panel does not start while the file is broken.

## The panel is up but hivemind-core is not

**Diagnostics.** hivemind-core failed to start or stopped with an error. Read `GET /api/startup-error`, or start with `--log-level DEBUG`. An agent or database plugin in `server.json` that is not installed is one cause.

**"Satellites can't connect yet".** hivemind-core has not reached the `READY` state, so its listeners are not open. `GET /api/health` shows `core_ready` as `false`. Read the log for the reason.

**Port `5678` already in use.** One cause is a second hivemind-core on the host. Stop it, or start the panel with `--no-core`.

## Satellites

**The satellite cannot reach the server.** hivemind-core often listens on `0.0.0.0`, which a satellite cannot dial. In the pairing dialog, set **Host** to an address of the server. Open port `5678` in the firewall. The panel `--port` is a different port.

**The connection is refused.** The **Monitor** page lists rejected connections with their reason. hivemind-core logs `Client provided an invalid api key` for a wrong key, and `protocol v3 handshake with <peer> FAILED: <reason>` for a failed handshake.

**The satellite connects but gets no answer.** A client starts with an empty allow list. Apply a [template](web-ui.md#acl-templates). Check that the OVOS messagebus and `ovos-core` run.

**A reinstalled satellite is refused.** The server pins the key of each client at first contact. When the reason is `client Noise static key contradicts the pinned key` and you did change the hardware, clear the pin.

```bash
hivemind-core reset-noise-pin <client-id>
```

## Test Chat does not connect

Test Chat connects with the identity file `~/.config/hivemind/_identity.json` of the user that runs the panel. Without that file it does not connect. See [hivemind-admin-panel#141](https://github.com/JarbasHiveMind/hivemind-admin-panel/issues/141). Create it as the same user.

```bash
hivemind-client --shared set-identity --siteid admin-panel
```

Test Chat also fails when the WebSocket transport uses TLS, and when another client already pinned its key to the client that you selected.

## Plugins and restarts

**An install fails.** Only an admin can install. The panel returns the error text of `uv` or `pip`. An install stops after 120 seconds.

**An installed plugin or a changed setting does nothing.** Restart the process. The **Restart** buttons and `POST /api/config/restart` do not restart hivemind-core.

## Profile activation with client copy fails

Activation with the option to copy clients returns `500` with `Migration failed` when the source has a client that the target lacks. `POST /api/database/migrate` has the same fault when it copies clients, but it answers `200` with `"success": false` and a message that starts with `Migration failed`. `POST /api/database/copy-client` answers `500`, and `POST /api/database/{module}/clear` answers `500` for a database that holds clients. To move the clients, take a backup with `GET /api/backup`, activate without the copy, restart the process and restore the backup. The target database assigns the client ids again. See [hivemind-admin-panel#142](https://github.com/JarbasHiveMind/hivemind-admin-panel/issues/142).

---
[← Prev](api-reference.md) · [Home](index.md) · [Next →](development.md)
