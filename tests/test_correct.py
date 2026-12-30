"""Corrections, with a made-up editor, a made-up Claude and a made-up camera."""
import json
import shutil
import sys
from pathlib import Path

import pytest

pytest.importorskip("PIL.Image")        # only the writer's job has it
ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
import build  # noqa: E402
import correct  # noqa: E402

DRAFT = """---
title: Lamp
date: 2027-01-08
photo: trial-9-front.jpg
article: long
---

It shines.

## Lamp
tag: Home
icon: ovos-skill-lamp
screen: old.png
alt: Old

It shines.

#### Under the hood

It sends a word.

[ovos-skill-lamp](https://github.com/emkay-voice/ovos-skill-lamp)

## New this month

### Radio
tag: Music

There are 17 stations.

### Blocks

Put them together.

## Fixed

- A thing
"""


@pytest.fixture
def paper(tmp_path, monkeypatch):
    for name in ("_drafts", "_posts", "articles", "static/img"):
        (tmp_path / name).mkdir(parents=True)
    (tmp_path / "_drafts/trial-9.md").write_text(DRAFT)
    (tmp_path / "articles/long.md").write_text("# Why\n\n*About.*\n\nA drawer.\n")
    shutil.copy(ROOT / "icon.png", tmp_path / "static/img/old.png")
    monkeypatch.setattr(correct, "ROOT", tmp_path)
    for f in (correct.find, correct.paper, correct.stories.find):
        monkeypatch.setattr(f, "__defaults__", (tmp_path,))
    shutil.copy(ROOT / "site.yaml", tmp_path)
    shutil.copy(ROOT / "icon.png", tmp_path)
    shutil.copytree(ROOT / "static", tmp_path / "static", dirs_exist_ok=True)
    (tmp_path / "stories").mkdir()
    monkeypatch.setattr(build, "ROOT", tmp_path)
    return tmp_path


def github(who="andlo", body="trial-9, story 2: there are 18 stations", label="correction"):
    def look(url):
        if url.endswith("/permission"):
            return {"permission": "admin" if "andlo" in url else "read"}
        if "/issues/" in url:
            return {"title": "trial-9, story 2: Radio", "body": body, "user": {"login": who}, "comments": 0, "number": 7, "labels": [{"name": label}]}
        return {"versions": []} if "build.json" in url else {"content": ""}
    return look


def change(do, story=1, **more):
    return {"do": do, "story": story, "old": "", "new": "", "wish": "", "attached": 0, "alt": "", "done": f"{do} {story}", **more}


class Camera:
    def draft(self, story, folder, ask, report):
        story["screen"], story["alt"] = "7-screen.png", "A lamp"

    def take(self, kind, n, story, given, change, report):
        assert story["repos"][0]["repo"] == "emkay-voice/ovos-skill-lamp" or n != 1
        return ({"screen": "new.png", "alt": "New"}, "") if kind == "phone" else ({}, "")


def run(paper, *changes, look=None):
    out = paper / "out"
    correct.think(7, out, lambda *_: {"changes": list(changes), "answer": ""}, look or github(), Camera())
    correct.place(out, paper)
    return (paper / "_drafts/trial-9.md").read_text(), (out / "answer.md").read_text()


def test_the_stories_are_numbered_as_on_the_page():
    assert [h for h, *_ in correct.blocks(DRAFT)] == ["Lamp", "Radio", "Blocks"]


def test_words_and_pictures_are_put_right(paper):
    text, answer = run(paper, change("text", 2, old="17 stations", new="18 stations"), change("text", old="A drawer.", new="A shelf."), change("phone"))
    assert "There are 18 stations." in text and "screen: new.png\nalt: New\n" in text and "Old" not in text and "shelf" in (paper / "articles/long.md").read_text()
    assert text.count("photo: ") == 1 and "Not done" not in answer and "proof-trial-9.html" in answer and "new.png" in answer
    assert [h for h, *_ in correct.blocks(text)] == ["Lamp", "Radio", "Blocks"] and text.endswith("## Fixed\n\n- A thing\n")


def test_what_nobody_said_is_not_put_in(paper):
    text, answer = run(paper, change("text", 2, old="17 stations", new="99 stations"), change("text", 2, old="not there", new="x"), change("text", 2, old="17 stations", new="[17](https://bad.example)"), change("wide", 3))
    assert text == DRAFT and answer.count("Not done") == 4


def test_a_picture_can_be_taken_away(paper):
    text, _ = run(paper, change("no phone"))
    assert "screen:" not in text and "alt:" not in text and "icon: ovos-skill-lamp" in text


def test_a_stranger_changes_nothing(paper):
    out = paper / "out"
    asked = []
    edits = correct.think(7, out, lambda *a: asked.append(a), github(who="stranger"), Camera())
    assert not asked and not edits["text"] and not edits["done"] and json.loads((out / "edits.json").read_text()) == edits


def test_a_new_draft_keeps_the_picture_there_was():
    old = "### A\npicture: drawing.jpg\nalt: A drawing\nsay: Who are you?\nface: wink\n\nOld.\n"
    assert correct.kept("### B\ntag: Home\n\nNew.\n", old) == "### B\ntag: Home\npicture: drawing.jpg\nalt: A drawing\nsay: Who are you?\nface: wink\n\nNew.\n"
    assert "drawing" not in correct.kept("### B\nscreen: 1.png\nalt: C\n\nNew.\n", old)


def test_a_story_in_its_own_issue(paper, monkeypatch):
    import collect
    import writer
    look = github(body="Lamps", label="idea")
    known = type("Known", (), {"__init__": lambda self, ask: None, "ours": {"emkay-voice/ovos-skill-lamp": {"name": "Lamp", "description": "Lights"}},
                               "about": lambda self, r: {"id": r, "repo": r, "name": "Lamp", "type": "Skill", "about": "", "examples": ["light it"], "version": "1.0", "icon": "", "state": "comes with Emkay", "posts": []}})
    monkeypatch.setattr(collect, "Known", known)
    monkeypatch.setattr(collect, "commits", lambda *a: [])
    monkeypatch.setattr(writer, "fetch_icons", lambda *a: None)
    act = []

    def ask(task, schema, style):
        want = schema["properties"]
        if "repos" in want:
            return {"repos": ["emkay-voice/ovos-skill-lamp", "somebody/else"]}
        if "kind" in want:
            return {"headline": "Light it", "kind": "Home", "try": "It shines.", "how": "You ask.", "hood": "It sends a word.", "say": "light it", "mood": "happy"}
        if "keep" in want:
            return {"headline": "Light it", "try": "It shines.", "how": "You ask.", "hood": "It sends a word.", "keep": True, "problems": ""}
        if "parts" in want:
            assert "THE DRAFT THERE WAS" in task
            return {"title": "Light", "about": "Why.", "first": "A drawer.", "parts": []}
        return {"changes": act, "answer": ""}

    def go(draft=False):
        out = paper / "out"
        shutil.rmtree(out, ignore_errors=True)
        edits = correct.think(7, out, ask, look, Camera(), draft)
        correct.place(out, paper)
        return edits
    assert not go()["done"]                     # a comment before there is a story is only a note
    edits = go(draft=True)
    text = (paper / "stories/7.md").read_text()
    assert text.startswith("### Light it\n") and "screen: 7-screen.png" in text and edits["add"] == ["drafted", "short"] and "write a draft" in edits["remove"]
    act[:] = [change("text", old="It shines.", new="It glows."), change("phone")]
    go()
    assert "It glows." in (paper / "stories/7.md").read_text() and "screen: new.png\nalt: New\n" in (paper / "stories/7.md").read_text()
    act[:] = [change("long")]
    assert go()["add"] == ["drafted", "long read"] and not (paper / "stories/7.md").exists() and (paper / "articles/7.md").read_text().startswith("# Light\n")
