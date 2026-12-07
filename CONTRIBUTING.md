# Contributing to Awesome Pion

Contributions are welcome. Please read these guidelines before opening a pull request.

## Guidelines

1. **Public and accessible only**: every linked repository, page, image or application must be publicly reachable without signing in. No private repositories, internal hosts or local paths.
2. **Real Pion content**: projects should be written in [Pion](https://github.com/AFK-surf/pion), target its ecosystem (tooling, editors, verification, packages), or ship substantial production components in Pion.
3. **Where entries live**: curated entries are in [`data/ecosystem.json`](data/ecosystem.json). Add yours to the right group, then run `python3 scripts/sync_packages.py`. It regenerates the README tables, the banners and `site/data/*.json`. Never edit generated blocks or files by hand.
   - `summary`: factual and short, no marketing. Wrap code and paths in backticks.
   - Applications may add `site`, `platforms`, and either `shots` (screenshots served from `site/assets/shots/`, WebP, about 2000 px wide, plus `readme_light`/`readme_dark` public image URLs) or `facts` (label and value pairs shown when there is no screenshot).
4. **Packages**: the Official Packages section and `site/data/packages.json` come from the [`pion-packages` catalog](https://github.com/AFK-surf/pion-packages/blob/main/catalog.json); a daily workflow opens a sync pull request. Refresh by hand with `python3 scripts/sync_packages.py --fetch`.
5. **One addition per pull request**, so each entry can be verified quickly.

## The site

`site/` is plain HTML, CSS and JavaScript with no build step and a strict Content Security Policy (no inline scripts, styles or handlers; everything is served from the same origin). Preview it with:

```sh
python3 -m http.server --directory site 8000
```

`.github/workflows/pages.yml` deploys `site/` to GitHub Pages on every push to `main`.

## Validation

```sh
python3 scripts/check.py                 # format, hygiene, anchors, site CSP rules
python3 scripts/sync_packages.py --check # generated outputs match data/ecosystem.json
python3 scripts/check.py --check-links   # live check of every curated link and image
python3 scripts/sync_packages.py --fetch --check
```
