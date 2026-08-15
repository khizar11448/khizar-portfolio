# Portfolio — Khizar Younas

A small Python static-site generator. `build.py` renders the templates in
`templates/` with data from `content.py` into `docs/*.html` — plain HTML/CSS,
no framework, no client-side JS. `docs/` is committed straight to GitHub and
served by GitHub Pages directly from the repo (no build step on GitHub's
side, no Actions workflow needed).

## Pages

- `index.html` — home
- `work.html` — all four cases, strongest first
- `work-<slug>.html` — one page per case (fly-rank, ai-ids, hisab-kitaab, nova)
- `about.html` — background, coursework, stack
- `contact.html` — email, GitHub, LinkedIn

## How it's built

- `content.py` — every word of real copy on the site, in one place, so
  content can change without touching HTML.
- `templates/*.html.j2` — Jinja2 templates. `base.html.j2` holds the shared
  header/nav/footer; every other template extends it.
- `static/style.css` — one shared stylesheet for the whole site.
- `build.py` — loops over `content.py`, renders each template, writes the
  result into `docs/`.

## Local development

```bash
pip install -r requirements.txt
python build.py
python -m http.server --directory docs 8000
# open http://localhost:8000
```

Rerun `python build.py` after any change to `content.py`, `templates/`, or
`static/` — it fully rebuilds `docs/`.

## Deploying (GitHub Pages, no Actions needed)

```bash
git init
git add .
git commit -m "Portfolio: live site, 4 case studies"
git branch -M main
git remote add origin https://github.com/khizar11448/YOUR-REPO-NAME.git
git push -u origin main
```

Then on GitHub: **Settings → Pages → Build and deployment → Source** = "Deploy
from a branch", **Branch** = `main`, folder = `/docs`. Save. The live URL
(normally `https://khizar11448.github.io/YOUR-REPO-NAME/`) appears on that
same settings page within a minute or two.
