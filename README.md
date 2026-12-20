# Leon Abelmann - Personal website

A static site with **no database, no PHP, no CMS**. Content lives in
`content/*.md`; the menu lives in `menu.yaml`. Every push to `main`
rebuilds and publishes the site to GitHub Pages.

## How to make a change

1. Edit or add a Markdown file in `content/` (e.g. `content/research.md`).
2. If it is a new page, add one line to `menu.yaml`:
   ```yaml
   - research: Research
   ```
3. Commit and push. The site updates in about a minute.

## Local preview

```bash
python3 build.py
```
then open `docs/index.html` in a browser, or use `python3 -m http.server -d docs`.

## Structure

- `content/` - your pages (Markdown)
- `menu.yaml` - navigation menu (single source of truth)
- `template.html` - shared layout
- `style.css` - site styling
- `build.py` - site generator
- `docs/` - generated output (do not edit)
- `.github/workflows/pages.yml` - automatic publishing

## Enable GitHub Pages (one time, in the browser)

1. Open https://github.com/LeonAbelmann/site/settings/pages
2. Under **Build and deployment**, set Source to **GitHub Actions**.
3. Done: the site will be at https://leonabelmann.github.io/site/
