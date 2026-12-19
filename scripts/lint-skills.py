#!/usr/bin/env python3
"""Validate the skill library. Every rule here replaces a line of CONTRIBUTING prose.

Checks, per skills/<name>/SKILL.md:
  frontmatter   name + description present, name is kebab-case and equals the folder
  description   starts with "Use ", ends with a "Triggers:" list, at most 1024 chars
  shape         body opens with the only H1, related section is "## Related skills"
  size          SKILL.md at most 20000 bytes, detail belongs in sibling files
  cross-refs    another skill is always named as a link: [`name`](../name)
  vendor paths  no harness install folders in skill prose

Checks, repo-wide:
  links         every relative markdown link resolves to a real file or folder
  README        skills table and count badge match the folders in skills/
"""

import glob
import os
import re
import sys

MAX_DESCRIPTION_CHARS = 1024
MAX_SKILL_BYTES = 20000
RELATED_HEADING = "## Related skills"
RELATED_VARIANT = re.compile(
    r"^##\s+(?:\d+\.\s+)?(related\b.*|cross-skills.*|relationship to other skills.*|how this skill relates.*)$",
    re.IGNORECASE | re.MULTILINE,
)
VENDOR_PATH = re.compile(r"\.(?:claude|cursor)/")
FENCE = re.compile(r"^```.*?^```[ \t]*$", re.DOTALL | re.MULTILINE)
INLINE_CODE = re.compile(r"`[^`\n]*`")
LINK = re.compile(r"\[[^\]]*\]\(([^)\s]+)\)")
EXTERNAL = ("http://", "https://", "mailto:", "#")


def read(path):
    with open(path, encoding="utf-8") as f:
        return f.read()


def split_frontmatter(text):
    match = re.match(r"^---\n(.*?)\n---\n", text, re.DOTALL)
    if not match:
        return None, text
    return match.group(1), text[match.end():]


def frontmatter_value(frontmatter, key):
    match = re.search(rf"^{key}:[ \t]*(.*(?:\n[ \t]+.*)*)", frontmatter, re.MULTILINE)
    if not match:
        return None
    raw = re.sub(r"^[>|][-+]?[ \t]*", "", match.group(1))
    return " ".join(raw.split()).strip("\"'")


def without_fences(text):
    return FENCE.sub("", text)


def check_frontmatter(path, folder, frontmatter):
    errors = []
    name = frontmatter_value(frontmatter, "name")
    description = frontmatter_value(frontmatter, "description")

    if not name:
        errors.append(f"{path}: frontmatter missing 'name'. Add `name: {folder}`.")
    elif name != folder:
        errors.append(f"{path}: name '{name}' must equal the folder name '{folder}'.")
    if not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", folder):
        errors.append(f"{path}: folder '{folder}' must be kebab-case.")

    if not description:
        errors.append(f"{path}: frontmatter missing 'description'.")
        return errors
    if not description.startswith("Use "):
        errors.append(
            f"{path}: description must lead with the trigger. Start it with "
            f"'Use when ...' (got '{description[:40]}...')."
        )
    if "Triggers:" not in description:
        errors.append(f"{path}: description must end with a 'Triggers:' keyword list.")
    if len(description) > MAX_DESCRIPTION_CHARS:
        errors.append(
            f"{path}: description is {len(description)} chars, max {MAX_DESCRIPTION_CHARS}. "
            f"Cut coverage detail, keep triggers."
        )
    return errors


def check_shape(path, body):
    errors = []
    prose = without_fences(body)
    lines = [line for line in prose.splitlines() if line.strip()]
    if not lines or not lines[0].startswith("# "):
        errors.append(f"{path}: body must open with a single '# Title' line.")
    h1_count = sum(1 for line in prose.splitlines() if line.startswith("# "))
    if h1_count > 1:
        errors.append(f"{path}: {h1_count} H1 headings, keep exactly one.")
    for match in RELATED_VARIANT.finditer(prose):
        if match.group(0).strip() != RELATED_HEADING:
            errors.append(
                f"{path}: rename heading '{match.group(0).strip()}' to '{RELATED_HEADING}'."
            )
    return errors


def check_size(path):
    size = os.path.getsize(path)
    if size > MAX_SKILL_BYTES:
        return [
            f"{path}: {size} bytes, max {MAX_SKILL_BYTES}. Move recipes, source lists "
            f"and long tables into sibling files and link them."
        ]
    return []


def check_cross_refs(path, folder, body, skill_names):
    errors = []
    prose = without_fences(body)
    linked = LINK.sub("", prose)
    for other in sorted(skill_names - {folder}):
        if re.search(rf"(?:`|\*\*){re.escape(other)}(?:`|\*\*)", linked):
            errors.append(
                f"{path}: mentions skill '{other}' without a link. "
                f"Write [`{other}`](../{other})."
            )
    return errors


def check_vendor_paths(path, text):
    if VENDOR_PATH.search(text):
        return [
            f"{path}: contains a harness install path. Use `.agents/skills/` "
            f"and keep vendor folders in ports/README.md."
        ]
    return []


def check_links(path, text):
    errors = []
    prose = INLINE_CODE.sub("``", without_fences(text))
    base = os.path.dirname(path)
    for target in LINK.findall(prose):
        if target.startswith(EXTERNAL):
            continue
        relative = target.split("#", 1)[0]
        if relative and not os.path.exists(os.path.join(base, relative)):
            errors.append(f"{path}: broken link '{target}'. Fix the path or remove the link.")
    return errors


def check_readme(skill_names):
    errors = []
    text = read("README.md")
    listed = set(re.findall(r"\[`([a-z0-9-]+)`\]\(skills/\1\)", text))
    for missing in sorted(skill_names - listed):
        errors.append(
            f"README.md: skill '{missing}' is not in the Skills table. "
            f"Add a row linking [`{missing}`](skills/{missing})."
        )
    for stale in sorted(listed - skill_names):
        errors.append(f"README.md: table lists '{stale}' but skills/{stale}/ does not exist.")
    badge = re.search(r"badge/skills-(\d+)-", text)
    if not badge:
        errors.append("README.md: skill count badge not found.")
    elif int(badge.group(1)) != len(skill_names):
        errors.append(
            f"README.md: badge says {badge.group(1)} skills, there are {len(skill_names)}. "
            f"Update 'skills-{len(skill_names)}-blue'."
        )
    return errors


def main():
    skill_files = sorted(glob.glob("skills/*/SKILL.md"))
    if not skill_files:
        print("No skills/*/SKILL.md files found.")
        sys.exit(1)

    skill_names = {path.split("/")[-2] for path in skill_files}
    errors = []

    for path in skill_files:
        folder = path.split("/")[-2]
        text = read(path)
        frontmatter, body = split_frontmatter(text)
        if frontmatter is None:
            errors.append(f"{path}: missing YAML frontmatter (--- ... ---) at top of file.")
            continue
        errors.extend(check_frontmatter(path, folder, frontmatter))
        errors.extend(check_shape(path, body))
        errors.extend(check_size(path))
        errors.extend(check_cross_refs(path, folder, body, skill_names))

    docs = sorted(glob.glob("skills/**/*.md", recursive=True))
    for path in docs:
        errors.extend(check_vendor_paths(path, read(path)))
    for path in docs + ["README.md", "CONTRIBUTING.md", "ports/README.md"]:
        errors.extend(check_links(path, read(path)))

    errors.extend(check_readme(skill_names))

    if errors:
        print(f"Found {len(errors)} issue(s):\n")
        for error in errors:
            print(f"  - {error}")
        sys.exit(1)

    print(f"OK: {len(skill_files)} skill(s) validated.")


if __name__ == "__main__":
    main()
