"""An issue as data, for a skill that reads it aloud and shows the pictures. scripts/build.py writes it beside the page.

issues.json: {"issues": [{id, title, date, number, about, url, data}]}, newest first; proofs and trials are not in it.
<id>.json:   the same about one issue, and "hello" and "stories": [{id, section, title, tag, say, picture, about_picture, color, url, try, how, hood}]
Every text is a list of paragraphs in plain words, ready to be said. Links and marks are gone, and what was in a list is a paragraph each.
"""
import re
from html import unescape

import build


def words(text):
    """Markdown as a list of plain paragraphs."""
    raw = re.sub(r"</?(?:p|li|ul|ol|blockquote|h\d|pre)[^>]*>", "\n", build.html(re.sub(r"^\*\*\*$", "", text, flags=re.M)))
    lines = (" ".join(unescape(re.sub(r"<[^>]+>", "", line)).split()) for line in raw.split("\n"))
    return [line.removeprefix("– ") for line in lines if line and " · " not in line]      # a line of links has dots between them


def beginning(cover, first):
    """The words on the cover and the story's own, without saying the same twice."""
    return first if " ".join(first).startswith(" ".join(cover)) else cover + first


def spoken(post, site, path):
    top, *parts = re.split(r"^## ", post["body"], flags=re.M)
    out, page = [], site["url"] + path

    def add(section, title, body, anchor, picture="", about="", color=None, tag="", before=""):
        found, body = build.meta(body)
        first, more = build.layers(body)
        picture = found.get("screen") or found.get("picture") or (f"{found['icon']}.png" if found.get("icon") else picture)
        out.append({"id": len(out) + 1, "section": section, "title": " ".join(words(title)), "tag": found.get("tag", tag), "say": found.get("say", ""),
                    "picture": site["url"] + build.image(picture) if picture else "", "about_picture": found.get("alt", about), "color": build.paint(found.get("color") or color),
                    "url": f"{page}#{anchor}", "try": beginning(words(before), words(re.sub(r"\[See [^\]]*\]\([^)]*\)", "", first))),
                    "how": words(more.get(build.HOW, "")), "hood": words(more.get(build.HOOD, ""))})

    front = post.get("photo") or (f"{post['icon']}.png" if post.get("icon") else "")
    for n, part in enumerate(parts):
        head, _, body = part.partition("\n")
        head = head.strip()
        items = re.split(r"^### ", body, flags=re.M)[1:]
        if n == 0 and not items:
            add("lead", post["title"], body, "s1", front, "", post.get("color"), before=top)
        elif items:
            for item in items:
                name, _, text = item.partition("\n")
                add(head, name, text, f"s{len(out) + 1}" if head == "New this month" else "ovos")
        else:
            add(head, build.t(head), body, "you" if head == "From you" else "more")
    if post.get("article"):
        title, about, body = build.article(post["article"])
        out.append({"id": len(out) + 1, "section": "Thinking out loud", "title": title, "tag": "", "say": "", "picture": "", "about_picture": "", "color": "#05070a",
                    "url": page + "#think", "try": words(about), "how": words(body), "hood": []})
    return {**summary(post, site, path), "hello": post.get("hello", ""), "stories": out}


def summary(post, site, path):
    return {"id": post["slug"], "title": post["title"], "date": post["day"].isoformat(), "number": post.get("number", ""), "about": post.get("excerpt", ""),
            "url": site["url"] + path, "data": site["url"] + path.replace(".html", ".json")}
