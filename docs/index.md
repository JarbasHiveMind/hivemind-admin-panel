# HiveMind Admin Panel documentation
<!-- agent-hint
covers: the parts of a running panel and the list of docs pages in reading order
source: hivemind_admin_panel/__main__.py, hivemind_admin_panel/api.py
generated: no
verify: python3 docs/check_examples.py
see: getting-started.md
-->

One command gives you hivemind-core and a web page to run it. The [README](../README.md) has the install line.

```mermaid
flowchart LR
    B[Browser or script] -->|HTTP, port 8100| P[Admin panel]
    subgraph one process
        P --> C[hivemind-core]
    end
    S[Satellites] -->|WebSocket, port 5678| C
    C -->|port 8181| A[OVOS messagebus and ovos-core]
```

The panel and hivemind-core run in one process. With `--no-core` the panel runs alone and reads the same configuration and client database.

| Page | What you get there |
| :--- | :--- |
| [Getting started](getting-started.md) | The steps from the install to the first satellite |
| [Command line](cli.md) | The flags, the run modes and the exit codes |
| [Web interface](web-ui.md) | Each page of the panel, ACL templates, presets and chat bridges |
| [Configuration](configuration.md) | The `server.json` keys, the plugin modules and the files the panel writes |
| [Security](security.md) | Login, roles, limits and network exposure |
| [Operations](operations.md) | Monitoring, snapshots, backups, certificates and restarts |
| [Deployment](deployment.md) | Docker Compose, a service unit and a reverse proxy |
| [REST API](api-reference.md) | Each route with its role and request body |
| [Troubleshooting](troubleshooting.md) | Known faults and what to do |
| [Development](development.md) | The source layout, the tests and the CI workflows |
