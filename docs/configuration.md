# Configuration
<!-- agent-hint
covers: the server.json keys that the panel reads and writes, the plugin modules it knows and the files it keeps
source: hivemind_admin_panel/_auth.py, hivemind_admin_panel/api.py, hivemind_admin_panel/plugins_config.json
generated: no
verify: python3 docs/check_examples.py
see: security.md, operations.md
-->

The panel and hivemind-core use one file, `~/.config/hivemind-core/server.json`. This page lists the keys of the panel, the plugin modules that it offers and the other files that it keeps. The panel has no configuration file of its own. Its address and port come from the [command line](cli.md).

## Keys of the panel

| Key | Default | Effect |
| :--- | :--- | :--- |
| `admin_user` | `admin` | The name of the first account, which always has the `admin` role |
| `admin_pass` | `admin` | Its password, as plain text or as a `pbkdf2_sha256$` hash |
| `users` | empty | More accounts. Each entry has `username`, `password` and `role` (`operator` by default, or `admin`) |
| `admin_token_secret` | made on first use | The key that signs session tokens. A password change replaces it |
| `setup_acked` | empty | The security warnings that an admin dismissed |

```json
{
  "users": [
    {"username": "ops", "password": "a-long-password", "role": "operator"}
  ]
}
```

A password that you write by hand stays plain text in the file. A password that you change in the panel is stored as a hash. The panel sets the file mode to `0600` when it starts and each time it writes the file.

## Keys of hivemind-core

The panel also edits the blocks of hivemind-core: `agent_protocol`, `binary_protocol`, `network_protocol`, `database`, `policy`, `allowed_encodings` and `allowed_ciphers`. Their defaults come from hivemind-core. Restart the process after a change.

| Block | Default in hivemind-core |
| :--- | :--- |
| `agent_protocol` | `hivemind-ovos-agent-plugin` on `127.0.0.1:8181` |
| `binary_protocol` | no module |
| `network_protocol` | WebSocket on `0.0.0.0:5678` and HTTP on `0.0.0.0:5679`, for the installed transports |
| `database` | `hivemind-sqlite-db-plugin`, or `hivemind-json-db-plugin` when only `clients.json` exists |

## Plugin modules

The panel offers these modules. The module name goes into `server.json`. The panel reads the modules from `plugins_config.json`. The Package column names the package that provides the module.

| Kind | Module | Package |
| :--- | :--- | :--- |
| agent | `hivemind-ovos-agent-plugin` | `hivemind-ovos-agent-plugin` |
| agent | `hivemind-persona-agent-plugin` | `hivemind-persona-agent-plugin` |
| network | `hivemind-websocket-plugin` | `hivemind-websocket-protocol` |
| network | `hivemind-http-plugin` | `hivemind-http-protocol` |
| database | `hivemind-json-db-plugin` | `hivemind-json-db-plugin` |
| database | `hivemind-sqlite-db-plugin` | `hivemind-sqlite-database` |
| database | `hivemind-redis-db-plugin` | `hivemind-redis-database` |
| binary | `hivemind-audio-binary-protocol-plugin` | `hivemind-audio-binary-protocol` |

The module name and the package name are not always the same. Write the module name in `server.json`, and give the package name to the install box.

For three modules, `plugins_config.json` names a different package: `ovos-bus-client` for the OVOS agent, `ovos-persona` for the persona agent and `json_database` for the JSON database. The panel uses that name to show whether the module is installed, and its **Install** button installs that package. `hivemind-core` depends on `hivemind-ovos-agent-plugin` and `hivemind-json-db-plugin`, so both come with the panel. It does not depend on the persona agent. Install that plugin yourself, in the environment of the panel.

```bash
uv pip install --prerelease=allow hivemind-persona-agent-plugin
```

The stable release of this plugin on PyPI requires an earlier `hivemind-bus-client` than `hivemind-core` does, so the line allows prereleases.

## Install a package

An admin installs, upgrades and removes packages from the panel. The panel runs `uv pip install` for its own Python interpreter, and `pip` when `uv` is not there. The command has no prerelease flag. To get a prerelease, give a requirement with a prerelease floor, such as `hivemind-http-protocol>=0.0.1a1`. The panel refuses to remove a package that provides an active module. Restart the process to load an installed package.

## Files

The paths follow `XDG_CONFIG_HOME` and `XDG_DATA_HOME`.

| Path | Content |
| :--- | :--- |
| `~/.config/hivemind-core/server.json` | The configuration of hivemind-core and the panel |
| `~/.config/hivemind-core/config_backups/` | The last 20 snapshots of `server.json` |
| `~/.config/hivemind-core/database_profiles/` | Saved database settings, one file for each profile |
| `~/.config/hivemind-core/plugin_presets/` | [Plugin presets](web-ui.md#plugin-presets) |
| `~/.config/ovos_persona/` | Persona files |
| `~/.config/hivemind-admin/servers.json` | Registered OVOS servers |
| `~/.local/share/hivemind-admin/audit.log` | The audit log |
| `~/.local/share/hivemind/` | The TLS certificate and key that the panel makes, unless the WebSocket block names another `cert_dir` |

## Database profiles

A profile saves a database module and its settings. Its name has letters, digits, `_` and `-` only. **Test** checks the settings. **Activate** writes them into `server.json`. Activation takes no snapshot. An activation that also copies the clients fails when the target database lacks a client. See [Troubleshooting](troubleshooting.md#profile-activation-with-client-copy-fails).

---
[← Prev](web-ui.md) · [Home](index.md) · [Next →](security.md)
