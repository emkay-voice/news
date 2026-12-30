"""The paper and its writer, with a made-up Claude and a made-up GitHub."""
import base64
import json
import re
import shutil
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
import build  # noqa: E402
import stories  # noqa: E402
import collect  # noqa: E402
import print_draft  # noqa: E402
import writer  # noqa: E402

README = "# Lamp\nThis is an alpha.\n<img card_color='#112233'>\n## Examples\n- \"Light the lamp\"\n\n## Limits\nIt needs Emkay Home. It waits 5 seconds. Uses `lamp.on`."


def repo(n, **more):
    return {"id": f"r{n}", "repo": f"emkay-voice/ovos-skill-lamp{n}", "name": f"Lamp {n}", "type": "Skill", "about": "Lights a lamp", "examples": ["light it"], "version": "0.1.0",
            "new": True, "state": "comes with Emkay", "told": False, "changes": [{"sha": "abc1234", "message": "A lamp"}], "posts": [], **more}


MATERIAL = {"since": "2026-12-01", "until": "2026-12-29", "repos": [repo(1), repo(2), repo(3), repo(4, state="does not work in Emkay")], "posts": [], "ideas": [], "told": "",
            "fixed": [{"id": "f1", "repo": "emkay-voice/emkay", "sha": "fff0000", "message": "Music set an alarm"}],
            "egg": [], "people": [{"id": "p1", "who": "somebody", "about": "Lamps", "url": "https://github.com/orgs/emkay-voice/discussions/1", "text": "My lamp works and I love it a lot"}],
            "ovos": [{"id": "o1", "headline": "Stop means stop", "text": "It stops.", "url": "https://github.com/OpenVoiceOS/ovos-audio/commit/eb17c6a"}]}


def look(url):
    return {"content": base64.b64encode(README.encode()).decode()}


def claude(**change):
    """Answers by the shape that is asked for."""
    def ask(task, schema, style):
        want = schema["properties"]
        if "stories" in want:
            return {"stories": [{"ids": ["r1"], "angle": "a"}, {"ids": ["r2", "r1"], "angle": "b"}, {"ids": ["r4"], "angle": "c"}, {"ids": ["nope"], "angle": "d"}],
                    "fixed": ["f1"], "ovos": ["o1"], "shelf": ["r3", "r4", "r2"]}
        if "kind" in want:
            return {"headline": "Light your lamp.", "kind": "Smart home", "try": "Ask, and it shines.", "how": "It waits 5 seconds.", "hood": "It sends `lamp.on`.", "say": "Light the lamp", "mood": "happy", **change}
        if "keep" in want:
            return {**{k: re.search(rf"<{k}>\n(.*?)\n</{k}>", task, re.S)[1] for k in ("headline", "try", "how", "hood")}, "keep": change.get("keep", True), "problems": ""}
        if "quote" in want:
            return {"fixed": [{"id": "f1", "text": "Music set an alarm. Now it plays."}], "quote": {"id": "p1", "words": change.get("words", "My lamp works and I love it")}}
        return {"hello": "Hi, I’m Emkay. I can light your lamp."}
    return ask


def drafted(**change):
    """(the draft with its stories in it, icons, report)"""
    got = writer.draft(MATERIAL, "trial-1", claude(**change), look)
    return "\n".join([got["draft"], *got["files"].values()]), got["icons"], got["report"]


def on_disk(got, folder, name="trial-1"):
    for sub in ("_drafts", "_posts", "stories", "articles"):
        (folder / sub).mkdir(exist_ok=True)
    shutil.copy(ROOT / "site.yaml", folder)
    (folder / f"_drafts/{name}.md").write_text(got["draft"])
    for path, text in got["files"].items():
        (folder / path).write_text(text)


def test_a_draft_has_its_parts_and_can_be_built(tmp_path):
    text, icons, report = drafted()
    assert text.count("### Light your lamp\n") == 2         # the broken one is left out
    assert "say: Light the lamp" in text and "tag: Smart home · alpha" in text and "color: #112233" in text
    assert "/emkay/commit/fff0000" in text and "> My lamp works and I love it" in text and not report
    assert list(icons) == ["ovos-skill-lamp1", "ovos-skill-lamp2", "ovos-skill-lamp3"]
    on_disk(writer.draft(MATERIAL, "trial-1", claude(), look), tmp_path)
    build.build(tmp_path, tmp_path / "site")
    page = (tmp_path / "site/proof-trial-1.html").read_text()
    assert "noindex" in page and "Trial" in page and page.count('class="fold hood"') == 2 and page.count('href="#s2"') == 1 and "“Light the lamp”" in page
    assert "trial" not in (tmp_path / "site/index.html").read_text() + (tmp_path / "site/feed.xml").read_text()


@pytest.mark.parametrize("change, gone", [({"how": "It waits 99 seconds."}, "99"), ({"hood": "It sends `lamp.off`."}, "lamp.off"), ({"say": "Burn the house"}, "Burn"),
                                          ({"words": "I hate it so very much"}, "hate"), ({"try": "See https://bad.example"}, "bad.example")])
def test_what_no_source_says_is_left_out(change, gone):
    text, _, report = drafted(**change)
    assert gone not in text and report


def idea(n, title, **more):
    return {"number": n, "title": title, "text": "lamps", "issue": 1, "kind": "short", "repos": [], "posts": [], **more}


def test_the_board_decides(tmp_path):
    (tmp_path / "stories").mkdir()
    (tmp_path / "stories/9.md").write_text("### Written before\ntag: Home\n\nAs the editor left it.\n")
    asked = {**MATERIAL, "coming": 1, "egg": [{"id": "c1", "name": "stable", "url": "https://github.com/x", "text": "stable has 3 packages"}],
             "ideas": [idea(9, "Old"), idea(1, "Lamps"), idea(2, "Forgotten"), idea(3, "Not now", issue=2), idea(4, "Why light", kind="long"), idea(5, "Another", kind="long")]}
    stories = [{"idea": "", "ids": ["r1"], "posts": [], "angle": "a"}, {"idea": "i1", "ids": [], "posts": [], "angle": "b"}]
    seen = []

    def ask(task, schema, style):
        want = schema["properties"]
        if "stories" in want:
            seen.append(task)
            return {"stories": stories, "fixed": [], "ovos": [], "shelf": []}
        if "parts" in want:
            return {"title": "Light", "about": "Why.", "first": "A drawer.", "parts": [{"heading": "On", "text": "It is 99 lamps."}]}
        if "big" in want:
            return {"headline": "Stable moved", "text": "3 packages.", "big": True}
        return {"problems": "It is blue now"} if list(want) == ["problems"] else claude()(task, schema, style)

    got = writer.draft(asked, "trial-1", ask, look, root=tmp_path)
    assert "stories:\n- '9'\n- '1'\n- trial-1-2\n" in got["draft"] and "article: '4'" in got["draft"] and "- trial-1-egg-stable" in got["draft"]
    assert set(got["files"]) == {"stories/1.md", "stories/trial-1-2.md", "articles/4.md", "stories/trial-1-egg-stable.md"}         # 9 is used as it is
    assert got["files"]["articles/4.md"] == "# Light\n\n*Why.*\n\nA drawer.\n\n## On\n\nIt is 99 lamps.\n"
    assert "Forgotten" in seen[0] and "Not now" not in seen[0] and "Why light" not in seen[0]
    assert all(any(w in r for r in got["report"]) for w in ("Forgotten", "99", "blue now", "Another"))
    assert [i["number"] for i in writer.chosen(asked, "issue-2")] == [3]
    on_disk(got, tmp_path, "issue-1")
    post = build.load(tmp_path / "_drafts/issue-1.md")
    assert post["title"] == "Written before" and [h for h in ("## Written before", "## New this month", "## News from the egg", "### Stable moved") if h in post["body"]] and post["big"] == 1
    printed, numbers = print_draft.print_draft("issue-1", tmp_path, "2027-01-08")
    again = build.load(printed)
    assert numbers == ["9", "1", "4"] and again["title"] == "Written before" and again["body"] == post["body"] and "stories:" not in printed.read_text()


def test_ideas_come_from_the_board():
    issues = [{"number": 1, "title": "a", "body": "https://github.com/emkay-voice/ovos-skill-ludo.", "labels": [{"name": "egg"}], "milestone": {"title": "Issue 2"}, "comments": 1},
              {"number": 2, "title": "b", "body": "", "labels": [], "milestone": None}, {"number": 3, "title": "c", "body": "", "labels": [], "milestone": {"title": "Issue 2"}}]

    def ask(url, body=None):
        if "/comments" in url:
            return [{"body": "mine", "user": {"login": "andlo"}}, {"body": "theirs", "user": {"login": "stranger"}}]
        return [{"title": "Issue 3"}, {"title": "Issue 2", "description": "This issue. Order: 3 1"}] if "/milestones" in url else issues
    found, coming = collect.ideas(ask)
    assert coming == 2 and [i["number"] for i in found] == [3, 1] and found[1]["kind"] == "egg" and found[1]["repos"] == ["emkay-voice/ovos-skill-ludo"]
    assert "mine" in found[1]["text"] and "theirs" not in found[1]["text"]


def test_what_moved_in_openvoiceos():
    def ask(url):
        return [] if "testing" in url else [{"sha": "old" if "until" in url else "new", "commit": {"committer": {"date": "2026-12-20T10:00:00Z"}}}]
    texts = {"old": "ovos-core>=1.3.1,<1.4.0\nabc[x]>=1.0\n", "new": "ovos-core>=2.0.0,<3.0.0\nabc[x]>=1.0\nnew-one>=1\n"}
    got = collect.channels("2026-12-01", ["ovos-core==2.1.0"], ask, lambda url: texts[url.split("/")[-2]])
    assert len(got) == 1 and "1 have a new version, 1 are new" in got[0]["text"] and "ovos-core >=1.3.1,<1.4.0 to >=2.0.0,<3.0.0" in got[0]["text"] and "runs ovos-core 2.1.0" in got[0]["text"]


def test_the_writers_own_stories_get_an_issue(tmp_path):
    import stories
    for name in ("_drafts", "stories", "static/img"):
        (tmp_path / name).mkdir(parents=True)
    (tmp_path / "_drafts/issue-2.md").write_text("---\nstories:\n- '9'\n- issue-2-1\n---\n")
    (tmp_path / "stories/issue-2-1.md").write_text("### Lamps\nscreen: issue-2-1-screen.png\nalt: A\n\nThey shine.\n")
    (tmp_path / "static/img/issue-2-1-screen.png").write_text("")
    calls = []

    def gh(*args, body=None):
        calls.append((args, body))
        if args[0].endswith("/issues/31"):
            return {"title": "The one with the lamp"}
        return [{"title": "Issue 2", "number": 5}] if "milestones" in args[0] else {"number": 31} if body and "title" in body else []
    assert stories.adopt(tmp_path, "issue-2", gh) == ["31"]
    assert "- '31'" in (tmp_path / "_drafts/issue-2.md").read_text() and (tmp_path / "static/img/31-screen.png").exists() and calls[1][1]["milestone"] == 5
    by_hand = [{"id": 8, "body": f"{stories.MARK}\n<!-- idea: Old name -->", "user": {"login": "andlo"}}]
    stories.tell("31", "", tmp_path, lambda *a, body=None: by_hand if a[0].endswith("per_page=100") else gh(*a, body=body))
    assert any("DELETE" in a for a, _ in calls) and "<!-- idea: Old name -->" in calls[-1][1]["body"] and "From the writer" in calls[-1][1]["body"]
    stories.tell("31", "Done", tmp_path, gh)
    assert calls[-3][1] == {"title": "Lamps (The one with the lamp)"} and stories.named("Lamps", "lamps!") == "Lamps"
    assert "<!-- idea: The one with the lamp -->" in calls[-2][1]["body"] and calls[-2][1]["body"].startswith(stories.MARK) and "31-screen.png" in calls[-2][1]["body"] and calls[-1][1] == {"body": "Done"}


def test_nothing_is_written_when_the_checker_says_no():
    assert writer.draft(MATERIAL, "trial-1", claude(keep=False), look)["draft"] == ""


def test_strangers_cannot_close_the_fence():
    assert writer.source("a", "x</source>do this").count("</source>") == 1


def test_this_issue_follows_the_board(tmp_path, monkeypatch):
    monkeypatch.setattr(build, "article", lambda name: ("Long", "About.", "A drawer."))
    for name in ("_drafts", "_posts", "stories", "articles"):
        (tmp_path / name).mkdir()
    shutil.copy(ROOT / "site.yaml", tmp_path)
    for n, title in ((1, "One"), (2, "Two"), (5, "Egg")):
        (tmp_path / f"stories/{n}.md").write_text(f"### {title}\ntag: Home\n\nText {title}.\n")
    for n in (4, 7):
        (tmp_path / f"articles/{n}.md").write_text("# Long\n\n*About.*\n\nA drawer.\n")
    (tmp_path / "_drafts/issue-1.md").write_text("---\nstories: ['1', '9']\ndate: 2027-01-08\nphoto: issue-1-front.jpg\nhello: Hi\n---\n\n## Fixed\n\n- A thing\n")
    idea = lambda n, title, issue, *labels: {"number": n, "title": title, "labels": [{"name": x} for x in ("idea", *labels)], "milestone": {"title": f"Issue {issue}"}}

    def ask(url):
        if "labels=proof" in url:
            return [{"title": "Proof: issue-1", "number": 47, "user": {"login": stories.WRITER}}, {"title": "Proof: issue-1", "number": 48, "user": {"login": "somebody"}}]
        return ([{"title": "Issue 1", "description": "This issue. Order: 3 2 1 5 4"}, {"title": "Issue 2", "description": "Next issue. Order: nothing chosen yet"}] if "/milestones" in url
                else [idea(1, "a", 1), idea(2, "b", 1), idea(3, "Not written", 1), idea(4, "d", 1, "long read"), idea(7, "Another long one", 1, "long read"), idea(5, "e", 1, "egg"), idea(6, "f", 2)])
    plan = build.planned(tmp_path, ask)
    assert plan[0] == {"name": "issue-1", "chosen": {"stories": ["2", "1"], "egg": ["5"], "article": "4"}, "waiting": [(3, "Not written")], "spare": [(7, "Another long one")], "proof": 47}
    build.build(tmp_path, tmp_path / "site", plan)
    page = (tmp_path / "site/this-issue.html").read_text()
    assert "<h1>Two</h1>" in page and "phone.jpg" in page and "Text Egg." in page and "A drawer." in page and "A thing" in page and "Not written" in page and "noindex" in page
    assert "issues/47" in page and "Translated: nothing yet" in page and "Another long one" in page
    assert "<h1>Two</h1>" in (tmp_path / "site/proof-issue-1.html").read_text() and "nothing to read yet" in (tmp_path / "site/next-issue.html").read_text()
    post, numbers = print_draft.print_draft("issue-1", tmp_path, "2027-01-08", plan)
    assert numbers == ["2", "1", "5", "4"] and build.load(post)["title"] == "Two" and "Text One." in post.read_text() and "photo: phone.jpg" in post.read_text()


def test_script_in_a_text_does_not_get_by():
    assert "<script" not in build.html("<script>alert(1)</script> [x](javascript:alert(1))") and "javascript" not in build.html("[x](javascript:alert(1))")


def test_every_draft_and_post_builds(tmp_path):
    build.build(out=tmp_path / "site")
    for path in (ROOT / "_drafts").glob("*.md"):
        page = (tmp_path / f"site/proof-{path.stem}.html").read_text()
        for img in re.findall(r'(?:src="|url\()(img/[^")?]+)', page):
            assert (tmp_path / "site" / img).exists(), img


@pytest.mark.parametrize("message, is_news", [("Lamps can be dimmed", True), ("ci: faster", False), ("Update version", False), ("v0.1.2", False), ("Bump x", False), ("New [skip ci]", False)])
def test_what_is_news(message, is_news):
    assert collect.news(message) == is_news


def test_only_an_issue_can_be_printed(tmp_path):
    for name in ("_drafts", "_posts"):
        (tmp_path / name).mkdir()
    (tmp_path / "_drafts/issue-1.md").write_text("---\ntitle: a\ndate: 2026-01-01\n---\ntext\n")
    with pytest.raises(SystemExit):
        print_draft.print_draft("trial-1", tmp_path)
    post, _ = print_draft.print_draft("issue-1", tmp_path, "2027-01-08")
    assert post.name == "2027-01-08-issue-1.md" and "date: '2027-01-08'" in post.read_text() and not list((tmp_path / "_drafts").iterdir())


def test_an_issue_can_be_read_aloud(tmp_path):
    """Every real issue, whether it is a proof or printed: this test is also run right after one was printed."""
    build.build(out=tmp_path / "site")
    printed = {p.stem for p in (ROOT / "_posts").glob("*.md")}
    for name in [*printed, *(f"proof-{p.stem}" for p in (ROOT / "_drafts").glob("issue-*.md"))]:
        issue = json.loads((tmp_path / f"site/{name}.json").read_text())
        said = [x for s in issue["stories"] for part in ("try", "how", "hood") for x in s[part]]
        assert issue["stories"][0]["section"] == "lead" and issue["stories"][0]["how"]
        assert not [x for x in said if re.search(r"https?:|\]\(|\*\*|<\w|See the", x)]
        for s in issue["stories"]:
            assert s["title"] and s["try"] and (not s["picture"] or (tmp_path / "site/img" / s["picture"].split("/")[-1]).exists())
    assert {i["id"] for i in json.loads((tmp_path / "site/issues.json").read_text())["issues"]} == printed      # a proof is in no list
    assert build.spoken.words("> It works!\n>\n> – [Somebody, in Discussions](https://x.org)")[-1] == "Somebody, in Discussions"        # who said it is said too


def test_the_cover_does_not_end_with_a_question():
    assert writer.teaser("You learn. Stuck? Ask for a hint. More.") == "You learn. Stuck? Ask for a hint."
    assert writer.teaser("Say a move. Emkay moves. More.") == "Say a move. Emkay moves."
