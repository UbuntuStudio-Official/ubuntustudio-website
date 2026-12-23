#!/usr/bin/env python3
"""Decide if new text from the wiki can go live without a person.

Compares content/development/ with the last commit. Prints the reasons and exits
with 1 if a person should look at the change first.
"""
import re
import subprocess
import sys
from pathlib import Path
from urllib.parse import urlparse

import yaml

ROOT = Path(__file__).resolve().parent.parent
PAGES = "content/development"


def git(*args):
    return subprocess.run(["git", *args], cwd=ROOT, capture_output=True, text=True, check=True).stdout


def body(text):
    return text.split("\n---\n", 1)[-1]


def links(text):
    return set(re.findall(r"(?:https?|mailto):[^\s)>\]\"]+", text))


def problems(old, new, trusted):
    found = []
    for name in sorted(old.keys() | new.keys()):
        if name not in old or name not in new:
            found.append(f"{name}: the page is {'new' if name not in old else 'gone'}")
            continue
        before, after = body(old[name]), body(new[name])
        for link in sorted(links(after) - links(before)):
            host = urlparse(link).hostname or ""
            if not any(host == site or host.endswith(f".{site}") for site in trusted):
                found.append(f"{name}: new link to {link[:100]}")
        if len(after) < len(before) * 0.6:
            found.append(f"{name}: lost a lot of text")
        if len(after) > len(before) * 1.6:
            found.append(f"{name}: gained a lot of text")
    return found


def main():
    trusted = yaml.safe_load((ROOT / "data/wiki.yaml").read_text(encoding="utf-8"))["trusted_sites"]
    names = git("ls-tree", "-r", "--name-only", "HEAD", f"{PAGES}/").split()
    old = {Path(name).name: git("show", f"HEAD:{name}") for name in names}
    new = {file.name: file.read_text(encoding="utf-8") for file in (ROOT / PAGES).glob("*.md")}
    found = problems(old, new, trusted)
    print("\n".join(found) if found else "Safe to merge")
    sys.exit(bool(found))


if __name__ == "__main__":
    main()
