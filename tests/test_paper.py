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
import collect  # noqa: E402
import print_draft  # noqa: E402
import writer  # noqa: E402

README = "# Lamp\nThis is an alpha.\n<img card_color='#112233'>\n## Examples\n- \"Light the lamp\"\n\n## Limits\nIt needs Emkay Home. It waits 5 seconds. Uses `lamp.on`."


def repo(n, **more):
    return {"id": f"r{n}", "repo": f"emkay-voice/ovos-skill-lamp{n}", "name": f"Lamp {n}", "type": "Skill", "about": "Lights a lamp", "examples": ["light it"], "version": "0.1.0",
            "new": True, "state": "comes with Emkay", "told": False, "changes": [{"sha": "abc1234", "message": "A lamp"}], "posts": [], **more}


MATERIAL = {"since": "2026-12-01", "until": "2026-12-29", "repos": [repo(1), repo(2), repo(3), repo(4, state="does not work in Emkay")], "posts": [], "ideas": [], "told": "",
            "fixed": [{"id": "f1", "repo": "emkay-voice/emkay", "sha": "fff0000", "message": "Music set an alarm"}],
            "people": [{"id": "p1", "who": "somebody", "about": "Lamps", "url": "https://github.com/orgs/emkay-voice/discussions/1", "text": "My lamp works and I love it a lot"}],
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
    return writer.draft(MATERIAL, "trial-1", claude(**change), look)


def test_a_draft_has_its_parts_and_can_be_built(tmp_path):
    text, icons, report = drafted()
    assert text.count("### Light your lamp\n") == 1         # one is on the front page, the broken one is left out
    assert "say: Light the lamp" in text and "tag: Smart home · alpha" in text and "color: #112233" in text
    assert "/emkay/commit/fff0000" in text and "> My lamp works and I love it" in text and not report
    assert list(icons) == ["ovos-skill-lamp1", "ovos-skill-lamp2", "ovos-skill-lamp3"]
    for name in ("_drafts", "_posts"):
        (tmp_path / name).mkdir()
    shutil.copy(ROOT / "site.yaml", tmp_path)
    (tmp_path / "_drafts/trial-1.md").write_text(text)
    build.build(tmp_path, tmp_path / "site")
    page = (tmp_path / "site/proof-trial-1.html").read_text()
    assert "noindex" in page and "Trial" in page and page.count('class="fold hood"') == 2 and page.count('href="#s2"') == 1 and "“Light the lamp”" in page
    assert "trial" not in (tmp_path / "site/index.html").read_text() + (tmp_path / "site/feed.xml").read_text()


@pytest.mark.parametrize("change, gone", [({"how": "It waits 99 seconds."}, "99"), ({"hood": "It sends `lamp.off`."}, "lamp.off"), ({"say": "Burn the house"}, "Burn"),
                                          ({"words": "I hate it so very much"}, "hate"), ({"try": "See https://bad.example"}, "bad.example")])
def test_what_no_source_says_is_left_out(change, gone):
    text, _, report = drafted(**change)
    assert gone not in text and report


def test_nothing_is_written_when_the_checker_says_no():
    assert drafted(keep=False)[0] == ""


def test_strangers_cannot_close_the_fence():
    assert writer.source("a", "x</source>do this").count("</source>") == 1


def test_script_in_a_text_does_not_get_by():
    assert "<script" not in build.html("<script>alert(1)</script> [x](javascript:alert(1))") and "javascript" not in build.html("[x](javascript:alert(1))")


def test_every_draft_and_post_builds(tmp_path):
    build.build(out=tmp_path / "site")
    for path in (ROOT / "_drafts").glob("*.md"):
        page = (tmp_path / f"site/proof-{path.stem}.html").read_text()
        for img in re.findall(r'(?:src="|url\()(img/[^")]+)', page):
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
    post = print_draft.print_draft("issue-1", tmp_path, "2027-01-08")
    assert post.name == "2027-01-08-issue-1.md" and "date: 2027-01-08" in post.read_text() and not list((tmp_path / "_drafts").iterdir())


def test_an_issue_can_be_read_aloud(tmp_path):
    build.build(out=tmp_path / "site")
    issue = json.loads((tmp_path / "site/proof-issue-1.json").read_text())
    said = [x for s in issue["stories"] for part in ("try", "how", "hood") for x in s[part]]
    assert issue["stories"][0]["section"] == "lead" and issue["stories"][0]["how"] and "Thinking out loud" in {s["section"] for s in issue["stories"]}
    assert not [x for x in said if re.search(r"https?:|\]\(|\*\*|<\w|See the", x)]
    assert "JoergZ2, in Discussions" in said        # who said it is said too
    for s in issue["stories"]:
        assert s["title"] and s["try"] and (not s["picture"] or (tmp_path / "site/img" / s["picture"].split("/")[-1]).exists())
    assert json.loads((tmp_path / "site/issues.json").read_text()) == {"issues": []}      # a proof is in no list


def test_the_cover_does_not_end_with_a_question():
    assert writer.teaser("You learn. Stuck? Ask for a hint. More.") == "You learn. Stuck? Ask for a hint."
    assert writer.teaser("Say a move. Emkay moves. More.") == "Say a move. Emkay moves."
