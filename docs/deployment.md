# Deployment
<!-- agent-hint
covers: the Docker Compose stack, a single container, a systemd unit and a reverse proxy
source: Dockerfile, docker-compose.yml, docker/server.json, hivemind_admin_panel/__main__.py
generated: no
verify: python3 docs/check_examples.py
see: security.md, configuration.md
-->

This page shows how to run the panel as a service. Build the container image from a clone of the repository.

```bash
git clone https://github.com/JarbasHiveMind/hivemind-admin-panel
cd hivemind-admin-panel
```

## Docker Compose

`docker-compose.yml` runs two services.

- `redis`: a Valkey server that stores the clients in the `redis-data` volume.
- `hivemind`: the panel with hivemind-core. It reads `docker/server.json`, which is mounted read-only.

It publishes the WebSocket port `5678` on all interfaces and the panel on `127.0.0.1:8100` only.

### Edit docker/server.json first

1. The file names the database module `hivemind-redis-database`, which does not exist. Change it to `hivemind-redis-db-plugin` in both places. See [hivemind-admin-panel#140](https://github.com/JarbasHiveMind/hivemind-admin-panel/issues/140).
2. Set `admin_pass`. The value in the repository is public. The panel does not treat it as a default password, so it shows no warning.
3. Add `admin_token_secret` with a long random value, for example from `openssl rand -hex 32`. The panel cannot save this key into a read-only file.
4. In `agent_protocol`, set the `host` of `hivemind-ovos-agent-plugin` to an OVOS messagebus that the container can reach. The stack does not run one.

The panel cannot save changes to `server.json` in this stack. To change the password, the plugins, the persona or the policy, edit the file and restart the container.

### Volume folders

The container runs as the user `hivemind`. The `Dockerfile` does not create the two folders that the named volumes mount. If the process cannot write its log or its state, add this line to `Dockerfile` before the line `USER hivemind`.

```dockerfile
RUN mkdir -p /home/hivemind/.config/hivemind-core /home/hivemind/.local/share/hivemind-core && chown -R hivemind:hivemind /home/hivemind
```

### Start

```bash
docker compose up --build
```

Open <http://127.0.0.1:8100>. From another computer, use an SSH tunnel or a reverse proxy.

Before you change the Valkey image to another major version, back up the `redis-data` volume. A server of an earlier version can be unable to read the dump file of a later one.

```bash
docker compose stop redis
docker run --rm -v hivemind-admin-panel_redis-data:/data -v "$PWD":/backup alpine \
  tar czf /backup/redis-data.tar.gz -C /data .
docker compose start redis
```

## Single container

```bash
docker build -t hivemind-admin-panel .
```

The image starts `hivemind-admin-panel --host 0.0.0.0 --port 8100`, so it stops with exit code `2` while the credentials are `admin` / `admin`. Mount a `server.json` with your own password at `/home/hivemind/.config/hivemind-core/server.json`. Publish the panel on `127.0.0.1` only, with `-p 127.0.0.1:8100:8100`.

The image exposes `5678` (WebSocket), `5679` (HTTP) and `8100` (panel).

## systemd

```ini
[Unit]
Description=HiveMind Admin Panel
After=network-online.target

[Service]
User=hivemind
ExecStart=/opt/hivemind/.venv/bin/hivemind-admin-panel --host 127.0.0.1 --port 8100
Restart=on-failure

[Install]
WantedBy=multi-user.target
```

This unit runs hivemind-core and the panel together. Change the path to the command of your environment. Add `--no-core` when another service runs hivemind-core.

## Reverse proxy with TLS

Keep the panel on `127.0.0.1` and end TLS at the proxy. The proxy must pass the original `Host` header, with its port, or the panel refuses each change with `403`.

```nginx
server {
    listen 443 ssl;
    server_name hivemind.example.org;
    # ssl_certificate and ssl_certificate_key

    location / {
        proxy_pass http://127.0.0.1:8100;
        proxy_set_header Host $http_host;
        proxy_set_header X-Forwarded-For $remote_addr;
        proxy_set_header X-Forwarded-Proto $scheme;
        proxy_buffering off;
    }
}
```

`proxy_buffering off` lets the live monitor view receive events as they happen.

---
[← Prev](operations.md) · [Home](index.md) · [Next →](api-reference.md)
