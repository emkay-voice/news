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


POSTS = "query{repository(owner:\"emkay-voice\",name:\"emkay\"){%s}}"


def linked(text, ask=get):
    """Our own posts in Discussions that an idea links to, however old they are."""
    numbers = list(dict.fromkeys(re.findall(r"github\.com/orgs/emkay-voice/discussions/(\d+)", text)))[:4]
    if not numbers:
        return []
    try:
        found = ask(API + "graphql", {"query": POSTS % " ".join(f"d{n}:discussion(number:{n}){{title url body author{{login}}}}" for n in numbers)})["data"]["repository"]
    except (OSError, ValueError, KeyError, TypeError) as why:
        print("the posts of an idea not read:", why, file=sys.stderr)
        return []
    return [{"title": d["title"], "url": d["url"], "text": d["body"][:6000]} for d in found.values() if d and (d.get("author") or {}).get("login") in US]


def idea(i, ask=get):
    """An idea as the writer takes it: its text, what we have written under it, and what it links to."""
    labels, text = {x["name"] for x in i["labels"]}, i.get("body") or ""
    if i.get("comments"):
        try:
            text += "".join(f"\n\n{c['body']}" for c in ask(f"{API}repos/emkay-voice/news/issues/{i['number']}/comments?per_page=100") if c["user"]["login"] in US - {"github-actions"})
        except (OSError, ValueError) as why:
            print("comments not read:", i["number"], why, file=sys.stderr)
    return {"number": i["number"], "title": i["title"], "text": text[:8000], "kind": "long" if "long read" in labels else "egg" if "egg" in labels else "short",
            "repos": list(dict.fromkeys(re.findall(r"github\.com/(emkay-voice/[\w.-]*\w)", text))), "posts": linked(text, ask)}


def board(ask=get):
    """([(issue number, idea as GitHub has it)] in the board's order, the number of This issue). Which issue an idea goes in is its milestone, "Issue 2", and the milestone's description says
    in which order they stand on the board: "Order: 12 7 15". Only we can set a milestone, so an idea from somebody else is not used before one of us has read it."""
    found = ask(f"{API}repos/emkay-voice/news/issues?state=open&labels=idea&per_page=100")
    stones = ask(f"{API}repos/emkay-voice/news/milestones?state=open&per_page=100")
    numbered = lambda title: int(m[1]) if (m := re.fullmatch(r"Issue (\d+)", title or "")) else 0
    order = [int(n) for m in stones for line in re.findall(r"Order: ([\d ]+)", m.get("description") or "") for n in line.split()]
    out = [(n, i) for i in found if (n := numbered((i.get("milestone") or {}).get("title")))]
    out.sort(key=lambda row: (order.index(row[1]["number"]) if row[1]["number"] in order else len(order), row[1]["number"]))
    return out, min(filter(None, (numbered(m["title"]) for m in stones)), default=0)


def ideas(ask=get):
    """(the ideas on the board with all the writer may use, the number of This issue)"""
    try:
        rows, coming = board(ask)
    except (OSError, ValueError) as why:
        print("ideas not read:", why, file=sys.stderr)
        return [], 0
    return [{**idea(i, ask), "issue": n} for n, i in rows], coming


RELEASES = "OpenVoiceOS/ovos-releases"


def channels(since, versions, ask=get, read=None):
    """What moved in OpenVoiceOS' stable and testing since then, as text for News from the egg. One for each that moved."""
    read = read or (lambda url: urllib.request.urlopen(url, timeout=60).read().decode())
    parse = lambda text: {m[1].lower().replace("_", "-"): m[2].strip() for m in re.finditer(r"^([A-Za-z0-9][\w.-]*)(?:\[[^\]]*\])?\s*([<>=!~][^#;\n]*)", text, re.M)}
    low = lambda s: re.findall(r"\d+", s.split(",")[0])[:2]
    out = []
    for name in ("stable", "testing"):
        try:
            path = f"constraints-{name}.txt"
            past = ask(f"{API}repos/{RELEASES}/commits?path={path}&until={since}T00:00:00Z&per_page=1")
            now = ask(f"{API}repos/{RELEASES}/commits?path={path}&per_page=1")
            if not past or not now or past[0]["sha"] == now[0]["sha"]:
                continue
            old, new = (parse(read(f"https://raw.githubusercontent.com/{RELEASES}/{c[0]['sha']}/{path}")) for c in (past, now))
        except (OSError, ValueError, KeyError) as why:
            print("the channels not read:", why, file=sys.stderr)
            continue
        moved = [p for p in new if p in old and old[p] != new[p]]
        big = [p for p in moved if low(old[p]) != low(new[p])]
        added, gone = sorted(set(new) - set(old)), sorted(set(old) - set(new))
        if moved or added or gone:
            core = next((v for v in versions if v.lower().startswith("ovos-core==")), "").partition("==")[2]
            out.append({"id": f"c{len(out) + 1}", "name": name, "url": f"https://github.com/{RELEASES}/commits/dev/{path}".replace("/dev/", "/HEAD/"), "text":
                        f"OpenVoiceOS' {name} channel changed between {since} and {now[0]['commit']['committer']['date'][:10]}. It is a list of {len(new)} packages and the versions that are known to work together. "
                        f"{len(moved)} have a new version, {len(added)} are new in the list, {len(gone)} are gone.\novos-core, the heart of it: {old.get('ovos-core', 'not there')} before, {new.get('ovos-core', 'not there')} now."
                        f"{f' Emkay runs ovos-core {core} now.' if core else ''}\nLarger steps: {'; '.join(f'{p} {old[p]} to {new[p]}' for p in big[:25]) or 'none'}\nNew: {', '.join(added[:25]) or 'none'}\n"
                        f"Gone: {', '.join(gone[:25]) or 'none'}\nWhat the channels are: alpha gets everything first, testing is tried by those who want to help, and stable is for those who just want it to work."})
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


class Known:
    """What is known about our repositories, from OVOS Klondike Mercantile, Emkay's own build and the store's test."""

    def __init__(self, ask=get):
        self.versions = ask(BUILD).get("versions", [])
        self.shipped, self.tried = {v.split("==")[0].lower().replace("_", "-") for v in self.versions}, ask(TRIED)
        self.ours = {"/".join(e["source"].split("/")[3:5]): e for e in ask(KLONDIKE) if e["author"] == "emkay-voice" and not e.get("archived")}

    def about(self, repo):
        e, package = self.ours[repo], (self.ours[repo].get("package_name") or repo.split("/")[1]).lower()
        state = "comes with Emkay" if package in self.shipped else {"works": "tried in Emkay, works", "broken": "does not work in Emkay"}.get(
            (self.tried.get(package) or {}).get("status"), "not in the store's own test")
        return {"id": repo, "repo": repo, "name": e["name"], "type": e.get("component_type") or "", "about": e.get("description") or "", "examples": (e.get("examples") or [])[:8],
                "version": e.get("pypi_version") or "", "icon": e.get("icon") or "", "new": False, "state": state, "told": False, "changes": [], "posts": []}


def collect(since=None, root=ROOT, ask=get, today=None, read=None):
    today = today or datetime.now(timezone.utc).date().isoformat()
    since = since or last(root)
    told = "\n".join(p.read_text() for p in (root / "_posts").glob("*.md"))
    know = Known(ask)
    ours = know.ours
    active = [r for r, e in ours.items() if r not in NOT_NEWS | APPS and (e.get("pushed_at") or "")[:10] >= since]
    with ThreadPoolExecutor(8) as pool:
        changes = dict(zip([*active, *sorted(APPS)], pool.map(lambda r: commits(r, since, ask), [*active, *sorted(APPS)])))
    ours_posts, theirs = talk(since, ask)
    wanted, coming = ideas(ask)
    asked = {r for i in wanted for r in i["repos"]} & (ours.keys() - APPS - NOT_NEWS)      # told about when somebody wants it, news or not
    repos = []
    for repo in [*active, *sorted(asked - set(active))]:
        new = (ours[repo].get("repo_created_at") or "")[:10] >= since
        if not changes.get(repo) and not new and repo not in asked:
            continue
        repos.append({**know.about(repo), "id": f"r{len(repos) + 1}", "new": new, "told": f"github.com/{repo}" in told,
                      "changes": changes.get(repo, [])[:MOST], "posts": [p for p in ours_posts if f"github.com/{repo}" in p["text"]][:2]})
    fixed = [{"id": f"f{i}", "repo": r, **c} for i, (r, c) in enumerate(((r, c) for r in sorted(APPS) for c in changes[r][:60]), 1)]
    return {"since": since, "until": today, "repos": repos, "fixed": fixed, "posts": ours_posts, "people": [{"id": f"p{i}", **t} for i, t in enumerate(theirs, 1)],
            "ideas": wanted, "coming": coming, "ovos": nugget(since, know.shipped, ask, read), "egg": channels(since, know.versions, ask, read), "told": re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", told)[-20000:]}


if __name__ == "__main__":
    want = argparse.ArgumentParser()
    want.add_argument("--since")
    print(json.dumps(collect(want.parse_args().since or None), indent=1, ensure_ascii=False))
