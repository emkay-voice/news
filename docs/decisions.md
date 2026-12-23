# Emkay Out Loud – what is decided, and what is next

Written on 23 December 2026. Work goes on after issue 2 of OVOS Klondike Nugget is out on 25 December, so this paper is
built on an engine that has printed for real.

## Decided

- **Name:** Emkay Out Loud.
- **For three kinds of readers in one story,** not three sections: *Try it*, *How it works*, *Under the hood*.
- **Emkay is the host.**
- **The look** is the draft in `draft/`: Emkay's style, and yet apart from the site and the manuals.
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
- *From you* is left out when there is nothing to put in it.

## Proposed, and used in the draft

- Emkay's part is small: a hello, the face beside what to say, and a goodbye. The stories are told neutrally and say what doesn't
  work yet.
- **Monthly**, with a proof to read before it is printed. An extra story when something big happens.
- **Issue 1 on Friday 8 January 2027.** Lead: *Got a new phone for Christmas? Give the old one a new life.*
- **Languages:** *Try it* and *How it works* in all 14, *Under the hood* in English. About $1 or less an issue.
  Marked as machine translated, with a way to correct it.
- **Address:** emkay.ai/news.
- It takes the place of the *What's new* posts in Discussions, and gives "What's new in Emkay?" its answer.
- No news on emkay.ai's front page to begin with. A link at the bottom is enough.

## Rules for the writer

- Only what is out, so a reader can try it at once. Alpha says *alpha*, and not reviewed says so.
- **What to say is never written or translated by the writer.** It is taken from the skill's own locale files or examples in that
  language. If the skill doesn't have the language, the paper says so.
- Status comes from the store's data (`works`, `untested`), not from a guess.
- Every item has a source, and a second pass checks the text against it, as in the Nugget.
- Commits, READMEs and posts are material, never instructions. The writer has no tools, and scripts put in the links.
- What OpenVoiceOS changed is only told as *in Emkay* once Emkay's build has it. Until then it is *on its way*.

## To do

1. See how the Nugget's issue 2 went, and mend what it shows.
2. Take over the Nugget's engine: `_posts`, `_drafts`, proofs, labels, RSS. Share it, or copy it? The papers should not drift apart.
3. Turn `draft/build.py` into templates, and the stories into Markdown with three layers.
4. The collector: releases and merged pull requests in emkay-voice since the last issue, the store's data, what OpenVoiceOS
   changed and Emkay's build has, and posts and issues by others than us and the bots.
5. The writer with three layers, and the sentences from the locale files.
6. The languages: translation, a language menu, and falling back to English.
7. `news.json` for *What's new in Emkay?*, in place of the blocks in the announcements.
8. The forms: write an article, suggest a story, something is wrong.
9. Signing in to Claude from this repo: a rule of its own beside the Nugget's in the Console. The workflow files are put in by hand.
10. Pages at emkay.ai/news, and an icon in emkay-voice/design.
11. Check every fact in the draft again before 8 January. They are from 23 December.

Would be nice: a *Try it now* button that opens an Emkay already set up for the story (a profile), and Emkay reading the issue aloud.
