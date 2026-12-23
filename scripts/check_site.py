#!/usr/bin/env python3
"""Check the built site: broken internal links and anchors, unused assets, h1/main count.

Usage: hugo -d /tmp/site --gc --minify && python3 check_site.py /tmp/site BASE_URL
"""
import re, sys
from collections import Counter
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urljoin

root, base = Path(sys.argv[1]), sys.argv[2].rstrip("/") + "/"


class Page(HTMLParser):
    def __init__(self):
        super().__init__()
        self.ids, self.urls, self.tags, self.redirect = set(), [], Counter(), False

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        self.tags[tag] += 1
        self.redirect |= tag == "meta" and a.get("http-equiv") == "refresh"
        if a.get("id"):
            self.ids.add(a["id"])
        self.urls += [a[k] for k in ("href", "src", "poster") if a.get(k)]
        self.urls += [p.split()[0] for p in (a.get("srcset") or "").split(",") if p.strip()]
        if tag == "meta" and a.get("property") == "og:image":
            self.urls.append(a["content"])


pages = {}
for f in root.rglob("*.html"):
    if re.fullmatch(r"google[0-9a-f]+\.html", f.name):  # Google Search Console file, not a page
        continue
    page = pages[f.relative_to(root).as_posix()] = Page()
    page.feed(f.read_text(encoding="utf-8"))

errors, used = [], set()
for name, page in pages.items():
    if page.redirect:
        continue
    for tag in ("h1", "main"):
        if page.tags[tag] != 1:
            errors.append(f"{tag.upper():7}{name}: {page.tags[tag]}")
    here = base + re.sub(r"index\.html$", "", name)
    for raw in page.urls:
        url, _, frag = urljoin(here, raw).partition("#")
        if not url.startswith(base):
            continue
        target = unquote(url[len(base):].split("?")[0])
        if not target or target.endswith("/"):
            target += "index.html"
        if not (root / target).is_file():
            errors.append(f"LINK   {name}: {raw}")
        else:
            used.add(target)
            if frag and target in pages and unquote(frag) not in pages[target].ids:
                errors.append(f"ANCHOR {name}: {raw}")

for css in root.rglob("*.css"):
    for ref in re.findall(r"url\([\"']?([^\"')]+)", css.read_text(encoding="utf-8")):
        if not ref.startswith("data:"):
            used.add((css.parent / ref).resolve().relative_to(root.resolve()).as_posix())
for f in (root / "assets").rglob("*"):
    if f.is_file() and f.relative_to(root).as_posix() not in used:
        errors.append(f"UNUSED {f.relative_to(root).as_posix()}")

print("\n".join(sorted(errors)))
print(f"pages: {len(pages)}, problems: {len(errors)}", dict(Counter(e.split()[0] for e in errors)))
sys.exit(bool(errors))
