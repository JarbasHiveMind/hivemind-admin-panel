# Web interface
<!-- agent-hint
covers: the pages of the web interface, the ACL templates, plugin presets, Test Chat, personas and chat bridges
source: hivemind_admin_panel/static/index.html, hivemind_admin_panel/acl_config.json, hivemind_admin_panel/api.py, hivemind_admin_panel/_chat.py
generated: no
verify: python3 docs/check_examples.py
see: api-reference.md, operations.md
-->

This page says what each page of the web interface does. The panel serves the interface on `/`. It is available in Portuguese, Spanish and English, with a theme selector at the bottom of the menu. An `operator` account can read the pages, but most changes need an `admin` account.

## Pages

| Menu entry | What you do there |
| :--- | :--- |
| Dashboard | Read the security check, the client and connection counts and the active plugins |
| Clients | Add, edit and delete clients and provision chat bridges |
| Permissions | Set the message types, skill and intent lists and flags of one client |
| Personas | Create, test, export and activate personas |
| Test Chat | Send sentences with the credentials of a client |
| Agent Protocol | Select the agent backend |
| Database | Manage database profiles |
| Network | Enable and disable network protocols |
| OpenVoiceOS Plugins | See and install STT, TTS, wake word, VAD and agent plugins |
| Binary Protocol | Enable and configure the binary protocol for audio |
| Presets | Save named plugin configurations and apply them |
| Encodings | Set the allowed encodings and ciphers |
| Monitor | See live metrics, events, rejected connections and logs |
| Topology | See hivemind-core and its clients and pair a satellite |
| OVOS Servers | Register external persona, STT, TTS, translation and other servers |
| Operations | Back up and restore, manage certificates and the policy chain, and go back to a config snapshot |

![The permissions page with the rules for messages, skills and intents and the client selector](img/permissions.png)

## Permissions

hivemind-core admits a message type only when the allow list of the client has it. The page also sets a skill deny list and an intent deny list per client, and these flags: admin, escalate and propagate. The broadcast flag has no control on the page. Set it with `PUT /api/clients/{client_id}/acl`. The body needs `client_id` and `can_broadcast`.

### ACL templates

A template replaces the three lists of a client. The panel ships these templates in `acl_config.json`.

| Template | Allowed message types |
| :--- | :--- |
| Minimal | `recognizer_loop:utterance` |
| Voice Satellite | `recognizer_loop:utterance`, `speak`, `mycroft.audio.is_alive`, `mycroft.audio.is_ready`, `mycroft.audio.speak.status`, `mycroft.stop`, `mycroft.phal.is_alive`, `mycroft.phal.is_ready`, `mycroft.volume.get`, `mycroft.volume.set`, `mycroft.volume.increase`, `mycroft.volume.decrease`, `mycroft.volume.mute`, `mycroft.volume.unmute` |
| Hivemind Player | `speak`, `mycroft.audio.is_alive`, `mycroft.audio.is_ready`, `mycroft.audio.speak.status`, `mycroft.stop`, `mycroft.phal.is_alive`, `mycroft.phal.is_ready`, `mycroft.volume.get`, `mycroft.volume.set`, `mycroft.volume.increase`, `mycroft.volume.decrease`, `mycroft.volume.mute`, `mycroft.volume.unmute`, `mycroft.audio.service.play`, `mycroft.audio.service.resume`, `mycroft.audio.service.pause`, `mycroft.audio.service.stop`, `mycroft.audio.service.prev`, `mycroft.audio.service.next`, `mycroft.audio.service.set_track_position`, `ovos.common_play.player.status`, `ovos.common_play.track_info`, `ovos.common_play.get_track_length`, `ovos.common_play.get_track_position`, `ovos.common_play.playlist.queue`, `ovos.common_play.play`, `ovos.common_play.resume`, `ovos.common_play.pause`, `ovos.common_play.stop`, `ovos.common_play.previous`, `ovos.common_play.next`, `ovos.common_play.set_track_position`, `ovos.common_play.playlist.clear`, `ovos.common_play.shuffle.set`, `ovos.common_play.shuffle.unset`, `ovos.common_play.repeat.set`, `ovos.common_play.repeat.unset`, `ovos.common_play.repeat.one` |

A client that sends `ovos.utterance.handle` needs that type in its list too.

## Test Chat

Test Chat opens a connection from the panel to hivemind-core with the key and password of the client that you select. Your sentence goes through the permissions of that client and then to the agent. Only an admin can start a session or send in it.

- A sentence travels as `recognizer_loop:utterance`, so the client needs that type.
- hivemind-core pins one key for each client, so make a separate client for the test.
- The panel keeps at most 12 sessions, one for each client. The start of a session closes each session that had no use for 15 minutes.
- The connection does not use TLS. It does not work when the WebSocket transport uses TLS.
- The panel needs a HiveMind identity file on its host. See [Troubleshooting](troubleshooting.md#test-chat-does-not-connect).

## Personas

A persona is a JSON file in `~/.config/ovos_persona/`. It needs a `name` and a list of `handlers` (the key `solvers` also works). Persona chat needs the `ovos-persona` package in the environment of the panel. **Test** checks the persona file and the installed handlers, and does not need that package.

**Activate** sets `hivemind-persona-agent-plugin` as the agent backend and writes the path of the persona into its configuration. That plugin must be installed, see [Plugin modules](configuration.md#plugin-modules). The panel refuses to activate a persona with errors or with handlers that are not installed. To activate it anyway, call `POST /api/personas/{name}/activate?force=true`. Restart the process to apply the change.

## Plugin presets

A preset is a named module with its configuration. The types are `agent`, `network`, `stt`, `tts`, `vad` and `ww`. The panel stores presets in `~/.config/hivemind-core/plugin_presets/`.

**Test** only checks that the module is installed. **Apply** writes the preset into `server.json`. An `agent` or `network` preset goes to its own block. A speech preset goes into the active binary protocol, so enable the binary protocol first. You cannot apply a preset whose source is an OVOS server.

## Topology and pairing

The Topology page draws hivemind-core and each client, with its online state. Select a client to open the pairing dialog. It gives the key, the password, the host, the port and the TLS setting, as text and as a QR code.

![The mesh topology with hivemind-core in the middle and the clients around it](img/topology.png)

## Chat bridges

A bridge is a client that moves messages between a chat room and hivemind-core. **Add Bridge** on the Clients page makes a client with the allow list `recognizer_loop:utterance`, the tag `bridge:<id>` and a pairing bundle. You install and run the bridge yourself.

| Bridge | Id | Repository |
| :--- | :--- | :--- |
| Matrix | `matrix` | [HiveMind-matrix-bridge](https://github.com/JarbasHiveMind/HiveMind-matrix-bridge) |
| Twitch | `twitch` | [HiveMind-twitch-bridge](https://github.com/JarbasHiveMind/HiveMind-twitch-bridge) |
| Mattermost | `mattermost` | [HiveMind_mattermost_bridge](https://github.com/JarbasHiveMind/HiveMind_mattermost_bridge) |
| DeltaChat | `deltachat` | [HiveMind-deltachat-bridge](https://github.com/JarbasHiveMind/HiveMind-deltachat-bridge) |
| HackChat | `hackchat` | [HiveMind-HackChatBridge](https://github.com/JarbasHiveMind/HiveMind-HackChatBridge) |

![The dialog that provisions a chat bridge client](img/add-bridge.png)

## OVOS servers

This page keeps a list of external servers of the types persona, STT, TTS, translation and other. Each entry has a name, a type and a base URL. The health check asks `/v1/models` of a persona server and `/status` of an STT, TTS or translation server. When that request gets no answer, it asks the base URL. The health check of a server of the type other asks its base URL. Each request has a timeout of 3 seconds. The list does not change what hivemind-core uses. To use a server, configure the matching plugin with its URL.

## Monitor

The Monitor page shows live metrics, recent events, rejected connections with their reason, the hivemind-core log and the audit log. See [Operations](operations.md).

![The monitor page with live metrics and recent events](img/monitor.png)

---
[← Prev](cli.md) · [Home](index.md) · [Next →](configuration.md)
