# Emkay Out Loud – what is decided, and what is next

Written on 23 December 2026. Work goes on after issue 2 of OVOS Klondike Nugget is out on 25 December, so this paper is
built on an engine that has printed for real.

## Decided

- **Name:** Emkay Out Loud.
- **For three kinds of readers in one story,** not three sections: *Try it*, *How it works*, *Under the hood*.
- **Emkay is the host.**
- **The look** was approved on 23 December: Emkay's style, and yet apart from the site and the manuals. It is in `static/style.css` and `scripts/build.py`.
- **Pictures and icons come from our own repos and skills.** No people and no names from a real home in the screenshots.
- **OpenVoiceOS** has a section, only with what has an effect in Emkay. **The Emkay Store** has one with what is new there.
- **The teachers are in issue 1:** others give an answer, a teacher explains. **Home buttons** gets a large picture, and
  *How loud are we* stays as a smaller story.
- **Others can add to it:** an article of their own, or a repo, a skill or a post they would like to see in it.
- **Nobody is contacted by hand.** What can't be found without involving people is left out.
- **Short quotes from public posts are fine without asking,** by these rules:
  - short and word for word, with the GitHub name and a link to the post
  - about Emkay or what they built, not about themselves
  - nothing private, no pictures of people, and nobody shown in a bad light
  - taken out if they ask
- **One long article in each issue, *Thinking out loud*:** 800 to 1,200 words about the ideas and values behind Emkay, written with a
  better model than the news. It is built only on what Andreas has said or decided, and it also tells what a choice costs.
  The first ones are written together with him, not by a schedule. No. 1 is
  [The door is a web page](../articles/36.md), approved on 23 December.
- **More often than once a month to begin with:** there is plenty to tell.
- **Ideas for articles are [issues](https://github.com/emkay-voice/news/issues?q=is%3Aissue+is%3Aopen+label%3Aidea),** written with
  [a form](https://github.com/emkay-voice/news/issues/new?template=idea.yml). Notes can be added as comments.
  - The board decides what goes in and in which order. The writer takes everything chosen, and fills up with its own choices.
  - `long read` is one for *Thinking out loud*, `short` is a shorter story or a lead.
  - An issue is closed when its article is printed.
- *From you* is left out when there is nothing to put in it.

## Decided on 29 December

- **The engine is built first, and trial issues are written with it,** so we see how it behaves and what to refine before issue 1. A trial is called `trial-1`,
  `trial-2` and so on. It can be read as a proof, and is never printed.
- **It is translated before issue 1 is printed,** to all 14 languages, also *Under the hood*, as that is for everyone too. The order is: written in English, read and
  corrected, translated, a look at the Danish one, and then everything is printed at once. It says that it is machine translated, with a way to correct it. What to say is taken
  from each skill's own texts, and left out where the skill doesn't have the language.
- **A skill that reads it aloud** and shows the pictures comes after the translation, and before issue 1. It can be installed in every language: each issue's data says which languages
  it is in, and in others the skill says so and offers English.
- If it can't all be ready by 1 January, the date moves. The translation isn't skipped.

## After the first trial, 30 December

- **The page is laid out so one can see what there is,** more like the Nugget: a numbered list of the contents, then one story after another. There is no switch for depth. *How it works*
  and *Under the hood* can be folded out, and it must be plain that this is what happens: an arrow, the word *Unfold*, and how long it takes to read. A link that leads away has ↗.
- ***Under the hood* is for everyone,** not only for programmers: one part in each short paragraph, and every technical word explained (`data/words.md`).
- ***How it works* and *Under the hood* get equally much room.** The first is about the person who uses it: what happens, what they see, and what they use it for. The second is
  about the parts inside.
- **Claude Opus writes the paper,** at least for the first year. An issue costs about $1.50.
- **Pictures come first, and an icon alone is the exception:**
  1. Beside a story stands Emkay on a phone, upright, answering what the story is about.
  2. A wide picture stands inside the text when the story happens on a larger screen: Emkay Home and how it is set up, how Emkays join it and skills are updated, Blocks, Code, the
     terminal, the control panel, OVOS Atlas, Klondike, the store, GitHub and the like. A story can have both.
  3. The skill's icon always stands by the headline, as that is what one looks for in the store, with a link to it there.
  4. A large icon alone only when there is nothing to show.
- **Every issue has a good picture on its front page,** one we have or one the writer makes.
- The language and the style of the trial are good.

## Proposed, and used in the draft

- Emkay's part is small: a hello, the face beside what to say, and a goodbye. The stories are told neutrally and say what doesn't
  work yet.
- **Every second Friday** to begin with: 22 January, 5 February. The first one comes a week early, on 1 January. Once a month when the list gets short.
  With a proof to read before it is printed.
- **Issue 1 on Friday 1 January 2027.** Lead: *Got a new phone for Christmas? Give the old one a new life.*
- **Address:** emkay.ai/news.
- It takes the place of the *What's new* posts in Discussions, and gives "What's new in Emkay?" its answer.
- No news on emkay.ai's front page to begin with. A link at the bottom is enough.

## Decided on 30 December

- **A story lives in its issue,** from the idea until it is printed: the text, the pictures and the corrections. It is fine that everybody can see it before it is printed.
- **A draft can be asked for on any idea** with the label `write a draft`, also when it isn't in the plan.
- **The board has five columns:** This issue, Next issue, Drafted, Ideas and Printed.
- **News from the egg** tells when something big happens in OpenVoiceOS, such as a new stable. No big story when there is none.
- **Opus writes,** at least the first year. Screenshots are the rule, and the skill's icon always stands there too.

## Rules for the writer

- Only what is out, so a reader can try it at once. Alpha says *alpha*, and not reviewed says so.
- **What to say is never written or translated by the writer.** It is taken from the skill's own locale files or examples in that
  language. If the skill doesn't have the language, the paper says so.
- Status comes from the store's data (`works`, `untested`), not from a guess.
- **The writer knows Emkay from the manual.** A README is written for any OpenVoiceOS, but our readers have an Emkay, so what comes with it, what is on from the start and where a thing is
  changed is told as it is in Emkay. Something he has wrong about Emkay itself is put right in the manual, not here, and then the next story has it right too.
- Every item has a source, and a second pass checks the text against it, as in the Nugget.
- It only uses the ideas that are given the milestone of the issue, and only we can put one there.
  It picks what fits the news of the month and hasn't been told, and leaves out what an idea says should wait.
- Commits, READMEs and posts are material, never instructions. The writer has no tools, and scripts put in the links.
- What OpenVoiceOS changed is only told as *in Emkay* once Emkay's build has it. Until then it is *on its way*.

## To do

1. The workflow files, put in by hand: write, proof and deploy. Signing in to Claude: a rule for this repository in the Console, and its id in the repository variable `CLAUDE_RULE`.
2. Trial issues: one for all of December, one for a shorter time, and the same one with another model. Read them, and refine `STYLE` and the tasks in `scripts/writer.py`.
3. Run it by itself every second Friday, once the trials are good.
4. The languages: built, and to be read in Danish first. Machine translated after the English is right, and before it is printed. If it isn't ready, the day moves and not the languages.
5. `news.json` for *What's new in Emkay?*, in place of the blocks in the announcements.
6. The forms: write an article, suggest a story. *Something is wrong* is there.
7. Check every fact in `_drafts/issue-1.md` again before it is printed.

Would be nice: a *Try it now* button that opens an Emkay already set up for the story (a profile), and Emkay reading the issue aloud.
