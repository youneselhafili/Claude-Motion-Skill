#!/usr/bin/env python3
"""Build the ZIP that people upload to Claude.

Usage: python3 scripts/build_skill_zip.py [expected-version]

Reads Claude-motion-skill.md, never writes to it. The only difference in the
packaged SKILL.md is that the top-level `version` field, which Claude's uploader
rejects, moves under `metadata`, which it accepts.
"""
import re
import sys
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SOURCE = ROOT / "Claude-motion-skill.md"
OUTPUT = ROOT / "dist" / "claude-motion-skill-for-claude.zip"
ALLOWED = {"name", "description", "license", "compatibility", "metadata", "allowed-tools"}


def check(ok, message):
    if not ok:
        sys.exit(f"error: {message}")


def split(text):
    match = re.match(r"---\n(.*?\n)---\n(.*)", text, re.S)
    check(match, "the file must start with YAML frontmatter between --- lines")
    return match.groups()


def package(source):
    front, body = split(source)
    fields = {}
    # shortcut: reads one-line `key: value` fields only, use a YAML parser if the frontmatter grows
    for line in front.splitlines():
        match = re.fullmatch(r"([a-z-]+): (\S.*)", line)
        check(match, f"unsupported frontmatter line: {line}")
        key, value = match.groups()
        check(key not in fields, f"duplicate field: {key}")
        check(not re.search(r": | #|:$", value) and value[0] not in "\"'[]{}>|*&!%@`#,?-",
              f"{key} needs YAML quoting, which this script does not read")
        fields[key] = value

    version, name = fields.get("version", ""), fields.get("name", "")
    description = fields.get("description", "")
    check(re.fullmatch(r"\d+\.\d+\.\d+", version), "version must look like 1.2.3")
    check(re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", name) and len(name) <= 64,
          "name must use lowercase letters, digits and single hyphens, 64 characters at most")
    check(not re.search("claude|anthropic", name), "name must not contain a reserved word")
    check(0 < len(description) <= 1024, "description must have 1 to 1024 characters")
    check(not re.search("[<>]", description), "description must not contain angle brackets")
    extra = set(fields) - ALLOWED - {"version"}
    check(not extra, f"fields not accepted by Claude: {sorted(extra)}")
    check("metadata" not in fields, "metadata is written by this script")

    front = front.replace(f"version: {version}\n", f'metadata:\n  version: "{version}"\n')
    return name, version, f"---\n{front}---\n{body}"


def main():
    source = SOURCE.read_bytes().decode("utf-8")
    name, version, skill = package(source)
    if len(sys.argv) > 1:
        check(sys.argv[1].removeprefix("v") == version,
              f"release {sys.argv[1]} does not match skill version {version}")

    OUTPUT.parent.mkdir(exist_ok=True)
    # A fixed date and no compression give the same bytes on every machine.
    entry = zipfile.ZipInfo(f"{name}/SKILL.md", (1980, 1, 1, 0, 0, 0))
    entry.create_system = 3
    entry.external_attr = 0o100644 << 16
    with zipfile.ZipFile(OUTPUT, "w") as archive:
        archive.writestr(entry, skill.encode("utf-8"))

    with zipfile.ZipFile(OUTPUT) as archive:
        check(archive.testzip() is None, "the ZIP is damaged")
        check(archive.namelist() == [f"{name}/SKILL.md"], "unexpected files in the ZIP")
        packed = archive.read(f"{name}/SKILL.md").decode("utf-8")
    check(split(packed)[1] == split(source)[1], "the instructions changed during packaging")
    print(f"{OUTPUT.relative_to(ROOT)}: {name}/SKILL.md, version {version}")


if __name__ == "__main__":
    main()
