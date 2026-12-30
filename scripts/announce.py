"""Tells in Emkay's Discussions, under Announcements, that an issue is out.

    python scripts/announce.py issue-1 [--dry]

One post for the whole issue, with a line and a link for each story. The hidden block at the end is what Emkay says when somebody asks
"What's new in Emkay?": every announcement has one, in all the languages. Here it is made of the headlines, as they are translated.
An issue that has been told about already is not told about again. Needs a token in GH_TOKEN that can write discussions in emkay-voice/emkay.
"""
import re
import subprocess
import sys
import time
import json
from pathlib import Path

import yaml

import build
import spoken

OUT = "There is a new issue of my magazine, Emkay Out Loud, at emkay dot AI slash news. This is what is in it:"
SHELVES = """query{repository(owner:"emkay-voice",name:"emkay"){id discussionCategories(first:30){nodes{id name}} discussions(first:50,orderBy:{field:CREATED_AT,direction:DESC}){nodes{title url}}}}"""
MAKE = "mutation($r:ID!,$c:ID!,$t:String!,$b:String!){createDiscussion(input:{repositoryId:$r,categoryId:$c,title:$t,body:$b}){discussion{url}}}"


def written(post, root):
    """(title, text) of the post."""
    site, path = yaml.safe_load((root / "site.yaml").read_text()), f"{post['slug']}.html"
    build.speak()
    data = spoken.spoken(post, site, path)
    stories = [s for s in data["stories"] if s["section"] in ("lead", "New this month")]
    long = next((s for s in data["stories"] if s["section"] == "Thinking out loud"), None)
    lines = [f"- **[{s['title']}]({s['url']})** – {build.teaser(' '.join(s['try']))}" for s in stories]
    if long:
        lines.append(f"- **[{long['title']}]({long['url']})** – the long read. {' '.join(long['try'])}")
    title = f"Emkay Out Loud, {str(post.get('number', '')).lower()}: {post['title']}"
    said, codes = [], []
    for code in ["en", *build.LANGUAGES]:
        if not build.speak(code, root):
            continue
        q = post if code == "en" else build.walk(post)
        heads = [" ".join(s["title"].split()) for s in spoken.spoken(q, site, path)["stories"] if s["section"] in ("lead", "New this month")]
        if build.t(OUT) == OUT and code != "en":
            continue
        name = re.sub(r"-(\w+)$", lambda m: "-" + m[1].upper(), code)       # pt-br is pt-BR there
        said.append((name, build.t(OUT) + " " + " ".join(h if h[-1] in ".?!" else h + "." for h in heads), f"Emkay Out Loud: {heads[0]}"))
        codes.append("English" if code == "en" else build.LANGUAGES[code]["name"])
    build.speak()
    block = "\n".join([*(f"{c}: {text}" for c, text, _ in said), *(f"title.{c}: {head}" for c, _, head in said if c != "en")]).replace("--", "–")
    return title, (f"A new issue of **[Emkay Out Loud]({site['url']}{path})** is out, the magazine about Emkay.\n\n" + "\n".join(lines)
                   + f"\n\nRead it in {', '.join(codes[:-1]) + ' or ' + codes[-1] if len(codes) > 1 else codes[0]}. The other languages are machine translated from English.\n\n"
                   f"What do you think of it, and what should we write about? Tell us here, or [suggest a story]({site['repo']}/issues/new/choose).\n\n<!-- emkay\n{block}\n-->\n")


def gql(query, **values):
    r = subprocess.run(["gh", "api", "graphql", "--input", "-"], input=json.dumps({"query": query, "variables": values}), capture_output=True, text=True)
    if r.returncode:
        raise SystemExit("GitHub said no. Can the token write discussions in emkay-voice/emkay?")
    return json.loads(r.stdout)["data"]


def is_there(url, tries=60):
    """The page takes some minutes to come."""
    import urllib.request
    for _ in range(tries):
        try:
            with urllib.request.urlopen(url, timeout=20) as answer:
                if answer.status == 200:
                    return True
        except OSError:
            pass
        time.sleep(15)
    return False


def main(name, dry=False, root=build.ROOT, ask=gql, there=is_there):
    path = next((root / "_posts").glob(f"*-{name}.md"), None) if re.fullmatch(r"issue-\d+", name) else None
    if not path:
        raise SystemExit(f"{name} is not printed")
    title, body = written(build.load(path), root)
    if dry:
        print(title, body, sep="\n\n")
        return ""
    shelf = ask(SHELVES)["repository"]
    if old := next((d["url"] for d in shelf["discussions"]["nodes"] if d["title"].startswith(title.split(":")[0] + ":")), ""):
        print("Told already:", old)
        return old
    if not there(re.search(r"\]\((https://[^)]*\.html)\)", body)[1]):
        raise SystemExit("The page has not come, so nothing is told")
    category = next(c["id"] for c in shelf["discussionCategories"]["nodes"] if c["name"] == "Announcements")
    url = ask(MAKE, r=shelf["id"], c=category, t=title, b=body)["createDiscussion"]["discussion"]["url"]
    print(url)
    return url


if __name__ == "__main__":
    main(sys.argv[1], "--dry" in sys.argv)
