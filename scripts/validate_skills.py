"""Validate skills: front matter, name/folder match, UTF-8, docs inventory, cross-references."""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKILLS = ROOT / "skills"
MOJIBAKE = ("\u00e2\u20ac", "\u00c3", "\ufffd")
NAME_RE = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")
FORBIDDEN = re.compile(r"\b(opencode|copilot|claude|gpt-\d|gemini|cursor|obsidian)\b", re.I)


def front_matter(text):
    m = re.match(r"^---\r?\n(.*?)\r?\n---\r?\n", text, re.S)
    if not m:
        return None
    return dict(
        line.split(":", 1) for line in m.group(1).splitlines() if ":" in line
    )


def main():
    errors = []
    names = set()

    for md in sorted(ROOT.rglob("*.md")):
        try:
            text = md.read_text(encoding="utf-8")
        except UnicodeDecodeError:
            errors.append(f"{md.relative_to(ROOT)}: not valid UTF-8")
            continue
        if text.startswith("\ufeff"):
            errors.append(f"{md.relative_to(ROOT)}: has BOM")
        if any(m in re.sub(r"`[^`\n]*`", "", text) for m in MOJIBAKE):
            errors.append(f"{md.relative_to(ROOT)}: encoding corruption")

    for skill_dir in sorted(p for p in SKILLS.iterdir() if p.is_dir()):
        path = skill_dir / "SKILL.md"
        rel = path.relative_to(ROOT)
        if not path.exists():
            errors.append(f"{skill_dir.name}: missing SKILL.md")
            continue
        text = path.read_text(encoding="utf-8")
        fm = front_matter(text)
        if fm is None:
            errors.append(f"{rel}: missing front matter")
            continue
        name = fm.get("name", "").strip()
        desc = fm.get("description", "").strip()
        if name != skill_dir.name:
            errors.append(f"{rel}: name '{name}' != folder '{skill_dir.name}'")
        if not NAME_RE.match(name):
            errors.append(f"{rel}: name not kebab-case")
        if not desc:
            errors.append(f"{rel}: missing description")
        if FORBIDDEN.search(text):
            errors.append(f"{rel}: references a specific tool or model: {FORBIDDEN.search(text).group(0)}")
        names.add(name)

    for doc in ("README.md", "AGENTS.md"):
        text = (ROOT / doc).read_text(encoding="utf-8")
        for name in names:
            if f"`{name}`" not in text:
                errors.append(f"{doc}: missing skill `{name}`")

    for path in SKILLS.rglob("SKILL.md"):
        for ref in re.findall(r"`([a-z0-9]+(?:-[a-z0-9]+)+)`", path.read_text(encoding="utf-8")):
            if ref.endswith(("-orchestration", "-efficiency", "-standards", "-review", "-bootstrap")) and ref not in names:
                errors.append(f"{path.relative_to(ROOT)}: references unknown skill `{ref}`")

    for e in errors:
        print(f"ERROR {e}")
    print(f"{len(names)} skills checked, {len(errors)} error(s)")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
