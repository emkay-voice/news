import io
import json
import re
import sys
import tarfile
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))

import announce  # noqa: E402
import build  # noqa: E402
import claude  # noqa: E402
import correct  # noqa: E402
import due  # noqa: E402
import translate  # noqa: E402

STORY = """### Maths out loud

tag: Learning
icon: ovos-skill-math-teacher
say: Teach me maths

Ask for maths. It waits for you. And there is [more](https://emkay.ai/).

#### How it works

It asks, and you answer.

#### Under the hood

The skill `ovos-skill-math-teacher` does it.
"""


def paper(tmp_path):
    for name in ("stories", "_drafts", "_posts", "translations"):
        (tmp_path / name).mkdir()
    (tmp_path / "stories/7.md").write_text(STORY)
    (tmp_path / "_drafts/issue-1.md").write_text(
        "---\nstories: ['7']\ndate: 2027-01-08\nnumber: Issue 1\nmonth: January 2027\nhello: Hi!\nshelf:\n- {skill: ovos-skill-chess, name: Chess, say: play chess}\n---\n\n## From you\n\n> It works!\n\nThank you.\n")
    (tmp_path / "site.yaml").write_text((ROOT / "site.yaml").read_text())
    return {"name": "issue-1", "chosen": {"stories": ["7"]}, "waiting": []}


def skills(url):
    """The files of a skill, as GitHub packs them."""
    math = "math" in url
    data = io.BytesIO()
    with tarfile.open(fileobj=data, mode="w:gz") as tar:
        for lang, name, says in (("en-US", "Maths" if math else "Chess", ["Teach me maths."] if math else ["play chess"]), ("da-DK", "Matematik" if math else "Skak", ["Lær mig matematik."] if math else ["spil skak"])):
            for path, text in ((f"x-main/locale/{lang}/skill.json", json.dumps({"name": name, "examples": says})), (f"x-main/locale/{lang}/intents/a.intent", "(hej|dav)\n")):
                info = tarfile.TarInfo(path)
                info.size = len(text.encode())
                tar.addfile(info, io.BytesIO(text.encode()))
    return data.getvalue()


def ask(task, schema, style):
    if "places" in schema["properties"]:
        return {"places": [{"n": int(n), "words": "asks", "why": "nobody says that"} for n, t in re.findall(r'<source id="(\d+)">\n(.*?)\n</source>', task, re.S) if "It asks" in t]}
    if task.startswith("An editor"):
        assert task.count(" notes") == 2        # the word in the task, and one text
        return {"texts": [{"n": int(n), "text": t + "!"} for n, t in re.findall(r'<source id="(\d+) Dansk">\n(.*?)\n</source>', task, re.S)]}
    return {"texts": [{"n": int(n), "text": "DA " + t} for n, t in re.findall(r'<source id="(\d+)">\n(.*?)\n</source>', task, re.S)]}


def made(tmp_path, ask=ask):
    plan = paper(tmp_path)
    report = translate.run(build.this(plan, tmp_path), ["da"], tmp_path / "out", ask, skills, tmp_path)
    translate.place(tmp_path / "out", tmp_path)
    build.build(tmp_path, tmp_path / "site", [plan])
    return plan, report


def test_a_page_in_danish(tmp_path):
    plan, _ = made(tmp_path)
    page = (tmp_path / "site/this-issue.da.html").read_text()
    assert '<html lang="da">' in page and "DA Maths out loud" in page and "DA It asks, and you answer." in page
    assert "“Lær mig matematik.”" in page and "Skak" in page and "“spil skak”" in page        # the skill's own words
    assert "DA The skill <code>ovos-skill-math-teacher</code> does it." in page
    assert "DA It asks, and you answer.!" in page                                             # the editor's note was used
    assert "It works!" in page and "DA It works!" not in page                                 # what somebody said stays as it was
    assert "where=this-issue.da%20%28Dansk%29%2C%20story%201" in page       # not in the story's own issue, that is the English one
    assert "machine translated" in page and "not translated yet" not in page
    assert 'href="this-issue.da.html"' in (tmp_path / "site/this-issue.html").read_text()
    data = json.loads((tmp_path / "site/this-issue.da.json").read_text())
    assert data["language"] == "da" and data["stories"][0]["say"] == "Lær mig matematik." and data["stories"][1]["title"] == "DA From you"
    assert not (tmp_path / "site/this-issue.fr.html").exists()
    assert build.Speaking.code == "en"
    assert translate.wanted(build.this(plan, tmp_path), "da", {"title": "x", "url": "x", "repo": "x", "tell": "x", "links": {}, "description": "x"}, tmp_path) == ([], [])


def test_only_what_was_changed_is_translated_again(tmp_path):
    plan, _ = made(tmp_path)
    (tmp_path / "stories/7.md").write_text(STORY.replace("It asks, and", "It asks. Then"))
    build.build(tmp_path, tmp_path / "site", [plan])
    page = (tmp_path / "site/this-issue.da.html").read_text()
    assert "It asks. Then you answer." in page and "1 text not translated yet" in page
    asked = []
    translate.run(build.this(plan, tmp_path), ["da"], tmp_path / "out", lambda *a: asked.append(a[0]) or ask(*a), skills, tmp_path)
    assert asked[0].count("<source id=") == 2           # what Emkay understands, and the one text


def test_a_lost_link_is_not_used(tmp_path):
    def careless(task, schema, style):
        got = ask(task, schema, style)
        if "places" in got:
            return got
        return {"texts": [{**t, "text": re.sub(r"\[(.*?)\]\(.*?\)", r"\1", t["text"])} for t in got["texts"]]}
    _, report = made(tmp_path, careless)
    assert any("Stays in English" in r and "Ask for maths" in r for r in report)


def test_every_language_keeps_the_places():
    for path in (ROOT / "translations").glob("*.json"):
        assert path.stem in build.LANGUAGES
        for a, b in json.loads(path.read_text()).items():
            assert "|" in a or re.findall(r"\{\w+\}", a) == [] or sorted(re.findall(r"\{\w+\}", a)) == sorted(re.findall(r"\{\w+\}", b)), (path.name, a)


def test_a_translation_is_corrected_from_an_issue(tmp_path):
    made(tmp_path)
    issue = {"number": 9, "title": "this-issue.da (Dansk): ", "body": "It says it wrong", "labels": [{"name": "correction"}]}
    name, files, which = correct.paper(issue, tmp_path)
    path, text = next(iter(files.items()))
    assert (name, path, which) == ("this-issue.da", "translations/da.json", [])
    assert correct.holds(path, text, "DA It asks") and not correct.holds(path, text, '"It asks, and')
    new = json.loads(correct.swap(path, text, "It asks", 'Den "spørger"'))
    assert new["It asks, and you answer."] == 'DA Den "spørger", and you answer.!'


def test_all_the_languages_at_once(tmp_path, monkeypatch):
    monkeypatch.setattr(translate, "AT_ONCE", 200)
    plan, sent = paper(tmp_path), []

    def send(questions, until):
        sent.append(len(questions))
        def one(q):
            if "Translate every text to Français" in q[0]:
                return RuntimeError("expired")
            return ask(*q) if "Dansk" in q[0] else {k: [] for k in q[1]["properties"]}
        return [one(q) for q in questions]
    report = translate.run(build.this(plan, tmp_path), ["da", "fr"], tmp_path / "out", None, skills, tmp_path, lambda jobs: claude.together(jobs, send))
    translate.place(tmp_path / "out", tmp_path)
    assert len(sent) <= 4 and sent[0] > 4 and sent[0] % 2 == 0         # everybody's first question goes in the first batch
    assert "DA It asks, and you answer.!" in json.loads((tmp_path / "translations/da.json").read_text()).values()
    assert any("got no answer (expired)" in r for r in report)
    missing = translate.left(build.this(plan, tmp_path), tmp_path)
    assert "da" not in missing and missing["fr"] > 10


def test_a_batch(monkeypatch):
    asked, looks = [], iter(['{"id": "b", "processing_status": "in_progress"}', '{"id": "b", "processing_status": "ended", "results_url": "https://x/r"}',
                             '{"custom_id":"q1","result":{"type":"errored"}}\n{"custom_id":"q0","result":{"type":"succeeded","message":{"content":[{"type":"text","text":"{\\"a\\": 1}"}],"stop_reason":"end_turn","usage":{"input_tokens":10,"output_tokens":4}}}}'])
    monkeypatch.setattr(claude, "who", dict)
    monkeypatch.setattr(claude, "post", lambda url, body, **h: asked.append(body) or {"id": "b", "processing_status": "in_progress"})
    monkeypatch.setattr(claude, "fetch", lambda url: next(looks))
    monkeypatch.setattr(claude, "halved", [0, 0])
    got = claude.answers([("one", {}, "s"), ("two", {}, "s")], 9e9 + 1e9, 0)
    assert got[0] == {"a": 1} and str(got[1]) == "errored" and claude.halved == [10, 4]
    assert [q["custom_id"] for q in asked[0]["requests"]] == ["q0", "q1"]


def test_the_issue_is_announced(tmp_path):
    made(tmp_path)
    (tmp_path / "_drafts/issue-1.md").rename(tmp_path / "_posts/2027-01-01-issue-1.md")
    path = tmp_path / "_posts/2027-01-01-issue-1.md"
    path.write_text(path.read_text().replace("## From you", "## Maths out loud\n" + STORY.split("\n", 1)[1] + "\n## From you").replace("stories: ['7']", "title: Maths out loud"))
    sent, there = [], {"id": "R", "discussionCategories": {"nodes": [{"id": "A", "name": "Announcements"}]}, "discussions": {"nodes": []}}

    def github(query, **values):
        if not values:
            return {"repository": there}
        sent.append(values)
        return {"createDiscussion": {"discussion": {"url": "https://x"}}}
    assert announce.main("issue-1", root=tmp_path, ask=github, there=lambda url: True) == "https://x"
    assert sent[0]["c"] == "A" and sent[0]["t"] == "Emkay Out Loud, issue 1: Maths out loud"
    assert "2027-01-01-issue-1.html#s1)** – Ask for maths." in sent[0]["b"] and "Read it in English or Dansk." in sent[0]["b"]
    hidden = sent[0]["b"].split("<!-- emkay")[1]
    assert f"\nen: {announce.OUT} Maths out loud." in hidden and f"\nda: DA {announce.OUT} DA Maths out loud." in hidden and "\ntitle.da: Emkay Out Loud: DA Maths" in hidden and "\nfr:" not in hidden
    there["discussions"]["nodes"].append({"title": sent[0]["t"], "url": "https://x"})
    announce.main("issue-1", root=tmp_path, ask=github, there=lambda url: True)
    assert len(sent) == 1


def test_the_writer_starts_a_week_before(tmp_path):
    (tmp_path / "_drafts").mkdir()
    stones = [{"title": "Issue 3", "due_on": "2027-02-05T00:00:00Z"}, {"title": "Issue 2", "due_on": "2027-01-22T00:00:00Z"}]
    look = lambda url: stones if "milestones" in url else []
    day = lambda d: datetime(2027, 1, d, 5, tzinfo=timezone.utc)
    assert due.due(look, tmp_path, day(10)) == "" and due.due(look, tmp_path, day(15)) == "issue-2"
    (tmp_path / "_drafts/issue-2.md").write_text("x")
    assert due.due(look, tmp_path, day(15)) == ""

