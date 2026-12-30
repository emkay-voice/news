"""What the writer knows about Emkay itself."""
import product
import writer


def test_the_manual_is_read_as_words():
    text = product.emkay()
    assert "Say *hello*, see chapter 5." in text
    assert "http" not in text and "<img" not in text and "not for him" not in text and '"not"' not in text


def test_he_knows_who_has_it_already():
    assert product.where("ovos-skill-lamp1").startswith("comes with Emkay: whoever")
    assert "comes with Emkay Home" in product.where("ovos-skill-lamp2")
    assert "has to be added" in product.where("ovos-skill-lamp3")


def test_a_story_gets_what_the_manual_says_about_its_own_part_and_the_words_of_its_page():
    def look(url):
        if "/git/trees/" in url:
            return {"tree": [{"path": "lamp/locale/da-DK/controlpanel.json"}, {"path": "lamp/locale/en-US/controlpanel.json"}]}
        assert url.endswith("lamp/locale/en-US/controlpanel.json")
        return {"title": "The lamp's page"}
    text = product.about("emkay-voice/ovos-skill-lamp1", look)
    assert "Lights the lamp" in text and "Another lamp" not in text and "The lamp's page" in text


def test_writer_and_checker_are_both_told(monkeypatch):
    asked = []

    def ask(task, schema, style):
        asked.append(task)
        return {"headline": "A", "kind": "Home", "try": "b", "how": "c", "hood": "d", "say": "", "mood": "happy", "keep": True, "problems": ""}
    writer.tell({"key": "x", "angle": "a", "say": [], "source": "s", "repos": [{"readme": "", "version": "1", "repo": "emkay-voice/x"}]}, ask, [])
    assert len(asked) == 2 and all('<source id="emkay">' in a and "WHAT COMES WITH EMKAY" in a for a in asked)
