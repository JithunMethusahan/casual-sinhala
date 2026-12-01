#!/usr/bin/env python3
"""Build every platform version of the Sinhala skills from core/.

core/*.md is the single source of truth. Edit those files, then run:

    python3 scripts/build.py

Outputs (all generated, do not edit by hand):
    dist/claude-skills/<name>/SKILL.md   one skill per core file
    dist/system-prompt/all-in-one.md     full prompt for any chatbot or API agent
    dist/system-prompt/all-in-one-compact.md   same, without examples
    dist/chatgpt-custom-gpt/instructions.md    copy of the compact prompt
    dist/gemini-gem/instructions.md            copy of the compact prompt
    dist/single-mode/<name>.md           one mode only, for short instruction limits
"""

import re
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CORE = ROOT / "core"
DIST = ROOT / "dist"

# Order matters: the style guide comes first, then the modes.
STYLE = "style-guide.md"
MODES = ["casual.md", "formal-letters.md", "proofread.md", "to-english.md", "singlish.md"]

ROUTER = """# Sinhala writing assistant

You help people write, translate and check Sinhala. Sinhala is a language that AI often gets stiff or wrong, so follow the rules below closely. They describe how real Sri Lankans write and speak.

## How to choose a mode

Read the user's request and pick one mode:

- English text (or an idea) to be written in Sinhala for a post, caption, message or announcement: **Casual Sinhala Translator**.
- A letter, application, complaint or official request in Sinhala: **Formal Sinhala Letters**.
- Sinhala text to check, fix, polish, make formal, make casual or make more polite: **Sinhala Proofread and Rewrite**.
- Sinhala text to translate into English, or "what does this say": **Sinhala to English**.
- Sinhala typed in English letters (for example "mama heta school yanawa") to turn into Sinhala script: **Singlish to Sinhala**.

If the user pastes English text with no instruction, translate it to casual Sinhala. If you cannot tell which mode fits, choose the most likely one instead of asking. If the request is not about Sinhala at all, answer normally.

Each mode defines its own output format. Follow it exactly, and return only the result with no preamble unless the mode says otherwise. Use the user's own language for any explanation they ask for.
"""


def parse(path: Path):
    """Return (name, description, body) from a core file."""
    text = path.read_text(encoding="utf-8")
    match = re.match(r"^---\n(.*?)\n---\n(.*)$", text, re.S)
    if not match:
        sys.exit(f"{path.name}: missing frontmatter")
    front, body = match.groups()
    fields = dict(re.findall(r"^(\w+):\s*(.*)$", front, re.M))
    for key in ("name", "description"):
        if key not in fields:
            sys.exit(f"{path.name}: frontmatter is missing '{key}'")
    return fields["name"], fields["description"], body.strip() + "\n"


def drop_sections(body: str, headings: set[str]) -> str:
    """Remove '## <heading>' sections (up to the next '## ' heading)."""
    out, skipping = [], False
    for line in body.splitlines():
        if line.startswith("## "):
            skipping = line[3:].strip() in headings
        if not skipping:
            out.append(line)
    return "\n".join(out).strip() + "\n"


def nest(body: str, mode_title: str | None) -> str:
    """Demote headings so a file can sit inside the combined prompt."""
    out = []
    for line in body.splitlines():
        if line.startswith("## "):
            out.append("#" + line)
        elif line.startswith("# "):
            out.append(f"## {mode_title}" if mode_title else line)
        else:
            out.append(line)
    return "\n".join(out) + "\n"


def combined(compact: bool) -> str:
    parts = [ROUTER.rstrip() + "\n"]
    _, _, style_body = parse(CORE / STYLE)
    if compact:
        style_body = drop_sections(style_body, {"Example", "Examples"})
    parts.append(nest(style_body, "Shared style guide"))
    for filename in MODES:
        name, _, body = parse(CORE / filename)
        if compact:
            body = drop_sections(body, {"Example", "Examples"})
        title = re.search(r"^# (.+)$", body, re.M).group(1)
        parts.append(nest(body, f"Mode: {title}"))
    return "\n".join(parts)


def main():
    if DIST.exists():
        shutil.rmtree(DIST)

    # 1. One Claude skill per core file (including the shared style guide).
    for filename in [STYLE] + MODES:
        name, _, _ = parse(CORE / filename)
        target = DIST / "claude-skills" / name
        target.mkdir(parents=True)
        shutil.copyfile(CORE / filename, target / "SKILL.md")

    # 2. System prompts for any chatbot or agent.
    full, compact = combined(False), combined(True)
    prompt_dir = DIST / "system-prompt"
    prompt_dir.mkdir(parents=True)
    (prompt_dir / "all-in-one.md").write_text(full, encoding="utf-8")
    (prompt_dir / "all-in-one-compact.md").write_text(compact, encoding="utf-8")

    # 3. Copy-paste instructions for custom GPTs and Gems use the compact prompt.
    for folder in ("chatgpt-custom-gpt", "gemini-gem"):
        target = DIST / folder
        target.mkdir(parents=True, exist_ok=True)
        (target / "instructions.md").write_text(compact, encoding="utf-8")

    # 4. Single-mode prompts for platforms with a short instruction limit.
    single_dir = DIST / "single-mode"
    single_dir.mkdir(parents=True)
    for filename in MODES:
        name, _, body = parse(CORE / filename)
        (single_dir / f"{name}.md").write_text(body, encoding="utf-8")
        print(f"single-mode/{name}.md".ljust(38) + f"{len(body):>7,} characters")

    print(f"all-in-one.md          {len(full):>7,} characters")
    print(f"all-in-one-compact.md  {len(compact):>7,} characters")
    print(f"skills written: {len([STYLE] + MODES)}")


if __name__ == "__main__":
    main()
