# AGENTS.md

`hivemind-admin-panel` is a web admin panel and REST API for hivemind-core. One command starts hivemind-core in the same process and serves the panel. The docs are in [docs/](docs/index.md).

## Map

| Path | Content |
| :--- | :--- |
| `hivemind_admin_panel/__main__.py` | The command, run modes, bind safety and the hivemind-core hooks |
| `hivemind_admin_panel/api.py` | All REST routes, under `/api` |
| `hivemind_admin_panel/_auth.py` | Accounts, password hashes, tokens, audit log |
| `hivemind_admin_panel/_chat.py`, `_persona_chat.py`, `_metrics.py` | Chat sessions and live data in memory |
| `hivemind_admin_panel/static/` | Web interface with no build step |
| `hivemind_admin_panel/*.json` | ACL templates, persona example, plugin list |
| `tests/`, `frontend/` | Python tests, JavaScript tests |
| `docs/`, `docs/check_examples.py` | Docs and the script that compares their tables with the code |

## Test and lint

| Command | CI workflow |
| :--- | :--- |
| `uv pip install --python .venv/bin/python --prerelease=allow -e ".[test]"` then `.venv/bin/python -m pytest tests` | `build-tests.yml`, `coverage.yml` |
| `npm ci` then `npm test` | `frontend-tests.yml` |
| `ruff check` | `lint.yml` |
| `python3 docs/check_examples.py` | none, run it after a change to routes, flags, templates or the menu |

## Rules that tests enforce

- Each `POST`, `PUT`, `PATCH` and `DELETE` route has `Depends(require_admin)`, or is in `OPERATOR_ALLOWED` in `tests/test_admin_role_coverage.py` with a reason.
- An `operator` does not receive secrets in configuration, profile, persona, preset or client responses (`tests/test_admin_role_coverage.py`).
- Each field of a request model is used by its handler (`tests/test_request_model_fields.py`).
- A floor on a `hivemind-` dependency is a prerelease, and each dependency has a version constraint (`tests/test_requirements.py`).
- `app.js` escapes values that it puts in HTML and inline handlers (`tests/test_frontend_escaping.py`).
- Text keeps a contrast of 4.5:1 on the page surfaces of each theme. Button text keeps 4.5:1, or the lower ratio that the test records for that button (`tests/test_theme_contrast.py`).

## Other rules

- `license_check.yml` checks the licenses of the dependencies. The package is Apache-2.0.
- Do not edit `version.py`. The release workflows change it.
- The `--host` default stays `127.0.0.1`.
- A route that changes `server.json` calls `_snapshot_config` in `api.py` first. Password change, profile activation, database migration and the two `/setup/ack` routes do not. The write of a missing `admin_token_secret` does not either.
