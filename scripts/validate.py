#!/usr/bin/env python3
"""Checks that the manifests in this repository agree with each other.

Run it before pushing: python3 scripts/validate.py
"""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
errors = []


def load(path):
    try:
        return json.loads((ROOT / path).read_text(encoding="utf-8"))
    except Exception as exc:  # noqa: BLE001
        errors.append(f"{path}: not valid JSON ({exc})")
        return {}


def urls_in(node):
    if isinstance(node, dict):
        servers = node.get("mcpServers")
        if isinstance(servers, dict):
            for server in servers.values():
                yield server.get("url") or server.get("httpUrl")
        for value in node.values():
            yield from urls_in(value)


server = load("server.json")
url = (server.get("remotes") or [{}])[0].get("url")
version = server.get("version")
if not (url or "").startswith("https://"):
    errors.append("server.json: the remote must be an absolute https:// URL")

for path in ("mcp.json", ".mcp.json", "gemini-extension.json"):
    found = [u for u in urls_in(load(path)) if u]
    if found != [url]:
        errors.append(f"{path}: server URL {found} differs from server.json ({url})")

versioned = ("plugin.json", ".claude-plugin/plugin.json", ".cursor-plugin/plugin.json",
             ".codex-plugin/plugin.json", "gemini-extension.json")
for path in versioned:
    manifest = load(path)
    if manifest.get("version") != version:
        errors.append(f"{path}: version {manifest.get('version')} differs from server.json ({version})")
    if path != "gemini-extension.json" and manifest.get("name") != "ardumaker":
        errors.append(f"{path}: name must be 'ardumaker'")

marketplace = load(".claude-plugin/marketplace.json")
for plugin in marketplace.get("plugins", []):
    if plugin.get("version") != version:
        errors.append(f".claude-plugin/marketplace.json: {plugin.get('name')} version differs")
load(".agents/plugins/marketplace.json")

skills = sorted((ROOT / "skills").glob("*/SKILL.md"))
if not skills:
    errors.append("skills/: no skill found")
for skill in skills:
    text = skill.read_text(encoding="utf-8")
    match = re.match(r"---\n(.*?)\n---\n", text, flags=re.S)
    if not match:
        errors.append(f"{skill.relative_to(ROOT)}: missing frontmatter")
        continue
    fields = dict(line.split(":", 1) for line in match.group(1).splitlines() if ":" in line)
    name = fields.get("name", "").strip()
    if name != skill.parent.name:
        errors.append(f"{skill.relative_to(ROOT)}: name '{name}' differs from its folder")
    if not fields.get("description", "").strip():
        errors.append(f"{skill.relative_to(ROOT)}: empty description")

# Every tool a skill names in backticks must exist in the generated reference.
reference = (ROOT / "docs" / "tools.md").read_text(encoding="utf-8")
known = set(re.findall(r"^\| `([a-z0-9_]+)` \|", reference, flags=re.M))
verbs = ("list|get|create|update|delete|install|uninstall|control|run|read|write|publish|setup|"
         "configure|verify|search|comment|add|restore|move|report|send|mark|query|insert|describe|save")
for skill in skills + [ROOT / "GEMINI.md"]:
    cited = set(re.findall(rf"`((?:{verbs})_[a-z0-9_]+)[`(]", skill.read_text(encoding="utf-8")))
    for tool in sorted(cited - known):
        errors.append(f"{skill.relative_to(ROOT)}: names `{tool}`, which is not in docs/tools.md")

readme_words = len((ROOT / "README.md").read_text(encoding="utf-8").split())
if readme_words < 40:
    errors.append("README.md: too short for the plugin directories (40 words minimum)")
if not (ROOT / "LICENSE").exists():
    errors.append("LICENSE: missing")

if errors:
    print("\n".join(errors))
    sys.exit(1)
print(f"OK: {len(skills)} skills, {len(known)} tools, version {version}, server {url}")
