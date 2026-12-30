"""Builds the paper: _posts/*.md and _drafts/*.md -> _site/.

An issue is Markdown with front matter:
  title, excerpt, date, number, month    hello: what Emkay says on the front page
  photo: a picture in static/img, or icon: a skill's icon and color: the colour behind it
  button: "Open Emkay | https://app.emkay.ai/"    article: a file in articles/ for Thinking out loud
  shelf: [{skill, name, say}] for Fresh in the store
  stories: [12, 7] and egg: [15]: files in stories/, the first one is the front page and gives the title. A printed issue holds the texts itself.
Without them: the text before the first ## is the lead. The first ## tells it in full. In "New this month" each ### is a story, with lines
right under the headline (tag, icon and color or picture and alt, wide, say, face) and then its text. "#### How it works" and
"#### Under the hood" are the two deeper layers, folded until somebody opens them. The page begins with a list of what is in it.
A file in _drafts/ is a proof: built as proof-<name>.html, which nothing links to and search engines are asked to leave out.
"""
import hashlib
import json
import re
import shutil
import sys
from datetime import date, datetime, timezone
from email.utils import format_datetime
from html import escape
from pathlib import Path
from urllib.parse import quote

import markdown
import nh3
import yaml

ROOT = Path(__file__).resolve().parent.parent
FACES = json.loads((ROOT / "data/faces.json").read_text())
HOW, HOOD, EGG = "How it works", "Under the hood", "News from the egg"
KEYS = "tag|icon|color|picture|screen|view|alt|view_alt|wide|say|face"


def teaser(text):
    """The first two sentences, for the cover. A question is not left hanging at the end."""
    first = re.split(r"(?<=[.?!])\s+", " ".join(text.split()))
    return " ".join(first[:3] if len(first) > 2 and first[1].endswith("?") else first[:2])


def gathered(post, body, root):
    """The paper with its stories in it. The first one is the front page."""
    ids = [str(i) for i in post["stories"]]
    texts = [(root / f"stories/{i}.md").read_text().strip() for i in ids]
    title, lead = stories.parts(texts[0])
    found, text = meta(lead)
    first = layers(text)[0]
    egg = "".join(f"\n\n{(root / f'stories/{i}.md').read_text().strip()}" for i in post.get("egg") or [])
    small = re.search(rf"^## {EGG}\n(.*?)(?=^## |\Z)", body, re.M | re.S)
    rest = body.replace(small[0], "") if small else body
    if egg or small:
        egg = f"\n\n## {EGG}{egg}\n\n{small[1].strip() if small else ''}"
    return ({"title": title, "excerpt": " ".join(first.split()), "icon": found.get("icon"), "color": found.get("color"), **post, "ids": ids, "big": len(post.get("egg") or [])},
            f"{teaser(first)}\n\n## {title}\n{lead}" + ("\n\n## New this month\n\n" + "\n\n".join(texts[1:]) if texts[1:] else "") + f"{egg}\n\n{rest.strip()}")


def load(path, chosen=None):
    """An issue. chosen: what the board says is in it, which goes before what stands in the file."""
    _, front, body = path.read_text().split("---\n", 2)
    return whole(yaml.safe_load(front) or {}, body, path.stem, path.parent.parent, chosen)


def whole(post, body, slug, root, chosen=None):
    if chosen is not None:
        lead = [str(i) for i in post.get("stories") or []][:1]
        post = {**{k: v for k, v in post.items() if k not in ("stories", "egg", "article")}, **chosen}
        if str(post.get("photo", "")).endswith("-front.jpg") and lead != post["stories"][:1]:
            post["photo"] = "phone.jpg"         # that one shows another story
    if post.get("stories"):
        post, body = gathered(post, body, root)
    day = post["date"] if isinstance(post["date"], date) else date.fromisoformat(str(post["date"])[:10])
    return {**post, "day": day, "slug": slug, "body": body.strip()}


def html(text):
    raw = markdown.markdown(text, extensions=["fenced_code", "sane_lists", "smarty"])
    return nh3.clean(raw, tags=nh3.ALLOWED_TAGS - {"img", "map", "area"}, url_schemes={"https", "mailto"}, link_rel="noopener")


def inline(text):
    return re.sub(r"^<p>|</p>$", "", html(text).strip())


def face(name, css=""):
    return f'<svg class="face {css}" viewBox="0 0 200 200" aria-hidden="true">{FACES.get(name, FACES["speaking"])}</svg>'


def image(name):
    return f"img/{re.sub(r'[^A-Za-z0-9._-]', '', str(name))}"


def icon(name):
    """A skill's icon, or Emkay's own when we have none."""
    path = image(f"{name}.png")
    return path if (ROOT / "static" / path).exists() else "icon.png"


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


def minutes(text):
    n = max(1, round(len(text.split()) / 200))
    return f"{n} minute{'' if n == 1 else 's'}"


def fold(name, text, css=""):
    """A part that opens where it stands. It says so, and how long it takes to read."""
    return (f'<details class="fold {css}"><summary><b>{name}</b><span><i class="shut">Unfold</i><i class="open">Fold up</i> · {minutes(text)}</span></summary>'
            f'<div>{html(text)}</div></details>')


def deep(more):
    return "".join(fold(name, more[name], css) for name, css in ((HOW, "how"), (HOOD, "hood")) if more.get(name))


def say(found):
    return f'<p class="say">{face(found.get("face", "speaking"))}<span>“{escape(found["say"])}”</span></p>' if found.get("say") else ""


def wrong(post, where, title=""):
    """The link in a proof to an issue that says what to put right, with the place filled in."""
    n = re.search(r"story (\d+)$", where)
    ids = post.get("ids") or []
    if n and int(n[1]) <= len(ids) and ids[int(n[1]) - 1].isdigit():
        return f"{post['fix'].split('/new?')[0]}/{ids[int(n[1]) - 1]}"
    return f'{post["fix"]}&title={quote(f"{where}: {title}" if title else f"{where}: ")}&where={quote(where)}'


def story(number, title, body, post):
    """One story: its number, a picture, what one can do, and the two deeper layers under it."""
    found, body = meta(body)
    first, more = layers(body)
    first = re.sub(r"^\*\*\*$", "", first, flags=re.M)
    if found.get("screen"):         # a screenshot of Emkay on a phone, upright
        pic = f'<img class="screen" src="{image(found["screen"])}" alt="{escape(found.get("alt", ""))}" width="390" height="844" loading="lazy">'
    elif found.get("picture"):
        pic = f'<img class="big" src="{image(found["picture"])}" alt="{escape(found.get("alt", ""))}" loading="lazy">'
    elif found.get("icon"):
        pic = f'<img src="{icon(found["icon"])}" alt="" width="192" height="192" loading="lazy">'
    else:
        pic = ""
    # the icon stands by the headline when a picture has taken its place: it is what one looks for in the store
    small = f'<img class="mark" src="{icon(found["icon"])}" alt="" width="64" height="64">' if found.get("icon") and (found.get("screen") or found.get("picture")) else ""
    # never wider than the text; a click shows it as large as it is
    view = f'<a class="view" href="{image(found["view"])}"><img src="{image(found["view"])}" alt="{escape(found.get("view_alt", ""))}" loading="lazy"></a>' if found.get("view") else ""
    name = str(found.get("icon", ""))
    shop = f'<a href="https://store.emkay.ai/?skill={name}">Find it in the store</a> · ' if re.fullmatch(r"ovos-skill-[a-z0-9-]+", name) else ""
    fix = f' · <a href="{escape(wrong(post, f"{post['slug']}, story {number}", " ".join(title.split())))}">Something wrong here?</a>' if post.get("fix") else ""
    return (f'<article id="s{number}" class="{"" if pic else "bare"}"><div class="pic">{pic}</div><div class="txt"><p class="tag">{number}{f" · {escape(found["tag"])}" if found.get("tag") else ""}</p>'
            f'<div class="head">{small}<h2>{inline(title)}</h2></div><div class="try">{html(first)}</div>{say(found)}{view}{deep(more)}<p class="up">{shop}<a href="#contents">↑ What is in this issue</a>{fix}</p></div></article>')


def article(name):
    """(title, what it is about, text) of a long article."""
    title, about, body = (ROOT / "articles" / f"{re.sub(r'[^a-z0-9-]', '', name)}.md").read_text().split("\n\n", 2)
    return title.lstrip("# "), about.strip("*"), body


def essay(name):
    title, about, body = article(name)
    first, mark, rest = body.partition("\n## ")
    return (f'<section class="band think" id="think"><div class="in"><div class="side"><p class="kind">Thinking out loud</p><h2>{inline(title)}</h2>'
            f'<p>{inline(about)}</p></div><div class="essay">{html(first)}{fold("The rest of the article", mark + rest) if mark else ""}</div></div></section>')


def shelf(post):
    items = "".join(f'<li><img src="{icon(s["skill"])}" alt="" width="192" height="192" loading="lazy"><b>{escape(s["name"])}</b><span>“{escape(s["say"])}”</span></li>'
                    for s in post.get("shelf") or [])
    return (f'<section class="band" id="store"><div class="in"><h2>Fresh in the store</h2><p class="under">Say what is under the icon once you have them, or go and look in the '
            f'<a href="https://store.emkay.ai/">Emkay Store</a>.</p><ul class="shelf" tabindex="0" aria-label="New skills">{items}</ul></div></section>') if items else ""


def content(post):
    top, *parts = re.split(r"^## ", post["body"], flags=re.M)
    button = [b.strip() for b in str(post.get("button", "Open Emkay | https://app.emkay.ai/")).split("|")]
    picture = (f'<div class="photo" style="background-image:url({image(post["photo"])})">' if post.get("photo") else
               f'<div class="photo plain" style="background-color:{paint(post.get("color"))}"><img src="{icon(post.get("icon"))}" alt="" width="192" height="192">')
    small = " · ".join(str(x) for x in (post.get("number"), post.get("month"), "What your voice assistant learned") if x)
    told, listed, last, tail, more = [], [], [], {}, []
    for n, part in enumerate(parts):
        head, _, body = part.partition("\n")
        name = head.strip()
        if n == 0 and name != "New this month":
            told.append(story(1, name, body, post))
            listed.append((1, post["title"], "On the front page"))
        elif name == "New this month":
            for text in re.split(r"^### ", body, flags=re.M)[1:]:
                title, _, inside = text.partition("\n")
                listed.append((len(told) + 1, title, meta(inside)[0].get("tag", "")))
                told.append(story(len(told) + 1, title, inside, post))
        elif name == EGG:
            items = "".join(f"<li{' class=big' if k < post.get('big', 0) else ''}><h3>{inline(i.partition(chr(10))[0])}</h3>{html(i.partition(chr(10))[2])}</li>" for k, i in enumerate(re.split(r"^### ", body, flags=re.M)[1:]))
            tail["ovos"] = (f'<section class="band ovos" id="ovos"><div class="in"><div><h2>{name}</h2><p>Emkay is built on OpenVoiceOS, an open voice assistant with an egg for a logo. When something gets better there, it gets '
                            f'better here too.</p><p>For the full story, read our sister paper, <a href="https://emkay.ai/nugget/">OVOS Klondike Nugget</a>.</p></div><ul>{items}</ul></div></section>')
        elif name == "From you":
            tail["you"] = (f'<section class="band you" id="you"><div class="in"><div><h2>{name}</h2>{html(body)}</div><div><p>Where does your Emkay live? '
                           '<a href="https://github.com/orgs/emkay-voice/discussions/68">Show us</a>, and it may end up here.</p></div></div></section>')
        else:
            last.append((name, f"<div><h2>{inline(name)}</h2>{html(body)}</div>"))
    if post.get("article"):
        more.append(("think", f"Thinking out loud: {article(post['article'])[0]}"))
    more += [("ovos", EGG)] * ("ovos" in tail) + [("store", "Fresh in the store")] * bool(post.get("shelf")) + [("you", "From you")] * ("you" in tail)
    more += [("more", " and ".join(name for name, _ in last))] * bool(last)
    contents = (f'<nav class="band" id="contents" aria-labelledby="c"><div class="in"><h2 id="c">What is in this issue</h2><ol>'
                + "".join(f'<li><a href="#s{n}"><b>{n}</b><span>{inline(title)}<small>{escape(tag)}</small></span></a></li>' for n, title, tag in listed) + "</ol><p>And after the stories: "
                + ", ".join(f'<a href="#{to}">{escape(name)}</a>' for to, name in more) + '.</p><p class="key">Every story starts with what you can do. How it works and what is under the hood are folded away below it. '
                'They open on this page. A link with ↗ takes you somewhere else.</p><button type="button" id="all" hidden>Unfold everything</button></div></nav>')
    return (f'<header class="top"><div class="words"><div class="name">{face("happy", "live")}<div>Emkay Out Loud<small>{escape(small)}</small></div></div>'
            f'<div class="lead"><h1>{inline(post["title"])}</h1>{html(top)}<a class="btn" href="{escape(button[-1])}">{escape(button[0])}</a><a href="#s1">Read the story</a></div></div>'
            f'{picture}<p class="hello">{escape(post.get("hello", ""))}</p></div></header>{contents}<section class="stories">{"".join(told)}</section>'
            + (essay(post["article"]) if post.get("article") else "") + tail.get("ovos", "") + shelf(post) + tail.get("you", "")
            + (f'<section class="band quiet" id="more"><div class="in two">{"".join(d for _, d in last)}</div></section>' if last else ""))


def fresh(page):
    """A picture that was changed gets a new address, so nobody sees the old one from their browser's memory."""
    def mark(m):
        path = ROOT / "static" / m[2]
        return f"{m[1]}{m[2]}?{hashlib.sha256(path.read_bytes()).hexdigest()[:8]}" if path.exists() else m[0]
    return re.sub(r'(src="|url\()(img/[\w.-]+)', mark, page)


def page(site, title, body, about="", path="", proof=""):
    full, about = f"{title} – {site['title']}" if title else site["title"], escape(about or site["description"])
    links = " · ".join(f'<a href="{escape(u)}">{escape(n)}</a>' for n, u in site["links"].items())
    return f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{escape(full)}</title>
{'<meta name="robots" content="noindex">' if proof else ""}<meta name="description" content="{about}"><link rel="canonical" href="{site['url']}{path}"><link rel="icon" href="icon.png">
<meta property="og:title" content="{escape(full)}"><meta property="og:description" content="{about}"><meta property="og:url" content="{site['url']}{path}"><meta property="og:image" content="{site['url']}icon.png">
<link rel="alternate" type="application/rss+xml" title="{escape(site['title'])}" href="feed.xml"><link rel="stylesheet" href="style.css"></head><body>{proof}
<main>{fresh(body)}</main>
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


def planned(root=ROOT, ask=None):
    """What the board has under This issue and Next issue: [{name, chosen: for load(), waiting: [(number, title)] that have no text yet}]."""
    import collect
    rows, coming = collect.board(ask or collect.get)
    out = []
    for n in (coming, coming + 1) if coming else ():
        here = [i for number, i in rows if number == n]
        written = [i for i in here if stories.find(i["number"], root)]
        eggs = [str(i["number"]) for i in written if "egg" in {x["name"] for x in i["labels"]}]
        long = [str(i["number"]) for i in written if (root / f"articles/{i['number']}.md").exists()]
        chosen = {"stories": [i for i in (str(w["number"]) for w in written) if i not in eggs + long], **({"egg": eggs} if eggs else {}), **({"article": long[0]} if long else {})}
        out.append({"name": f"issue-{n}", "chosen": chosen, "waiting": [(i["number"], i["title"]) for i in here if i not in written]})
    return out


def build(root=ROOT, out=None, plan=()):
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
    on_board = {p["name"]: p for p in plan}

    def proof(post, path, kind, name, more=""):
        post = {**post, "fix": f"{site['repo']}/issues/new?template=correct.yml"}
        by = post.get("written_by")
        paper(post, path, f'<p class="proof"><b>{kind}</b>{f" · {escape(by)}" if by else ""} · <a href="{escape(wrong(post, name))}">Tell the writer what is wrong</a> · <a href="{stories.BOARD}">The board</a>{more}</p>')

    for path in sorted((root / "_drafts").glob("*.md")):
        there = on_board.get(path.stem, {}).get("chosen")
        proof(load(path, there if there and there["stories"] else None), f"proof-{path.stem}.html",
              "Trial: written to try the writer, and never printed" if path.stem.startswith("trial-") else "Proof: not printed yet", path.stem,
              f' · <a href="{site["repo"]}/edit/main/_drafts/{path.name}">Correct it yourself</a>')
    for p, path, kind in zip([*plan, None, None], ("this-issue.html", "next-issue.html"), ("This issue", "Next issue")):
        waiting = "".join(f' · <a href="{site["repo"]}/issues/{n}">{escape(title)}</a>' for n, title in p["waiting"]) if p else ""
        waiting = f"<br>No text yet{waiting}" if waiting else ""
        if not p or not p["chosen"]["stories"]:
            long = p["chosen"].get("article") if p else ""
            says = "only the long article so far" if long else "nothing to read yet"
            (out / path).write_text(page(site, kind, f'<section class="band"><div class="in"><h1>{kind}: {says}</h1><p>What goes in is on <a href="{stories.BOARD}">the board</a>.</p></div></section>'
                                         + (essay(long) if long else ""), path=path, proof=f'<p class="proof"><b>{kind}</b>{waiting}</p>'))
            continue
        draft, n = root / f"_drafts/{p['name']}.md", p["name"].split("-")[1]
        post = load(draft, p["chosen"]) if draft.exists() else whole({"date": date.today(), "number": f"Issue {n}", "photo": "phone.jpg", "hello": "Hi, I’m Emkay! This one is still being made."}, "", p["name"], root, p["chosen"])
        proof(post, path, f"{kind}: not printed yet", p["name"], waiting)
    if every:
        paper(every[0], "index.html")
    else:
        (out / "index.html").write_text(page(site, "", '<section class="band"><div class="in"><h1>The first issue is on its way</h1><p>Come back soon.</p></div></section>', proof=" "))
    rows = "".join(f'<li><a href="{p["slug"]}.html">{escape(p["title"])}</a> – {p["day"].day} {p["day"]:%B %Y}</li>' for p in every) or "<li>None yet</li>"
    (out / "archive.html").write_text(page(site, "Earlier issues", f'<section class="band"><div class="in"><h1>Earlier issues</h1><ul>{rows}</ul></div></section>', path="archive.html"))
    (out / "feed.xml").write_text(feed(site, every))
    (out / "issues.json").write_text(json.dumps({"issues": [spoken.summary(p, site, f"{p['slug']}.html") for p in every]}, ensure_ascii=False, indent=1))
    return every


import spoken  # noqa: E402 - they use the functions above
import stories  # noqa: E402

if __name__ == "__main__":
    try:
        board = planned()
    except (OSError, ValueError) as why:        # GitHub doesn't answer: the pages are as the drafts have them
        print("the board not read:", why, file=sys.stderr)
        board = []
    build(plan=board)
    print(*sorted(p.name for p in (ROOT / "_site").glob("*.html")), file=sys.stderr)
