# Getting started
<!-- agent-hint
covers: the steps from the install to the first satellite
source: hivemind_admin_panel/__main__.py, hivemind_admin_panel/api.py, hivemind_admin_panel/acl_config.json
generated: no
verify: python3 docs/check_examples.py
see: web-ui.md, security.md
-->

This page takes you from an empty host to a satellite that can talk to your assistant.

## 1. Start the agent backend

hivemind-core does not answer questions itself. It passes them to an agent backend. The default backend is `hivemind-ovos-agent-plugin`, which connects to an OVOS messagebus at `127.0.0.1:8181`. Install and start an OVOS messagebus, `ovos-core` and your skills first.

When the messagebus is not there, hivemind-core waits up to 10 seconds (`connection_timeout`). Then it starts its listeners and retries in the background. Until the bus connects, the messages of your satellites do not reach an agent.

## 2. Install and start the panel

```bash
uv pip install --prerelease=allow hivemind-admin-panel
```

```bash
hivemind-admin-panel
```

This starts hivemind-core and the web page. You do not run `hivemind-core` as a second process. The panel listens on `127.0.0.1:8100`. To use it from another computer, open an SSH tunnel.

```bash
ssh -L 8100:127.0.0.1:8100 user@server
```

## 3. Log in and set a password

Open <http://127.0.0.1:8100>. The page shows a login form. The first account is `admin` with the password `admin`.

The panel then asks you to change the password. It must have at least 12 characters and must not be a known default. The panel stores it as a PBKDF2 hash in `server.json`. Until you change the default password, the API answers `403` to every request except those for health, login, password and setup status.

You can do the same step with `curl`.

```bash
curl -u admin:admin -X POST http://127.0.0.1:8100/api/auth/password \
  -H 'Content-Type: application/json' \
  -d '{"old_password": "admin", "new_password": "choose-a-long-one"}'
```

## 4. Add a client

Open **Clients** and select **Add Client**. Give it a name. The panel makes an access key and a password. The access key is the public identifier of the client. The password is the secret.

![The client list with the Add Bridge and Add Client buttons](img/clients.png)

## 5. Give the client its permissions

At first, a client cannot send any message. hivemind-core admits only the message types in the allow list of the client, and the list starts empty.

Open **Permissions**, select the client and apply a [template](web-ui.md#acl-templates). The **Minimal** template allows `recognizer_loop:utterance`. hivemind-core admits a client on the exact topic that it sends. Some clients send `ovos.utterance.handle` in place of `recognizer_loop:utterance`. For such a client, add that type too.

## 6. Give the satellite its credentials

Open **Topology** and select the client. In the pairing dialog, set **Host** to the address that the satellite uses to reach this computer. Then select **Generate**. The dialog shows a QR code and the same data as JSON: key, password, host, port and the TLS setting.

Put these values into the satellite, for example with `hivemind-client set-identity`.

## 7. Check the connection

The **Dashboard** and the **Topology** page show connected clients. The **Monitor** page shows rejected connections and the hivemind-core log. The **Test Chat** page sends a sentence with the credentials of a client, so you can check its permissions and the agent. See [Troubleshooting](troubleshooting.md) if the chat does not connect.

---
[← Prev](index.md) · [Home](index.md) · [Next →](cli.md)
