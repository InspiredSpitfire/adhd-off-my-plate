#!/usr/bin/env python3
"""Check and package this plugin for Codex, ChatGPT, and Dots.

A Dot has no installer of its own: it uses the plugins installed on the ChatGPT
account, and those arrive as a ZIP (plugin directory submission or a workspace
upload) or through Codex on a connected computer. So "works in a Dot" means a
package that passes OpenAI's published plugin and skill rules.

    python3 scripts/build_openai_plugin.py check   # rules only, writes nothing
    python3 scripts/build_openai_plugin.py build   # check, then write dist/<name>-<version>-openai.zip

This is a preflight, not OpenAI's validator. It covers the rules listed in this
file, taken from developers.openai.com/plugins (manifest fields and submission
errors, read 2026-12-08) and openai/skills quick_validate.py, and where two
sources gave different limits it uses the tighter one. The upload still runs
OpenAI's own validation and skill scans, and it has rules this file does not
(the category list, SVG contents, supported-text checks). The ZIP leaves out everything a submission rejects or cannot use:
lifecycle hooks, Claude Code commands and agents, the eval and sandbox folders.
Exit 0 on success, 1 on any failed rule.
"""
import json
import re
import sys
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MANIFEST = ROOT / ".codex-plugin" / "plugin.json"
MARKETPLACE = ROOT / ".agents" / "plugins" / "marketplace.json"

# What ships. Files are named one by one outside skills/ and templates/ so a new
# folder never rides along by accident.
SHIP_TREES = ("skills", "templates")
SHIP_FILES = (
    ".codex-plugin/plugin.json",
    "RULES.md", "README.md", "INSTALL.md", "LICENSE", "THIRD-PARTY.md",
    "scripts/_ws.py", "scripts/due.py", "scripts/surfaced.py",
    "scripts/init_workspace.py", "scripts/plate_lint.py",
    "examples/sample-brain-dump.md", "examples/sample-plate.md", "examples/sample-plate-bad.md",
    "assets/icon.svg", "assets/icon.png",
)
# A submitted ZIP may not carry these (hooks, app references).
FORBIDDEN_NAMES = ("hooks.json", ".app.json")
SKILL_KEYS = {"name", "description", "license", "allowed-tools", "metadata"}
NAME_RE = re.compile(r"[a-z0-9]+(-[a-z0-9]+)*\Z")
_ID = r"(?:0|[1-9][0-9]*|[0-9]*[A-Za-z-][0-9A-Za-z-]*)"
SEMVER_RE = re.compile(rf"(?:0|[1-9][0-9]*)\.(?:0|[1-9][0-9]*)\.(?:0|[1-9][0-9]*)(?:-{_ID}(?:\.{_ID})*)?")
ICON_TYPES = (".png", ".jpg", ".jpeg", ".webp", ".svg")
MAX_ICON = 5 * 1024 * 1024

errors = []


def need(ok, message):
    if not ok:
        errors.append(message)
    return ok


def load(path):
    try:
        return json.loads(path.read_text())
    except (OSError, json.JSONDecodeError) as exc:
        errors.append(f"{path.relative_to(ROOT)}: cannot read ({exc})")
        return {}


def text(value, limit):
    return isinstance(value, str) and 0 < len(value) <= limit


def one_line(value):
    return isinstance(value, str) and "\n" not in value and "\r" not in value


def png_size(path):
    head = path.read_bytes()[:24]
    if head[:8] != b"\x89PNG\r\n\x1a\n":
        return None
    return int.from_bytes(head[16:20], "big"), int.from_bytes(head[20:24], "big")


def check_icon(field, value):
    if not need(isinstance(value, str) and value.startswith("./"), f"interface.{field}: required, a path starting with ./"):
        return
    path = ROOT / value[2:]
    if not need(path.is_file(), f"interface.{field}: {value} does not exist"):
        return
    need(path.suffix.lower() in ICON_TYPES, f"interface.{field}: must be PNG, JPEG, WebP, or SVG")
    need(path.stat().st_size <= MAX_ICON, f"interface.{field}: over 5 MiB")
    need(value[2:] in SHIP_FILES, f"interface.{field}: {value} is not in SHIP_FILES, so the ZIP would miss it")
    if path.suffix.lower() == ".png":
        size = png_size(path)
        need(size is not None and size[0] == size[1] and 48 <= size[0] <= 4096,
             f"interface.{field}: PNG must be square, 48 to 4096 px (got {size})")


def check_manifest():
    m = load(MANIFEST)
    need(isinstance(m.get("name"), str) and len(m["name"]) <= 64 and NAME_RE.match(m["name"]),
         "name: required, at most 64 characters, lowercase letters, numbers, single hyphens")
    version = m.get("version")
    need(isinstance(version, str) and len(version) <= 64 and SEMVER_RE.fullmatch(version),
         "version: required, MAJOR.MINOR.PATCH, at most 64 characters")
    need(text(m.get("description"), 1024) and one_line(m.get("description")),
         "description: required, one line, at most 1024 characters")
    need(isinstance(m.get("author"), dict) and text(m["author"].get("name"), 120), "author.name: required, at most 120 characters")
    need(m.get("skills") == "./skills/", 'skills: expected "./skills/"')
    need("mcpServers" not in m, "mcpServers: omit it, this plugin is skills only")
    need("$schema" not in m, "$schema: omit it in the Codex format")
    i = m.get("interface") if isinstance(m.get("interface"), dict) else {}
    need(bool(i), "interface: required")
    for field, limit in (("displayName", 30), ("shortDescription", 30), ("longDescription", 4000), ("developerName", 80)):
        got = i.get(field)
        if field != "longDescription":
            need(not isinstance(got, str) or one_line(got), f"interface.{field}: must be one line")
        need(text(got, limit), f"interface.{field}: required, at most {limit} characters (got {len(got) if isinstance(got, str) else 'nothing'})")
    need(text(i.get("category"), 80), "interface.category: required")
    caps = i.get("capabilities")
    need(isinstance(caps, list) and len(caps) <= 20 and all(text(c, 120) for c in caps),
         "interface.capabilities: required, a list of up to 20 strings of at most 120 characters (use [] for none)")
    prompts = i.get("defaultPrompt", [])
    need(isinstance(prompts, list) and len(prompts) <= 3 and all(text(p, 128) for p in prompts),
         "interface.defaultPrompt: up to 3 prompts, at most 128 characters each")
    check_icon("composerIcon", i.get("composerIcon"))
    check_icon("logo", i.get("logo"))
    return m


def check_marketplace(name):
    mk = load(MARKETPLACE)
    entries = [e for e in mk.get("plugins", []) if isinstance(e, dict) and e.get("name") == name]
    if not need(len(entries) == 1, f"marketplace.json: exactly one entry named {name}"):
        return
    e = entries[0]
    policy = e.get("policy") if isinstance(e.get("policy"), dict) else {}
    need(policy.get("installation") in ("AVAILABLE", "INSTALLED_BY_DEFAULT", "NOT_AVAILABLE"),
         "marketplace.json: policy.installation must be AVAILABLE, INSTALLED_BY_DEFAULT, or NOT_AVAILABLE")
    need(policy.get("authentication") in ("ON_INSTALL", "ON_USE"), "marketplace.json: policy.authentication must be ON_INSTALL or ON_USE")
    need(text(e.get("category"), 80), "marketplace.json: category is required")
    src = e.get("source")
    need(isinstance(src, str) or (isinstance(src, dict) and src.get("source") in ("local", "url", "git-subdir", "npm")),
         "marketplace.json: source must be local, url, git-subdir, or npm")


def frontmatter(path):
    """Return (fields, body), or None when the --- fences are not both exact lines."""
    lines = path.read_text().replace("\r\n", "\n").split("\n")  # not splitlines(): it also breaks on U+2028 and friends
    if not lines or lines[0] != "---" or "---" not in lines[1:]:
        return None
    close = lines.index("---", 1)
    out = {}
    for line in lines[1:close]:
        match = re.match(r"^([A-Za-z][A-Za-z-]*):\s*(.*)$", line)
        if match:
            out[match.group(1)] = match.group(2).strip()
    return out, "\n".join(lines[close + 1:])


def check_skills(plugin_name):
    found = sorted((ROOT / "skills").glob("*/SKILL.md"))
    need(bool(found), "skills/: no SKILL.md found")
    for path in found:
        label = f"skills/{path.parent.name}"
        parsed = frontmatter(path)
        if not need(parsed is not None, f"{label}: SKILL.md needs frontmatter between two lines that are exactly ---"):
            continue
        fm, body = parsed
        need(set(fm) <= SKILL_KEYS, f"{label}: frontmatter keys not allowed: {sorted(set(fm) - SKILL_KEYS)}")
        name, desc = fm.get("name", ""), fm.get("description", "")
        need(name == path.parent.name and len(name) <= 64 and NAME_RE.match(name),
             f"{label}: name must equal the folder name, lowercase with single hyphens, at most 64 characters")
        need(0 < len(desc) <= 1024, f"{label}: description must be 1 to 1024 characters (got {len(desc)})")
        need(len(f"{plugin_name}:{name}") <= 64, f"{label}: plugin:skill name is over 64 characters")
        need(bool(body.strip()), f"{label}: SKILL.md has no body")
        need("<" not in desc and ">" not in desc, f"{label}: description may not contain < or >")
    return len(found)


def ship_list():
    files = []
    for relative in SHIP_FILES:
        path = ROOT / relative
        if need(path.is_file(), f"{relative}: listed in SHIP_FILES and missing"):
            files.append(path)
    for tree in SHIP_TREES:
        for path in sorted((ROOT / tree).rglob("*")):
            if path.is_file() and path.name != ".DS_Store" and "__pycache__" not in path.parts:
                files.append(path)
    for path in files:
        need(path.name not in FORBIDDEN_NAMES and "hooks" not in path.relative_to(ROOT).parts,
             f"{path.relative_to(ROOT)}: hooks and app references cannot be submitted")
    return files


def main(argv):
    mode = argv[1] if len(argv) > 1 else "check"
    if mode not in ("check", "build"):
        print(__doc__)
        return 2
    manifest = check_manifest()
    check_marketplace(manifest.get("name"))
    count = check_skills(manifest.get("name") or "")
    files = ship_list()
    if errors:
        for line in errors:
            print(f"FAIL  {line}")
        print(f"\n{len(errors)} rule(s) failed. Nothing written.")
        return 1
    print(f"PASS  manifest, marketplace entry, {count} skills, {len(files)} files to ship")
    if mode == "build":
        out = ROOT / "dist" / f"{manifest['name']}-{manifest['version']}-openai.zip"
        out.parent.mkdir(exist_ok=True)
        with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as archive:
            for path in files:
                archive.write(path, path.relative_to(ROOT).as_posix())
        print(f"WROTE {out.relative_to(ROOT)} ({out.stat().st_size // 1024} KB), manifest at the ZIP root")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
