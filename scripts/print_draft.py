"""Makes a draft a post, dated today: python scripts/print_draft.py issue-1. A trial is never printed.

The post holds the texts of its stories, so what is printed stays as it was. Prints the numbers of the issues they come from.
"""
import re
import sys
from datetime import datetime, timezone
from pathlib import Path

import yaml

import build


def print_draft(name, root=Path("."), today=None, plan=()):
    """(the post, the numbers of its stories)"""
    if not re.fullmatch(r"issue-\d+", name):
        raise SystemExit(f"Only an issue can be printed, not {name}")
    today = today or datetime.now(timezone.utc).date().isoformat()
    draft = root / "_drafts" / f"{name}.md"
    chosen = next((p["chosen"] for p in plan if p["name"] == name and p["chosen"]["stories"]), None)
    front, whole = yaml.safe_load(draft.read_text().split("---\n", 2)[1]), build.load(draft, chosen)
    if chosen:
        front = {**{k: v for k, v in front.items() if k not in ("stories", "egg", "article")}, **chosen, "photo": whole["photo"]}
    used = [str(i) for i in [*front.pop("stories", []), *front.pop("egg", []), front.get("article", "")]]
    front = {**{k: whole[k] for k in ("title", "excerpt", "icon", "color", "big") if whole.get(k)}, **front, "date": today}
    post = root / "_posts" / f"{today}-{name}.md"
    post.write_text("---\n" + yaml.safe_dump(front, allow_unicode=True, sort_keys=False, width=1000) + f"---\n\n{whole['body']}\n")
    draft.unlink()
    return post, [i for i in used if i.isdigit()]


if __name__ == "__main__":
    print(*print_draft(sys.argv[1], plan=build.planned())[1])         # what is printed is what stands under This issue
