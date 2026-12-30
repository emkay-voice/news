"""The photographer, with a made-up Emkay and a made-up Claude."""
import sys
from pathlib import Path

import pytest

Image = pytest.importorskip("PIL.Image")        # only the writer's job has it
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))
import pictures  # noqa: E402

STORY = {"key": "r1", "headline": "A lamp", "try": "It shines.", "sayings": ["light it"], "repos": [{"repo": "emkay-voice/ovos-skill-lamp", "state": "tried in Emkay, works"},
         {"repo": "emkay-voice/ovos-skill-chess", "state": "comes with Emkay"}, {"repo": "emkay-voice/blocks", "state": ""}]}


class Page:
    def screenshot(self):
        import io
        out = io.BytesIO()
        Image.new("RGB", (390, 844), "#22a7f0").save(out, "PNG")
        return out.getvalue()

    def wait_for_timeout(self, ms):
        self.waited = ms


class Emkay:
    def __init__(self):
        self.page, self.heard, self.said, self.spoke = Page(), [], [], None

    def say(self, words):
        self.heard.append(words)

    def listen(self, seconds):
        pass

    def tap(self, words):
        return False


def acts(*some):
    left = iter(some)
    return lambda task, schema, style: dict(zip(("do", "words", "alt"), next(left)))


def test_it_talks_until_there_is_a_picture():
    emkay = Emkay()
    image, alt = pictures.direct(STORY, emkay, acts(("say", "light it", ""), ("tap", "Kitchen", ""), ("wait", "", ""), ("keep", "", "A  lamp")))
    assert emkay.heard == ["light it"] and alt == "A lamp" and image.size == (390, 844)


def test_it_can_keep_the_screen_from_when_emkay_spoke():
    emkay = Emkay()
    emkay.spoke = Image.new("RGB", (390, 844), "#ff0000")
    image, _ = pictures.direct(STORY, emkay, acts(("keep spoken", "", "It says who it is")))
    assert image.getpixel((0, 0)) == (255, 0, 0)


def test_it_gives_up():
    assert pictures.direct(STORY, Emkay(), acts(("stop", "", ""))) is None
    assert pictures.direct(STORY, Emkay(), lambda *_: {"do": "wait", "words": "", "alt": ""}) is None


def test_only_what_emkay_lacks_is_fetched():
    assert pictures.needed(STORY) == ["ovos-home-plugin-demo", "ovos-skill-lamp"]


def test_the_screen_lands_on_the_phone():
    table = pictures.on_the_table(Image.new("RGB", (390, 844), "#ff0000"))
    x0, y0, *_ = pictures.NEAR
    r, g, b = table.getpixel((round((265 - x0) * 2.4), round((450 - y0) * 2.4)))
    assert r > 200 and g < 40 and table.getpixel((5, 5))[1] > 100


def test_a_page_that_is_not_ours_is_not_opened():
    asked = iter([{"stories": [{"key": "r1", "pictures": ["github somebody/else", "https://bad.example"]}]}])
    assert pictures.wide([{**STORY, "how": ""}], {}, None, lambda *_: next(asked), []) == {}
