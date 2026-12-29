"""Gathers what is new around Emkay, without any AI.

    python scripts/collect.py [--since 2026-12-01] > material.json

From OVOS Klondike Mercantile: our repositories, their examples and icons. From GitHub: their commits, our posts in
Discussions, what others wrote there, and the ideas in this repository. From Emkay and its store: what comes with Emkay, and what
has been tried in it. From OVOS Klondike Nugget: news about OpenVoiceOS, already checked there.
"""
import argparse
import json
import os
import re
import sys
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timezone
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
RAW = "https://raw.githubusercontent.com/emkay-voice/"
API = "https://api.github.com/"
KLONDIKE = RAW + "klondike/main/docs/skills.json"
BUILD = "https://app.emkay.ai/build.json"
TRIED = RAW + "store/main/data/compat.json"
US = {"andlo", "emkay-voice", "github-actions"}
APPS = {"emkay-voice/emkay", "emkay-voice/emkay-home", "emkay-voice/emkay-bootable"}     # their repairs go under Fixed
NOT_NEWS = {"emkay-voice/news", "emkay-voice/nugget", "emkay-voice/emkay-knowledge"}
NOISE = re.compile(r"(ci|chore|docs?|tests?|refactor|style|build|deps|i18n|bump|release|merge|revert|lint|typo|wip|readme|changelog|license|icon|topics?)\b"
                   r"|v?\d+\.\d+|(update|new) (version|changelog|readme)|initial commit", re.I)
MOST = 14        # commits told about for one repository


def get(url, body=None):
    headers = {"User-Agent": "emkay-out-loud"}
    if url.startswith(API) and os.environ.get("GH_TOKEN"):
        headers["Authorization"] = f"Bearer {os.environ['GH_TOKEN']}"
    ask = urllib.request.Request(url, json.dumps(body).encode() if body else None, headers)
    with urllib.request.urlopen(ask, timeout=60) as answer:
        return json.loads(answer.read())


def front(path):
    return yaml.safe_load(path.read_text().split("---\n", 2)[1]) or {}


def last(root=ROOT):
    """The day the news of the last printed issue stopped."""
    return max((str(front(p).get("news_until") or front(p)["date"]) for p in (root / "_posts").glob("*.md")), default="2026-12-01")


def news(message):
    title = message.split("\n")[0].strip()
    return bool(title) and "[skip ci]" not in message and not NOISE.match(title)


def commits(repo, since, ask=get):
    try:
        found = ask(f"{API}repos/{repo}/commits?since={since}T00:00:00Z&per_page=100")
    except (OSError, ValueError) as why:
        print("not read:", repo, why, file=sys.stderr)
        return []
    return [{"sha": c["sha"][:7], "message": c["commit"]["message"][:1500]} for c in found if news(c["commit"]["message"])]


TALK = """query($since:Int!){repository(owner:"emkay-voice",name:"emkay"){discussions(first:$since,orderBy:{field:UPDATED_AT,direction:DESC}){nodes{
number title url body createdAt author{login} comments(first:40){nodes{url body createdAt author{login} replies(first:20){nodes{url body createdAt author{login}}}}}}}}}"""


def talk(since, ask=get):
    """(our own posts, what others wrote) in Discussions since then."""
    try:
        nodes = ask(API + "graphql", {"query": TALK, "variables": {"since": 40}})["data"]["repository"]["discussions"]["nodes"]
    except (OSError, ValueError, KeyError, TypeError) as why:
        print("discussions not read:", why, file=sys.stderr)
        return [], []
    ours, theirs = [], []
    for d in nodes:
        every = [d, *(c for c in d["comments"]["nodes"]), *(r for c in d["comments"]["nodes"] for r in c["replies"]["nodes"])]
        for p in every:
            who = (p.get("author") or {}).get("login") or ""
            if p["createdAt"][:10] < since or not who:
                continue
            text = re.sub(r"<!--.*?-->", "", p["body"], flags=re.S).strip()
            if who in US:
                if p is d:
                    ours.append({"title": d["title"], "url": d["url"], "text": text[:6000]})
            elif not who.endswith("[bot]"):
                theirs.append({"who": who, "about": d["title"], "url": p["url"], "text": text[:1500]})
    return ours, theirs


def ideas(ask=get):
    try:
        found = ask(f"{API}repos/emkay-voice/news/issues?state=open&labels=idea&per_page=100")
    except (OSError, ValueError):
        return []
    out = []
    for i in found:
        labels = {x["name"] for x in i["labels"]}
        ours = i.get("author_association") in {"OWNER", "MEMBER", "COLLABORATOR"}
        if "next issue" in labels or ours:      # an idea from somebody else needs the mark
            out.append({"number": i["number"], "title": i["title"], "text": (i.get("body") or "")[:3000], "next": "next issue" in labels, "long": "long read" in labels})
    return out


def nugget(since, shipped, ask=get, read=None):
    """What the Nugget has told since then about packages that come with Emkay: its headline, text and link."""
    read = read or (lambda url: urllib.request.urlopen(url, timeout=60).read().decode())
    out = []
    try:
        for f in ask(f"{API}repos/emkay-voice/nugget/contents/_posts"):
            if not f["name"].endswith(".md") or f["name"][:10] < since:
                continue
            for part in re.split(r"^### ", read(f["download_url"]), flags=re.M)[1:]:
                head, _, body = part.partition("\n")
                link = re.search(r"\[See the change\]\((https://github\.com/([\w.-]+)/([\w.-]+)/commit/\w+)\)", body)
                if link and link[2] != "emkay-voice" and link[3].lower().replace("_", "-") in shipped:
                    out.append({"id": f"o{len(out) + 1}", "headline": head.strip(), "text": body[:link.start()].strip(), "url": link[1]})
    except (OSError, ValueError, KeyError) as why:
        print("the Nugget not read:", why, file=sys.stderr)
    return out


def collect(since=None, root=ROOT, ask=get, today=None, read=None):
    today = today or datetime.now(timezone.utc).date().isoformat()
    since = since or last(root)
    shipped = {v.split("==")[0].lower().replace("_", "-") for v in ask(BUILD).get("versions", [])}
    tried = ask(TRIED)
    told = "\n".join(p.read_text() for p in (root / "_posts").glob("*.md"))
    ours = {"/".join(e["source"].split("/")[3:5]): e for e in ask(KLONDIKE) if e["author"] == "emkay-voice" and not e.get("archived")}
    active = [r for r, e in ours.items() if r not in NOT_NEWS | APPS and (e.get("pushed_at") or "")[:10] >= since]
    with ThreadPoolExecutor(8) as pool:
        changes = dict(zip([*active, *sorted(APPS)], pool.map(lambda r: commits(r, since, ask), [*active, *sorted(APPS)])))
    ours_posts, theirs = talk(since, ask)
    repos = []
    for repo in active:
        e, package = ours[repo], (ours[repo].get("package_name") or repo.split("/")[1]).lower()
        new = (e.get("repo_created_at") or "")[:10] >= since
        if not changes[repo] and not new:
            continue
        state = "comes with Emkay" if package in shipped else {"works": "tried in Emkay, works", "broken": "does not work in Emkay"}.get(
            (tried.get(package) or {}).get("status"), "not in the store's own test")
        repos.append({"id": f"r{len(repos) + 1}", "repo": repo, "name": e["name"], "type": e.get("component_type") or "", "about": e.get("description") or "",
                      "examples": (e.get("examples") or [])[:8], "version": e.get("pypi_version") or "", "icon": e.get("icon") or "", "new": new, "state": state, "told": f"github.com/{repo}" in told,
                      "changes": changes[repo][:MOST], "posts": [p for p in ours_posts if f"github.com/{repo}" in p["text"]][:2]})
    fixed = [{"id": f"f{i}", "repo": r, **c} for i, (r, c) in enumerate(((r, c) for r in sorted(APPS) for c in changes[r][:60]), 1)]
    return {"since": since, "until": today, "repos": repos, "fixed": fixed, "posts": ours_posts, "people": [{"id": f"p{i}", **t} for i, t in enumerate(theirs, 1)],
            "ideas": ideas(ask), "ovos": nugget(since, shipped, ask, read), "told": re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", told)[-20000:]}


if __name__ == "__main__":
    want = argparse.ArgumentParser()
    want.add_argument("--since")
    print(json.dumps(collect(want.parse_args().since or None), indent=1, ensure_ascii=False))
