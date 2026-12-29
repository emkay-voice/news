---
title: Learn step by step, then try it yourself
excerpt: 'Say “Teach me programming.” Emkay shows you one, works one through with you, and then lets you practise. Stuck? Ask for a “hint” or say “I don’t know”. There is no rush: after a question, it waits a full minute for your answer.'
date: '2026-12-29'
month: December 2026
news_from: '2026-12-01'
news_until: '2026-12-29'
hello: Hi, I’m Emkay. I can play Ludo with you on your own board, or teach you programming, one step at a time.
icon: ovos-teacher-core
color: '#1E2735'
written_by: claude-sonnet-5-6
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
- skill: ovos-skill-photo-frame
  name: Photo frame
  say: show my pictures
- skill: ovos-skill-fallback-learn
  name: Teach me
  say: the answer to what's the cat called is Whiskers
---

Say “Teach me programming.” Emkay shows you one, works one through with you, and then lets you practise. Stuck?

## Learn step by step, then try it yourself
tag: Learning · alpha
icon: ovos-teacher-core
color: #1E2735
say: Teach me programming.
face: happy

Say “Teach me programming.” Emkay shows you one, works one through with you, and then lets you practise. Stuck? Ask for a “hint” or say “I don’t know”. There is no rush: after a question, it waits a full minute for your answer.

#### How it works

First Emkay solves one out loud, step by step. Next, you do one together, answering small questions. Then you practise, with hints, praise and help with mistakes. On a screen, you can also read what it says.

There are teachers for maths, reading, code and more. If one is missing, Emkay can offer to fetch it. Teachers about the body, the brain and children’s rights are never fetched by voice.

**Good to know:** Most teachers are alpha, an early version. The shared part they are built on is still an idea being tried out, and it may change a lot or be dropped. The teachers’ texts still wait for experts to review them, including programming. The programming and AI teachers have been tried in Emkay, but maths, reading and language have not. In twelve of the fourteen languages, the texts are machine translated.

#### Under the hood

When you ask to be taught, `ovos-teacher-pipeline` picks the teacher. A pipeline is a row of steps that try to understand your sentence. This one knows which teacher has which topic.

For programming, the job goes to `ovos-skill-code-teacher`. A skill is a small program that can do one kind of thing. This one brings the subject, such as loops and the questions about them.

The way of teaching comes from `ovos-teacher-core`, a shared library, which means a toolbox that several programs use. It runs the lesson from showing to practising, and follows how each learner is doing.

When it is your turn, `ovos-patient-listening` helps Emkay wait. You can answer without first saying the wake word, the word that makes an assistant listen.

Meanwhile, if there is a screen, it shows the lesson, with the line being spoken lit up. So you can listen and read at the same time.

[ovos-teacher-core](https://github.com/emkay-voice/ovos-teacher-core) · [ovos-skill-math-teacher](https://github.com/emkay-voice/ovos-skill-math-teacher) · [ovos-skill-reading-teacher](https://github.com/emkay-voice/ovos-skill-reading-teacher) · [ovos-skill-language-teacher](https://github.com/emkay-voice/ovos-skill-language-teacher) · [ovos-skill-code-teacher](https://github.com/emkay-voice/ovos-skill-code-teacher) · [ovos-skill-ai-teacher](https://github.com/emkay-voice/ovos-skill-ai-teacher)

## New this month

### Your board, your dice, and one more player
tag: Play
icon: ovos-skill-ludo
color: #7C2D12
say: play Ludo
face: wink

Get out your own Ludo board and dice, and say “play Ludo”. Tell Emkay each move, and it keeps track and says whose turn it is, by name. Give it a colour and it plays too. Somebody just has to move its pieces. Two at the table become three.

#### How it works

First, say who has which colour: “dad is green, mum is red and you are blue”. Then play as usual and say each move, like “green 3 five forward”. Emkay throws its own die and tells you which of its pieces to move. You need a board and dice, and if Emkay plays, someone to move its pieces.

Kalaha, chess, checkers, backgammon and four in a row work with your own board too. There you play against Emkay and make its moves for it.

**Good to know:** Ludo follows the Danish board and rules, so say “show the rules” before you start. If your board and the screen disagree, say “undo”. While a game is on, what you say goes to the game first. In Ludo, languages other than English and Danish are machine translated and only loosely checked.

#### Under the hood

The skill `ovos-skill-ludo` runs the game. A skill is a small program that can do one kind of thing. When you say “play Ludo”, the media player, which looks after music and other things you can “play”, hands your request to it.

Next comes your move. Usually you need a wake word, the word that makes the assistant listen. During Ludo, `ovos-patient-listening` lets Emkay hear your move without it, so you have time to think. After a long silence, the saved game waits for the wake word.

Then `engine.py`, the file with the board and the rules, works out where your piece goes. It knows about stars, globes and knocking a piece home.

On Emkay's turn, the skill throws a die, chooses a piece and tells you which one to move. It plays like a careful family player.

The screen shows the board, and the game is saved after every move. You can stop for dinner and carry on later.

[ovos-skill-ludo](https://github.com/emkay-voice/ovos-skill-ludo) · [ovos-skill-kalaha](https://github.com/emkay-voice/ovos-skill-kalaha) · [ovos-skill-chess](https://github.com/emkay-voice/ovos-skill-chess) · [ovos-skill-checkers](https://github.com/emkay-voice/ovos-skill-checkers) · [ovos-skill-backgammon](https://github.com/emkay-voice/ovos-skill-backgammon) · [ovos-skill-four-in-a-row](https://github.com/emkay-voice/ovos-skill-four-in-a-row)

### Ask what's on tonight, then listen or watch
tag: TV and radio · alpha
icon: ovos-skill-radio
color: #1B5E20
say: what is on tv tonight
face: happy

Ask Emkay what is on television or radio tonight. Want to hear or see something? Say “play” and the name of a station or channel from your sources, then listen or watch. First add Radio or Television from the store and choose where your programmes come from. Then the sofa is your job.

#### How it works

Radio and Television are two skills, and they come with no stations or streams of their own. You choose sources, or add your own. Some sources have terms. They stay off until you have read them and said yes. With the old film source added, films and cartoons are there at once.

When the radio guide is fetched, the source is not told what you ask, but it can see your device's internet address. If you ask for the latest episode of something, or the one from a certain day, that is looked up at the source. If you keep Emkay to “local only”, the radio fetches and plays nothing from the net.

**Good to know:** both skills are alpha, so expect some rough edges. The two parts that find a station or channel by its name are marked as not tried in Emkay yet. A programme in the TV guide can't always be watched here. Short names with a number, like “show DR1”, need a fix that is still waiting for review. A web browser can't read every source. Sending to another room and borrowing the guide from Emkay Home are new and not tested much. Radio languages other than English and Danish are machine translated and not checked.

#### Under the hood

The skills `ovos-skill-radio` and `ovos-skill-tv` answer your questions. A skill is a small program that can do one kind of thing, here radio or television.

They learn what is on from providers. A provider is a small add-on that knows one source. For example, `ovos-radio-provider-abc` knows Australia's public radio and its programmes, and `ovos-tv-provider-archive` brings old films from the Internet Archive.

When you say “play”, `ovos-media-provider-radio` or `ovos-media-provider-tv` finds the station or channel by its name. These are plugins, parts that can be swapped for others of the same kind.

Then OCP, the media player, takes over. It is the same player that handles music, so “pause” and “stop” work in the familiar way.

For television there is one more step. The plugin `ovos-video-plugin-browser` shows the picture on the screen in your web browser.

If your house has a speaker or screen that Emkay can use, `ovos-PHAL-plugin-media-output` can send radio, films and streams to another room. YouTube and others with their own web player can't be sent. A PHAL plugin looks after things around the assistant, such as devices.

[ovos-skill-radio](https://github.com/emkay-voice/ovos-skill-radio) · [ovos-skill-tv](https://github.com/emkay-voice/ovos-skill-tv) · [ovos-media-provider-radio](https://github.com/emkay-voice/ovos-media-provider-radio) · [ovos-media-provider-tv](https://github.com/emkay-voice/ovos-media-provider-tv) · [ovos-radio-provider-abc](https://github.com/emkay-voice/ovos-radio-provider-abc) · [ovos-tv-provider-archive](https://github.com/emkay-voice/ovos-tv-provider-archive)

### Check what leaves your device, just by asking
tag: Privacy
icon: ovos-skill-guardian
color: #05070a
say: What did you send out today?
face: listening

Ask Emkay what it sent out today, and it tells you which services it contacted, and how often. You don’t have to guess. Want your words to stay at home? Say “go offline”. Then nothing you say leaves your device.

#### How it works

Usually Emkay turns your speech into text, and makes its voice, right on your phone, tablet or computer. Some things, such as the weather or the radio, need the internet. Emkay keeps a log of what it contacts: when, which service, who asked and how much. It doesn’t keep what was sent.

Ask “who hears what I say?” to check where your speech is understood. Offline, the time, timers and the calculator still work. If a question needs the internet, Emkay can offer to go online for just that one.

**Good to know:** The first time, Emkay downloads what it needs to hear and speak. Meanwhile, or on a device that is too small, OpenVoiceOS’ servers may help, unless you are offline. The step-by-step view of how Emkay understood you is alpha, an early version. Swedish and Norwegian texts are machine translated.

#### Under the hood

When you speak, `ovos-stt-plugin-whisper-browser` usually turns the sound into text. A plugin is a part that can be swapped for another. This one works inside your web browser, so the recording stays on your device.

Then `ovos-skill-guardian` takes your privacy question. A skill is a small program that can do one kind of thing. This one reads the log of what was contacted and puts the answer into words.

If you ask to see how you were understood, `ovos-xray` has followed the sentence before, step by step. A screen can show what was heard, who answered and what left the device.

The answer is spoken by `ovos-tts-plugin-piper-browser`. It makes the voice on your device, once the voice has been downloaded.

If you say “go offline”, the skill only asks. `ovos-phal-plugin-browser` does the work. It looks after things around the assistant, here your browser. It keeps hearing and speaking on the device, and refuses other internet requests, except to Emkay’s own site and for the downloads it needs to hear and speak.

[ovos-skill-guardian](https://github.com/emkay-voice/ovos-skill-guardian) · [ovos-xray](https://github.com/emkay-voice/ovos-xray) · [ovos-stt-plugin-whisper-browser](https://github.com/emkay-voice/ovos-stt-plugin-whisper-browser) · [ovos-tts-plugin-piper-browser](https://github.com/emkay-voice/ovos-tts-plugin-piper-browser)

### Build a farting skill that blames the dog
tag: Play · alpha
icon: blocks
color: #05070a

Snap blocks together, like a puzzle, and teach Emkay something new. It can even fart, then whistle innocently. Ask “was that you?” and it blames the dog. Ask again, and it owns up. You hear Emkay answer a second after you build it.

#### How it works

Emkay Blocks works in your web browser, with nothing to install. You start with a block such as “When someone says” and add what should happen: say something, make a face, play a sound or remember something. What you build is a skill, a small program that can do one kind of thing.

The farting skill shows how far blocks can go. It lies, remembers, makes faces and farts at random. You can open it, see how it is made and change it.

**Good to know:** Emkay Blocks is an early alpha, which means a very early version. It has not been tried in Emkay yet, so expect some rough edges.

#### Under the hood

Emkay Blocks turns your blocks into a skill written in Python, a programming language. A skill is a small program that can do one kind of thing.

When you say something, `ovos-core` takes the sentence and finds the skill that should answer. Your new skill can be that one.

The skill then decides what to do, such as saying a line, remembering something or making a face. The parts talk over the message bus. It works like a noticeboard in a shared kitchen: every part can put up a note, and every part can read it.

The face on the screen is drawn by `ovos-gui-web`. It can look happy, laugh, wink and more, or wear a face you made yourself.

If you use the blocks for notes and drums, `ovos-phal-plugin-midi` plays them on Emkay's synth, an instrument made of software. It is a plugin, a part that can be swapped for another of the same kind. You can also put a small recording of your own inside the skill.

[blocks](https://github.com/emkay-voice/blocks)

### Tap the lamps in the room you're in
tag: Smart home · alpha
icon: ovos-skill-home-panel
color: #000000
say: Show the home buttons
face: happy

With Emkay Home, say “Show the home buttons” and your room appears on the screen. Tap a lamp to turn it on, or tap the blinds to open or close them. Swipe to reach the other rooms. It's handy when you would rather touch than talk.

#### How it works

The first page is the room where your screen stands. If Emkay doesn't know which room that is, it asks you, and you tap the answer. Things that are on light up, also when somebody else used the switch on the wall.

Swipe on and you find your scenes, the other rooms and the whole house. A page called Right now shows what may need a look, such as an open front door.

**Good to know:** This is an alpha, an early version that will change, and it is not tried in Emkay yet. It needs Emkay Home with your things at home connected, such as lamps or blinds. An Emkay gets the buttons when it shares that home. A device that is only allowed to look at the home shows the buttons, but can't use them.

#### Under the hood

The skill `ovos-skill-home-panel` hears your sentence and puts the buttons together. A skill is a small program that can do one kind of thing.

It asks `ovos-PHAL-plugin-home` what is in your house. A plugin is a part that can be swapped for another of the same kind, and this one looks after the home.

The two talk over the message bus. It works like a noticeboard in a shared kitchen: every part can put up a note, and every part can read it.

The home plugin gets its knowledge from smaller plugins, one for each brand. For example, `ovos-home-plugin-hue` knows about Philips Hue lamps. Rooms with the same name become one room, even with different brands inside.

Then `ovos-gui-web` draws the pages in your browser. When you tap a lamp, the skill passes your wish to the home plugin, which asks the right brand to switch it.

[ovos-skill-home-panel](https://github.com/emkay-voice/ovos-skill-home-panel) · [ovos-PHAL-plugin-home](https://github.com/emkay-voice/ovos-PHAL-plugin-home)

## From OpenVoiceOS, and into Emkay

### “Is it cloudy?” gets a yes or a no

The weather skill now answers yes-or-no questions about the sky from the forecast, in every language it speaks. It also learned Norwegian Bokmål, by machine translation. [See the change](https://github.com/OpenVoiceOS/ovos-skill-weather/commit/65a4d96)

### Weather for the city you name

Ask about another city and you now get that city's forecast. In the `units` setting, `fahrenheit` now works, and it also changes wind and rain units. With `time_format` set to `full`, you hear 24-hour times. The daily high and low now name the day. [See the change](https://github.com/OpenVoiceOS/ovos-skill-weather/commit/c21c656)

### Stop now clears waiting speech too

When `ovos-audio` gets a stop, it now drops speech and sounds that were still waiting to play. When you stop one skill, `ovos-core` sends the audio stop first. This way, you still hear the skill's spoken reply. [See the change](https://github.com/OpenVoiceOS/ovos-audio/commit/eb17c6a)

## From you

> Really like this idea! As a student, I think having different noise thresholds for silent work and group activities makes a lot of sense.
>
> – [ayzonsmoke, in Discussions](https://github.com/emkay-voice/emkay/discussions/432#discussioncomment-20666425)

## Fixed

- Asking for music with “Put on some music” or “spiel etwas jazz” could miss the mark, and a question like “when does it start getting dark” could be mistaken for a request to play. Emkay now tells them apart. [See the fix](https://github.com/emkay-voice/emkay/commit/f9ce14f)
- The media player could get in the way when another skill had the very sentence you said. Now it steps aside, so “start karaoke” goes to karaoke. [See the fix](https://github.com/emkay-voice/emkay/commit/e1de932)
- A newly installed skill, such as the dance teacher, had no page in ⚙ until Emkay started again. Now its page is there as soon as you install it. [See the fix](https://github.com/emkay-voice/emkay/commit/06f49e3)
- In Emkay Home, an update could make skills forget things, such as the children's progress. Now what they remember is kept safe through updates. [See the fix](https://github.com/emkay-voice/emkay-home/commit/9f3ab47)
