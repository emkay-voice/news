---
title: Your Ludo board, your dice, one more player
excerpt: Put your own Ludo board on the table and say each move out loud. Emkay remembers where every piece is and whose turn it is, and calls you by name. Give it a colour, and it plays too. It has no hands, so somebody has to move its pieces. Two at the table are suddenly three.
date: '2026-12-29'
month: December 2026
news_from: '2026-12-01'
news_until: '2026-12-29'
hello: Hi, I’m Emkay. I can play Ludo with you on your own board, but you’ll have to move my pieces. I can also teach you to cook.
icon: ovos-skill-ludo
color: '#7C2D12'
written_by: claude-opus-5-6
article: the-door-is-a-web-page
shelf:
- skill: ovos-skill-adventure
  name: Adventures
  say: let's play an adventure
- skill: ovos-skill-bricks
  name: Bricks
  say: I need a red two by four brick
- skill: ovos-skill-exercise-coach
  name: Exercise coach
  say: Let's do chair exercises
- skill: ovos-skill-hygge
  name: Hygge
  say: hygge time
- skill: ovos-skill-knockknock
  name: Knock knock
  say: tell me a joke
- skill: ovos-skill-fallback-learn
  name: Teach me
  say: the answer to what's the cat called is Whiskers
---

Put your own Ludo board on the table and say each move out loud. Emkay remembers where every piece is and whose turn it is, and calls you by name.

## Your Ludo board, your dice, one more player
tag: Play
screen: screen-ludo.png
alt: Emkay on a phone: the Ludo board, whose turn it is, and Emkay saying: Say a colour, a piece and how far, like green 3 five forward
icon: ovos-skill-ludo
color: #7C2D12
say: play Ludo
face: happy

Put your own Ludo board on the table and say each move out loud. Emkay remembers where every piece is and whose turn it is, and calls you by name. Give it a colour, and it plays too. It has no hands, so somebody has to move its pieces. Two at the table are suddenly three.

#### How it works

First, Emkay asks who plays which colour. Then you throw your own dice and say what you do, such as "green 3 five forward". Emkay throws a die of its own and tells you which piece to move for it. You don't need to say its name before every move, and the game is saved as you go.

Emkay can't see your table. If a piece stands somewhere else on the screen than on your board, say "undo" or "red 2 home".

**Good to know:** Ludo follows the Danish rules and expects a Danish board. If your colours sit in another order, you can change that in the control panel. All languages except English and Danish are machine translated and only loosely checked.

#### Under the hood

When you ask for Ludo, the skill `ovos-skill-ludo` starts the game. A skill is a small program that can do one kind of thing. This one knows about stars, globes and sending pieces home.

Then it is your turn, and `ovos-patient-listening` gives you time to think. It lets Emkay hear your move without the wake word, the word that normally makes it listen. If you are quiet for long, Emkay says "take your time". Later the game is saved and waits for the wake word.

What you say goes to the game before any other skill. So when you say "pass", Ludo hears it first and knows that you have no move.

Inside the skill, `engine.py` is the referee. It holds the board and the rules, and works out what your move leads to. Did you land on a star? Then your piece goes on to the next one.

Another part, `boardgame.py`, does what all the board games have in common. It saves the game, shows the board on the screen and brings up the page with the rules when you ask for it.

Other games for your own table, such as Kalaha and Yatzy, are skills of their own. Each brings its own rules, but they wait for you in the same patient way.

[ovos-skill-ludo](https://github.com/emkay-voice/ovos-skill-ludo) · [ovos-skill-yatzy](https://github.com/emkay-voice/ovos-skill-yatzy) · [ovos-skill-kalaha](https://github.com/emkay-voice/ovos-skill-kalaha) · [ovos-skill-chess](https://github.com/emkay-voice/ovos-skill-chess) · [ovos-skill-backgammon](https://github.com/emkay-voice/ovos-skill-backgammon) · [ovos-skill-checkers](https://github.com/emkay-voice/ovos-skill-checkers)

## New this month

### Ask what is on tonight, then watch or listen
tag: TV and radio · alpha
screen: screen-tv.png
alt: Emkay on a phone: tonight on British television, with The Graduate as worth watching, and BBC One, BBC Two, ITV1 and Channel 4 below
icon: ovos-skill-tv
color: #1565C0
say: what is on TV tonight?
face: happy

Ask what is on TV tonight, and Emkay picks out a few things that may be worth staying up for. Wondering when your favourite programme is on? Ask that too. Then turn on a radio station you have chosen, or a TV channel, and say “next channel” when you get bored with what is on TV. Nobody has to look for the remote control.

#### How it works

Television and Radio are two skills you add from the store. They come without any channels inside. You choose the sources yourself: old films and cartoons, a radio station, or channels you add on your own. If a source has terms to accept, it stays off until you have read them and turned it on.

For many countries, the TV guide comes from a public list. Elsewhere you can add a guide of your own. You can ask about ordinary television, but you can only watch it here if one of your sources has it. The lists are made by volunteers, so they can have mistakes, or stop.

**Good to know:** Both skills are alphas. Television needs a screen that can show the picture. Short names with a number, such as DR1, may not be understood yet. Sending picture or sound to another room is brand new and not tested much, and YouTube can't be sent that way.

#### Under the hood

The skill `ovos-skill-tv` answers when you ask about television. A skill is a small program that can do one kind of thing. Its sister, `ovos-skill-radio`, does the same for radio.

To know what “tonight” means, and what is on then, both use `ovos-broadcast-guide`. It reads programme guides, but it never fetches one itself. It is a bit like a friend who reads the TV pages aloud, if you bring the newspaper.

Ask “when is Barnaby?” without saying TV, and it could be about a birthday. So the question goes out as a common query: all skills that may know the answer are asked, and the best answer wins. The television only answers if it knows a programme of that name.

The channels come from providers, small packages with one source each. `ovos-tv-provider-archive` has old films and cartoons. It uses the clock to work out what is on, so devices with the same settings show the same film at the same moment.

When you want to watch or listen, OCP takes over. That is the media player in OpenVoiceOS, the open source assistant Emkay is built on. It plays music too, so “pause” and “stop” work the same way.

And if you speak while the television is on, the picture steps aside and goes quiet, so you can be heard. Not everybody in a living room is that polite.

[ovos-skill-tv](https://github.com/emkay-voice/ovos-skill-tv) · [ovos-skill-radio](https://github.com/emkay-voice/ovos-skill-radio) · [ovos-media-provider-tv](https://github.com/emkay-voice/ovos-media-provider-tv) · [ovos-media-provider-radio](https://github.com/emkay-voice/ovos-media-provider-radio) · [ovos-broadcast-guide](https://github.com/emkay-voice/ovos-broadcast-guide) · [ovos-tv-provider-archive](https://github.com/emkay-voice/ovos-tv-provider-archive)

### Learn something new, and take your time answering
tag: Learning · alpha
icon: ovos-teacher-core
color: #1E2735
say: Teach me programming.
face: listening

Pick a teacher: there are seventeen, from maths and reading to cooking, space and dance. Ask for programming, for example. First Emkay shows you how, then you do one together, then you practise. Need to think? Emkay waits. You can also say “hint”, “say it again” or “I don’t know”.

#### How it works

Every teacher follows the same three steps. Emkay solves one out loud, asks you the small questions while you do the next one together, and then gives you a handful of your own. If you make a mistake, it explains what went wrong.

After a question it waits a full minute, and you can answer without saying the wake word again. If you need longer, it says something kind and asks once more. “I need a break” works too: the lesson waits, and goes on where it stopped.

**Good to know:** Most of the teachers are alpha. They work, but nobody who knows the subject has read their texts yet. The teachers for maths, reading and languages have not been tried in Emkay yet. The programming teacher is released, but its texts are not reviewed either. In twelve of the fourteen languages, the texts are machine translated. The teacher about the body is off until a parent turns it on.

#### Under the hood

When you say “Teach me programming”, somebody has to decide which teacher should answer. That is the job of `ovos-teacher-pipeline`. A pipeline is a row of steps that try to understand a sentence. This one knows the teachers and their topics, and if two of them fit, it asks you.

Then `ovos-skill-code-teacher` takes over. A skill is a small program that can do one kind of thing. This one knows about loops, variables and functions, and has the questions to go with them.

How to teach, it gets from `ovos-teacher-core`. That is a library, a set of parts that many programs share. The three steps, the hints and the levels live here, so a new teacher only has to bring its subject.

The patience has a part of its own, `ovos-patient-listening`. It keeps the ear open after a question, so a late answer is heard too. The board games use it as well.

The face follows along. It is happy at a right answer and thoughtful at a wrong one, but never sad.

The shared library also looks after children. If a child tells something serious, the lesson stops, and the teacher calmly points to a safe grown-up and an emergency number. In twelve countries it also gives a helpline. No teacher can turn this off. The texts, and the phrases that recognise something serious, are machine made and not reviewed yet by people who work with children.

[ovos-teacher-core](https://github.com/emkay-voice/ovos-teacher-core) · [ovos-skill-code-teacher](https://github.com/emkay-voice/ovos-skill-code-teacher) · [ovos-skill-math-teacher](https://github.com/emkay-voice/ovos-skill-math-teacher) · [ovos-skill-reading-teacher](https://github.com/emkay-voice/ovos-skill-reading-teacher) · [ovos-skill-language-teacher](https://github.com/emkay-voice/ovos-skill-language-teacher) · [ovos-skill-ai-teacher](https://github.com/emkay-voice/ovos-skill-ai-teacher)

### When a finger is easier than a sentence
tag: Smart home · alpha
screen: screen-home-buttons.png
alt: Emkay on a phone: buttons for the living room, with a blind that is open and a ceiling lamp at 70 percent, and what the sensors say
view: home.png
view_alt: The same buttons on a wide screen, beside Emkay’s face: who is home, how much the car is charged, a lamp that has been on for four hours, and an open front door
icon: ovos-skill-home-panel
color: #000000
say: Show the home buttons
face: wink

The baby is asleep, or your mouth is full of toast. Ask for the home buttons once, then just tap: a lamp goes on, the blinds go up, the room gets a little warmer. The room you are in comes first. Tap *More* to see the others.

#### How it works

The lamps, plugs and blinds in the room each get a button. Tap a lamp, a plug or a blind, and use − and + for the heat. A lamp that is on is yellow, and if somebody uses the switch on the wall, the screen follows.

Next to your room is *Right now*: a door that is open, or a light that has been on for hours. It can also show what you usually press at this hour. That is counted only on your device, and you can make it forget.

**Good to know:** This is an early version, an alpha, and it has not been tried in Emkay yet. You need a smart home that is connected, and an Emkay in the browser needs to share it with Emkay Home. A device that may only look at the home shows the buttons, but tells you so when you tap one. If the screen doesn't know which room it is in, it asks you.

#### Under the hood

The skill `ovos-skill-home-panel` makes the buttons. A skill is a small program that can do one kind of thing. This one hears your sentence, puts your room first and decides what belongs on each page.

It doesn't know your lamps itself. For that it asks `ovos-PHAL-plugin-home`, a plugin, which is a part that can be swapped for another. This one gathers everything into one home, even when the lamps and blinds come from different brands.

Each brand has its own small plugin, a bit like an interpreter. One speaks with Philips Hue, another with IKEA's hub, the box that connects the lamps.

A web browser can't reach such a hub by itself. So `ovos-PHAL-plugin-peers` lets Emkay borrow the home from a device in the house that can. Only the command and its answer travel between them, and they stay on the home's own network.

Then `ovos-gui-web` draws the pages, and you can swipe between them.

When you tap, the wish goes back the same way to the lamp. The parts talk over the message bus, which works like a noticeboard in a shared kitchen: every part can put up a note, and every part can read it. When a lamp changes, there is a note about that too, so the button lights up whoever turned it on.

[ovos-skill-home-panel](https://github.com/emkay-voice/ovos-skill-home-panel) · [ovos-PHAL-plugin-home](https://github.com/emkay-voice/ovos-PHAL-plugin-home) · [ovos-PHAL-plugin-peers](https://github.com/emkay-voice/ovos-PHAL-plugin-peers)

### See for yourself what leaves your Emkay
tag: Privacy
icon: ovos-skill-guardian
color: #05070a
say: What did you send out today?
face: speaking

Ask what your Emkay sent out today, and it tells you which services it contacted and how many times. Ask who hears what you say, and it answers that too. Want to keep everything at home? Say “go offline”, and nothing you say leaves the device. Timers, the calculator and the games still work.

#### How it works

Emkay keeps a log of everything it contacts. The log notes the time, the service, who asked and the size. It never keeps what was asked, so the log can't give your questions away. You can also read it yourself in the menu under the listening icon.

The weather, the news and the radio need the internet. If you are offline and ask for the weather, Emkay can offer to go online for that one question, and then go offline again. A small green shield shows that you are offline.

**Good to know:** Speech is normally understood on your device. While the speech model is still downloading, or if the device is too small for it, OpenVoiceOS' servers help instead, but not when you have said “go offline”. The Swedish and Norwegian texts are machine translated.

#### Under the hood

First, somebody has to hear you. Normally that is `ovos-stt-plugin-whisper-browser`. It is a plugin, a part that can be swapped for another, and it turns your speech into text inside the browser.

Then `ovos-core` takes the sentence and finds the skill that should answer. A skill is a small program that can do one kind of thing.

Here it is `ovos-skill-guardian`. It opens the log, counts today's visits and puts the most used service first. Emkay's own site files are left out, because they are the assistant itself.

The answer goes to `ovos-tts-plugin-piper-browser`, which makes the voice on your device. The voice is downloaded once, and after that it needs no internet to speak.

When you say “go offline”, the skill only asks. It puts a note on the message bus, which works like a noticeboard in a shared kitchen: every part can read it. `ovos-phal-plugin-browser` sees the note and does the work. From then on, requests are refused, except to Emkay's own site and for downloading speech models and voices.

And if you wonder how a sentence was understood, `ovos-xray` follows each one, step by step. It is still an alpha: it works, but the messages it sends to other parts may still change.

[ovos-skill-guardian](https://github.com/emkay-voice/ovos-skill-guardian) · [ovos-xray](https://github.com/emkay-voice/ovos-xray) · [ovos-stt-plugin-whisper-browser](https://github.com/emkay-voice/ovos-stt-plugin-whisper-browser) · [ovos-tts-plugin-piper-browser](https://github.com/emkay-voice/ovos-tts-plugin-piper-browser)

### Build your own skill and blame the dog
tag: Play · alpha
view: view-blocks.png
view_alt: Emkay Blocks: coloured blocks that count the days until Christmas Eve, and an Emkay beside them, ready to be started
icon: blocks
color: #05070a

Put blocks together in your browser and decide what Emkay listens for and what it answers. A second later, you can hear it. Make a good morning greeting, a quiz or something sillier. There is one you can open and change: it makes rude noises, pulls faces and blames the dog.

#### How it works

You start with a block such as *When someone says*, and write the sentence. Under it you put what should happen: say something, ask a question, change the face or play a sound. Other blocks can remember things, so the joker who blamed the dog can own up when you ask again.

You only need a browser. You can add your own pictures and recordings, up to 1 MB each. When you are happy with your skill, you can put it on your own Emkays.

**Good to know:** Emkay Blocks is an early alpha, and it is listed as not tried in Emkay yet. The blocks for lights, doors and other things in the house need a home connected, for example through Emkay Home. There is also a first guide for readers from about 12 years, but it is a draft and no teacher has reviewed it yet.

#### Under the hood

What you build is a skill, a small program that can do one kind of thing. Blocks turns your blocks into Python, the language OpenVoiceOS is written in. You don't have to look at it, but it is there.

The Emkay next to the blocks runs your skill right in the browser. So you can ask "was that you?" and hear the excuse a second later.

When you say something, `ovos-core` takes the sentence and finds the skill that should answer. If it is one of your sentences, your blocks get their turn.

Your skill doesn't draw the face itself. It asks for a laugh or a wink, and `ovos-gui-web` draws it on the screen.

Notes, drums and other sounds come from `ovos-phal-plugin-midi`. It is a plugin, a part that can be swapped for another, and it plays them on Emkay's synth. Your own recordings are different: they are kept inside the skill.

The parts talk over the message bus. It works like a noticeboard in a shared kitchen: every part can put up a note, and every part can read it. Your skill can leave a note there too, even one about the dog.

[blocks](https://github.com/emkay-voice/blocks)

## From OpenVoiceOS, and into Emkay

### Weather for the city you name

Ask about another city and you now get that city's forecast. In the `units` setting, `fahrenheit` now works, and it also changes wind and rain units. With `time_format` set to `full`, you hear 24-hour times. The daily high and low now name the day. [See the change](https://github.com/OpenVoiceOS/ovos-skill-weather/commit/c21c656)

### Stop now clears waiting speech too

When `ovos-audio` gets a stop, it now drops speech and sounds that were still waiting to play. When you stop one skill, `ovos-core` sends the audio stop first. This way, you still hear the skill's spoken reply. [See the change](https://github.com/OpenVoiceOS/ovos-audio/commit/eb17c6a)

### Better answers about dates and hours

Ask the date and time skill in the past tense about a holiday or 29 February, and you get the last one. The next leap year is the first after this year. Questions like "in two hours" now count real hours when clocks change. [See the change](https://github.com/OpenVoiceOS/ovos-skill-date-time/commit/b28b356)

## From you

> A visual warning before an audible one is a nice touch too!
>
> – [ayzonsmoke, in Discussions](https://github.com/emkay-voice/emkay/discussions/432#discussioncomment-20666425)

## Fixed

- Say “put on some music” or “spiel etwas jazz”, and Emkay now knows you want music. And when you ask what time something starts, it no longer takes that as a wish to play something. [See the fix](https://github.com/emkay-voice/emkay/commit/f9ce14f)
- When you installed a new skill from the store, its page was missing from the control panel until Emkay started again. Now the page is there as soon as the skill is installed. [See the fix](https://github.com/emkay-voice/emkay/commit/06f49e3)
- In Emkay Home, the first question after a start was not always understood. Now it is. [See the fix](https://github.com/emkay-voice/emkay-home/commit/ad015d7)
- In Emkay Home, an update could wipe what the skills remember, such as the children's progress. Now it is still there after an update. [See the fix](https://github.com/emkay-voice/emkay-home/commit/9f3ab47)
