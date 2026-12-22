# Ubuntu Studio website (new)

Work-in-progress Hugo rewrite of the Ubuntu Studio website.

## How it is built

The site runs on Hugo 0.140.2 extended and deploys to GitHub Pages via GitHub Actions. There are no CSS or JS frameworks (no Bootstrap or WordPress leftovers) - just one stylesheet (`assets/css/site.css`) and a small vanilla JS file (`assets/js/site.js`). Fonts are self-hosted Ubuntu variable fonts, and screenshots are converted to WebP during the build.

Search is static as well: Hugo generates `index.json` on every build and `/search/` filters it in the browser.

## Folders

- `content/` - Markdown pages, with guides in `content/guides/`, release notes in `content/release-notes/`, and news in `content/news/`
- `data/` - YAML files for the home page, releases, apps list, and shared texts
- `layouts/` - Hugo templates and shortcodes
- `assets/` - CSS, JS, and screenshots
- `static/` - fonts and older post images
- `scripts/check_site.py` - checks built HTML for broken links, anchors, unused files, and `<h1>`/`<main>` tags

## Editing

You can edit pages, news, and release info in the browser with Pages CMS (https://app.pagescms.org/) using your GitHub account, or edit the Markdown/YAML files in Git.

Menu links are in `hugo.toml`. News posts go into `content/news/YYYY-MM-DD-slug.md`.

## Local build

```sh
hugo server -D
```

Full build + link check (same as CI):

```sh
hugo -d /tmp/site --gc --minify --cleanDestinationDir --baseURL https://ubuntustudio-official.github.io/ubuntustudio-website-new/
python3 scripts/check_site.py /tmp/site https://ubuntustudio-official.github.io/ubuntustudio-website-new/
```
