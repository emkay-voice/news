"""Builds the paper: _posts/*.md and _drafts/*.md -> _site/.

An issue is Markdown with front matter:
  title, excerpt, date, number, month    hello: what Emkay says on the front page
  photo: a picture in static/img, or icon: a skill's icon and color: the colour behind it
  button: "Open Emkay | https://app.emkay.ai/"    article: a file in articles/ for Thinking out loud
  shelf: [{skill, name, say}] for Fresh in the store
The text before the first ## is the lead. The first ## tells it in full. In "New this month" each ### is a story, with lines
right under the headline (tag, icon and color or picture and alt, wide, say, face) and then its text. "#### How it works" and
"#### Under the hood" are the two deeper layers. In the lead, *** puts what follows in the second column.
A file in _drafts/ is a proof: built as proof-<name>.html, which nothing links to and search engines are asked to leave out.
"""
import json
import re
import shutil
import sys
from datetime import date, datetime, timezone
from email.utils import format_datetime
from html import escape
from pathlib import Path

import markdown
import nh3
import yaml

ROOT = Path(__file__).resolve().parent.parent
FACES = json.loads((ROOT / "data/faces.json").read_text())
HOW, HOOD = "How it works", "Under the hood"
KEYS = "tag|icon|color|picture|alt|wide|say|face"


def load(path):
    _, front, body = path.read_text().split("---\n", 2)
    post = yaml.safe_load(front) or {}
    day = post["date"] if isinstance(post["date"], date) else date.fromisoformat(str(post["date"])[:10])
    return {**post, "day": day, "slug": path.stem, "body": body.strip()}


def html(text):
    raw = markdown.markdown(text, extensions=["fenced_code", "sane_lists", "smarty"])
    return nh3.clean(raw, tags=nh3.ALLOWED_TAGS - {"img", "map", "area"}, url_schemes={"https", "mailto"}, link_rel="noopener")


def inline(text):
    return re.sub(r"^<p>|</p>$", "", html(text).strip())


def face(name, css=""):
    return f'<svg class="face {css}" viewBox="0 0 200 200" aria-hidden="true">{FACES.get(name, FACES["speaking"])}</svg>'


def image(name):
    return f"img/{re.sub(r'[^A-Za-z0-9._-]', '', str(name))}"


def paint(color):
    return color if re.fullmatch(r"#[0-9A-Fa-f]{6}", str(color or "")) else "#05070a"


def meta(text):
    """The lines of settings at the top of a story, and the rest of it."""
    found, lines = {}, text.strip().split("\n")
    while lines and (m := re.fullmatch(rf"({KEYS}): (.*)", lines[0])):
        found[m[1]] = m[2].strip()
        lines.pop(0)
    return found, "\n".join(lines).strip()


def layers(text):
    parts = re.split(rf"^#### ({HOW}|{HOOD})\s*$", text, flags=re.M)
    return parts[0].strip(), dict(zip(parts[1::2], (p.strip() for p in parts[2::2])))


def deep(more):
    return "".join(f'<details class="{css}"><summary>{name}</summary><div>{html(more[name])}</div></details>' for name, css in ((HOW, "how"), (HOOD, "hood")) if more.get(name))


def say(found):
    return f'<p class="say">{face(found.get("face", "speaking"))}<span>“{escape(found["say"])}”</span></p>' if found.get("say") else ""


def story(text):
    head, _, body = text.partition("\n")
    found, body = meta(body)
    first, more = layers(body)
    if found.get("picture"):
        pic = f'<img src="{image(found["picture"])}" alt="{escape(found.get("alt", ""))}" loading="lazy">'
    else:
        pic = f'<img class="ic" src="{image(found.get("icon", "") + ".png")}" alt="" width="192" height="192" loading="lazy">'
    return (f'<article class="{"wide" if found.get("wide") else ""}"><div class="pic" style="background:{paint(found.get("color"))}">{pic}</div><div class="txt">'
            f'<p class="tag">{escape(found.get("tag", ""))}</p><h3>{inline(head)}</h3>{html(first)}{say(found)}{deep(more)}</div></article>')


def article(name):
    """(title, what it is about, text) of a long article."""
    title, about, body = (ROOT / "articles" / f"{re.sub(r'[^a-z0-9-]', '', name)}.md").read_text().split("\n\n", 2)
    return title.lstrip("# "), about.strip("*"), body


def essay(name):
    title, about, body = article(name)
    first, _, rest = html(body).partition("<h2>")
    minutes = max(1, round(len(body.split()) / 220))
    return (f'<section class="band think" id="think"><div class="in"><div class="side"><p class="kind">Thinking out loud</p><h2>{inline(title)}</h2>'
            f'<p>{inline(about)}</p></div><div class="essay">{first}<details><summary>Read it all, {minutes} minutes</summary><div><h2>{rest}</div></details></div></div></section>')


def shelf(post):
    items = "".join(f'<li><img src="{image(s["skill"] + ".png")}" alt="" width="192" height="192" loading="lazy"><b>{escape(s["name"])}</b><span>“{escape(s["say"])}”</span></li>'
                    for s in post.get("shelf") or [])
    return (f'<section class="band" id="store"><div class="in"><h2>Fresh in the store</h2><p class="under">Say what is under the icon once you have them, or go and look in the '
            f'<a href="https://store.emkay.ai/">Emkay Store</a>.</p><ul class="shelf" tabindex="0" aria-label="New skills">{items}</ul></div></section>') if items else ""


def content(post):
    top, *parts = re.split(r"^## ", post["body"], flags=re.M)
    button = [b.strip() for b in str(post.get("button", "Open Emkay | https://app.emkay.ai/")).split("|")]
    picture = (f'<div class="photo" style="background-image:url({image(post["photo"])})">' if post.get("photo") else
               f'<div class="photo plain" style="background-color:{paint(post.get("color"))}"><img src="{image(str(post.get("icon")) + ".png")}" alt="" width="192" height="192">')
    small = " · ".join(str(x) for x in (post.get("number"), post.get("month"), "What your voice assistant learned") if x)
    out = [f'<header class="top"><div class="words"><div class="name">{face("happy", "live")}<div>Emkay Out Loud<small>{escape(small)}</small></div></div>'
           f'<div class="lead"><h1>{inline(post["title"])}</h1>{html(top)}<a class="btn" href="{escape(button[-1])}">{escape(button[0])}</a><a href="#lead">Read how</a></div></div>'
           f'{picture}<p class="hello">{escape(post.get("hello", ""))}</p></div></header>',
           '<nav class="depth" aria-label="How deep"><div class="in"><span id="d">How deep do you want to go?</span><div class="seg" role="group" aria-labelledby="d">'
           + "".join(f'<button type="button" id="d{n}" aria-pressed="{"true" if n == 1 else "false"}">{t}</button>' for n, t in enumerate(("Try it", HOW, HOOD), 1)) + "</div></div></nav>"]
    last, tail = [], {}
    for n, part in enumerate(parts):
        head, _, body = part.partition("\n")
        name = head.strip()
        if n == 0 and name != "New this month":
            found, body = meta(body)
            first, more = layers(body)
            left, _, right = first.partition("\n***\n")
            out.append(f'<section class="band" id="lead"><div class="in old"><div><h2>{inline(name)}</h2>{html(left)}{say(found)}</div><div>{html(right)}{deep(more)}</div></div></section>')
        elif name == "New this month":
            out.append(f'<section class="band" id="new"><div class="in"><h2>{name}</h2><div class="grid">{"".join(story(s) for s in re.split(r"^### ", body, flags=re.M)[1:])}</div></div></section>')
            if post.get("article"):
                out.append(essay(post["article"]))
        elif name.startswith("From OpenVoiceOS"):
            items = "".join(f"<li><h3>{inline(i.partition(chr(10))[0])}</h3>{html(i.partition(chr(10))[2])}</li>" for i in re.split(r"^### ", body, flags=re.M)[1:])
            tail["ovos"] = (f'<section class="band ovos" id="ovos"><div class="in"><div><h2>{name}</h2><p>Emkay is built on OpenVoiceOS. When something gets better there, it gets better here too. These are '
                            f'in Emkay or on their way.</p><p>For the full story, read our sister paper, <a href="https://emkay.ai/nugget/">OVOS Klondike Nugget</a>.</p></div><ul>{items}</ul></div></section>')
        elif name == "From you":
            tail["you"] = (f'<section class="band you" id="you"><div class="in"><div><h2>{name}</h2>{html(body)}</div><div><p>Where does your Emkay live? '
                           '<a href="https://github.com/orgs/emkay-voice/discussions/68">Show us</a>, and it may end up here.</p></div></div></section>')
        else:
            last.append(f"<div><h2>{inline(name)}</h2>{html(body)}</div>")
    out += [tail.get("ovos", ""), shelf(post), tail.get("you", "")]
    if last:
        out.append(f'<section class="band quiet" id="more"><div class="in two">{"".join(last)}</div></section>')
    return "".join(out)


def page(site, title, body, about="", path="", proof=""):
    full, about = f"{title} – {site['title']}" if title else site["title"], escape(about or site["description"])
    links = " · ".join(f'<a href="{escape(u)}">{escape(n)}</a>' for n, u in site["links"].items())
    return f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{escape(full)}</title>
{'<meta name="robots" content="noindex">' if proof else ""}<meta name="description" content="{about}"><link rel="canonical" href="{site['url']}{path}"><link rel="icon" href="icon.png">
<meta property="og:title" content="{escape(full)}"><meta property="og:description" content="{about}"><meta property="og:url" content="{site['url']}{path}"><meta property="og:image" content="{site['url']}icon.png">
<link rel="alternate" type="application/rss+xml" title="{escape(site['title'])}" href="feed.xml"><link rel="stylesheet" href="style.css"></head><body>{proof}
<main>{body}</main>
<footer class="band"><div class="in">{face("wink")}<div><h2>That’s it from me!</h2><p>Emkay Out Loud is written by AI from code and data, and read by a human before it comes out.
Did we get something wrong, or do you have an idea? <a href="{escape(site['tell'])}">Tell us</a>.</p><p><a href="archive.html">Earlier issues</a> · <a href="feed.xml">RSS</a> · {links}</p></div></div></footer>
<script src="paper.js" defer></script></body></html>
"""


def feed(site, every):
    when = lambda d: format_datetime(datetime(d.year, d.month, d.day, 6, tzinfo=timezone.utc))
    items = "".join(f"<item><title>{escape(p['title'])}</title><link>{site['url']}{p['slug']}.html</link><guid>{site['url']}{p['slug']}.html</guid><pubDate>{when(p['day'])}</pubDate>"
                    f"<description>{escape(p.get('excerpt', ''))}</description></item>" for p in every[:30])
    return (f'<?xml version="1.0" encoding="utf-8"?>\n<rss version="2.0"><channel><title>{escape(site["title"])}</title><link>{site["url"]}</link>'
            f'<description>{escape(site["description"])}</description><language>en</language>{items}</channel></rss>\n')


def build(root=ROOT, out=None):
    site, out = yaml.safe_load((root / "site.yaml").read_text()), out or root / "_site"
    every = sorted((load(p) for p in (root / "_posts").glob("*.md")), key=lambda p: p["day"], reverse=True)
    shutil.rmtree(out, ignore_errors=True)
    shutil.copytree(ROOT / "static", out)
    shutil.copy(ROOT / "icon.png", out)

    def paper(p, path, proof=""):
        (out / path).write_text(page(site, p["title"], content(p), p.get("excerpt", ""), path, proof))
        (out / path.replace(".html", ".json")).write_text(json.dumps(spoken.spoken(p, site, path), ensure_ascii=False, indent=1))

    for p in every:
        paper(p, f"{p['slug']}.html")
    for path in sorted((root / "_drafts").glob("*.md")):
        kind = "Trial: written to try the writer, and never printed" if path.stem.startswith("trial-") else "Proof: not printed yet"
        by = load(path).get("written_by")
        paper(load(path), f"proof-{path.stem}.html", f'<p class="proof"><b>{kind}</b>{f" · {escape(by)}" if by else ""} · <a href="{site["repo"]}/edit/main/_drafts/{path.name}">Correct it on GitHub</a></p>')
    if every:
        paper(every[0], "index.html")
    else:
        (out / "index.html").write_text(page(site, "", '<section class="band"><div class="in"><h1>The first issue is on its way</h1><p>Come back soon.</p></div></section>', proof=" "))
    rows = "".join(f'<li><a href="{p["slug"]}.html">{escape(p["title"])}</a> – {p["day"].day} {p["day"]:%B %Y}</li>' for p in every) or "<li>None yet</li>"
    (out / "archive.html").write_text(page(site, "Earlier issues", f'<section class="band"><div class="in"><h1>Earlier issues</h1><ul>{rows}</ul></div></section>', path="archive.html"))
    (out / "feed.xml").write_text(feed(site, every))
    (out / "issues.json").write_text(json.dumps({"issues": [spoken.summary(p, site, f"{p['slug']}.html") for p in every]}, ensure_ascii=False, indent=1))
    return every


import spoken  # noqa: E402 - it uses the functions above

if __name__ == "__main__":
    build()
    print(*sorted(p.name for p in (ROOT / "_site").glob("*.html")), file=sys.stderr)
