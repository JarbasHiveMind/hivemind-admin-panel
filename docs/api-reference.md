# REST API
<!-- agent-hint
covers: every route of the admin API with its access level, query parameters and request body
source: hivemind_admin_panel/api.py, hivemind_admin_panel/__main__.py
generated: no
verify: python3 docs/check_examples.py
see: security.md
-->

The panel serves a REST API under `/api`. This page lists every route. A running panel also serves the OpenAPI description at `/api/openapi.json` and an interactive view at `/api/docs`.

## Access

| Level | Meaning |
| :--- | :--- |
| none | No login |
| account | Any account, `operator` or `admin` |
| admin | An `admin` account |

Send `Authorization: Bearer <token>` with a token from `POST /api/auth/login`, or HTTP Basic. The stream at `/api/events` also accepts a `ticket` query parameter. Send request bodies as `application/json`.

A request without valid credentials gets `401`. An `operator` on an admin route gets `403`. See [Security](security.md) for the other refusals. While `server.json` cannot be parsed, most routes answer `503`.

## Routes

The paths are relative to `/api`.

| Method | Path | Access | Body or query |
| :--- | :--- | :--- | :--- |
| GET | `/health` | none | |
| GET | `/startup-error` | account | |
| POST | `/auth/login` | none | `LoginRequest` |
| POST | `/auth/logout` | account | |
| GET | `/auth/me` | account | |
| POST | `/auth/password` | account | `PasswordChange` |
| GET | `/audit` | account | `limit` |
| GET | `/config` | account | |
| POST | `/config` | admin | `ConfigUpdate` |
| GET | `/config/defaults` | account | |
| POST | `/config/validate` | account | `ConfigUpdate` |
| POST | `/config/diff` | account | `ConfigUpdate` |
| POST | `/config/restart` | admin | |
| GET | `/config/backups` | account | |
| POST | `/config/backups` | admin | |
| POST | `/config/backups/restore` | admin | `ConfigRestoreRequest` |
| GET | `/config/backups/diff` | account | `file` |
| GET | `/backup` | admin | |
| POST | `/restore` | admin | `RestoreRequest` |
| GET | `/policy` | account | |
| PUT | `/policy` | admin | `PolicyUpdate` |
| GET | `/certs` | account | |
| POST | `/certs/generate` | admin | |
| GET | `/setup/status` | account | |
| POST | `/setup/ack` | admin | `SetupAck` |
| DELETE | `/setup/ack/{check_id}` | admin | |
| GET | `/clients` | account | |
| POST | `/clients` | admin | `ClientCreate` |
| GET | `/clients/active` | account | |
| POST | `/clients/bulk` | admin | `BulkClientRequest` |
| GET | `/clients/{client_id}` | account | |
| PUT | `/clients/{client_id}` | admin | `ClientUpdate` |
| DELETE | `/clients/{client_id}` | admin | |
| GET | `/clients/{client_id}/credentials` | admin | |
| POST | `/clients/{client_id}/rename` | admin | `name` |
| PUT | `/clients/{client_id}/tags` | admin | `TagsRequest` |
| GET | `/clients/{client_id}/pairing` | admin | `host` |
| GET | `/clients/{client_id}/pairing/qr.svg` | admin | `host` |
| GET | `/clients/{client_id}/acl` | account | |
| PUT | `/clients/{client_id}/acl` | admin | `ACLUpdateRequest` |
| POST | `/clients/{client_id}/acl/apply-template` | admin | `template_name` |
| POST | `/clients/{client_id}/allow-msg` | admin | `MsgTypeRequest` |
| POST | `/clients/{client_id}/deny-msg` | admin | `MsgTypeRequest` |
| POST | `/clients/{client_id}/blacklist-msg` | admin | `MsgTypeRequest` |
| POST | `/clients/{client_id}/allow-skill` | admin | `SkillRequest` |
| POST | `/clients/{client_id}/blacklist-skill` | admin | `SkillRequest` |
| POST | `/clients/{client_id}/allow-intent` | admin | `IntentRequest` |
| POST | `/clients/{client_id}/blacklist-intent` | admin | `IntentRequest` |
| POST | `/clients/{client_id}/allow-escalate` | admin | |
| POST | `/clients/{client_id}/blacklist-escalate` | admin | |
| POST | `/clients/{client_id}/allow-propagate` | admin | |
| POST | `/clients/{client_id}/blacklist-propagate` | admin | |
| POST | `/clients/{client_id}/make-admin` | admin | |
| POST | `/clients/{client_id}/revoke-admin` | admin | |
| GET | `/acl/config` | account | |
| GET | `/acl/templates` | account | |
| GET | `/acl/messages` | account | |
| GET | `/acl/skills` | account | |
| GET | `/acl/intents` | account | |
| GET | `/connections` | account | |
| GET | `/stats` | account | |
| GET | `/topology` | account | |
| GET | `/metrics` | account | |
| GET | `/logs` | account | `lines`, `level` |
| GET | `/events` | account | `interval`, `limit`, `ticket` |
| GET | `/events/recent` | account | `limit`, `since` |
| POST | `/events/ticket` | account | |
| GET | `/messages/recent` | account | `limit`, `msg_type`, `peer` |
| GET | `/plugins` | account | |
| POST | `/plugins/install` | admin | `PluginInstallRequest` |
| POST | `/plugins/uninstall` | admin | `PluginInstallRequest` |
| POST | `/plugins/upgrade` | admin | `PluginInstallRequest` |
| POST | `/plugins/enable` | admin | `ConfigUpdateRequest` |
| GET | `/plugins/installed/ovos/{plugin_type}` | account | |
| GET | `/plugins/installed/hivemind/{plugin_type}` | account | |
| GET | `/plugins/agents` | account | |
| GET | `/plugins/memory` | account | |
| GET | `/plugins/solvers` | account | |
| GET | `/ovos/test-bus` | account | `host`, `port` |
| GET | `/database/profiles` | account | |
| POST | `/database/profiles` | admin | `DatabaseProfileCreate` |
| GET | `/database/profiles/{name}` | account | |
| PUT | `/database/profiles/{name}` | admin | `DatabaseProfileUpdate` |
| DELETE | `/database/profiles/{name}` | admin | |
| POST | `/database/profiles/{name}/test` | admin | |
| POST | `/database/profiles/{name}/activate` | admin | `ActivateProfileRequest` |
| GET | `/database/backends` | account | |
| POST | `/database/test` | account | `module`, `config` |
| POST | `/database/migrate` | admin | `DatabaseMigrationRequest` |
| POST | `/database/copy-client` | admin | `CopyClientRequest` |
| GET | `/database/{module}/clients` | account | |
| POST | `/database/{module}/clear` | admin | |
| GET | `/persona/config` | account | |
| PUT | `/persona/config` | admin | JSON object |
| GET | `/personas` | account | |
| POST | `/personas` | admin | `PersonaCreate` |
| GET | `/personas/active` | account | |
| GET | `/personas/{name}` | account | |
| PUT | `/personas/{name}` | admin | JSON object |
| DELETE | `/personas/{name}` | admin | |
| GET | `/personas/{name}/export` | account | |
| POST | `/personas/{name}/test` | account | |
| POST | `/personas/{name}/activate` | admin | `force` |
| POST | `/personas/{name}/chat` | account | `PersonaChatRequest` |
| POST | `/personas/{name}/chat/sessions` | admin | |
| POST | `/personas/chat/sessions/{sid}/say` | admin | `PersonaChatSay` |
| GET | `/personas/chat/sessions/{sid}/messages` | account | `since` |
| DELETE | `/personas/chat/sessions/{sid}` | admin | |
| GET | `/presets` | account | |
| GET | `/presets/{ptype}` | account | |
| POST | `/presets/{ptype}` | admin | `PresetCreate` |
| GET | `/presets/{ptype}/{name}` | account | |
| PUT | `/presets/{ptype}/{name}` | admin | `PresetUpdate` |
| DELETE | `/presets/{ptype}/{name}` | admin | |
| POST | `/presets/{ptype}/{name}/test` | account | |
| POST | `/presets/{ptype}/{name}/apply` | admin | |
| GET | `/servers` | account | |
| POST | `/servers` | admin | `ServerCreate` |
| DELETE | `/servers/{server_id}` | admin | |
| GET | `/servers/{server_id}/health` | account | |
| GET | `/bridges/catalog` | account | |
| POST | `/bridges/provision` | admin | `BridgeProvision` |
| GET | `/chat/sessions` | account | |
| POST | `/chat/sessions` | admin | `ChatStart` |
| POST | `/chat/sessions/{sid}/say` | admin | `ChatSay` |
| GET | `/chat/sessions/{sid}/messages` | account | `since` |
| DELETE | `/chat/sessions/{sid}` | admin | |

## Request bodies

| Model | Fields |
| :--- | :--- |
| `LoginRequest` | `username`, `password` |
| `PasswordChange` | `old_password`, `new_password` |
| `ConfigUpdate` | `config` |
| `ConfigRestoreRequest` | `file` |
| `RestoreRequest` | `config`, `clients`, `servers`, `restore_config` |
| `PolicyUpdate` | `chain` |
| `SetupAck` | `id` |
| `ClientCreate` | `name`, `api_key`, `password`, `is_admin` |
| `ClientUpdate` | `name`, `api_key`, `password`, `is_admin`, `can_escalate`, `can_propagate`, `can_broadcast`, `allowed_types`, `skill_blacklist`, `intent_blacklist` |
| `ACLUpdateRequest` | `client_id`, `is_admin`, `can_escalate`, `can_propagate`, `can_broadcast`, `allowed_types`, `skill_blacklist`, `intent_blacklist` |
| `MsgTypeRequest` | `msg_type` |
| `SkillRequest` | `skill_id` |
| `IntentRequest` | `intent_id` |
| `BulkClientRequest` | `action`, `client_ids`, `template_name` |
| `TagsRequest` | `tags` |
| `PluginInstallRequest` | `package` |
| `ConfigUpdateRequest` | `plugin_type`, `module`, `enabled`, `config` |
| `DatabaseProfileCreate` | `name`, `module`, `config` |
| `DatabaseProfileUpdate` | `module`, `config` |
| `ActivateProfileRequest` | `migrate_data` |
| `DatabaseMigrationRequest` | `target_module`, `preserve_data` |
| `CopyClientRequest` | `source_module`, `target_module`, `api_key` |
| `PersonaCreate` | `name`, `description`, `handlers`, `solvers`, `memory_module` |
| `PresetCreate` | `name`, `module`, `config`, `source`, `server_id` |
| `PresetUpdate` | `module`, `config`, `source`, `server_id` |
| `PersonaChatRequest` | `message`, `lang` |
| `PersonaChatSay` | `message`, `lang` |
| `ServerCreate` | `name`, `type`, `url` |
| `BridgeProvision` | `type`, `name`, `host` |
| `ChatStart` | `client_id` |
| `ChatSay` | `utterance`, `lang` |

`PersonaCreate` also keeps any other field, such as the configuration block of a handler. The `action` of `BulkClientRequest` is one of `delete`, `make_admin`, `revoke_admin` and `apply_template`. A `DELETE` on a client removes its credential. `GET /api/clients/{client_id}/credentials` returns the password, and `GET /api/clients` returns access keys to admins only.

---
[← Prev](deployment.md) · [Home](index.md) · [Next →](troubleshooting.md)
