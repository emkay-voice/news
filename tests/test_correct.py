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
    monkeypatch.setattr(correct.find, "__defaults__", (tmp_path,))
    monkeypatch.setattr(build, "ROOT", tmp_path)
    return tmp_path


def github(who="andlo", body="trial-9, story 2: there are 18 stations"):
    def look(url):
        if url.endswith("/permission"):
            return {"permission": "admin" if "andlo" in url else "read"}
        if "/issues/" in url:
            return {"title": "trial-9, story 2: Radio", "body": body, "user": {"login": who}, "comments": 0}
        return {"versions": []} if "build.json" in url else {"content": ""}
    return look


def change(do, story=1, **more):
    return {"do": do, "story": story, "old": "", "new": "", "wish": "", "attached": 0, "alt": "", "done": f"{do} {story}", **more}


class Camera:
    def take(self, kind, n, story, given, change, report):
        assert story["repos"][0]["repo"] == "emkay-voice/ovos-skill-lamp" or n != 1
        return ({"screen": "new.png", "alt": "New"}, "trial-9-front.jpg") if kind == "phone" else ({}, "")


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
