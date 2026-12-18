#!/usr/bin/env python3
"""Render a Raspberry Pi Foundation style project folder into one HTML page.

Used by build_site.py. Reads en/meta.yml, en/step_N.md and the quiz files.
This is an approximate rendering for checking content and hosting the
projects; it is not the official Code Club projects site renderer.
"""
import html
import re
import sys
from pathlib import Path

import markdown
import yaml



# How each code block language is labelled on the page.
LANGUAGE_LABELS = {"sonic-pi": "Sonic-Pi"}


def split_header(body):
    """Split an optional '---\\nyaml\\n---' header from the start of a block."""
    m = re.match(r"\s*---\n(.*?)\n---\n?(.*)", body, re.S)
    if m:
        return yaml.safe_load(m.group(1)) or {}, m.group(2)
    return {}, body


# Sonic Pi editor colours (read from the web editor at sonic-pi.net/code.html).
SP_KEYWORDS = {"do", "end", "if", "else", "elsif", "unless", "while", "until", "true", "false", "nil",
               "def", "define", "begin", "rescue", "ensure", "then", "case", "when", "return", "and", "or",
               "not", "loop", "in", "next", "break"}
SP_TOKEN = re.compile(
    r'(?P<comment>#.*$)'
    r'|(?P<string>"(?:\\.|[^"\\])*"|\'(?:\\.|[^\'\\])*\')'
    r'|(?P<kwarg>\b[A-Za-z_]\w*:(?!:))'
    r'|(?P<symbol>(?<![\w:]):[A-Za-z_]\w*[?!]?)'
    r'|(?P<number>(?<![\w.])\d+(?:\.\d+)?\b)'
    r'|(?P<word>\b[A-Za-z_]\w*[?!]?)'
)


def highlight_sonic_pi(line):
    """Return one line of Sonic Pi code as HTML with the editor's colour classes."""
    out, pos = [], 0
    for m in SP_TOKEN.finditer(line):
        out.append(html.escape(line[pos:m.start()]))
        kind, tok = m.lastgroup, m.group()
        if kind == "word":
            out.append(f'<span class="sp-keyword">{tok}</span>' if tok in SP_KEYWORDS else html.escape(tok))
        else:
            cls = "symbol" if kind in ("kwarg", "symbol") else kind
            out.append(f'<span class="sp-{cls}">{html.escape(tok)}</span>')
        pos = m.end()
    out.append(html.escape(line[pos:]))
    return "".join(out)


def code_block(code, lang_label="", start=1, highlights=(), numbers=True, colour=True):
    rows = []
    for i, line in enumerate(code.split("\n"), start):
        cls = ' class="hl"' if i in highlights else ""
        num = f"<i>{i}</i>" if numbers else ""
        body = highlight_sonic_pi(line) if colour else html.escape(line)
        rows.append(f'<span{cls}>{num}{body or " "}</span>')
    label = f'<div class="lang">{html.escape(lang_label)}</div>' if lang_label else ""
    return f'\n<div class="code{"" if numbers else " nonum"}">{label}<pre>{"".join(rows)}</pre></div>\n'


def convert_code(text):
    def repl(m):
        meta, code = split_header(m.group(1))
        lang = meta.get("language", "")
        lang = LANGUAGE_LABELS.get(lang, lang)
        code = code.strip("\n")
        start = int(meta.get("line_number_start", 1))
        highlights = set()
        for part in str(meta.get("line_highlights", "")).replace(" ", "").split(","):
            if "-" in part:
                a, b = part.split("-")
                highlights.update(range(int(a), int(b) + 1))
            elif part:
                highlights.add(int(part))
        numbers = str(meta.get("line_numbers", True)).lower() != "false"
        colour = meta.get("language", "") in ("sonic-pi", "ruby")
        return code_block(code, lang, start, highlights, numbers, colour)

    text = re.sub(r"--- code ---\n(.*?)--- /code ---", repl, text, flags=re.S)
    # Fenced Sonic Pi code (used in quiz questions) gets the same colours, without line numbers.
    return re.sub(r"```sonic-pi\n(.*?)\n```",
                  lambda m: code_block(m.group(1), "", numbers=False), text, flags=re.S)


def convert_blocks(text):
    text = convert_code(text)

    def collapse(m):
        meta, body = split_header(m.group(1))
        title = html.escape(str(meta.get("title", "More")))
        return f'\n<details class="collapse" markdown="1"><summary>{title}</summary>\n\n{body}\n\n</details>\n'

    # Innermost collapses first so nesting works.
    pat = re.compile(r"--- collapse ---\n((?:(?!--- collapse ---).)*?)--- /collapse ---", re.S)
    while pat.search(text):
        text = pat.sub(collapse, text)

    for name in ["task", "challenge", "save", "no-print"]:
        text = re.sub(
            rf"--- {name} ---\n(.*?)--- /{name} ---",
            lambda m, n=name: f'\n<div class="{n}" markdown="1">\n\n{m.group(1)}\n\n</div>\n',
            text,
            flags=re.S,
        )
    text = re.sub(r"--- print-only ---\n.*?--- /print-only ---", "", text, flags=re.S)
    return text


def render_md(text):
    # Let Markdown work inside the raw HTML used for intros and key-term callouts.
    text = re.sub(r"<(div|p)(?![^>]*markdown=)([^>]*)>", r'<\1 markdown="1"\2>', text)
    text = convert_blocks(text)
    # Code Club files often start a list straight after a line of text.
    text = re.sub(r"(?m)^([^\n<+*\s-][^\n]*)\n([+*-] )", r"\1\n\n\2", text)
    return markdown.markdown(
        text,
        extensions=["md_in_html", "attr_list", "fenced_code", "tables"],
    )


def render_question(path, qnum):
    raw = path.read_text(encoding="utf-8")
    inner = re.search(r"--- question ---\n(.*)--- /question ---", raw, re.S).group(1)
    meta, rest = split_header(inner)
    prompt, choices = rest.split("--- choices ---", 1)
    choices = choices.split("--- /choices ---")[0]
    items = re.findall(
        r"- \((x| )\) (.*?)\n\s*--- feedback ---\n(.*?)--- /feedback ---", choices, re.S
    )
    out = [f'<div class="question"><div class="legend">{html.escape(meta.get("legend", ""))}</div>']
    out.append(render_md(prompt))
    for i, (mark, label, feedback) in enumerate(items):
        correct = "1" if mark == "x" else "0"
        out.append(
            f'<label class="choice"><input type="radio" name="q{qnum}" data-correct="{correct}"> '
            f'{markdown.markdown(label.strip())[3:-4]}</label>'
            f'<div class="feedback" hidden>{render_md(feedback.strip())}</div>'
        )
    out.append('<button class="check">Check my answer</button></div>')
    return "\n".join(out)


def build_project(project_dir, out_html, home_href=None, badge="Preview", hero=None, hero_alt=""):
    """Render one project folder (containing en/) into a single HTML page."""
    en = Path(project_dir) / "en"
    meta = yaml.safe_load((en / "meta.yml").read_text(encoding="utf-8"))
    steps = []
    for n, step in enumerate(meta["steps"], 1):
        path = en / f"step_{n}.md"
        if not path.exists():
            print(f"Warning: {path} is missing", file=sys.stderr)
            continue
        body = render_md(path.read_text(encoding="utf-8"))
        quiz = step.get("knowledge_quiz")
        if quiz:
            qdir = en / quiz["path"]
            for q in range(1, int(quiz["questions"]) + 1):
                body += render_question(qdir / f"question_{q}.md", q)
        steps.append((step["title"], body))

    def fix_images(s):
        return s.replace('src="images/', 'src="en/images/')

    nav = "".join(
        f'<li><a href="#" data-step="{i}">{i + 1}. {html.escape(t)}</a></li>' for i, (t, _) in enumerate(steps)
    )
    sections = "".join(
        f'<section class="step" id="step-{i}">{fix_images(b)}</section>' for i, (_, b) in enumerate(steps)
    )
    home = f'<a class="home" href="{home_href}">&larr; All projects</a>' if home_href else ""
    page = TEMPLATE.replace("{{TITLE}}", html.escape(meta["title"]))
    page = page.replace("{{DESC}}", html.escape(str(meta.get("description", "")).strip()))
    page = page.replace("{{HOME}}", home).replace("{{BADGE}}", html.escape(badge))
    hero_html = f'<div class="hero"><img src="{hero}" alt="{html.escape(hero_alt)}"></div>' if hero else ""
    page = page.replace("{{HERO}}", hero_html)
    page = page.replace("{{NAV}}", nav).replace("{{SECTIONS}}", sections)
    Path(out_html).parent.mkdir(parents=True, exist_ok=True)
    Path(out_html).write_text(page, encoding="utf-8")
    return meta


TEMPLATE = """<!DOCTYPE html>
<html lang="en-GB"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{{TITLE}} (preview)</title>
<style>
:root{--teal:#0faeb0;--ink:#1d1d1f;--muted:#5f6368;--line:#e3e6ea;--bg:#f6f8fa}
*{box-sizing:border-box}
body{margin:0;font:16px/1.6 system-ui,-apple-system,"Segoe UI",Roboto,sans-serif;color:var(--ink);background:var(--bg)}
.hero img{display:block;width:100%;height:clamp(140px,22vw,280px);object-fit:cover}
header{background:#fff;border-bottom:1px solid var(--line);padding:16px 24px}
header h1{margin:0;font-size:1.4rem}header p{margin:4px 0 0;color:var(--muted)}
.home{display:inline-block;margin-bottom:6px;color:var(--teal);text-decoration:none;font-size:.9rem}
.badge{display:inline-block;font-size:.75rem;background:#fff3cd;border:1px solid #f0d58a;border-radius:4px;padding:1px 6px;margin-left:8px;vertical-align:middle}
.wrap{display:flex;gap:24px;max-width:1100px;margin:0 auto;padding:24px}
nav{flex:0 0 240px}nav ol{list-style:none;margin:0;padding:0;position:sticky;top:16px}
nav a{display:block;padding:8px 12px;border-radius:6px;color:var(--ink);text-decoration:none;font-size:.95rem}
nav a:hover{background:#e9eef2}nav a.active{background:var(--teal);color:#fff}
main{flex:1;min-width:0;background:#fff;border:1px solid var(--line);border-radius:10px;padding:24px 32px}
.step{display:none}.step.active{display:block}
h2{margin-top:0;font-size:1.6rem}h3{margin-top:1.6em}
img{max-width:100%;border-radius:6px}
.missing{display:inline-flex;align-items:center;justify-content:center;width:300px;min-height:140px;padding:12px;background:repeating-linear-gradient(45deg,#f2f4f6,#f2f4f6 10px,#e9edf0 10px,#e9edf0 20px);border:1px dashed #b8c0c8;color:var(--muted);font-size:.85rem;text-align:center}
.task{position:relative;border:1px solid var(--line);border-left:6px solid var(--teal);border-radius:6px;padding:4px 16px 4px 48px;margin:16px 0}
.task::before{content:"";position:absolute;left:14px;top:18px;width:18px;height:18px;border:2px solid var(--teal);border-radius:4px;cursor:pointer;background:#fff}
.task.done::before{background:var(--teal);box-shadow:inset 0 0 0 3px #fff}
.challenge{border:2px dashed #f2a541;background:#fffaf2;border-radius:8px;padding:4px 16px;margin:16px 0}
details.collapse{border:1px solid var(--line);border-radius:6px;margin:12px 0;background:#fafbfc}
details.collapse summary{cursor:pointer;padding:10px 14px;font-weight:600;color:var(--teal)}
details.collapse>*:not(summary){margin-left:14px;margin-right:14px}
.code{margin:12px 0;border-radius:8px;overflow:hidden;border:1px solid #e3e6ea;background:#fff}
.code .lang{font-size:.75rem;color:#5f6368;padding:4px 12px;border-bottom:1px solid #e3e6ea;background:#f6f8fa}
.code pre{margin:0;padding:10px 0;overflow-x:auto;color:#5e5e5e;font:15px/1.7 Hack,"Cascadia Mono","SF Mono",Menlo,Consolas,"Liberation Mono",monospace}
.code pre span{display:block;padding:0 14px}.code pre span.hl{background:#fff4d6;box-shadow:inset 4px 0 0 #ff8c00}
.code pre span span{display:inline;padding:0;background:none;box-shadow:none}
.code pre i{display:inline-block;width:2.2em;color:#d3d3d3;font-style:normal;user-select:none}
.sp-comment{font-style:italic;color:#5e5e5e}.sp-number{color:#0070e0}.sp-symbol{color:#ff1493}
.sp-keyword{color:#ff8c00}.sp-string{color:#61ce3c}
main>section pre:not(.code pre){background:#f6f8fa;color:#3c4043;border:1px solid #e3e6ea;padding:10px 14px;border-radius:6px;overflow-x:auto}main pre code{background:none;padding:0;color:inherit}
code{background:#eef1f4;padding:1px 5px;border-radius:4px;font-size:.92em}
table{border-collapse:collapse;margin:12px 0}td,th{border:1px solid var(--line);padding:4px 10px}
.question{border:1px solid var(--line);border-radius:8px;padding:12px 18px;margin:18px 0}
.legend{font-weight:700;color:var(--teal)}
.choice{display:block;padding:6px 8px;border-radius:6px;cursor:pointer}.choice:hover{background:#f2f5f7}
.feedback{margin:4px 0 8px 28px;padding:6px 12px;border-radius:6px;font-size:.95rem}
.feedback.right{background:#e6f6ec;border-left:4px solid #2e9e5b}.feedback.wrong{background:#fdecec;border-left:4px solid #d64545}
button{font:inherit;background:var(--teal);color:#fff;border:0;border-radius:6px;padding:8px 16px;cursor:pointer;margin-top:8px}
.pager{display:flex;justify-content:space-between;margin-top:32px;border-top:1px solid var(--line);padding-top:16px}
.pager button[disabled]{opacity:.35;cursor:default}
@media (max-width:760px){.wrap{flex-direction:column}nav{flex:none}nav ol{position:static}main{padding:18px}}
</style></head><body>
{{HERO}}<header>{{HOME}}<h1>{{TITLE}}<span class="badge">{{BADGE}}</span></h1><p>{{DESC}}</p></header>
<div class="wrap"><nav><ol>{{NAV}}</ol></nav>
<main>{{SECTIONS}}
<div class="pager"><button id="prev">Previous</button><button id="next">Next step</button></div></main></div>
<script>
const steps=[...document.querySelectorAll('.step')],links=[...document.querySelectorAll('nav a')];
let cur=0;
function show(i){cur=Math.max(0,Math.min(steps.length-1,i));
steps.forEach((s,k)=>s.classList.toggle('active',k===cur));
links.forEach((a,k)=>a.classList.toggle('active',k===cur));
document.getElementById('prev').disabled=cur===0;document.getElementById('next').disabled=cur===steps.length-1;
try{history.replaceState(null,'','#step-'+(cur+1))}catch(e){}window.scrollTo(0,0)}
links.forEach((a,k)=>a.addEventListener('click',e=>{e.preventDefault();show(k)}));
document.getElementById('prev').onclick=()=>show(cur-1);document.getElementById('next').onclick=()=>show(cur+1);
document.querySelectorAll('.task').forEach(t=>t.addEventListener('click',e=>{if(e.offsetX<40)t.classList.toggle('done')}));
document.querySelectorAll('img').forEach(img=>img.addEventListener('error',()=>{
const ph=document.createElement('span');ph.className='missing';ph.textContent='Image to create: '+img.getAttribute('src').split('/').pop()+'. '+img.alt;
img.replaceWith(ph)}));
document.querySelectorAll('.question').forEach(q=>q.querySelector('.check').addEventListener('click',()=>{
q.querySelectorAll('.feedback').forEach(f=>f.hidden=true);
const pick=q.querySelector('input:checked');if(!pick)return;
const fb=pick.closest('label').nextElementSibling;fb.hidden=false;
fb.className='feedback '+(pick.dataset.correct==='1'?'right':'wrong')}));
const m=location.hash.match(/step-(\\d+)/);show(m?parseInt(m[1])-1:0);
</script></body></html>
"""

