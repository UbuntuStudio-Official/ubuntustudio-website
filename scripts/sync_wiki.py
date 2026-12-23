#!/usr/bin/env python3
"""Copy the Ubuntu Wiki pages listed in data/wiki.yaml to content/development/ as Markdown.

Needs pandoc and python3-yaml. Usage: python3 scripts/sync_wiki.py
Nothing is written if any page cannot be read, so a broken wiki never empties the site.
"""
import html
import json
import re
import subprocess
import sys
import time
import urllib.request
from datetime import datetime
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import quote, urljoin, urlparse

import yaml

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "content/development"
AGENT = "ubuntustudio-website-sync (+https://github.com/ubuntustudio-official/ubuntustudio-website-new)"

# Anyone can edit the wiki, so only plain text tags get through. No scripts, styles, or pictures.
KEEP = set("p h2 h3 h4 ul ol li dl dt dd b strong i em code pre blockquote br table tr th td a".split())
SKIP = {"script", "style", "noscript", "iframe", "object", "svg", "form"}
VOID = {"br", "img", "meta", "link", "hr", "input", "wbr", "area", "base", "col", "embed", "source", "track"}


class Cleaner(HTMLParser):
    """Text of .mw-parser-output with the KEEP tags, links made absolute."""

    def __init__(self, base, links):
        super().__init__()
        self.base, self.links = base, links
        self.out, self.stack, self.skip, self.inside = [], [], 0, 0
        self.edited, self.in_edited = "", False

    def handle_starttag(self, tag, attrs):
        attrs = {k: v or "" for k, v in attrs}
        classes = attrs.get("class", "").split()
        if attrs.get("id") == "footer-info-lastmod":
            self.in_edited = True
        if tag in VOID:
            if tag == "br" and self.inside and not self.skip:
                self.out.append("<br>")
            return
        hide = tag in SKIP or "mw-editsection" in classes or attrs.get("id") == "toc"
        body = "mw-parser-output" in classes
        close = ""
        if self.inside and not self.skip and not hide and tag in KEEP:
            if tag == "a":
                url = self.url(attrs.get("href", ""))
                if url:
                    self.out.append(f'<a href="{html.escape(url)}">')
                    close = "</a>"
            else:
                self.out.append(f"<{tag}>")
                close = f"</{tag}>"
        self.stack.append((tag, close, hide, body))
        self.skip += hide
        self.inside += body

    def handle_endtag(self, tag):
        self.in_edited = False
        if tag in VOID or tag not in [s[0] for s in self.stack]:
            return
        while True:
            name, close, hide, body = self.stack.pop()
            self.out.append(close)
            self.skip -= hide
            self.inside -= body
            if name == tag:
                return

    def handle_data(self, text):
        if self.in_edited:
            self.edited += text
        if self.inside and not self.skip:
            self.out.append(html.escape(text))

    def url(self, href):
        if not href or href.startswith("#"):
            return ""
        full = urljoin(self.base, href)
        parts = urlparse(full)
        if parts.scheme not in ("http", "https", "mailto"):
            return ""
        page = full.split("#")[0]
        return self.links.get(page, full)


def fetch(url):
    request = urllib.request.Request(url, headers={"User-Agent": AGENT})
    with urllib.request.urlopen(request, timeout=30) as answer:
        return answer.read().decode("utf-8")


def convert(source, page, links, site):
    cleaner = Cleaner(f"{site}/{page['wiki']}", links)
    cleaner.feed(source)
    cleaner.close()
    body = "".join(cleaner.out).strip()
    date = re.search(r"(\d{1,2} \w+ \d{4})", cleaner.edited)
    if len(body) < 100 or not date:
        raise ValueError("no text or no edit date found")
    edited = datetime.strptime(date[1], "%d %B %Y").date()

    # One big heading over the whole page is its title.
    title = page["title"]
    first = re.match(r"<h2>(.*?)</h2>", body, re.S)
    if first and body.count("<h2>") == 1:
        title = html.unescape(re.sub(r"<[^>]+>", "", first[1])).strip()
        body = body[first.end():].replace("h3>", "h2>").replace("h4>", "h3>")

    text = subprocess.run(
        ["pandoc", "-f", "html", "-t", "gfm-raw_html", "--wrap=none"],
        input=body, capture_output=True, text=True, check=True,
    ).stdout
    text = re.sub(r"(?m)^(\s*(?:[-*]|\d+\.)\s+)\\\[([ xX])\\\] ", lambda m: f"{m[1]}[{m[2].lower()}] ", text)
    # Shorter lines, so the pull request shows only what changed.
    text = re.sub(r"(?m)^\|.*\|$", lambda m: re.sub(r"-{3,}", "---", re.sub(r" {2,}", " ", m[0])), text)
    text = re.sub(r"(?<=\w )\\#(?=\w)", "#", text)
    # Hugo must not run shortcodes that come from the wiki.
    text = text.replace("{{", "{ {").strip()

    head = {
        "title": title,
        "linkTitle": page.get("menu", page["title"]),
        "url": page["url"],
        "weight": page["weight"],
        "summary": page["summary"],
        "wiki": page["wiki"],
        "wiki_edited": edited.isoformat(),
    }
    if page.get("aliases"):
        head["aliases"] = page["aliases"]
    front = "".join(f"{key}: {json.dumps(value, ensure_ascii=False)}\n" for key, value in head.items())
    return f"---\n# Copied from the Ubuntu Wiki by scripts/sync_wiki.py. Edit the wiki page, not this file.\n{front}---\n\n{text}\n"


def main():
    config = yaml.safe_load((ROOT / "data/wiki.yaml").read_text(encoding="utf-8"))
    site, pages, links = config["site"], config["pages"], {}
    for number, page in enumerate(pages, 1):
        page["weight"] = number * 10
        page.setdefault("url", f"/get-involved/development/{page['file']}/")
        links[f"{site}/{page['wiki']}"] = page["url"]

    files = {}
    for page in pages:
        try:
            source = fetch(f"{site}/{quote(page['wiki'])}")
            files[f"{page['file']}.md"] = convert(source, page, links, site)
        except (OSError, ValueError, subprocess.CalledProcessError) as error:
            sys.exit(f"{page['wiki']}: {error}. Nothing was changed.")
        time.sleep(2)

    OUT.mkdir(parents=True, exist_ok=True)
    for old in OUT.glob("*.md"):
        if old.name not in files:
            old.unlink()
    for name, text in files.items():
        (OUT / name).write_text(text, encoding="utf-8")
    print(f"{len(files)} pages copied")


if __name__ == "__main__":
    main()
