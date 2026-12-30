---
title: Your board, your dice, and one more player
excerpt: Get out your Ludo board and dice, and give Emkay a colour. You say your moves aloud, and it keeps track of the board, the rules and whose turn it is, by name. It throws its own die too. It just can’t reach the table, so somebody has to move its pieces.
date: '2026-12-30'
month: December 2026
news_from: '2026-12-01'
news_until: '2026-12-30'
hello: Hi, I’m Emkay. I’ll play Ludo with you and throw my own die, but you’ll have to move my pieces. I can also tell you what’s on tonight.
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
- skill: ovos-skill-drawing
  name: Draw and Guess
  say: let's play draw and guess
- skill: ovos-skill-exercise-coach
  name: Exercise coach
  say: Let's do chair exercises
- skill: ovos-skill-hygge
  name: Hygge
  say: hygge time
- skill: ovos-skill-fallback-learn
  name: Teach me
  say: the answer to what's the cat called is Whiskers
---

Get out your Ludo board and dice, and give Emkay a colour. You say your moves aloud, and it keeps track of the board, the rules and whose turn it is, by name.

## Your board, your dice, and one more player
tag: Play
icon: ovos-skill-ludo
color: #7C2D12
say: play Ludo
face: happy

Get out your Ludo board and dice, and give Emkay a colour. You say your moves aloud, and it keeps track of the board, the rules and whose turn it is, by name. It throws its own die too. It just can’t reach the table, so somebody has to move its pieces.

#### How it works

Say “play Ludo”, and Emkay asks who plays which colour. You answer: “dad is green, mum is red and you are blue”. Here, “you” is Emkay. It only plays if you give it a colour.

Throw the dice, move your piece and say what you did: “green 3 five forward”. The board on the screen follows along, and Emkay calls the next player: “Dad, your turn with green.” On its own turn it says: “I threw 4 – move blue 2.”

So two people at the table become three. And if you disagree about what a star does, say “show the rules”. Emkay puts them on the screen and reads them aloud.

Said something wrong? Say “undo”. Is a piece still out on the screen, but home on your board? Say “red 2 home”. If you think for a long time, Emkay says “take your time”.

Bedtime in the middle of a game? Say “stop playing” and leave the board standing. Tomorrow, “play Ludo” goes on where you were. You need a Ludo board, a die and Emkay. The game is already there.

**Good to know:** Emkay plays by the Danish rules, so yours may differ. All languages except English and Danish are machine translated and only loosely checked.

#### Under the hood

When you say “play Ludo”, the media player may answer first. It is called OCP, and it can answer everything that starts with “play”. It searches for Ludo, the skill answers that it has the game, and OCP hands it over.

The skill `ovos-skill-ludo` takes it from there. A skill is a small program that can do one kind of thing. While you play, it hears every sentence before the other skills do, so “red 1 out” goes straight to the game.

Normally Emkay waits for a wake word, the word that makes it listen. `ovos-patient-listening` lets it hear your move without one. If it stays quiet for long, Emkay asks if you are still there, and then the game waits, saved, for the wake word.

Inside the skill, `engine.py` knows the board and the rules. It works like a referee with a notebook: it counts the squares, sends pieces home and knows who is next. It never sees your real board, only what you tell it.

Then the skill draws the board as one picture, with a number on every piece and the players’ names by their colours. It fits a screen that lies down or stands up.

After every move, the game is saved on your device. If you use My Emkay, which keeps your things the same on all your Emkays, the game is there too.

[ovos-skill-ludo](https://github.com/emkay-voice/ovos-skill-ludo) · [ovos-skill-kalaha](https://github.com/emkay-voice/ovos-skill-kalaha) · [ovos-skill-yatzy](https://github.com/emkay-voice/ovos-skill-yatzy) · [ovos-skill-snakes-and-ladders](https://github.com/emkay-voice/ovos-skill-snakes-and-ladders) · [ovos-skill-chess](https://github.com/emkay-voice/ovos-skill-chess) · [ovos-skill-checkers](https://github.com/emkay-voice/ovos-skill-checkers)

## New this month

### Learn something new with a teacher who waits
tag: Learning · alpha
icon: ovos-teacher-core
color: #1E2735
say: Teach me maths.
face: happy

Pick a subject: maths, reading, space, cooking, even dancing. Emkay has seventeen teachers, and they all work the same way. First Emkay shows you one. Then you do one together. Then you practise on your own. Need time to think? Take it. The teacher waits.

#### How it works

Say “Teach me maths”. Emkay solves a problem out loud, step by step. The problem is big on the screen, and the line being said lights up.

Then you do one together, and Emkay asks the small questions on the way. After that, you practise. If an answer is wrong, you hear what went wrong. After a question, Emkay waits a full minute, and you can just answer.

Stuck? Say “hint”, “say it again” or “I don’t know”. Say “I need a break”, and the lesson waits and goes on where it stopped. “Stop” ends it.

It can help with homework too: ask “How do I work out 47 plus 38?” and Emkay explains that very sum. In the car, you can play rhyming games with no screen. In a quiz, several children take turns, each at their own level.

You need Emkay and the teacher for your subject. If that teacher is missing, Emkay can offer to fetch it. The teachers about the body, the brain and children’s rights are never fetched by voice. The teacher about the body stays off until a parent turns it on.

**Good to know:** Most teachers are alpha: they work, but still need someone who knows the subject to read their texts. Some of the released ones, such as code, teeth and health, are not reviewed yet either. In twelve of the fourteen languages, the texts are machine translated.

#### Under the hood

When you say “teach me fractions”, somebody has to decide which teacher gets the question. That is the job of `ovos-teacher-pipeline`. A pipeline is a row of steps that try to understand a sentence. If two teachers fit, it asks you which one you mean.

Each teacher is a skill, a small program that can do one kind of thing. `ovos-skill-math-teacher` knows about sums and fractions, and `ovos-skill-reading-teacher` knows about rhymes and letters. They bring the subject, but not the way of teaching.

That comes from `ovos-teacher-core`, a library, which means a box of shared parts that other programs can use. It holds the three steps of the lesson, the levels and the hints. This is why the dance teacher and the maths teacher work alike.

The waiting is done with `ovos-patient-listening`. It keeps the ear open after a question, so you don’t need the wake word, the word that makes Emkay listen. The board games use it too.

The shared library also has a safety layer that can’t be turned off. If a child tells something serious, the lesson stops. The teacher stays calm, points to a grown-up the child feels safe with, and gives a number to call. Nothing about it is kept. These texts, and the phrases that recognise a serious sentence, are machine made and not yet reviewed by people who work with children.

[ovos-teacher-core](https://github.com/emkay-voice/ovos-teacher-core) · [ovos-skill-math-teacher](https://github.com/emkay-voice/ovos-skill-math-teacher) · [ovos-skill-reading-teacher](https://github.com/emkay-voice/ovos-skill-reading-teacher) · [ovos-skill-language-teacher](https://github.com/emkay-voice/ovos-skill-language-teacher) · [ovos-skill-code-teacher](https://github.com/emkay-voice/ovos-skill-code-teacher) · [ovos-skill-ai-teacher](https://github.com/emkay-voice/ovos-skill-ai-teacher)

### Ask what's on tonight, then sit back and watch
tag: TV and radio · alpha
icon: ovos-skill-tv
color: #1565C0
say: what is on TV tonight?
face: happy

Ask what is on tonight, and Emkay picks out a few things that may be worth seeing. Ask when a programme starts, and it looks that up too. Then watch a channel, an old film or a cartoon, or listen to the radio. You choose the channels and stations yourself, so the news can live next door to the cartoons.

#### How it works

Ask what is on TV tonight, and Emkay tells you up to four things, such as a film, a match or a big show. If nothing is playing, the screen shows those first, and then the rest, channel by channel.

Maybe it is Friday, and the family wants a film. Ask which films are on. Or you are cooking, and want to know what is on the radio. Tap a station on the screen to hear it.

To change channel, say “next channel”. You see its name for three seconds, and then the picture comes. When you talk, the picture steps aside and goes quiet. A film you asked for waits for you, but a channel goes on. You can also say “pause”, “continue” or “stop”.

If your device can't show the picture, Emkay says so. If there is no recording of a radio programme from the day you ask for, it tells you which one is nearest.

You need TV and Radio from the store, and then a restart. Choose your channels and stations in the control panel. Some must be turned on by you, after you have read their terms.

**Good to know:** Both are alphas. The TV guide can have mistakes, and many ordinary channels are only in the guide, not there to watch. Short names with a number, such as DR1, may not be understood yet.

#### Under the hood

Two skills answer your questions: `ovos-skill-tv` and `ovos-skill-radio`. A skill is a small program that can do one kind of thing. These two know about programmes: what is on now, and when something starts.

“When is Barnaby?” could also be about a birthday. So if you don't say “TV”, the question goes through common query. That means all skills that may know the answer are asked, and the best answer wins. The TV skill only answers if there is a programme of that name.

For ordinary television, the skill reads a public list for your country. It keeps the programmes for your chosen channels on the device, so it doesn't have to fetch them every time you ask.

When you want to watch or listen, `ovos-media-provider-tv` and `ovos-media-provider-radio` find the channel or station by its name. They come along with the skills.

The channels and stations themselves come from providers, one small package for each source, and from what you add yourself. `ovos-tv-provider-archive` has old films and cartoons, and `ovos-radio-provider-kexp` has a station in Seattle. They are kept apart because each source has its own terms.

Last comes OCP, the media player in OpenVoiceOS, the open source voice assistant Emkay is built on. It plays everything, one thing at a time. That is why “pause” and “stop” work just as they do for music.

[ovos-skill-tv](https://github.com/emkay-voice/ovos-skill-tv) · [ovos-skill-radio](https://github.com/emkay-voice/ovos-skill-radio) · [ovos-media-provider-tv](https://github.com/emkay-voice/ovos-media-provider-tv) · [ovos-media-provider-radio](https://github.com/emkay-voice/ovos-media-provider-radio)

### Ask Emkay what it sent out today
tag: Privacy
icon: ovos-skill-guardian
color: #05070a
say: What did you send out today?
face: speaking

Ask what Emkay sent out today, and it tells you which services it contacted and how many times. Ask who hears what you say, and it answers that too. Would you rather keep everything at home? Say “go offline”, and nothing you say leaves the device until you let it go online again. You don’t have to take our word for it.

#### How it works

You ask: “What did you send out today?” Emkay names the services, the most used first: Wikipedia three times, say, and a blog once. If you wonder about the last answer only, ask “What just happened?” It tells you what it heard, what it answered and what went out meanwhile.

Say “go offline”, and a small green shield shows up on the listening icon. It stays on after a restart. Not sure which it is? Ask “Are you online?”

Timers, the calculator and the games still work. So the homework sums can go on, and the pasta still gets its timer.

Then somebody asks about the weather before school. That needs the internet, so Emkay offers to go online for a moment and try again. Say yes, and you get the forecast. Afterwards it tells you it is offline again.

You need only Emkay in your browser, as this comes with it. The first time, it downloads what it needs to hear and speak. That download carries nothing you said.

**Good to know:** while that download is running, or on a device that is too small for it, a server may help with the listening and speaking, unless you have gone offline. Ask “Who hears what I say?” to check the listening. The Swedish and Norwegian texts are machine translated.

#### Under the hood

The skill `ovos-skill-guardian` does the talking. A skill is a small program that can do one kind of thing. This one answers questions about your privacy.

It gets its facts from a log, a kind of diary that Emkay keeps. Each time something is contacted, the log notes when, which service, who asked and how much came back. It never notes what was asked. Otherwise the diary would become the very thing it is there to show.

To tell you who hears you, the skill looks at which speech recognition is chosen. That is the part that turns your voice into words. It can work on the device, in the browser or on a server.

When you say “go offline”, the skill only asks for it. The work is done by `ovos-phal-plugin-browser`, a plugin, which is a part that can be swapped for another. It moves listening and speaking onto your device and refuses nearly everything else. Emkay’s own site and the downloads for hearing and speaking still get through.

The two talk over the message bus, which works like a noticeboard in a shared kitchen: every part can put up a note, and every part can read it.

Then there is `ovos-xray`, which follows each sentence step by step. It can show what was heard, who tried to understand it and how sure each one was. It is still alpha: it works, but the notes it puts on the noticeboard may change.

[ovos-skill-guardian](https://github.com/emkay-voice/ovos-skill-guardian) · [ovos-xray](https://github.com/emkay-voice/ovos-xray) · [ovos-network-log](https://github.com/emkay-voice/ovos-network-log)

### Tap the house instead of talking to it
tag: Smart home · alpha
icon: ovos-skill-home-panel
color: #000000
say: Show the home buttons
face: happy

Sometimes a finger is quicker than a sentence. Ask for the home buttons, and the room you are in comes first: tap the lamp, and it turns on. Swipe, and you see what matters right now, such as a front door that is open. Keep swiping for the scenes, and find the other rooms under *More*.

#### How it works

Say “Show the home buttons”, and they fill the screen. The first time, you may be asked which room you are in. Tap the answer, and it is remembered.

Now you see that room. Tap a lamp and it lights up yellow. Tap the blinds and they open or close. The heat has a minus and a plus. If somebody uses the switch on the wall, the screen changes too.

It is bedtime, and you are already on the sofa. Swipe to *Right now*: a lamp has been on for hours, and a window is open. The lamp you can turn off from here. The window still needs your legs.

Looking for another room? Tap *More* and choose it, or say “Show the buttons in the kitchen”. A pin at the top takes you back. Tapped the wrong lamp? Tap it again. If your device may only look at the home, it tells you so when you tap.

You need a home with things Emkay can reach, such as lights or blinds. Without one, you get a page that says how to connect it. The buttons are in Emkay Home from the start, and your Emkay gets them when it shares that home.

**Good to know:** this is an alpha, an early version. It works, and it will change as it is used.

#### Under the hood

When you ask for the buttons, the skill `ovos-skill-home-panel` answers. A skill is a small program that can do one kind of thing. This one chooses what goes on each page, and in which order.

It doesn't know your lamps itself. For that it asks `ovos-PHAL-plugin-home`, a plugin that gathers everything into one home. A plugin is a part that can be swapped for another of the same kind. This one also knows which room your device stands in.

Behind it sits one small plugin for each brand, such as `ovos-home-plugin-hue` for Philips Hue. Each speaks its own brand's language, so the buttons don't have to. If two brands both have a “Kitchen”, it becomes one room.

The skill and the home talk over the message bus. That works like a noticeboard in a shared kitchen: every part can put up a note, and every part can read it. Your tap becomes a note, and so does a lamp that somebody else turned on. That is how the page keeps up.

*Right now* is made with simple rules, not a model that guesses. One rule counts what you usually press at this hour, once it has happened on a few different days. The counting stays on your device, and one button makes it forget.

Last comes `ovos-gui-web`, which draws the pages in Emkay and lets you swipe between them.

[ovos-skill-home-panel](https://github.com/emkay-voice/ovos-skill-home-panel) · [ovos-PHAL-plugin-home](https://github.com/emkay-voice/ovos-PHAL-plugin-home)

### Teach a talking robot to blame the dog
tag: Learning
icon: ovos-guide
color: #05070a
view: trial-4-view-1.png
view_alt: Emkay Blocks in a browser: colourful blocks snap together to teach Emkay to count the days until Christmas Eve, with Emkay's smiling face and a Start Emkay button beside them.

Open a free book in your browser and teach a talking robot to check for monsters, blame the dog and keep a secret. You start with blocks, and later you take a peek at the code. It is written for readers from about 12 years, and you need no account and no password.

#### How it works

You open *My First Guide to the OVOS Universe* and start reading. It has 13 chapters, and you can try the examples in your browser along the way.

First you build with blocks. One block says *When someone says*, and there you put the words the robot should know. Under it you put what it should *say*. About a second later you can hear Emkay answer.

Then you can add more. Emkay can ask something back, remember a thing, or laugh and wink. If you don't like the answer, change the block and try again. Later in the book you look at the code, and when there is a mistake in it, Emkay tells you what is wrong.

You can do it alone, with a school class or with a parent. Perhaps the two of you make a “good morning” for the breakfast table. Perhaps somebody wants the monsters checked before bed. The last chapter is for teachers and parents.

You need a browser, and nothing has to be installed. You can also get the book as a PDF.

**Good to know:** The book is a draft, so there may be mistakes nobody has found yet, and no teacher has reviewed it. The blocks are an early alpha, which means they are still being made.

#### Under the hood

What you build is a skill. A skill is a small program that can do one kind of thing, such as checking for monsters. Emkay Blocks is the workshop where you put it together, much like in Scratch.

Behind the blocks there is Python, the language OpenVoiceOS is written in. Blocks makes the Python for you, so the peek at the code is a look at something real. `Pyodide` is Python made to run inside a web browser.

When you say your sentence, `ovos-core` takes it and finds the skill that should answer. It looks for the intent, which is what somebody means. Many different sentences can have the same intent.

Your skill then does its job and answers. If you have used a face block, `ovos-gui-web` draws the laugh or the wink. That is the part that shows things on the screen.

The parts talk over the message bus. It works like a noticeboard in a shared kitchen: every part can put up a note, and every part can read it. So your skill doesn't have to know who else is there. It can blame the dog without knowing who draws the face.

[ovos-guide](https://github.com/emkay-voice/ovos-guide) · [blocks](https://github.com/emkay-voice/blocks)

## From OpenVoiceOS, and into Emkay

### Weather for the city you name

Ask about another city and you now get that city's forecast. In the `units` setting, `fahrenheit` now works, and it also changes wind and rain units. With `time_format` set to `full`, you hear 24-hour times. The daily high and low now name the day. [See the change](https://github.com/OpenVoiceOS/ovos-skill-weather/commit/c21c656)

### Stop now clears waiting speech too

When `ovos-audio` gets a stop, it now drops speech and sounds that were still waiting to play. When you stop one skill, `ovos-core` sends the audio stop first. This way, you still hear the skill's spoken reply. [See the change](https://github.com/OpenVoiceOS/ovos-audio/commit/eb17c6a)

### Better answers about dates and hours

Ask the date and time skill in the past tense about a holiday or 29 February, and you get the last one. The next leap year is the first after this year. Questions like "in two hours" now count real hours when clocks change. [See the change](https://github.com/OpenVoiceOS/ovos-skill-date-time/commit/b28b356)

## From you

> As a student, I think having different noise thresholds for silent work and group activities makes a lot of sense.
>
> – [ayzonsmoke, in Discussions](https://github.com/emkay-voice/emkay/discussions/432#discussioncomment-20666425)

## Fixed

- Emkay didn't always understand that “put on some music” means you want music, and a question like “when does it start getting dark” could be taken as a wish to play something. Now it can tell the two apart, and “spiel etwas jazz” works too. [See the fix](https://github.com/emkay-voice/emkay/commit/f9ce14f)
- When you installed a new skill from the store, its page was missing from the control panel until Emkay started again. Now the page is there as soon as the skill is installed. [See the fix](https://github.com/emkay-voice/emkay/commit/06f49e3)
- In Emkay Home, the first question after a start was not always understood. Now it is. [See the fix](https://github.com/emkay-voice/emkay-home/commit/ad015d7)
- In Emkay Home, what the skills remember, such as the children's progress, could get lost in an update. Now it stays. [See the fix](https://github.com/emkay-voice/emkay-home/commit/9f3ab47)
