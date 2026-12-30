# How the paper is made

1. **`scripts/collect.py`** gathers what is new, without any AI: our repositories and their changes, what comes with Emkay or has been tried in it, our posts in
   Discussions and what others wrote there, the ideas in the issues, and news about OpenVoiceOS that the Nugget has printed.
2. **`scripts/writer.py`** lets Claude choose the stories and write each in three layers from its README, posts and changes. What Emkay itself is, what comes with it and where a thing is
   turned on, he has from **`scripts/product.py`**, which reads the Emkay manual, Emkay's newest build and Emkay Home's list each time. In a new conversation Claude checks every sentence
   against the same sources. Then the script takes out a layer with a number or a name in code style that isn't in the source. What to say, quotes and links
   are never Claude's own words: it only chooses among those it is given.
3. **`scripts/pictures.py`** takes the pictures. It starts a real Emkay on a phone with the story's skills and the demo house, and Claude talks to it until the screen shows the
   story. Wide pictures are of our own pages (`data/places.yaml`) or from the manual. The front page is the phone on the table with the first story's screen on it.
4. The draft lands in `_drafts/` and can be read as a **proof**, `proof-issue-2.html`. Nothing links to it.
5. A human reads and corrects it, and puts the label `publish now` on its issue. **`scripts/print_draft.py`** makes it a post.
6. **`scripts/build.py`** builds the site. **`scripts/spoken.py`** puts each issue beside it as data, for a skill that reads it aloud: `issues.json` lists
   them, and each has its stories in plain words with their pictures.

## What goes in, and when

Every story has an issue here with the label `idea`, from the first thought until it is printed. The board
[Emkay Out Loud](https://github.com/orgs/emkay-voice/projects/2) shows them:

| Column | |
|---|---|
| **This issue** | goes in the issue that comes out next. The top one is the front page, and the rest follow in that order |
| **Next issue** | goes in the one after that. It moves up when this one is printed |
| **Drafted** | there is a text, but no plan yet |
| **Ideas** | good ideas that wait |
| **Printed** | has been in the paper, and the card shows in which issue |

Drag the cards. emkay-voice/design (`tools/out_loud.py`) carries the board over to milestones, which is what the writer and the pages read, and
[this-issue.html](https://emkay.ai/news/this-issue.html) and [next-issue.html](https://emkay.ai/news/next-issue.html) are printed again. They show the two columns as they are, and which stories have no text yet.
What stands on this-issue.html is what is printed. The writer takes everything under This issue and
fills up with its own choices, which get an issue each. It does so by itself about a week before the day of the milestone, or when it is asked to in
[Actions → Write an issue](https://github.com/emkay-voice/news/actions/workflows/write.yml) with a name such as `issue-2`. In a trial they get no issue. A trial takes what is under This issue.

What kind of story it is, is a label:

- `short`: an ordinary story, with *try it*, *how it works* and *under the hood*.
- `long read`: the long article, *Thinking out loud*. One in each issue. The writer makes the first draft; what it says in the first person must be Andreas' own.
- `egg`: a piece for *News from the egg*, about OpenVoiceOS. When stable or testing has moved, the writer makes one itself if it matters to somebody with an Emkay.

Without a `long read`, the first article in `articles/` that hasn't been printed goes in.

## A draft, and putting it right

1. Write the idea. What we write under it is notes for the writer. So is what it links to: repositories and posts in Discussions.
2. Put on the label `write a draft`, in any column. A few minutes later the story stands in the issue with its pictures, and the label is gone. The issue gets the
   story's headline as its title, with the old one in brackets, so "the one with the egg" can still be found.
3. Write what is wrong, in your own words and in any language, about a text or a picture. Paste a picture to show it, or write "use this one" to have it printed. `scripts/correct.py` puts it right,
   and the story in the issue is always the newest.
4. "Make it a long one" or "make it short" has it written again as the other kind. The label once more has it written from the beginning, built on what is there.

The issue and the paper show the same file in `stories/` or `articles/`, so a correction is made once. When the paper is put together, a story that is written stays as it is; the writer only says
what may be out of date in it.

In a proof, **Something wrong here?** leads to the story's issue. What is wrong with the rest of the paper goes in an issue with the label `correction`.

Only people who can write in this repository can have something written or changed. Others can say what they think.

A **trial** (`trial-1`) goes the same way as far as the proof, and can't be printed.

The way a story is written in Markdown stands at the top of `scripts/build.py`.

## In other languages

When the English is right, *This issue* is translated, with labels on the issue *Proof: issue-N*. It is the card under **Proof** on the board, and *Translate and print it* at the top of
[This issue](https://emkay.ai/news/this-issue.html), where the languages stand too:

1. **`translate danish`** when nothing more will be changed in the English. It is done at once and takes about ten minutes. Read it, and put right what sounds wrong.
2. **`translate`** the day before it is printed. All the other languages go off together, which costs half and takes from some minutes to a few hours. The issue tells when they are there.
3. **`publish now`** prints it. When something isn't translated, it says so first, and prints when the label is put on once more.

When it is printed, Next issue moves up and becomes This issue, the stories' issues are closed, and their cards go to Printed. A few minutes later **`scripts/announce.py`** makes one post about the
issue in [Announcements](https://github.com/emkay-voice/emkay/discussions/categories/announcements), with a line for each story. It also holds what Emkay answers to *What's new in Emkay?*, in every language the paper is in.

The translation can also be done by hand: in [Actions → Translate the paper](https://github.com/emkay-voice/news/actions/workflows/translate.yml), press **Run workflow** and write the languages, such as `da`, `da de fr`, or
`all`. Afterwards there is a language menu on the page, and each language has its own: `this-issue.da.html`.

- `translations/<code>.json` has every English text with the translated one beside it. Only what isn't there is translated, so when a story is corrected, run it again: it costs that story and no more. Until then the corrected
  part stands in English, and the top of the page says how many there are.
- **What to say, and what a skill is called,** is taken from the skill's own words in that language. When it has none, the line is left out, and the summary of the run says so.
- What somebody has said in *From you* stays as it is.
- Each text is read once more by an editor who doesn't see the English and only hears how it sounds, and then put right. One that lost a link, a paragraph or a name in code style is not used.
- **Something sounds wrong?** Follow *Something wrong here?* on the page in that language and write what it should be. When one of us does it, it is put right, and stays right. It can also be changed in the file.
- The page says that it is machine translated. A language is only on the menu when the front page story is there.

## Try it on your own computer

```bash
pip install -r requirements.txt -r requirements-pictures.txt pytest
python -m pytest tests
python scripts/build.py
python -m http.server -d _site
```
