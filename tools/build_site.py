#!/usr/bin/env python3
"""Build the website for the whole path.

Usage:  python3 tools/build_site.py      (run from the repository folder)
Needs:  pip install markdown pyyaml
Output: site/index.html (the path home page) and site/<project>/index.html
        for every project folder that exists. Open site/index.html in a
        browser, or let the GitHub workflow host the site folder.
"""
import html
import shutil
from pathlib import Path

import yaml

from codeclub_render import build_project

ROOT = Path(__file__).resolve().parent.parent
SITE = ROOT / "site"
STAGE_COLOURS = {"Explore": "#0faeb0", "Design": "#f2a541", "Invent": "#e8197b"}


def main():
    path = yaml.safe_load((ROOT / "path.yml").read_text(encoding="utf-8"))
    SITE.mkdir(exist_ok=True)
    headers = ROOT / "assets" / "headers"
    if headers.exists():
        shutil.copytree(headers, SITE / "assets" / "headers", dirs_exist_ok=True)

    cards = []
    for i, p in enumerate(path["projects"], 1):
        folder = ROOT / "projects" / p["folder"]
        ready = (folder / "en" / "meta.yml").exists()
        if ready:
            out = SITE / p["folder"] / "index.html"
            hero = headers / f'{p["folder"]}.png'
            build_project(folder, out, home_href="../index.html", badge=f'{p["stage"]} project {i} of {len(path["projects"])}',
                          hero=f'../assets/headers/{p["folder"]}.png' if hero.exists() else None,
                          hero_alt=p.get("header_alt", ""))
            images = folder / "en" / "images"
            if images.exists():
                shutil.copytree(images, SITE / p["folder"] / "en" / "images", dirs_exist_ok=True)
            print(f"Built {p['folder']}")
        colour = STAGE_COLOURS.get(p["stage"], "#5f6368")
        link_open = f'<a class="card" href="{p["folder"]}/index.html">' if ready else '<div class="card soon">'
        link_close = "</a>" if ready else "</div>"
        status = "" if ready else '<span class="status">Coming soon</span>'
        cards.append(
            f'{link_open}<span class="stage" style="background:{colour}">{i}. {html.escape(p["stage"])}</span>'
            f'<h2>{html.escape(p["title"])}</h2><p>{html.escape(p["blurb"])}</p>{status}{link_close}'
        )

    page = HOME.replace("{{TITLE}}", html.escape(path["title"]))
    page = page.replace("{{EDUCATORS}}", educators_section(path))
    page = page.replace("{{DESC}}", html.escape(path["description"]))
    page = page.replace("{{AUDIENCE}}", html.escape(path.get("audience", "")))
    home_hero = ROOT / "assets" / "headers" / "home.png"
    page = page.replace("{{HERO}}", f'<div class="hero"><img src="assets/headers/home.png" alt="{html.escape(path.get("header_alt", ""))}"></div>' if home_hero.exists() else "")
    page = page.replace("{{CARDS}}", "".join(cards))
    (SITE / "index.html").write_text(page, encoding="utf-8")
    (SITE / ".nojekyll").write_text("", encoding="utf-8")
    print(f"Site written to {SITE}")


def educators_section(path):
    """The section for teachers and club leaders, built from path.yml."""
    edu = path.get("educators")
    if not edu:
        return ""
    notes = "".join(f"<li>{html.escape(n)}</li>" for n in edu.get("notes", []))
    rows = []
    for i, p in enumerate(path["projects"], 1):
        if not p.get("music"):
            continue
        ready = (ROOT / "projects" / p["folder"] / "en" / "meta.yml").exists()
        colour = STAGE_COLOURS.get(p["stage"], "#5f6368")
        title = html.escape(p["title"])
        name = f'<a href="{p["folder"]}/index.html">{title}</a>' if ready else f'{title} <span class="status">Planned</span>'
        music = "".join(f"<li>{html.escape(m)}</li>" for m in p["music"])
        coding = html.escape("; ".join(p.get("coding", [])))
        rows.append(
            f'<article class="skill"><span class="stage" style="background:{colour}">{i}. {html.escape(p["stage"])}</span>'
            f'<h3>{name}</h3><h4>Music</h4><ul>{music}</ul>'
            + (f'<h4>Coding</h4><p>{coding}</p>' if coding else "")
            + "</article>"
        )
    return (
        f'<section class="edu" id="for-educators"><h2>{html.escape(edu.get("heading", "For educators"))}</h2>'
        f'<p class="intro">{html.escape(edu.get("intro", ""))}</p>'
        + (f'<ul class="notes">{notes}</ul>' if notes else "")
        + f'<div class="skills">{"".join(rows)}</div></section>'
    )


HOME = """<!DOCTYPE html>
<html lang="en-GB"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{{TITLE}}: Sonic Pi projects</title>
<style>
:root{--ink:#1d1d1f;--muted:#5f6368;--line:#e3e6ea}
*{box-sizing:border-box}
body{margin:0;font:16px/1.6 system-ui,-apple-system,"Segoe UI",Roboto,sans-serif;color:var(--ink);background:#f6f8fa}
.hero img{display:block;width:100%;height:clamp(160px,26vw,340px);object-fit:cover}
header{background:#1d1d1f;color:#fff;padding:32px 24px 40px}
header div{max-width:1100px;margin:0 auto}
header h1{margin:0;font-size:clamp(2rem,5vw,3rem);line-height:1.05}
header p{margin:12px 0 0;max-width:60ch;color:#d6d6d6;font-size:1.1rem}
.aud{display:inline-block;margin-top:16px;font-size:.85rem;border:1px solid #555;border-radius:20px;padding:2px 12px;color:#ccc}
main{max-width:1100px;margin:0 auto;padding:32px 24px}
.how{color:var(--muted);margin:0 0 24px}
.grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(min(100%,300px),1fr));gap:18px}
.card{display:block;background:#fff;border:1px solid var(--line);border-radius:10px;padding:20px;color:inherit;text-decoration:none}
a.card:hover{border-color:#0faeb0;box-shadow:0 4px 14px rgba(0,0,0,.06)}
.card h2{margin:12px 0 6px;font-size:1.3rem}.card p{margin:0;color:var(--muted)}
.stage{display:inline-block;color:#fff;font-size:.8rem;font-weight:600;border-radius:4px;padding:2px 8px}
.soon{opacity:.6}.status{display:inline-block;margin-top:12px;font-size:.8rem;color:var(--muted);border:1px dashed #b8c0c8;border-radius:4px;padding:1px 8px}
.edu{margin-top:56px;padding-top:32px;border-top:1px solid var(--line)}
.edu h2{margin:0 0 10px;font-size:1.6rem;line-height:1.2}
.edu .intro{max-width:75ch;margin:0 0 12px}
.edu .notes{margin:0 0 24px;padding-left:20px;color:var(--muted);max-width:75ch}
.skills{display:grid;grid-template-columns:repeat(auto-fill,minmax(min(100%,320px),1fr));gap:18px}
.skill{background:#fff;border:1px solid var(--line);border-radius:10px;padding:18px 20px}
.skill h3{margin:10px 0 4px;font-size:1.15rem}.skill h3 a{color:inherit}
.skill h4{margin:12px 0 4px;font-size:.8rem;text-transform:none;color:var(--muted);font-weight:600}
.skill ul{margin:0;padding-left:18px}.skill li{margin:3px 0}
.skill p{margin:0;color:var(--muted)}
footer{max-width:1100px;margin:0 auto;padding:0 24px 40px;color:var(--muted);font-size:.9rem;line-height:1.8}
footer a{color:#0faeb0}
</style></head><body>
{{HERO}}<header><div><h1>{{TITLE}}</h1><p>{{DESC}}</p><span class="aud">{{AUDIENCE}}</span></div></header>
<main><p class="how">Six projects. The first three guide you step by step, the next two let you make your own choices, and the last one is yours to invent.</p>
<div class="grid">{{CARDS}}</div>
{{EDUCATORS}}</main>
<footer>Made with <a href="https://sonic-pi.net/" target="_blank" rel="noopener">Sonic Pi</a>, the free live coding music instrument. Projects follow the Code Club 3, 2, 1, Make! format.<br>These projects were created by Robert Bilsland in collaboration with Claude, an AI assistant made by <a href="https://www.anthropic.com/" target="_blank" rel="noopener">Anthropic</a>.</footer>
</body></html>
"""

if __name__ == "__main__":
    main()
