#!/usr/bin/env python3
"""Compare the tables in the docs pages with the source files. Standard library only."""
import ast
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PKG = ROOT / "hivemind_admin_panel"
FAILED = []


def read(path):
    return (ROOT / path).read_text(encoding="utf-8")


def table(page, header):
    """Rows of the table of `page` whose first header cell is `header`."""
    lines = read(page).splitlines()
    start = next(i for i, line in enumerate(lines) if line.startswith(f"| {header} |"))
    rows = []
    for line in lines[start + 2:]:
        if not line.startswith("|"):
            break
        rows.append([cell.strip() for cell in line.strip("|").split("|")])
    return rows


def names(cell):
    return re.findall(r"`([^`]+)`", cell)


def check(what, documented, source):
    print(f"{what}: {len(documented)} documented, {len(source)} in source")
    if documented != source:
        FAILED.append(what)
        for item in sorted(set(map(repr, documented)) ^ set(map(repr, source))):
            print(f"  differs: {item}")


api = ast.parse(read("hivemind_admin_panel/api.py"))
functions = [n for n in api.body if isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef))]
classes = {n.name: n for n in api.body if isinstance(n, ast.ClassDef)}
assigns = {t.id: n.value for n in api.body if isinstance(n, ast.Assign)
           for t in n.targets if isinstance(t, ast.Name)}


def routes():
    levels = {"verify_credentials": "account", "require_admin": "admin"}
    found = set()
    for fn in functions:
        for dec in fn.decorator_list:
            if not (isinstance(dec, ast.Call) and isinstance(dec.func, ast.Attribute)
                    and dec.func.attr in ("get", "post", "put", "delete", "patch")):
                continue
            guards = [d.args[0].id for kw in dec.keywords if kw.arg == "dependencies"
                      for d in kw.value.elts]
            found.add((dec.func.attr.upper(), dec.args[0].value,
                       levels[guards[0]] if guards else "none"))
    return found


documented = {(r[0], names(r[1])[0], r[2]) for r in table("docs/api-reference.md", "Method")}
check("routes", documented, routes())

models = {}
for row in table("docs/api-reference.md", "Model"):
    models[names(row[0])[0]] = names(row[1])
source = {name: [s.target.id for s in classes[name].body if isinstance(s, ast.AnnAssign)]
          for name in models if name in classes}
check("request models", sorted(models.items()), sorted(source.items()))
bodies = {names(r[3])[0] for r in table("docs/api-reference.md", "Method")
          if names(r[3]) and names(r[3])[0][0].isupper()}
check("body models without a field row", sorted(bodies - set(models)), [])

flags = {}
for node in ast.walk(ast.parse(read("hivemind_admin_panel/__main__.py"))):
    if isinstance(node, ast.Call) and getattr(node.func, "attr", "") == "add_argument":
        kw = {k.arg: k.value for k in node.keywords}
        action = kw["action"].value if "action" in kw else ""
        if action == "store_true":
            default = "off"
        elif action == "version":
            default = ""
        else:
            default = str(kw["default"].value)
        flags[node.args[0].value] = default
documented = {names(r[0])[0]: r[1].strip("`") for r in table("docs/cli.md", "Flag")}
check("command flags", sorted(documented.items()), sorted(flags.items()))

templates = json.loads((PKG / "acl_config.json").read_text(encoding="utf-8"))["templates"]
documented = {r[0]: names(r[1]) for r in table("docs/web-ui.md", "Template")}
check("ACL templates", sorted(documented.items()),
      sorted((t["name"], t["allowed_types"]) for t in templates))

html = (PKG / "static" / "index.html").read_text(encoding="utf-8")
nav = html[html.index('<aside class="sidebar"'):html.index("</aside>")]
menu = re.findall(r'class="nav-item[^>]*>.*?data-i18n="[A-Za-z]+">([^<]+)<', nav, re.S)
check("menu entries", [r[0] for r in table("docs/web-ui.md", "Menu entry")],
      [m.strip() for m in menu])

bridges = ast.literal_eval(assigns["_BRIDGES"])
documented = [(r[0], names(r[1])[0], re.search(r"\((http[^)]+)\)", r[2]).group(1))
              for r in table("docs/web-ui.md", "Bridge")]
check("chat bridges", documented, [(b["label"], b["id"], b["repo"]) for b in bridges])

catalog = json.loads((PKG / "plugins_config.json").read_text(encoding="utf-8"))
kinds = {"agent": "agent_protocols", "network": "network_protocols",
         "database": "databases", "binary": "binary_protocols"}
documented = {(r[0], names(r[1])[0]) for r in table("docs/configuration.md", "Kind")}
check("plugin modules", documented,
      {(kind, p["entry_point"]) for kind, key in kinds.items() for p in catalog[key]})

preset_types = ast.literal_eval(assigns["_PRESET_TYPES"])
line = next(x for x in read("docs/web-ui.md").splitlines() if x.startswith("A preset is"))
check("preset types", set(names(line.split("types are")[1].split(". The panel")[0])),
      preset_types)


def constant(path, name):
    for node in ast.walk(ast.parse(read(path))):
        if isinstance(node, ast.Assign) and getattr(node.targets[0], "id", "") == name:
            return eval(compile(ast.Expression(node.value), name, "eval"), {})
    raise KeyError(name)


documented = {r[0]: r[1] for r in table("docs/security.md", "Limit")}
minutes = int(constant("hivemind_admin_panel/api.py", "_LOGIN_WINDOW") // 60)
check("limits", sorted(documented.values()), sorted([
    f"{constant('hivemind_admin_panel/api.py', 'MIN_PASSWORD_LENGTH')} characters",
    f"{constant('hivemind_admin_panel/_auth.py', 'TOKEN_TTL') // 3600} hours",
    f"{constant('hivemind_admin_panel/api.py', '_LOGIN_MAX_FAILURES')} in {minutes} minutes",
    f"{constant('hivemind_admin_panel/api.py', '_SSE_TICKET_TTL')} seconds, one use",
]))

security = next(f for f in functions if f.name == "_security_checks")
found = set()
for node in ast.walk(security):
    if isinstance(node, ast.Dict):
        entry = {k.value: v for k, v in zip(node.keys, node.values) if isinstance(k, ast.Constant)}
        if "id" in entry and "severity" in entry:
            found.add((entry["id"].value, entry["severity"].value))
check("self-check", {(names(r[0])[0], r[1]) for r in table("docs/security.md", "Check")}, found)

gate = assigns["_SETUP_GATE_ALLOWED"].args[0]
text = read("docs/security.md")
line = next(x for x in text.splitlines() if "answers `403` to every request except" in x)
documented = {p[len("/api"):] for p in names(line.split("except")[1].split(". It also")[0])}
check("setup gate paths", documented, set(ast.literal_eval(gate)))

if FAILED:
    print("FAILED: " + ", ".join(FAILED))
    sys.exit(1)
print("all tables match the source")
