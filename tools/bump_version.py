#!/usr/bin/env python3
import re
from pathlib import Path


def main():
    pj = Path("pyproject.toml")
    text = pj.read_text()
    m = re.search(r"version\s*=\s*\"(\d+)\.(\d+)\.(\d+)\"", text)
    if not m:
        raise SystemExit("version not found")
    major, minor, patch = map(int, m.groups())
    patch += 1
    new = re.sub(r"version\s*=\s*\"\d+\.\d+\.\d+\"", f'"version" = "{major}.{minor}.{patch}"', text)
    pj.write_text(new)
    print(f"bumped to {major}.{minor}.{patch}")


if __name__ == "__main__":
    main()

