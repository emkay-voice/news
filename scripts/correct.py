"""Does what one of us writes in an issue: writes the draft of a story, and puts right what is wrong with one, or with the paper.

    python scripts/correct.py think 27 out/ [draft]   Claude reads issue 27, writes, or finds the words to change and takes new pictures; changes nothing here
    python scripts/correct.py place out/              puts it in, and writes out/answer.md
    python scripts/correct.py labels 27 out/          sets the labels that go with it

A story's own issue is about that story (scripts/stories.py): the label "write a draft" has it written, and a comment after that is something to put right. An issue
with the label "correction" is about the whole paper. What to do is said in plain words, in any language, and may have pictures in it. Only what people who
can write in this repository say is done; what somebody else has written is only something to read. The two halves are apart, so that the one that talks to Claude
can't change the repository, and so that two at once don't write over each other: the second half works on the texts as they are by then.
"""
import io
import json
import re
import shutil
import sys
import urllib.request
from datetime import datetime, timedelta, timezone
from pathlib import Path

import yaml

import build
import collect
import product
import stories
import writer
from claude import TEXT, claude, many, shape, source
from collect import API, BUILD, ROOT, get
from writer import STYLE, readme, sayings, unproven

REPO = f"{API}repos/{stories.REPO}/"
WHAT = ["text", "phone", "wide", "front", "no phone", "no wide"]

TASK = """The editor has read the proof of an issue and says what should be put right. Do what the last message asks, and nothing else. Every change is one of these in do:
- text: old is a passage copied exactly from the draft or the article, long enough to be there only once, and new is what stands there instead (empty to take it out). Keep the
  style, the Markdown and all links, and never write a new link. What the editor says is true. If the change makes something else in the paper wrong, change that too.
- phone: a new upright picture of Emkay for that story. wish says in English what must be seen in it, what to say to Emkay to get there, and what was wrong with the old one.
- wide: a new wide picture inside that story, of a web page or from the manual. wish as above.
- front: the front page's picture becomes the phone on the table, with that story's upright picture on it.
- no phone, no wide: take that picture away.
When the editor has attached a picture that is to be used itself, give its number in attached, for phone, wide or front, and an alt text for somebody who can't see it. When it only shows what is
wrong, attached is 0. story is the story's number in the list. Fields that are not needed are empty.
done: one short sentence to the editor, in the language of the last message, saying what this change is.
answer: only when something can't be done this way, or you had to guess, or were asked something: one to three sentences in the same language. Otherwise empty.
What the source "emkay" says about Emkay itself is right, and you may use it, such as where a thing is turned on. When the editor tells something about Emkay itself that "emkay" doesn't say, or says
otherwise, do as he says, and write in answer what the manual lacks, so that it can be put right there and the next story gets it right."""


def find(name, root=ROOT):
    """The issue's file, printed or not."""
    if not re.fullmatch(r"(issue|trial)-\d+", name):
        return None
    return next((p for p in [root / f"_drafts/{name}.md", *(root / "_posts").glob(f"*-{name}.md")] if p.exists()), None)


def blocks(text):
    """[(headline, start, end)] of the stories, in the order the page numbers them."""
    heads = [(m[1].strip(), m.end() + 1, m.start()) for m in re.finditer(r"^## (.*)$", text, re.M)] + [("", len(text), len(text))]
    out = []
    for n, (name, start, _) in enumerate(heads[:-1]):
        end = heads[n + 1][2]
        if name == "New this month":
            inside = [(m[1].strip(), start + m.end() + 1, start + m.start()) for m in re.finditer(r"^### (.*)$", text[start:end], re.M)] + [("", end, end)]
            out += [(h, a, inside[i + 1][2]) for i, (h, a, _) in enumerate(inside[:-1])]
        elif n == 0:
            out.append((name, start, end))
    return out


def settle(text, number, values):
    """Sets the lines at the top of a story, such as screen and alt. An empty one is taken away."""
    _, start, end = blocks(text)[number - 1]
    found, body = build.meta(text[start:end])
    found = {k: v for k, v in {**found, **values}.items() if v}
    keys = [k for k in build.KEYS.split("|") if k in found]
    return text[:start] + "\n".join(f"{k}: {found[k]}" for k in keys) + "\n\n" + body + "\n\n" * (end < len(text)) + text[end:].lstrip("\n")


def ours(login, ask=get):
    try:
        return ask(f"{REPO}collaborators/{login}/permission")["permission"] in ("admin", "write")
    except (OSError, ValueError, KeyError):
        return False


def attached(text, read=None):
    """The pictures in a message, those that were put into the issue on GitHub."""
    from PIL import Image
    read = read or (lambda url: urllib.request.urlopen(url, timeout=60).read())
    out = []
    for url in list(dict.fromkeys(re.findall(r"https://github\.com/user-attachments/assets/[\w-]+", text)))[:4]:
        try:
            out.append(Image.open(io.BytesIO(read(url))).convert("RGB"))
        except (OSError, ValueError) as why:
            print("picture not read:", url, why, file=sys.stderr)
    return out


def proven(new, src, sure):
    """What the new words say that neither the paper, the story's repositories nor the editor has said."""
    urls = [u for u in re.findall(r"\]\(([^)]*)\)", new) if u not in sure]
    text = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", new)
    return urls + unproven(re.sub(r"^#+ |^---$", "", text, flags=re.M), src)


def issue_is_idea(issue):
    return "idea" in {x["name"] for x in issue.get("labels", [])}


def paper(issue, root=ROOT):
    """(its name, {path: text} of everything that may be changed, [(number or path of a story)] as they are numbered), or None."""
    if issue_is_idea(issue):
        path = stories.find(issue["number"], root)
        return (str(issue["number"]), {str(path.relative_to(root)): path.read_text()}, [str(path.relative_to(root))] if path.parent.name == "stories" else []) if path else None
    lang = re.search(r"\b(this-issue|next-issue|issue-\d+)\.([a-z]{2}(?:-[a-z]{2})?)\b", f"{issue['title']}\n{issue.get('body') or ''}")
    if lang and lang[2] in build.LANGUAGES and (root / f"translations/{lang[2]}.json").exists():         # something wrong in a translation
        return lang[0], {f"translations/{lang[2]}.json": (root / f"translations/{lang[2]}.json").read_text()}, []
    name = next(iter(re.findall(r"\b(?:issue|trial)-\d+\b", f"{issue['title']}\n{issue.get('body') or ''}")), "")
    path = find(name, root)
    if not path:
        return None
    files = {str(path.relative_to(root)): path.read_text()}
    head = yaml.safe_load(files[str(path.relative_to(root))].split("---\n", 2)[1])
    own = [f"stories/{i}.md" for i in head.get("stories") or []]
    files |= {p: (root / p).read_text() for p in [*own, *(f"stories/{i}.md" for i in head.get("egg") or []), *([f"articles/{head['article']}.md"] if head.get("article") else [])]}
    return name, files, own or list(range(1, len(blocks(files[str(path.relative_to(root))])) + 1))


def holds(path, text, old):
    return any(old in v for v in json.loads(text).values()) if path.endswith(".json") else old in text


def swap(path, text, old, new):
    """In a translation only the translated words are changed, never the English they belong to."""
    if not path.endswith(".json"):
        return text.replace(old, new)
    return json.dumps({k: v.replace(old, new) for k, v in json.loads(text).items()}, ensure_ascii=False, indent=1) + "\n"


def rest(files, which):
    """(headline, settings and text) of a story in its own file, or by its number in a paper that holds the texts itself."""
    if isinstance(which, str):
        return stories.parts(files[which])
    text = next(iter(files.values()))
    head, start, end = blocks(text)[which - 1]
    return head, text[start:end]


def told(files, which, look, shipped):
    """A story from the paper, as scripts/pictures.py wants it."""
    headline, text = rest(files, which)
    found, body = build.meta(text)
    first, more = build.layers(body)
    repos = []
    for name in dict.fromkeys(re.findall(r"\(https://github\.com/(emkay-voice/[\w.-]+)\)", more.get(build.HOOD, ""))):
        repos.append({"repo": name, "state": "comes with Emkay" if name.split("/")[1].lower() in shipped else "", "examples": [], "readme": readme(name, look)})
    say = list(dict.fromkeys(s for r in repos for s in sayings(r, r["readme"])))
    return {"key": str(which), "headline": headline, "try": first, "how": more.get(build.HOW, ""), "say": found.get("say", ""), "sayings": say, "repos": repos, **{k: found.get(k, "") for k in ("screen", "view")}}


def new():
    return {"name": "", "files": [], "text": [], "set": [], "photo": "", "done": [], "not": [], "answer": "", "written": [], "gone": [], "add": [], "remove": []}


def write(issue, kind, out, ask, look, camera=None):
    """A draft of the story in its issue, built on the idea, what we have written under it and the draft that was there."""
    number, edits, report = issue["number"], new(), []
    idea = {**collect.idea(issue, look), "issue": 0}
    kind, before = kind or idea["kind"], stories.find(number)
    if before:
        idea["text"] += f"\n\nTHE DRAFT THERE WAS, corrected by the editor. Build on it, and keep what he has put right:\n{before.read_text()}"
    if kind == "long":
        path, text = f"articles/{number}.md", writer.essay(idea, ask, look, report)
    elif kind == "egg":
        path, text = f"stories/{number}.md", writer.egg(writer.editorial(idea, look), "", ask, report)
    else:
        know, path = collect.Known(look), f"stories/{number}.md"
        repos = [r for r in idea["repos"] if r in know.ours]
        if not repos:
            rows = "\n".join(f"- {r}: {e.get('description') or e['name']}" for r, e in sorted(know.ours.items()))
            got = ask("Which of these repositories is the idea about? The main one first, at most four, and none when it is about Emkay itself.\n\n" + source("idea", f"{idea['title']}\n{idea['text'][:3000]}")
                      + "\n\n" + source("repositories", rows), shape(repos=many(TEXT)), STYLE)["repos"]
            repos = [r for r in dict.fromkeys(got) if r in know.ours][:4]
        since = (datetime.now(timezone.utc) - timedelta(days=60)).date().isoformat()
        rows = [{**know.about(r), "changes": collect.commits(r, since, look)[:collect.MOST]} for r in repos[:6]] or [{**writer.EMKAY}]
        made = writer.tell(writer.gather({"repos": rows, "posts": idea["posts"], "angle": idea["title"], "idea": idea}, {}, look), ask, report)
        text = ""
        if made:
            made["id"] = str(number)
            (camera or pictures_of)(made, out / "static/img", ask, report)
            writer.fetch_icons({rows[0]["repo"].split("/")[1]: rows[0]["icon"]}, out / "static/img", report)
            text = writer.block(made)
            if before and before.parent.name == "stories":
                text = kept(text, before.read_text())
    if not text:
        edits["not"].append(f"There is no draft. {' '.join(r.strip('- ') for r in report) or 'The sources say too little. Write a little more about the idea, or link to what it is about.'}")
        edits["remove"] = ["write a draft"]
        return edits
    (out / path).parent.mkdir(parents=True, exist_ok=True)
    (out / path).write_text(text)
    label = {"long": "long read", "egg": "egg", "short": "short"}
    edits |= {"written": [path], "gone": [str(before.relative_to(ROOT))] if before and str(before.relative_to(ROOT)) != path else [], "add": ["drafted", label[kind]],
              "remove": ["write a draft", *(v for k, v in label.items() if k != kind)], "done": ["A new draft is in the story above." if before else "Here is a draft. It stands above."], "answer": "\n".join(report)}
    return edits


def kept(text, before):
    """What to say and the pictures of the draft there was, where the new one has none."""
    old, new = build.meta(stories.parts(before)[1])[0], build.meta(stories.parts(text)[1])[0]
    values = {k: old[k] for k in ("say", "face") if old.get("say") and not new.get("say")}
    if not new.get("screen") and not new.get("view"):
        values |= {k: old[k] for k in ("screen", "alt", "picture", "view", "view_alt") if old.get(k)}
    return own(text, values)


def own(text, values):
    """The file of a story with these settings."""
    whole = "## New this month\n\n"
    return settle(whole + text, 1, values).removeprefix(whole).rstrip() + "\n"


def pictures_of(story, folder, ask, report):
    from pictures import take
    take([story], folder, ask, report)


def think(number, out, ask=claude, look=get, camera=None, draft=False):
    """Writes edits.json, and the new texts and pictures."""
    issue = look(f"{REPO}issues/{number}")
    (out / "static/img").mkdir(parents=True, exist_ok=True)

    def done(edits):
        (out / "edits.json").write_text(json.dumps(edits, ensure_ascii=False, indent=1))
        return edits
    if draft:
        return done(write(issue, "", out, ask, look, camera and camera.draft))
    thread = [issue, *(look(f"{REPO}issues/{number}/comments?per_page=100") if issue.get("comments") else [])]
    trust = {login: ours(login, look) for login in {m["user"]["login"] for m in thread}}
    mine, there, edits = [m for m in thread if trust[m["user"]["login"]]], paper(issue), new()
    if not mine or not there:
        edits["answer"] = "I can't find that issue of the paper. Write which one it is, such as issue-1 or trial-5." if mine and not issue_is_idea(issue) else ""
        return done(edits)
    name, files, which = there
    single = name.isdigit()
    edits |= {"name": name, "files": list(files)}
    shipped = {v.split("==")[0].lower().replace("_", "-") for v in look(BUILD).get("versions", [])}
    all_of = [told(files, w, look, shipped) for w in which]
    said = "\n\n".join(f"{'EDITOR' if trust[m['user']['login']] else 'THE WRITER' if m['user']['login'] == 'github-actions[bot]' else 'SOMEBODY ELSE, only to read'}: {m.get('body') or ''}"
                       for m in thread if not (m.get("body") or "").startswith(stories.MARK))
    if mine[0] is issue:
        said = f"EDITOR, the title: {issue['title']}\n\n{said}"
    pics = attached("\n".join(m.get("body") or "" for m in mine))
    from pictures import see
    from PIL import Image
    more = ("\n- long, short, draft: write it again from the beginning, as a long article about the thought behind it, as an ordinary story, or as what it is. Only when the editor asks for that, and then "
            "nothing else." if single else "")
    parts = [{"type": "text", "text": f"{TASK}{more}\n\nThe stories:\n" + ("\n".join(f"{n}. {s['headline']}" for n, s in enumerate(all_of, 1)) or "none, it is a long article") + "\n\n"
              + source("emkay", "\n\n".join([product.emkay(), *(f"{r['repo']}\n{product.about(r['repo'], look)}" for s in all_of for r in s["repos"] if single and r["repo"] != writer.EMKAY["repo"])]))
              + "\n\n" + source("the messages, the last one last", said) + "".join("\n\n" + source(p, t) for p, t in files.items())}]
    for n, pic in enumerate(pics, 1):
        parts += [{"type": "text", "text": f"Picture {n}, attached by the editor:"}, see(pic)]
    for n, s in enumerate(all_of, 1):
        for key, what in (("screen", "phone"), ("view", "wide")):
            if s[key] and (ROOT / "static/img" / s[key]).exists():
                parts += [{"type": "text", "text": f"The {what} picture in story {n} now:"}, see(Image.open(ROOT / "static/img" / s[key]).convert("RGB"), 640)]
    got = ask(parts, shape(changes=many(shape(do={"type": "string", "enum": [*(w for w in WHAT if not single or w != "front"), *(("long", "short", "draft") if single else ())]}, story={"type": "integer"}, old=TEXT, new=TEXT, wish=TEXT,
                                              attached={"type": "integer"}, alt=TEXT, done=TEXT)), answer=TEXT), STYLE)
    if anew := next((c["do"] for c in got["changes"] if c["do"] in ("long", "short", "draft")), ""):
        return done(write(issue, "" if anew == "draft" else anew, out, ask, look, camera and camera.draft))
    edits["answer"] = got["answer"].strip()
    known, want = "\n".join([*files.values(), said, *(r["readme"] for s in all_of for r in s["repos"]), product.emkay()]), []
    for c in got["changes"]:
        if c["do"] == "text":
            if not c["old"] or not any(holds(p, t, c["old"]) for p, t in files.items()):
                edits["not"].append(f"{c['done']} (the words to change were not found: “{c['old'][:80]}”)")
            elif bad := proven(c["new"], known, known):
                edits["not"].append(f"{c['done']} (nobody has said this: {', '.join(bad)})")
            else:
                edits["text"].append([c["old"], c["new"]])
                edits["done"].append(c["done"])
        elif 1 <= c["story"] <= len(all_of):
            want.append(c)
    camera = camera or Camera(out / "static/img", name, ask)
    for c in want:
        n, story = which[c["story"] - 1], all_of[c["story"] - 1]
        if c["do"].startswith("no "):
            edits["set"].append([n, {"screen": "", "alt": ""} if c["do"] == "no phone" else {"view": "", "view_alt": ""}])
            edits["done"].append(c["done"])
            continue
        given = pics[c["attached"] - 1] if 1 <= c["attached"] <= len(pics) else None
        report = []
        try:
            values, photo = camera.take(c["do"], n, story, given, c, report)
        except Exception as why:        # one picture that can't be taken doesn't stop the rest
            values, photo = {}, ""
            report.append(str(why)[:200])
        if values:
            edits["set"].append([n, values])
        edits["photo"] = photo or edits["photo"]
        (edits["done"] if values or photo else edits["not"]).append(c["done"] + ("" if values or photo else f" ({' '.join(report) or 'no picture showed it'})"))
    return done(edits)


class Camera:
    """Takes the new pictures with scripts/pictures.py."""
    draft = staticmethod(pictures_of)

    def __init__(self, folder, name, ask):
        self.folder, self.name, self.ask = folder, name, ask

    def take(self, kind, which, story, given, change, report):
        """(what to set on the story, the front page's new picture)"""
        import pictures
        from PIL import Image
        from playwright.sync_api import sync_playwright
        alt, stem = " ".join(change["alt"].split()), Path(which).stem if isinstance(which, str) else f"{self.name}-{which}"
        if kind == "front":
            if given:
                return {}, pictures.save(given, self.folder, f"{self.name}-front", photo=True)
            return {}, pictures.cover([f"screen: {story['screen']}"], [self.folder, ROOT / "static/img"], self.folder, self.name) if story["screen"] else ""
        if given:
            got = given, alt
        else:
            with sync_playwright() as play:
                got = pictures.phone(story, play, self.ask, report, change["wish"]) if kind == "phone" else pictures.wide([story], pictures.library(), play, self.ask, report, change["wish"]).get(story["key"])
        if not got:
            return {}, ""
        if kind == "wide":
            return {"view": pictures.save(got[0], self.folder, f"{stem}-view"), "view_alt": got[1]}, ""
        story["screen"] = pictures.save(got[0], self.folder, f"{stem}-screen")
        return {"screen": story["screen"], "alt": got[1]}, ""


def covers(changed, root):
    """The front pages that show one of these stories get its new picture."""
    for path in (root / "_drafts").glob("*.md"):
        text = path.read_text()
        ids = [str(i) for i in yaml.safe_load(text.split("---\n", 2)[1]).get("stories") or []]
        if f"photo: {path.stem}-front.jpg" in text and changed & set(ids):
            from pictures import cover
            cover([(root / f"stories/{i}.md").read_text() for i in ids], [root / "static/img"], root / "static/img", path.stem)


def place(out, root=ROOT):
    """Puts the changes in the texts as they are now, and writes the answer for the issue."""
    edits = json.loads((out / "edits.json").read_text())
    for pic in (out / "static/img").glob("*"):
        shutil.copy(pic, root / "static/img")
    for path in edits["written"]:
        (root / path).parent.mkdir(exist_ok=True)
        shutil.copy(out / path, root / path)
    for path in edits["gone"]:
        (root / path).unlink(missing_ok=True)
    files = {p: (root / p).read_text() for p in edits["files"] if (root / p).exists()}
    if edits["files"] and not files:
        edits["not"].append("It has been printed or taken away in the meantime")
    for old, text in edits["text"] if files else []:
        if not any(holds(p, t, old) for p, t in files.items()):
            edits["not"].append(f"“{old[:80]}” is no longer there")
        files = {p: swap(p, t, old, text) for p, t in files.items()}
    for which, values in edits["set"] if files else []:
        values = {k: " ".join(v.split()) for k, v in values.items()}
        if isinstance(which, str):
            files[which] = own(files[which], values)
        else:
            first = next(iter(files))
            files[first] = settle(files[first], which, values)
    if edits["photo"] and files:
        first = next(iter(files))
        _, front, body = files[first].split("---\n", 2)
        front = re.sub(r"^photo: .*\n", "", front, flags=re.M)
        files[first] = f"---\n{front}photo: {edits['photo']}\n---\n{body}"
    for path, text in files.items():
        (root / path).write_text(text)
    if not edits["photo"]:
        covers({Path(p).stem for p in [*files, *edits["written"]] if p.startswith("stories/")}, root)
    build.build(root, out / "site")         # it must still be a paper
    pics = [p for _, v in edits["set"] for k, p in v.items() if k in ("screen", "view") and p] + [edits["photo"]] * bool(edits["photo"])
    lines = [f"- {d}" for d in edits["done"]] + [f"- **Not done:** {n}" for n in edits["not"]] + ([""] + [edits["answer"]] if edits["answer"] else [])
    if edits["done"]:
        lines += ["", *(f'<img src="https://raw.githubusercontent.com/{stories.REPO}/SHA/static/img/{p}" width="{240 if "-screen" in p else 480}" alt="">' for p in dict.fromkeys(pics))]
        if first := next((p for p in files if p.startswith(("_drafts", "_posts"))), ""):
            lines += ["", f"See it in a few minutes: https://emkay.ai/news/{'proof-' if first.startswith('_drafts') else ''}{Path(first).stem}.html"]
    (out / "answer.md").write_text("\n".join(lines).strip() + "\n")
    return edits


def labels(number, edits, ask=stories.gh):
    where = f"repos/{stories.REPO}/issues/{number}"
    there = {x["name"] for x in ask(f"{where}/labels")}
    for name in there & set(edits["remove"]):
        ask("-X", "DELETE", f"{where}/labels/{name.replace(' ', '%20')}")
    if edits["add"]:
        ask(f"{where}/labels", body={"labels": edits["add"]})


if __name__ == "__main__":
    if sys.argv[1] == "think":
        try:
            print(json.dumps(think(int(sys.argv[2]), Path(sys.argv[3]), draft=sys.argv[4:] == ["draft"]), ensure_ascii=False, indent=1))
        except SystemExit as why:       # Claude didn't answer: the issue is told why, and the label comes off, so it can be put on again
            said = str(why) if str(why).startswith("There is no money") else "Claude didn't answer. Try again in a little while"
            print(why, file=sys.stderr)
            (Path(sys.argv[3]) / "edits.json").write_text(json.dumps({**new(), "not": [said], "remove": ["write a draft"]}, ensure_ascii=False))
    elif sys.argv[1] == "labels":
        labels(sys.argv[2], json.loads((Path(sys.argv[3]) / "edits.json").read_text()))
    else:
        place(Path(sys.argv[2]))
