---
title: Your Ludo board just got one more player
excerpt: Get out your own Ludo board and dice, and play as you always do. Just say your moves out loud. Emkay keeps track of the pieces and tells you by name when it’s your turn. Give it a colour, and it plays too. It has no hands, so somebody must move its pieces.
date: '2026-12-30'
month: December 2026
news_from: '2026-12-01'
news_until: '2026-12-30'
hello: Hi, I’m Emkay. I can play Ludo with you on your own board, if somebody moves my pieces, and tell you what’s on TV tonight.
icon: ovos-skill-ludo
color: '#7C2D12'
written_by: claude-opus-5-6
photo: trial-4-front.jpg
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

Get out your own Ludo board and dice, and play as you always do. Just say your moves out loud.

## Your Ludo board just got one more player
tag: Play
icon: ovos-skill-ludo
color: #7C2D12
say: play Ludo
face: wink
screen: trial-4-screen-1.png
alt: A Ludo board on a phone screen with green, red and blue pieces in play, Dad and Emkay listed as players, and Emkay's speech bubble saying: "Mum, your turn with red."

Get out your own Ludo board and dice, and play as you always do. Just say your moves out loud. Emkay keeps track of the pieces and tells you by name when it’s your turn. Give it a colour, and it plays too. It has no hands, so somebody must move its pieces.

#### How it works

Put the board on the table and say *“play Ludo”*. Emkay asks who plays which colour. You can answer *“dad is green, mum is red and you are blue”*. Here, “you” is Emkay.

Throw the dice, move your piece and say what you did: *“green 3 five forward”*. The board on the screen follows along, and you hear who is next: *“Dad, your turn with green.”* When it’s Emkay’s turn, it throws its own die and says *“I threw 4 – move blue 2”*.

Said something wrong? Say *“undo”*. If you lose track of a piece, ask *“where is green 3?”* And if you can’t agree on the rules, say *“show the rules”*, and Emkay reads them to the whole table.

Two people after dinner are suddenly three players. If bedtime comes in the middle, say *“stop playing”* and leave the board standing. Tomorrow, *“play Ludo”* goes on where you were.

You need a Ludo board, dice and Emkay on a device near the table. The game comes with Emkay.

**Good to know:** Emkay plays by Danish rules and expects a Danish board, so yours may be a little different. Languages other than English and Danish are machine translated and only loosely checked.

#### Under the hood

When you say “play” and a name, OpenVoiceOS, the open source assistant Emkay is built on, asks its media player. That player is called `OCP`, and it normally finds music and films. Here it finds a game, and hands you over to it.

The game is the skill `ovos-skill-ludo`. A skill is a small program that can do one kind of thing. While you play, it hears everything you say before any other skill does.

Then somebody has to wait for your move. `ovos-patient-listening` helps with that. It keeps the ear open, so you don’t need the wake word, the word that normally makes Emkay listen. If the table goes quiet, you hear “take your time”, and later “are you still there?” After that the game is saved and waits for the wake word.

Your move goes to `engine.py`, the part that knows the board and the rules. It works a bit like the aunt who has read the whole rule book: it knows what a star does, and who gets knocked home.

Next, the skill draws the board again, with a number on every piece and the names beside the colours. It is one simple drawing, so it fits many kinds of screens.

Last, the game is saved on your device after every move. If you use My Emkay, which keeps your things the same on all your Emkays, your other devices get it too.

[ovos-skill-ludo](https://github.com/emkay-voice/ovos-skill-ludo) · [ovos-skill-yatzy](https://github.com/emkay-voice/ovos-skill-yatzy) · [ovos-skill-kalaha](https://github.com/emkay-voice/ovos-skill-kalaha) · [ovos-skill-snakes-and-ladders](https://github.com/emkay-voice/ovos-skill-snakes-and-ladders) · [ovos-skill-chess](https://github.com/emkay-voice/ovos-skill-chess) · [ovos-skill-checkers](https://github.com/emkay-voice/ovos-skill-checkers)

## New this month

### Seventeen patient teachers, and you set the pace
tag: Learning · alpha
icon: ovos-skill-math-teacher
color: #1E2735
say: Teach me maths.
face: happy

Say what you want to learn, and Emkay becomes your teacher. First it shows you how. Then you do one together. Then you practise on your own. There are seventeen teachers, from maths and reading to space and dance. If you need a moment to think, take it. Emkay waits.

#### How it works

Say “Teach me maths”, and the maths teacher begins. It solves one problem out loud, step by step. If you have a screen, you can read along while it talks.

Then you do one together. Emkay asks the small questions on the way, such as how many more 8 needs to reach ten. After that, you get a handful to do alone.

A wrong answer gets a hint, or an explanation of what went wrong. After a second one, you get the whole working. You can always say “hint”, “say it again” or “I don’t know”. Changed your mind? Say “stop”.

Stuck on homework at the kitchen table? Ask “How do I work out 47 plus 38?” and Emkay goes through your own sum. In the car, you can play rhyming games with the reading teacher, with no screen at all. And when it is the next child’s turn, say so: each learner has their own place.

Some things need a screen, such as clock faces and bar charts. Without one, the maths teacher leaves them out and tells you so. The body teacher stays off until a grown-up turns it on.

**Good to know:** most of the teachers are alpha. They work, but they may still change a lot, and nobody who knows the subject has read their texts yet. The code, tooth and health teachers are released, but their texts have not been reviewed either. In the body teacher, twelve of the fourteen languages are machine translated. If you know one of the subjects, you can help review it.

#### Under the hood

Each teacher is a skill, a small program that can do one kind of thing. The one for maths is called `ovos-skill-math-teacher`, and it knows about sums, clocks and fractions.

When you ask for a lesson, somebody has to find the right teacher. That is the job of the teacher pipeline, one of the steps that try to understand your sentence. It sends fractions to the maths teacher and spelling to the reading teacher.

The lesson itself comes from `ovos-teacher-core`. This is a library, a set of ready-made code that many programs can share. It is why all seventeen teach the same way: the three steps, the quick practice and the quiz are made once, and each teacher brings its own subject.

The library also follows how you are doing. In maths, four right out of five moves you up a level, and two wrong in a row moves you down. Things you have mastered come back after some days, so they stick. Your place is kept on the device.

One more part is shared by all: a safety layer that can’t be turned off. If a child tells something serious, the lesson stops. The teacher answers calmly and points to a grown-up the child feels safe with, and to a helpline. Nothing about it is kept.

[ovos-skill-math-teacher](https://github.com/emkay-voice/ovos-skill-math-teacher) · [ovos-skill-reading-teacher](https://github.com/emkay-voice/ovos-skill-reading-teacher) · [ovos-skill-language-teacher](https://github.com/emkay-voice/ovos-skill-language-teacher) · [ovos-skill-code-teacher](https://github.com/emkay-voice/ovos-skill-code-teacher) · [ovos-skill-ai-teacher](https://github.com/emkay-voice/ovos-skill-ai-teacher) · [ovos-skill-copyright-teacher](https://github.com/emkay-voice/ovos-skill-copyright-teacher)

### Ask what's on tonight, then watch or listen
tag: TV and radio · alpha
icon: ovos-skill-tv
color: #1565C0
say: what is on TV tonight?
face: happy
screen: trial-4-screen-3.png
alt: Emkay's channel list on a dark screen: Cartoons, Open films, Animals and nature, Space, The Earth from space and How it works, each with the programme showing and a play arrow.

Ask what is on TV tonight, and Emkay picks out a few things worth seeing. Waiting for one programme? Ask when it starts. You can ask about the radio too. Then say what you want to watch or hear, from channels and stations you have chosen yourself.

#### How it works

It is after dinner, and nobody can agree on what to watch. You ask what is on TV tonight. Emkay tells you up to four things, with films, matches and big shows before the news and weather. If the television is off, the screen also shows the rest, channel by channel.

Then say “play” and the name of a channel you have. Its name stands on a black screen for three seconds before the picture comes. Not what you wanted? Say “next channel”, “pause” or “stop”.

When you talk, the picture steps aside and goes quiet. A film you asked for waits for you. A channel goes on without you, as television does.

On the radio, some stations let you ask for yesterday's programme over breakfast. If there is none from that day, Emkay tells you which is nearest.

To start, add Television and Radio from the store. With Archive TV, you have old films and cartoons at once. You choose other channels and stations in the control panel. Some have terms to read before you turn them on.

**Good to know:** both are alphas, which means early versions. The TV guide can have mistakes, and it can list programmes you can't watch here. Emkay can also guess wrong about what is worth seeing. Short names with a number, such as DR1, may not be understood yet.

#### Under the hood

Two skills answer your questions: `ovos-skill-tv` and `ovos-skill-radio`. A skill is a small program that can do one kind of thing. These two know about programmes: what is on, and when.

What if you ask “when is Barnaby?” without saying TV? It could be about a birthday. So the question goes to common query, where all skills that may know the answer are asked, and the best answer wins. The TV skill only answers if there is a programme of that name.

For ordinary television, the skill reads a public list for your country. It keeps the programmes on your device for the channels you have chosen, so it doesn't have to fetch them every time.

When you say “play”, `ovos-media-provider-tv` or `ovos-media-provider-radio` finds the channel or station by its name. Neither has any channels inside.

Those come from providers, one small package for each source. `ovos-tv-provider-archive` brings old films, for example, and `ovos-radio-provider-abc` brings Australian radio. They are separate because each source has its own terms. You can add your own channels and stations too.

Last comes OCP, the media player in OpenVoiceOS, the open source assistant Emkay is built on. It plays everything, so “pause” and “stop” work just as they do for music.

[ovos-skill-tv](https://github.com/emkay-voice/ovos-skill-tv) · [ovos-skill-radio](https://github.com/emkay-voice/ovos-skill-radio) · [ovos-media-provider-tv](https://github.com/emkay-voice/ovos-media-provider-tv) · [ovos-media-provider-radio](https://github.com/emkay-voice/ovos-media-provider-radio) · [ovos-tv-provider-archive](https://github.com/emkay-voice/ovos-tv-provider-archive) · [ovos-radio-provider-abc](https://github.com/emkay-voice/ovos-radio-provider-abc)

### Tap your lamps, starting with the room you're in
tag: Smart home · alpha
icon: ovos-skill-home-panel
color: #000000
say: Show the home buttons
face: happy
screen: trial-4-screen-4.png
alt: Emkay's home buttons for the living room: air purifier on, blind open and ceiling lamp glowing yellow at 70 percent, with floor lamp and light strip off, and radiator buttons and sensor readings below.

Ask for the home buttons, and your house comes up on the screen. The room you are in is first. Tap the lamp to turn it on, or tap the blinds to open them. Swipe to see more. It's nice when somebody is asleep, or when your mouth is full of toast.

#### How it works

Say “Show the home buttons”, and the buttons fill the screen. You see the lamps, plugs and blinds in your room. A lamp that is on is yellow. For the heat, there is a minus and a plus.

Swipe, and you come to *Right now*: a front door that is open, or a light that has been on for hours. After that come the scenes. Under *More* you find the other rooms and the whole house.

Say it's bedtime, and you wonder what is still on. Open *Whole house*. It shows only what is on or open, and one button turns off every light.

Changed your mind? Tap again. You can also still use your voice, or the switch on the wall, and the buttons follow along. If the screen doesn't know where it is, it asks which room you are in and remembers your answer.

You need a home with things that can be controlled, connected to Emkay Home. Your Emkay gets the buttons when it shares that home. If no home is connected yet, a page tells you how to do it.

**Good to know:** this is an alpha, an early version. It works, but it will change as people use it. A device that may only look at the home shows the buttons, but tells you so when you tap one.

#### Under the hood

The skill `ovos-skill-home-panel` makes the buttons. A skill is a small program that can do one kind of thing. This one hears you ask, and decides which rooms and things to show, and in which order.

It doesn't draw them itself. That is done by `ovos-gui-web`, the part that takes care of the screen in Emkay. It gets the pages as plain data, a bit like a shopping list, and turns them into something you can swipe and tap.

When you tap a lamp, the skill doesn't call the lamp. It puts a message on the message bus, which works like a noticeboard in a shared kitchen: every part can put up a note, and every part can read it.

The note is for `ovos-PHAL-plugin-home`. A plugin is a part that can be swapped for another, and this one brings the house together. It also knows which room your screen stands in, if you have told it.

Behind it, each brand has its own small plugin, such as `ovos-home-plugin-hue` for Philips Hue. So the buttons never need to know who made the lamp.

When something changes in the house, that goes up on the noticeboard too. That's why a lamp turned on by voice also lights up on the screen. *Right now* follows simple rules, and your habits are counted only on the device.

[ovos-skill-home-panel](https://github.com/emkay-voice/ovos-skill-home-panel) · [ovos-skill-home](https://github.com/emkay-voice/ovos-skill-home) · [ovos-PHAL-plugin-home](https://github.com/emkay-voice/ovos-PHAL-plugin-home)

### Ask what left your device today
tag: Privacy
icon: ovos-skill-guardian
color: #05070a
say: What did you send out today?
face: listening
screen: trial-4-screen-5.png
alt: Emkay's Guardian screen lists what the device contacted today and how often: model downloads 15, en.wikisource.org 5, package installs 3 and GitHub 1, with Emkay's small smiling face below.

Ask what Emkay sent out today, and it tells you which services it contacted and how many times. Ask who hears what you say, and it answers that too. And if you would rather keep everything at home, say “go offline”. Then nothing you say leaves the device.

#### How it works

Say “What did you send out today?” and you hear a short list, the most used first: perhaps Wikipedia three times and the voice twice. It counts visits. The list can't tell you what was asked, because the log never keeps that.

Say your child has just asked for help with homework. Ask “What just happened?” and Emkay tells you what it heard, what it answered and whether anything left the device.

Say “Go offline” and a small green shield appears. The time, timers and the calculator still work. The shield stays on after a restart, until you say “Go online”.

Now somebody asks about the weather before a walk. Emkay can't get it, so it offers to go online for a moment and try again. Say yes, and you hear the forecast, and then that it is offline again. If you don't want that offer, you can turn it off.

You need nothing extra: this comes with Emkay. The first time, it downloads what it needs to hear and speak on your device.

**Good to know:** While that download is running, or on a device that is too small, a server may help with the listening. Ask “Who hears what I say?” to check. The Swedish and Norwegian versions are machine translated.

#### Under the hood

The skill `ovos-skill-guardian` does the talking. A skill is a small program that can do one kind of thing, and this one answers questions about privacy.

It doesn't watch the network itself. Emkay keeps a log, a kind of diary, of everything it contacts: when, which service, how much and which part asked. The skill reads the diary and sums it up for you. It leaves out Emkay's own site files, because they are the assistant itself.

To say who hears you, the skill looks at which speech recognition is chosen. That is the part that turns sound into words. It is a plugin, a part that can be swapped for another, and it can work on the device, in the browser or on a server.

When you say “go offline”, the skill only asks for it. The request goes over the message bus, which works like a noticeboard in a shared kitchen: every part can put up a note, and every part can read it.

In Emkay, `ovos-phal-plugin-browser` picks up that note. It moves listening and speaking onto the device and refuses almost everything else. Only Emkay's own site and the downloads for hearing and speaking get through. Refused requests are written in the diary too, so you can see who tried.

[ovos-skill-guardian](https://github.com/emkay-voice/ovos-skill-guardian) · [ovos-xray](https://github.com/emkay-voice/ovos-xray)

### Make a skill that fibs and blames the dog
tag: Learning · alpha
icon: blocks
color: #05070a
view: trial-4-view-1.png
view_alt: Emkay Blocks in a browser: colourful blocks snapped together make a skill that counts the days until Christmas Eve, beside a panel with Emkay's smiling face and a Start Emkay button.

Put blocks together in your browser and decide what Emkay answers. Let it tell a fib, look innocent and blame the dog when you ask *“was that you?”* A free first book helps you along, from about 12 years. You need no account, and there is nothing to install.

#### How it works

You start with a block that says *When someone says*, and write a sentence in it, such as “was that you?”. Under it you put what Emkay should do: say that it was the dog, and wink for a few seconds.

Then you try it. Emkay is right there next to the blocks, and answers a second later. You hear the fib and see the face. Not funny enough? Change the words or the face, and ask again.

Now make it remember. The first time you ask, it blames the dog. The second time, it owns up. If someone says something it doesn't know, you can have a block for that too, so it still has an answer.

A parent and a child can make a “good morning” skill together. A class can make quizzes and guessing games. If you would rather start with something finished, open the farting skill made of blocks, see how it is done, and change it.

All you need is a browser. The book starts with blocks and later takes a peek at the code. It also has a chapter for teachers and parents.

**Good to know:** The blocks are an early alpha. The book is a draft, and no teacher has reviewed it yet.

#### Under the hood

The blocks live in Emkay Blocks, a web page that works like Scratch. When you put them together, it makes a skill: a small program that can do one kind of thing. The skill is written in Python, the language OpenVoiceOS is made in, but you don't have to write any of it.

When you ask “was that you?”, `ovos-core` takes the sentence and finds the skill that should answer. That is your skill, because your *When someone says* block told it which words to listen for.

The skill doesn't draw the wink itself. It puts up a note on the message bus, which works like a noticeboard in a shared kitchen: every part can put up a note, and every part can read it.

`ovos-gui-web` is the screen. It reads the note and draws the face. If you build a face of your own, with eyes, mouth and colours, the same part shows it to you while you work.

Notes, drums and other sounds are played by `ovos-phal-plugin-midi`. A plugin is a part that can be swapped for another. This one works as a synth, an instrument that makes its sounds itself, so the skill needs no sound files for them.

The farting skill also has four blocks you can use in your own skills. One of them is a fart made of nothing but numbers.

[blocks](https://github.com/emkay-voice/blocks) · [ovos-guide](https://github.com/emkay-voice/ovos-guide)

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

- When you said “start karaoke”, the media player could grab the sentence for itself. Now it steps aside, and karaoke starts. [See the fix](https://github.com/emkay-voice/emkay/commit/e1de932)
- If you installed something new from the store, such as the dance teacher, its page was missing from the control panel until Emkay started again. Now the page is there as soon as it is installed. [See the fix](https://github.com/emkay-voice/emkay/commit/06f49e3)
- In Emkay Home, the first question after a start was not always understood. Now it is. [See the fix](https://github.com/emkay-voice/emkay-home/commit/ad015d7)
- In Emkay Home, an update could wipe what the skills remember, such as the children's progress. Now it is still there after an update. [See the fix](https://github.com/emkay-voice/emkay-home/commit/9f3ab47)
