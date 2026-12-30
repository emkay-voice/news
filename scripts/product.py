"""What every writer here must know about Emkay itself: what it is, what comes with it, and where a thing is done.

Nothing is written down here. It is read each time from the Emkay manual, from Emkay's newest build and from Emkay Home's list, so it is as right as they are.
When the writer has something about Emkay wrong, the manual is the place to put it right.

    python scripts/product.py [ovos-skill-bricks]     shows what the writer is given
"""
import re
import sys
import urllib.request
from functools import lru_cache

from collect import API, BUILD, RAW, get

MANUAL = RAW + "manual/main/docs/"
HOUSE = RAW + "emkay-home/main/emkay_home/profile/skills.list"
BASICS = ["01-the-idea", "03-emkay-in-a-browser", "05-menus", "06-control-panel", "07-together", "08-emkay-home", "11-privacy", "15-making-skills"]     # what one must know whatever the story is about
MORE = ["09-sharing-and-lending", "10-the-home", "12-learning", "13-skills", "14-plugins", "18-on-a-device"]       # here only what stands about the story's own parts


@lru_cache(None)
def page(url):
    try:
        with urllib.request.urlopen(url, timeout=60) as answer:
            return answer.read().decode()
    except OSError as why:      # without it he would write as badly informed as before, so rather no draft
        raise SystemExit(f"What the writer must know about Emkay could not be read: {url}: {why}")


def bare(text):
    """The manual's words, without code, pictures, HTML and addresses."""
    text = re.sub(r"^```.*?^```\n", "", text, flags=re.M | re.S)
    text = re.sub(r"!\[[^\]]*\]\([^)]*\)|<[^>]+>", "", text)
    return re.sub(r"\n{3,}", "\n\n", re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", text)).strip()


def low(name):
    return re.split(r"[\s<>=!~;\[]", name.strip(), maxsplit=1)[0].lower().replace("_", "-")


@lru_cache(None)
def comes():
    """(what comes with Emkay, what comes with Emkay Home), by the names of the packages."""
    return tuple({n for n in map(low, rows) if n.startswith("ovos-")} for rows in (get(BUILD)["versions"], page(HOUSE).splitlines()))


def where(name):
    """How somebody gets it, in words for the writer."""
    emkay, house = comes()
    if low(name) in emkay:
        return "comes with Emkay: whoever has an Emkay has it already" + ("; and with Emkay Home" if low(name) in house else "")
    return "does NOT come with Emkay, but comes with Emkay Home" if low(name) in house else "does NOT come with Emkay or Emkay Home: it has to be added"


@lru_cache(None)
def emkay():
    """What he knows whatever he writes about."""
    mine, house = comes()
    return ("THE EMKAY MANUAL\n\n" + "\n\n".join(bare(page(f"{MANUAL}{c}.md")) for c in BASICS)
            + f"\n\nWHAT COMES WITH EMKAY, from its newest build:\n{', '.join(sorted(mine))}\n\nWHAT COMES WITH EMKAY HOME BUT NOT WITH EMKAY:\n{', '.join(sorted(house - mine))}")


def about(repo, look=get):
    """What our own books say about one repository, how one gets it, and its page in the control panel."""
    name = repo.split("/")[1]
    out = [f"How one gets it: {where(name)}."]
    lines = [bare(line) for c in MORE for line in page(f"{MANUAL}{c}.md").splitlines() if re.search(rf"/{re.escape(name)}[)#/]", line)]
    if lines:
        out.append("From the Emkay manual (★ comes with Emkay, 🏠 comes with Emkay Home):\n" + "\n".join(dict.fromkeys(line[:900] for line in lines)))
    try:
        path = next((f["path"] for f in look(f"{API}repos/{repo}/git/trees/HEAD?recursive=1")["tree"] if f["path"].lower().endswith("locale/en-us/controlpanel.json")), "")
        if path:
            said = look(f"https://raw.githubusercontent.com/{repo}/HEAD/{path}")
            out.append("The words on its own page in the control panel (⚙, then Control panel):\n" + "\n".join(str(v) for v in said.values())[:2500])
    except (OSError, ValueError, KeyError, AttributeError) as why:
        print("its page in the control panel not read:", repo, why, file=sys.stderr)
    return "\n\n".join(out)


if __name__ == "__main__":
    print("\n\n".join(about(f"emkay-voice/{n}") for n in sys.argv[1:]) or emkay())
