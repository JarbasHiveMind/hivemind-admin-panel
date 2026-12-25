# Security
<!-- agent-hint
covers: accounts, roles, sessions, password rules, request checks, the security self-check and network exposure
source: hivemind_admin_panel/_auth.py, hivemind_admin_panel/api.py, hivemind_admin_panel/__main__.py
generated: no
verify: python3 docs/check_examples.py
see: deployment.md, api-reference.md
-->

The panel can install packages, clear databases and read client passwords. Treat access to it like shell access to its host. This page says how the panel protects itself and how to expose it.

## Accounts and roles

The first account is `admin_user` with `admin_pass` (both `admin` by default). More accounts go in the `users` list of `server.json`. There are two roles.

- `admin` can use every route.
- `operator` can read, and it can change its own password. It can validate and compare a configuration. It can test a database connection, a persona or a preset. It can send a test message to a persona and get the reply. It cannot test a saved database profile. It cannot change clients, the configuration or plugins, and it cannot read client passwords.

The [REST API](api-reference.md) table shows the role of each route.

## Login

The web interface has a login form. It sends the name and password to `POST /api/auth/login` and receives a signed token. Scripts send the token as `Authorization: Bearer <token>`, or use HTTP Basic.

## Limits

| Limit | Value |
| :--- | :--- |
| Shortest password that you can set | 12 characters |
| Life of a session token | 12 hours |
| Failed logins for one name before `429` | 10 in 5 minutes |
| Life of a ticket for the event stream | 30 seconds, one use |

A password also cannot be a known default, such as `admin`, `password`, `hivemind` or `change-me-before-exposing`. A password change replaces the signing key, so every token stops working.

The browser cannot set headers on an event stream. It asks `POST /api/events/ticket` for a ticket and puts it in the URL of `/api/events`. The ticket opens only that stream.

## Default credentials

While the first account uses `admin` / `admin`, the API answers `403` to every request except `/api/health`, `/api/auth/login`, `/api/auth/logout`, `/api/auth/me`, `/api/auth/password` and `/api/setup/status`. It also refuses to start on a non-loopback `--host` unless you pass `--i-know-what-im-doing`.

## Requests from other sites

A `POST`, `PUT`, `PATCH` or `DELETE` request is refused in these cases.

- The `Content-Type` is one that an HTML form can send: `application/x-www-form-urlencoded`, `multipart/form-data` or `text/plain`. The answer is `415`.
- `Sec-Fetch-Site` is `cross-site` or `same-site`, or the `Origin` host differs from the `Host` header. The answer is `403`.

A reverse proxy must pass the `Host` header through. The panel does not send `WWW-Authenticate` on a `401`, so a browser does not keep and send the credentials again.

## Self-check

The dashboard shows a security card from `GET /api/setup/status`. It runs these checks.

| Check | Severity | Passes when |
| :--- | :--- | :--- |
| `admin_password` | critical | The first account does not use the plain text `admin` / `admin` |
| `bind_host` | warning | The panel listens on a loopback address |

An admin can dismiss a warning. A critical check cannot be dismissed. There is no check for TLS on the WebSocket transport, because HiveMind encrypts its own messages.

## Network exposure

Keep the panel on `127.0.0.1`. Reach it through an SSH tunnel, or through a reverse proxy that handles TLS and authentication. The panel itself serves plain HTTP. See [Deployment](deployment.md).

## Secrets and records

- `server.json` holds the account passwords or their hashes, the signing key and, for some database modules, a database password. The panel sets its mode to `0600`.
- `GET /api/config` replaces these secrets with a placeholder. A save keeps the stored value when the placeholder comes back.
- `GET /api/backup` returns every client with its password. Only an admin can call it. Keep the file like a password store.
- The audit log records each `POST`, `PUT` and `DELETE` that succeeds, with the user, the path and the status. It also records each call to `/api/auth/login`, good or bad.

The access key of a client is its public identifier. The password of a client is the secret.

---
[← Prev](configuration.md) · [Home](index.md) · [Next →](operations.md)
