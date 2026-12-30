"""Prints the name of the issue the writer should put together today, such as issue-2, or nothing.

That is a week before This issue comes out, when nobody has had it put together yet. The day is the milestone's.
"""
import sys
from datetime import datetime, timedelta, timezone

import collect


def due(ask=collect.get, root=collect.ROOT, now=None, before=8):
    now = now or datetime.now(timezone.utc)
    _, coming = collect.board(ask)
    stone = next((m for m in ask(f"{collect.API}repos/emkay-voice/news/milestones?state=open&per_page=100") if m["title"] == f"Issue {coming}"), None)
    if not stone or not stone.get("due_on") or (root / f"_drafts/issue-{coming}.md").exists():
        return ""
    day = datetime.fromisoformat(stone["due_on"].replace("Z", "+00:00"))
    return f"issue-{coming}" if day - now <= timedelta(days=before) else ""


if __name__ == "__main__":
    try:
        print(due())
    except (OSError, ValueError) as why:
        print("GitHub didn't answer:", why, file=sys.stderr)
