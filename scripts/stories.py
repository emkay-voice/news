"""One story is one file, and has one issue. The paper and the issue both show the file, so a correction is made once.

stories/12.md        a story, or a piece for News from the egg: "### Headline", lines of settings (scripts/build.py), and its text
articles/12.md       a long article: "# Title", "*What it is about*", and its text
stories/issue-2-1.md a story the writer chose itself, before it has an issue; a trial's never get one

    python scripts/stories.py adopt out issue-2    gives those the writer chose an issue each, and files their number
    python scripts/stories.py tell 12 [answer.md]  shows the story in issue 12, with an answer under it
"""
import json
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
REPO = "emkay-voice/news"
THIS = "https://emkay.ai/news/this-issue.html"          # what is under This issue on the board
BOARD = "https://github.com/orgs/emkay-voice/projects/2"
MARK = "<!-- the story as it is now -->"
WRITER = "github-actions[bot]"        # the name the workflows write under


def find(number, root=ROOT):
    """The file of a story, or None when it isn't written yet."""
    if not re.fullmatch(r"[a-z0-9-]+", str(number)):
        return None
    return next((p for p in (root / f"stories/{number}.md", root / f"articles/{number}.md") if p.exists()), None)


def parts(text):
    """(headline, the rest) of a story's file."""
    head, _, body = text.partition("\n")
    return head.removeprefix("### ").strip(), body.strip()


def shown(text, sha):
    """The story as GitHub can show it in an issue."""
    import build
    if text.startswith("# "):
        return f"{text.strip()}\n"
    head, body = parts(text)
    found, body = build.meta(body)
    img = lambda key, alt, width: (f'<img src="https://raw.githubusercontent.com/{REPO}/{sha}/static/img/{found[key]}" alt="{found.get(alt, "").replace(chr(34), "")}" width="{width}">\n\n'
                                   if found.get(key) else "")
    say = f"> “{found['say']}”\n\n" if found.get("say") else ""
    first, more = build.layers(body)
    text = "".join(f"\n\n### {name}\n\n{more[name]}" for name in (build.HOW, build.HOOD) if more.get(name))
    return f"## {head}\n\n{found.get('tag', '')}\n\n{img('screen', 'alt', 240)}{img('picture', 'alt', 480)}{first}\n\n{say}{img('view', 'view_alt', 720)}{text}\n"


def gh(*args, body=None):
    done = subprocess.run(["gh", "api", *args, *(["--input", "-"] if body is not None else [])], input=json.dumps(body) if body is not None else None, capture_output=True, text=True)
    if done.returncode:
        raise SystemExit(f"GitHub said no: {done.stderr[:300]}")
    return json.loads(done.stdout) if done.stdout.strip() else None


def named(headline, idea):
    """The issue's title: the story's own, and what we called it when it was an idea, so that it can still be found."""
    same = lambda text: re.sub(r"\W+", " ", text).strip().lower()
    return headline if same(headline) == same(idea) else f"{headline[:180]} ({idea[:70]})"


def tell(number, answer="", root=ROOT, ask=gh):
    """The story in one comment that is kept up to date, its headline as the issue's title, and the answer in a comment of its own, so that somebody is told."""
    sha = subprocess.run(["git", "-C", str(root), "rev-parse", "HEAD"], capture_output=True, text=True).stdout.strip() or "main"
    where = f"repos/{REPO}/issues/{number}/comments"
    if path := find(number, root):
        text, issue = path.read_text(), ask(f"repos/{REPO}/issues/{number}")
        old = next((c for c in ask(f"{where}?per_page=100") if c["body"].startswith(MARK) and c["user"]["login"] in (WRITER, "andlo")), None)
        kept = re.search(r"^<!-- idea: (.*) -->$", old["body"], re.M) if old else None
        idea = kept[1] if kept else issue["title"].replace("--", "–")
        title = named(text.split("\n")[0].lstrip("# ").strip(), idea)
        if title != issue["title"]:
            ask("-X", "PATCH", f"repos/{REPO}/issues/{number}", body={"title": title})
        body = (f"{MARK}\n<!-- idea: {idea} -->\n✍️ **From the writer**\n\n{shown(text, sha)}\n---\n*Something to change? Write it here in your own words.* · "
                f"[This issue]({THIS}) · [The board]({BOARD})")
        if old and old["user"]["login"] != WRITER:         # it was put in by hand: the writer signs its own
            ask("-X", "DELETE", f"repos/{REPO}/issues/comments/{old['id']}")
            old = None
        if old:
            ask("-X", "PATCH", f"repos/{REPO}/issues/comments/{old['id']}", body={"body": body})
        else:
            ask(where, body={"body": body})
    if answer:
        ask(where, body={"body": answer.replace("/news/SHA/", f"/news/{sha}/")})


def adopt(out, name, ask=gh):
    """The writer's own stories get an issue and its number, in the draft too. The numbers."""
    draft, numbers = out / f"_drafts/{name}.md", []
    text = draft.read_text()
    which = next((m["number"] for m in ask(f"repos/{REPO}/milestones?state=open&per_page=100") if m["title"] == name.replace("issue-", "Issue ")), None)
    for path in sorted((out / "stories").glob(f"{name}-*.md")):
        head, _ = parts(path.read_text())
        made = ask(f"repos/{REPO}/issues", body={"title": head, "body": "The writer chose this one itself.", "labels": ["idea", "drafted", "egg" if "-egg-" in path.stem else "short"], **({"milestone": which} if which else {})})
        old, number = path.stem, str(made["number"])
        path.with_name(f"{number}.md").write_text(re.sub(rf"\b{old}-(screen|view)\.png", rf"{number}-\1.png", path.read_text()))
        path.unlink()
        for pic in (out / "static/img").glob(f"{old}-*.png"):
            pic.rename(pic.with_name(pic.name.replace(f"{old}-", f"{number}-", 1)))
        text = re.sub(rf"^- {old}$", f"- '{number}'", text, flags=re.M)
        numbers.append(number)
    draft.write_text(text)
    return numbers


if __name__ == "__main__":
    if sys.argv[1] == "adopt":
        print(*adopt(Path(sys.argv[2]), sys.argv[3]))
    else:
        tell(sys.argv[2], Path(sys.argv[3]).read_text() if len(sys.argv) > 3 else "")
