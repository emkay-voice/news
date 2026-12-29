"""Makes a draft a post, dated today: python scripts/print_draft.py issue-1. A trial is never printed."""
import re
import sys
from datetime import datetime, timezone
from pathlib import Path


def print_draft(name, root=Path("."), today=None):
    if not re.fullmatch(r"issue-\d+", name):
        raise SystemExit(f"Only an issue can be printed, not {name}")
    today = today or datetime.now(timezone.utc).date().isoformat()
    draft = root / "_drafts" / f"{name}.md"
    _, front, body = draft.read_text().split("---\n", 2)
    front = re.sub(r"^date:.*\n", "", front, flags=re.M) + f"date: {today}\n"
    post = root / "_posts" / f"{today}-{name}.md"
    post.write_text(f"---\n{front}---\n{body}")
    draft.unlink()
    return post


if __name__ == "__main__":
    print(print_draft(sys.argv[1]))
