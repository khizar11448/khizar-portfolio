"""
Static site generator for the portfolio.
Renders templates/*.html.j2 with content.py data into docs/*.html.
(docs/ so GitHub Pages can serve it directly from the repo, no separate branch needed.)

Usage:
    python build.py
"""
import shutil
from pathlib import Path

from jinja2 import Environment, FileSystemLoader

import content

ROOT = Path(__file__).parent
TEMPLATES_DIR = ROOT / "templates"
DIST_DIR = ROOT / "docs"

# Minimal inline favicon: "~" glyph on the brand color, so there's no extra
# binary asset to manage for a one-character mark.
FAVICON_SVG = (
    "%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 100 100'%3E"
    "%3Crect width='100' height='100' rx='20' fill='%2335507A'/%3E"
    "%3Ctext x='50' y='68' font-size='60' text-anchor='middle' "
    "fill='%23FAF9F5' font-family='monospace'%3E~%3C/text%3E%3C/svg%3E"
)


def render(env, template_name, out_name, **ctx):
    template = env.get_template(template_name)
    html = template.render(
        nav=content.NAV,
        favicon_svg=FAVICON_SVG,
        **ctx,
    )
    (DIST_DIR / out_name).write_text(html, encoding="utf-8")
    print(f"  {out_name}")


def build():
    if DIST_DIR.exists():
        shutil.rmtree(DIST_DIR)
    DIST_DIR.mkdir(parents=True)

    env = Environment(loader=FileSystemLoader(TEMPLATES_DIR))

    print("Building pages:")

    render(
        env, "index.html.j2", "index.html",
        title=f"{content.NAME} — backend & AI engineering",
        description=content.CLAIM,
        active="index.html",
        cases=content.CASES,
        **content.HOME,
    )

    render(
        env, "work.html.j2", "work.html",
        title=f"Work — {content.NAME}",
        description="Case studies: backend and AI engineering projects.",
        active="work.html",
        **content.WORK,
    )

    for i, case in enumerate(content.CASES):
        next_case = content.CASES[i + 1] if i + 1 < len(content.CASES) else None
        render(
            env, "case.html.j2", f"work-{case['slug']}.html",
            title=f"{case['title']} — {content.NAME}",
            description=case["one_liner"],
            active="work.html",
            name=content.NAME,
            case=case,
            next_case=next_case,
        )

    render(
        env, "about.html.j2", "about.html",
        title=f"About — {content.NAME}",
        description="Background, coursework, and stack.",
        active="about.html",
        **content.ABOUT,
    )

    render(
        env, "contact.html.j2", "contact.html",
        title=f"Contact — {content.NAME}",
        description="Get in touch.",
        active="contact.html",
        **content.CONTACT,
    )

    # static assets (css, etc.)
    static_src = ROOT / "static"
    if static_src.exists():
        shutil.copytree(static_src, DIST_DIR / "static")

    # .nojekyll so GitHub Pages serves files as-is (no Jekyll processing)
    (DIST_DIR / ".nojekyll").write_text("", encoding="utf-8")

    print(f"\nBuilt {len(list(DIST_DIR.glob('*.html')))} pages into {DIST_DIR}/")


if __name__ == "__main__":
    build()
