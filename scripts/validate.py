#!/usr/bin/env python3
"""Check that every template is complete, portable and free of company data."""
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
errors = []


def bad(path, msg):
    errors.append(f"{path.relative_to(ROOT)}: {msg}")


def frontmatter(path):
    """Top-level keys. Handles the block text (`description: |`) some skills use."""
    m = re.match(r"---\n(.*?)\n---\n", path.read_text(encoding="utf-8"), re.S)
    out, key = {}, None
    for line in m[1].split("\n") if m else []:
        top = re.match(r"([A-Za-z_-]+):[ \t]*(.*)$", line)
        if top:
            key = top[1]
            out[key] = "" if top[2] in ("|", ">", "|-", ">-") else top[2].strip().strip("\"'")
        elif key:
            out[key] = f"{out[key]} {line.strip()}".strip()
    return out


# Keys Claude accepts when a skill is uploaded.
KEYS = {"name", "description", "license", "allowed-tools", "metadata", "compatibility"}

agents = sorted(p for p in (ROOT / "agents").iterdir() if p.is_dir())
for agent in agents:
    for name in ("SOUL.md", "ROUTINES.md", "TOOLS.md", "skills/onboarding/SKILL.md"):
        if not (agent / name).is_file():
            bad(agent, f"missing {name}")
    for extra in agent.iterdir():
        if extra.name not in ("SOUL.md", "ROUTINES.md", "TOOLS.md", "skills"):
            bad(extra, "not part of a template")
    skills = {p.name for p in (agent / "skills").iterdir()}
    for name in sorted(skills):
        path = agent / "skills" / name / "SKILL.md"
        if not path.is_file():
            bad(path.parent, "missing SKILL.md")
            continue
        fm = frontmatter(path)
        if not fm or fm.get("name") != name:
            bad(path, "frontmatter name must match the folder")
        elif not 20 <= len(fm.get("description", "")) <= 1024:
            bad(path, "description must be 20 to 1024 characters")
        elif set(fm) - KEYS or re.search(r"[<>]", fm["description"]):
            bad(path, f"not uploadable: extra keys {sorted(set(fm) - KEYS)} or angle brackets in the description")
        elif re.search(r"^description: [^\"'].*: ", path.read_text(encoding="utf-8"), re.M):
            bad(path, "description contains ': ' and must be quoted")
        for ref in re.findall(r"`((?:references|scripts)/[\w./-]+)", path.read_text(encoding="utf-8")):
            if not any((agent / "skills" / s / ref).is_file() for s in skills):
                bad(path, f"points to a missing file: {ref}")
    table = (agent / "ROUTINES.md").read_text(encoding="utf-8")
    for row in re.findall(r"^\|[^|]+\|[^|]+\|([^|]+)\|$", table, re.M):
        for s in (x.strip() for x in row.split(",")):
            if s != "Skills" and not set(s) <= {"-"} and s not in skills:
                bad(agent / "ROUTINES.md", f"unknown skill: {s}")

SECRET = re.compile(r"sk-[A-Za-z0-9_-]{20,}|gh[pousr]_[A-Za-z0-9]{20,}|xox[abp]-[\w-]{10,}|AKIA[A-Z0-9]{16}"
                    r"|AIza[\w-]{30,}|-----BEGIN [A-Z ]*PRIVATE KEY")
files = subprocess.run(["git", "ls-files", "-co", "--exclude-standard"], cwd=ROOT, capture_output=True,
                       text=True, check=True).stdout.splitlines()
for name in files:
    path = ROOT / name
    if not path.is_file():
        continue
    if re.search(r"(^|/)(brain|workspace)/|\.db$|(^|/)\.env", name):
        bad(path, "company data does not belong here")
    text = path.read_text(encoding="utf-8", errors="replace")
    if SECRET.search(text):
        bad(path, "looks like it contains a secret")
    if path.suffix in (".md", ".sh", ".py") and path != Path(__file__).resolve() and re.search(r"\bhermes\b", text, re.I):
        bad(path, "tied to one platform")
    for link in re.findall(r"\]\((?!https?:|#|mailto:)([^)\s]+)\)", text) if path.suffix == ".md" else []:
        if not (path.parent / link).exists():
            bad(path, f"broken link: {link}")

print("\n".join(errors) or f"OK: {len(agents)} agents, {len(files)} files")
sys.exit(bool(errors))
