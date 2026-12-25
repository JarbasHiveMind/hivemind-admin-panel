# HiveMind Admin Panel
<!-- agent-hint
covers: what the panel is, how to install it, how to start it and where each docs page is
source: pyproject.toml, hivemind_admin_panel/__main__.py, hivemind_admin_panel/api.py
generated: no
verify: python3 docs/check_examples.py
see: docs/index.md
-->

A web admin panel for [hivemind-core](https://github.com/JarbasHiveMind/HiveMind-core). One command starts hivemind-core in the same process and serves a web page and a REST API. You use them to manage clients, permissions, plugins, personas, databases and backups.

![The dashboard with the security check, the client and connection counts and the network protocols](docs/img/dashboard.png)

## Install

```bash
uv pip install --prerelease=allow hivemind-admin-panel
```

The stable release on PyPI depends on an earlier hivemind-core than these pages describe, so the install line allows prereleases.

## Start

Start an OVOS messagebus and ovos-core on the same host first. The default agent backend of hivemind-core connects to the messagebus at `127.0.0.1:8181`.

```bash
hivemind-admin-panel
```

Open <http://127.0.0.1:8100> and log in as `admin` with the password `admin`. Then set a password of at least 12 characters. While the default password is in use, the API refuses all requests except those for health, login, password and setup status.

Satellites connect to hivemind-core, not to the panel. The default WebSocket port is `5678`.

## Documentation

| Page | What you get there |
| :--- | :--- |
| [Getting started](docs/getting-started.md) | The steps from the install to the first satellite |
| [Command line](docs/cli.md) | The flags, the run modes and the exit codes |
| [Web interface](docs/web-ui.md) | Each page of the panel, ACL templates, presets and chat bridges |
| [Configuration](docs/configuration.md) | The `server.json` keys, the plugin modules and the files the panel writes |
| [Security](docs/security.md) | Login, roles, limits and network exposure |
| [Operations](docs/operations.md) | Monitoring, snapshots, backups, certificates and restarts |
| [Deployment](docs/deployment.md) | Docker Compose, a service unit and a reverse proxy |
| [REST API](docs/api-reference.md) | Each route with its role and request body |
| [Troubleshooting](docs/troubleshooting.md) | Known faults and what to do |
| [Development](docs/development.md) | The source layout, the tests and the CI workflows |
| [HiveMind community docs: Admin Panel](https://jarbashivemind.github.io/HiveMind-community-docs/server/admin-panel/) | The panel in the context of a HiveMind setup |

## License

Apache-2.0. See [LICENSE](LICENSE).
