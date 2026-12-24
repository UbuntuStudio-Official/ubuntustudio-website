# Ubuntu Studio website (new)

Work-in-progress Hugo rewrite of the Ubuntu Studio website.

## How it is built

The site runs on Hugo 0.140.2 extended and deploys to GitHub Pages via GitHub Actions. The look comes from [Vanilla Framework](https://vanillaframework.io/), the design system of ubuntu.com, with a small JS file (`assets/js/site.js`). Fonts are self-hosted Ubuntu variable fonts, and screenshots are converted to WebP during the build.

Search is static as well: Hugo generates `index.json` on every build and `/search/` filters it in the browser.

## Folders

- `content/` - Markdown pages, with help in `content/help/`, guides in `content/guides/`, release notes in `content/release-notes/`, and news in `content/news/`
- `data/` - YAML files for the home page, releases, apps list, and shared texts
- `layouts/` - Hugo templates and shortcodes
- `assets/` - styles, JS, and pictures
- `static/` - fonts and older post images
- `scripts/sync_wiki.py` - copies the development pages from the Ubuntu Wiki
- `scripts/check_wiki_change.py` - decides if a change from the wiki can go live without a person
- `scripts/check_site.py` - checks built HTML for broken links, anchors, unused files, and `<h1>`/`<main>` tags

## Editing

You can edit pages, news, and release info in the browser with Pages CMS (https://app.pagescms.org/) using your GitHub account, or edit the Markdown/YAML files in Git.

To change the address of a page, change its `url` and add the old one to `aliases`, so old links keep working. Many `aliases` come from the WordPress site, please keep them.

Menu links are in `hugo.toml`. News posts go into `content/news/YYYY-MM-DD-slug.md`.

## Help pages

Add a page in Pages CMS under **Help**, or a file in `content/help/`. It needs `title`, `topic` and `weight`, the order inside the topic. The address is `/help/file-name/`. The page shows up in the menu on the left and on the Documentation tab of Help by itself. Topics and their order are in `data/help.yaml`.

`content/help/audio-handbook/` is an older book, kept as an archive. Its pages have a note at the top and are hidden from search engines. Once a chapter is checked and updated, move its file to `content/help/`, set `topic`, and the note is gone. The note is in `data/help.yaml`, the pictures are in `assets/handbook/`.

## Development pages

`content/development/` is a copy of the [Ubuntu Wiki pages](https://wiki.ubuntu.com/Ubuntu_Studio/dev). Edit them on the wiki, changes made here are lost. Every night at 1:07 (Warsaw time) `.github/workflows/sync-wiki.yml` runs `scripts/sync_wiki.py`. If something changed, it opens a pull request, waits for the build and merges it.

Anyone can edit the wiki, so `scripts/check_wiki_change.py` looks at the changes first. A link to a new site, a page that lost or gained a lot of text, or a new or removed page is not merged. The pull request stays open with a comment, and the run in Actions fails. Read the changes, then merge or fix the wiki page. Sites we trust are in `data/wiki.yaml`. To run it by hand: **Actions - Copy pages from the Ubuntu Wiki - Run workflow**.

The list of pages is in `data/wiki.yaml`.

## Styles

- `assets/scss/_setup.scss` - Vanilla settings we change: the blue color, the largest heading, our own fonts
- `assets/scss/_header-footer.scss` - header and footer
- `assets/scss/main.scss` - the list of Vanilla parts we use. To use one more, add it there
- `assets/scss/_home.scss` - home page
- `assets/scss/_help.scss` - help pages
- `assets/scss/_pages.scss` - all other pages

Look for a ready part in the [Vanilla docs](https://vanillaframework.io/docs) before writing new CSS. Our own classes start with `us-`.

Vanilla is licensed under LGPL-3.0. We do not change its files. The version is fixed in `package.json`. To update it, change the number there, run `npm install` and look through the pages before you merge.

## Local build

You need Hugo extended, [Dart Sass](https://sass-lang.com/dart-sass/) (`sudo snap install dart-sass`) and npm. Once after cloning:

```sh
npm ci
```

Then:

```sh
hugo server -D
```

Full build + link check (same as CI):

```sh
hugo -d /tmp/site --gc --minify --cleanDestinationDir --baseURL https://ubuntustudio-official.github.io/ubuntustudio-website/
python3 scripts/check_site.py /tmp/site https://ubuntustudio-official.github.io/ubuntustudio-website/
```

## Live site

www.ubuntustudio.org is served from [ubuntu/ubuntu-studio-website](https://github.com/ubuntu/ubuntu-studio-website). Pushes to `main` update the staging preview on GitHub Pages. To publish to `www.ubuntustudio.org`, run the `Build and deploy Hugo site` workflow manually (`workflow_dispatch`) on `main` - its `publish-live` job copies the finished site there. Do not edit files in that repository, the next build overwrites them.

- To stop publishing, set the repository variable `PUBLISH_LIVE` to `false` (**Settings - Secrets and variables - Actions - Variables**).
- The job uses the secret `LIVE_DEPLOY_KEY`, a deploy key with write access to that one repository.
- The tag `before-new-site` there is the old site.
- `static/google74c97416f4b3bfe5.html` proves to Google Search Console that the site is ours. Please keep it.

## License

- **Code** (templates, styles, scripts, configuration): MIT, see [LICENSE](LICENSE).
- **Texts** written for this site: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).
- **Wiki pages** in `content/development/` and the **Audio Handbook** in `content/help/audio-handbook/`, with its pictures: CC BY-SA 4.0, by their authors on the Ubuntu wikis.

These licenses do not cover:

- news posts and other texts from the old site, from before December 2026. They belong to their authors
- the Ubuntu and Ubuntu Studio names and logos. Ubuntu is a registered trademark of Canonical Ltd.
- the home page illustration by [Playmain](https://www.playmain.com/)
- screenshots and logos of other projects
- Ubuntu fonts in `static/assets/fonts/` and Vanilla Framework, which have their own licenses

By sending a pull request, you agree to publish your changes under the same licenses.
