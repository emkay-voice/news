# How the paper is made

1. **`scripts/collect.py`** gathers what is new, without any AI: our repositories and their changes, what comes with Emkay or has been tried in it, our posts in
   Discussions and what others wrote there, the ideas in the issues, and news about OpenVoiceOS that the Nugget has printed.
2. **`scripts/writer.py`** lets Claude choose the stories and write each in three layers from its README, posts and changes. In a new conversation Claude checks every sentence
   against the same sources. Then the script takes out a layer with a number or a name in code style that isn't in the source. What to say, quotes and links
   are never Claude's own words: it only chooses among those it is given.
3. **`scripts/pictures.py`** takes the pictures. It starts a real Emkay on a phone with the story's skills and the demo house, and Claude talks to it until the screen shows the
   story. Wide pictures are of our own pages (`data/places.yaml`) or from the manual. The front page is the phone on the table with the first story's screen on it.
4. The draft lands in `_drafts/` and can be read as a **proof**, `proof-issue-2.html`. Nothing links to it.
5. A human reads and corrects it, and puts the label `publish now` on its issue. **`scripts/print_draft.py`** makes it a post.
6. **`scripts/build.py`** builds the site. **`scripts/spoken.py`** puts each issue beside it as data, for a skill that reads it aloud: `issues.json` lists
   them, and each has its stories in plain words with their pictures.

## What goes in, and when

Ideas are issues here with the label `idea`. The board [Emkay Out Loud](https://github.com/orgs/emkay-voice/projects/2) shows them in columns: *Issue 1*, *Issue 2*, *Later*. A column is the
issue's milestone, so moving a card is all it takes.

- The writer takes everything in the column of the issue it writes, and fills up with its own choices. A trial takes the first column that is open. When an issue is out, close its milestone.
- `top story` puts it on the front page. `long read` makes it the long article, *Thinking out loud*. Everything else is an ordinary story.
- *Later*, and ideas in no column, are left alone.
- The text of the idea, our comments on it, and the repositories and Discussions it links to are what the story is made of. The more there is, the better it gets.

Without a `long read`, the first article in `articles/` that hasn't been printed goes in. A long article the writer has made is only a first draft: what it says in the first person must be Andreas' own.

## When something is wrong

Every story in a proof has a link, **Something wrong here?** It opens an issue where the place is filled in. Say what is wrong in your own words, in any language, about a text or a picture. Paste a
picture to show it, or write "use this one" to have it printed. `scripts/correct.py` puts it right, answers in the issue with the new picture, and closes it. Not right yet? Write again in the same issue.

Only people who can write in this repository can have something changed. An issue from anybody else stays open until one of us writes in it.

A **trial** (`trial-1`) goes the same way as far as the proof, and can't be printed.

The way a story is written in Markdown stands at the top of `scripts/build.py`.

## Try it on your own computer

```bash
pip install -r requirements.txt -r requirements-pictures.txt pytest
python -m pytest tests
python scripts/build.py
python -m http.server -d _site
```
