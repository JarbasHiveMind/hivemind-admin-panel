# Development
<!-- agent-hint
covers: the source layout, the test commands, the CI workflows and how the panel hooks into hivemind-core
source: pyproject.toml, package.json, .github/workflows/, tests/conftest.py, hivemind_admin_panel/__main__.py
generated: no
verify: python3 docs/check_examples.py
see: api-reference.md, ../AGENTS.md
-->

This page is for people who change the panel.

## Setup

```bash
git clone https://github.com/JarbasHiveMind/hivemind-admin-panel
cd hivemind-admin-panel
uv venv
uv pip install --python .venv/bin/python --prerelease=allow -e ".[test]"
```

## Layout

| Path | Content |
| :--- | :--- |
| `hivemind_admin_panel/__main__.py` | The command, the run modes and the hooks into hivemind-core |
| `hivemind_admin_panel/api.py` | The REST API, under `/api` |
| `hivemind_admin_panel/_auth.py` | Accounts, password hashes, tokens and the audit log |
| `hivemind_admin_panel/_chat.py`, `_persona_chat.py` | Test Chat and persona chat sessions |
| `hivemind_admin_panel/_metrics.py` | Events and messages in memory |
| `hivemind_admin_panel/static/` | The web interface, plain HTML, CSS and JavaScript with no build step |
| `tests/` | Python tests |
| `frontend/` | Tests of the JavaScript |
| `integration/` | A manual check against a running panel |

## How the panel sees hivemind-core

In the in-process run mode, the panel makes a `HiveMindService` and replaces its listener protocol class with a subclass. The subclass records connections, disconnections, rejected keys and messages, then calls hivemind-core. hivemind-core needs no code for the panel.

## Tests

```bash
.venv/bin/python -m pytest tests
npm ci
npm test
```

`tests/conftest.py` points `XDG_CONFIG_HOME`, `XDG_DATA_HOME` and `XDG_CACHE_HOME` at a temporary folder before it imports the package. It writes a `server.json` with a test password and a JSON client database, and calls the API through the FastAPI `TestClient`. The JavaScript tests run with Jest and jsdom.

## CI

| Workflow | What it does |
| :--- | :--- |
| `build-tests.yml` | Runs `tests/` on a matrix of Python versions |
| `coverage.yml` | Runs `tests/` with coverage of `hivemind_admin_panel` |
| `frontend-tests.yml` | Runs `npm ci` and `npm test` when the JavaScript or its tests change |
| `lint.yml` | Runs ruff |
| `license_check.yml`, `pip_audit.yml` | Check the licenses and known faults of the dependencies |
| `release_workflow.yml`, `publish_stable.yml` | Publish an alpha or a stable release to PyPI |
| `publish-docker.yml` | Builds the container image for GHCR on a push to `master`, a release or by hand |

Releases are automatic. Do not edit `hivemind_admin_panel/version.py`.

---
[← Prev](troubleshooting.md) · [Home](index.md)
