"""Check the skill: the frontmatter rules of the Agent Skills standard, and the word budget."""

import re
import sys
from pathlib import Path

LIMIT = 1000
FIELDS = {"name", "description", "license", "compatibility", "metadata", "allowed-tools"}
SKILL = Path(__file__).resolve().parent.parent / "skills" / "b1tplan" / "SKILL.md"


def problems(path: Path) -> list[str]:
    """Return every rule the skill file breaks, one line each."""
    text = path.read_text()
    match = re.match(r"---\n(.*?)\n---\n(.*)", text, re.S)
    if match is None:
        return ["no frontmatter"]
    head, body = match.groups()
    found = []
    top = dict(line.split(":", 1) for line in head.splitlines() if line[:1].isalpha())
    for key in sorted(set(top) - FIELDS):
        found.append(f"{key}: not a field of the standard")
    name = top.get("name", "").strip()
    if not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", name) or len(name) > 64:
        found.append(f"name: {name!r} breaks the naming rule")
    if name != path.parent.name:
        found.append(f"name: {name!r} is not the folder's name {path.parent.name!r}")
    if not 1 <= len(top.get("description", "").strip()) <= 1024:
        found.append("description: missing, or over 1024 characters")
    words = len(body.split())
    if words > LIMIT:
        found.append(f"body: {words} words, over {LIMIT}")
    print(f"{path.parent.name}: {words} words of {LIMIT}, {len(body.splitlines())} lines")
    return found


if __name__ == "__main__":
    broken = problems(SKILL)
    for line in broken:
        print(f"  {line}")
    sys.exit(1 if broken else 0)
