---
title: How loud are you all? Just ask
excerpt: Is it getting noisy? Ask Emkay how loud you are. Or let it listen out during class or in the evening, and kindly let you know when to keep it down. It only measures how loud the room is. Nothing is recorded.
date: '2026-12-29'
month: December 2026
news_from: '2026-12-01'
news_until: '2026-12-29'
hello: Hi, I’m Emkay. Tell me your cat’s name and I’ll remember it, or ask me to teach you the waltz in your living room.
icon: ovos-skill-inside-voice
color: '#3949AB'
written_by: claude-sonnet-5-6
article: the-door-is-a-web-page
shelf:
- skill: ovos-skill-bricks
  name: Bricks
  say: I need a red two by four brick
- skill: ovos-skill-drawing
  name: Draw and Guess
  say: let's play draw and guess
- skill: ovos-skill-exercise-coach
  name: Exercise coach
  say: Let's do chair exercises
- skill: ovos-skill-knockknock
  name: Knock knock
  say: tell me a joke
- skill: ovos-skill-ludo
  name: Ludo
  say: play Ludo
- skill: ovos-skill-photo-frame
  name: Photo frame
  say: show my pictures
- skill: ovos-skill-radio
  name: Radio
  say: what is on the radio
---

Is it getting noisy? Ask Emkay how loud you are. Or let it listen out during class or in the evening, and kindly let you know when to keep it down. It only measures how loud the room is. Nothing is recorded.

## Home and school

say: how loud are we
face: listening

#### How it works

Emkay turns the room’s sound into one number on the device, then drops the sound. If it stays too loud, its face shows it first. A soft “shh” follows, and then words. A slamming door doesn’t count.

In class, you can choose inside voices, group work or silent work. Each has its own limit, and a meter on the screen shows how it goes. At home, say “use inside voices after 8” for every evening. There it only makes a face, unless you choose otherwise. Without a screen, you get a soft “shh”.

**Good to know:** The decibels are a guess until you calibrate with a sound level meter, or a phone app that is one. Don’t use it to decide if a noise is harmful. It hasn’t been tried in a real classroom yet. Languages other than Danish and English are machine translated.

#### Under the hood

`ovos-skill-inside-voice` does the talking. `ovos-audio-transformer-plugin-noise-level` measures A-weighted loudness while the listener waits for the wake word. Any skill can send `ovos.noise.watch` with a limit, or `ovos.noise.calibrate` with a meter reading. Until calibrated, answers carry `calibrated` as `false`. On OpenVoiceOS, opt in by naming the plugin under `audio_transformers` in `mycroft.conf`; older versions put that section inside `"listener"`. It uses no threads or timers, so it also runs in Pyodide.

[ovos-skill-inside-voice](https://github.com/emkay-voice/ovos-skill-inside-voice) · [ovos-audio-transformer-plugin-noise-level](https://github.com/emkay-voice/ovos-audio-transformer-plugin-noise-level)

## New this month

### Your voice can get you off this spaceship
tag: Play
icon: ovos-skill-adventure
color: #6D4C9F
say: let's play an adventure
face: surprised

Say “let's play an adventure” and start exploring. You might wake up alone on a spaceship or, if you add it, look around an opera house. Pick things up, solve puzzles and watch each room appear as a picture, with music. Stuck? Ask for help. You get a small hint first.

#### How it works

Talk your way from room to room: “look”, “take the torch”, “what am I carrying?”. While you play, the game hears you first, and you don't need to wake Emkay for each move. Say “stop playing” when you are done. The game is saved after every move, so you can carry on tomorrow.

The spaceship story comes with Emkay. Its ship's computer would really like you to stay. The opera house story is short, with three rooms, and is a separate adventure you can add.

**Good to know:** apart from English and Danish, the languages are machine translated and only loosely read through. If your device hears its own music as words, turn off listening during music in the settings.

#### Under the hood

[ovos-skill-adventure](https://github.com/emkay-voice/ovos-skill-adventure) · [ovos-adventure-plugin-emkay-in-space](https://github.com/emkay-voice/ovos-adventure-plugin-emkay-in-space) · [ovos-adventure-plugin-cloak-of-darkness](https://github.com/emkay-voice/ovos-adventure-plugin-cloak-of-darkness)

### See how you were understood, and what left
tag: Privacy · alpha
icon: ovos-xray
color: #000000

Say something to Emkay, then ask, “Show me how you understood it”. You see it step by step: what Emkay heard, who answered, and what left your device. Curious about the whole day? Ask, “What did you send out today?” and Emkay tells you.

#### How it works

Emkay tries several ways to understand your sentence, one after another. Each one reports whether it fits and how sure it is, until there is a winner. The x-ray screen shows these steps. Without such a screen, you hear a short summary instead.

A network log keeps track of what Emkay contacts. It notes the time, who was contacted, what part of Emkay asked and the size, but never what was sent. In the browser, speech normally stays on your device. OpenVoiceOS servers can step in, for example while the speech model is still downloading.

**Good to know:** the x-ray is alpha, an early version whose inner messages may still change. On other OpenVoiceOS devices, you need to add the network log to see what left.

#### Under the hood

`ovos-xray` follows each sentence in `ovos-core` (3.7 or later), switched on by `ovos_xray.pth`. `ovos.xray.turn` carries `heard`, `stages`, `winner`, `network` and `said`. The network entries come from `ovos-network-log`, while Emkay gives its own network log. The last ten sentences are kept. `ovos-skill-guardian` answers by voice, and sends `ovos.xray.show` only where a screen shows the x-ray, which it checks with `ovos.xray.ping`. With Python 3.12 and later, `ovos.xray.record` follows the answering skill line by line.

[ovos-xray](https://github.com/emkay-voice/ovos-xray) · [ovos-skill-guardian](https://github.com/emkay-voice/ovos-skill-guardian)

### Say it, and it's on your list
tag: Smart home
icon: ovos-skill-lists
color: #7CB342

Say “Put milk and bread on the shopping list”, and on they go. Before you leave, ask “What's on the shopping list?” Need a list for tools too? Say what goes on it, and say yes to making it. A list can be yours, or, when the house shares it, one for the whole family.

#### How it works

If you don't name a list, Emkay uses the shopping list. For another one, include the word “list”, as in “Put nails on the tools list”. When there is more than one possible place or list, Emkay asks which you mean. For the shopping list, it asks once and then remembers.

Your own lists stay on your device. An add-on for syncing can bring them to all your devices. Family lists live with the house and are shared when the house lends them to everyone's devices.

**Good to know:** this is marked as a concept: built, but not yet used day to day. The part that stores the lists is in alpha, an early stage. Swedish and Norwegian are machine translated. Family sharing needs a house set up to lend its lists.

#### Under the hood

`ovos-skill-lists` only does the talking. The lists belong to `ovos-PHAL-plugin-calendar`, through `ovos.lists.*` on the bus, on the device or lent to it. The built-in `my` source holds yours, and `ovos-calendar-plugin-sync` can carry it across devices. The `house` source works with `ovos-PHAL-plugin-peers`. `ovos-calendar-plugin-homeassistant` adds Home Assistant's to-do lists. If you use `ovos-skill-alerts`, leave out its list intents with `intents.blacklisted_intents`.

[ovos-skill-lists](https://github.com/emkay-voice/ovos-skill-lists) · [ovos-PHAL-plugin-calendar](https://github.com/emkay-voice/ovos-PHAL-plugin-calendar)

### Learn to waltz or swing in your living room
tag: Learning
icon: ovos-skill-dance-teacher
color: #ff5c9a
say: Can you teach me the waltz?
face: happy

Push the chair aside and ask Emkay to teach you the waltz or swing. Footprints light up on the beat, a little figure dances along, and Emkay counts the steps for you. It starts slowly, then the band joins in and you get a little faster. Stepped wrong? Just say “again”.

#### How it works

A lesson begins without music. Emkay shows the step and tells you what happens, then counts it slowly. Next the band plays, and the tempo goes up bit by bit. A waltz lesson takes about a minute and a half.

You need a screen to see the steps. You can say “slower”, “pause”, “just the feet” or “I'm the follower”. “Mirror it” changes which side is which. Without the band or an instrument for it to play on, Emkay counts the beat by the clock.

**Good to know:** teachers or other professionals have not reviewed the texts yet. Putting a dance's extra figures together into a small routine is still to come.

#### Under the hood

`ovos-skill-dance-teacher` draws SVG pictures and sends them as frames to the system image page, in time with the count. `ovos-skill-jamband` plays over the bus and reports its beat grid, and `ovos-phal-plugin-midi` makes the sound.

The skill builds on `TeacherSkill` from `ovos-teacher-core`, which adds learner profiles, calm mode and the safety layer. The library is still marked as a concept: built, but not yet used day to day, and it may change a lot or be dropped. The dance teacher keeps its own way of teaching, with no engine contract. Each dance file sets a `slow` learning tempo.

[ovos-skill-dance-teacher](https://github.com/emkay-voice/ovos-skill-dance-teacher) · [ovos-teacher-core](https://github.com/emkay-voice/ovos-teacher-core)

### Teach Emkay what your cat is called
tag: Learning
icon: ovos-skill-fallback-learn
color: #00695C
say: the answer to what's the cat called is Whiskers
face: listening

Tell Emkay your cat’s name, or what to say when you say good night. It remembers. Teach the same question two answers, and it picks one each time. If an answer is wrong, say “that’s wrong” straight away, and give it the right one.

#### How it works

A learned answer is normally tried last, just before “I don’t understand”. So it fills the gaps and leaves other skills alone. Say “always” when you teach, and your answer goes first. It still can’t take over things like “stop”.

Say “let’s learn”, and Emkay asks you about questions nobody could answer. With My Emkay, your other devices learn the answers too. The unanswered questions stay on the device where you asked them.

**Good to know:** anybody in the room can teach it. A word filter stops swearing and slurs, but only if the good manners plugin is installed. Languages other than English and Danish are machine translated and only loosely read through.

#### Under the hood

`ovos-skill-fallback-learn` is a fallback at priority 95. With “always”, the question becomes the skill’s own intent. Data lives in `learned.json` and `unanswered.json` in the skill’s data folder. With My Emkay, each answer syncs on its own with `ovos.sync.set`, and the newest change wins. Bus messages sit under `ovos.fallback_learn.`, such as `teach`, `edit` and `forget`. It starts no threads and never waits for the bus, so it works in a browser.

[ovos-skill-fallback-learn](https://github.com/emkay-voice/ovos-skill-fallback-learn)

## From OpenVoiceOS, and into Emkay

### “Is it cloudy?” gets a yes or a no

The weather skill now answers yes-or-no questions about the sky from the forecast, in every language it speaks. It also learned Norwegian Bokmål, by machine translation. [See the change](https://github.com/OpenVoiceOS/ovos-skill-weather/commit/65a4d96)

### Weather for the city you name

Ask about another city and you now get that city's forecast. In the `units` setting, `fahrenheit` now works, and it also changes wind and rain units. With `time_format` set to `full`, you hear 24-hour times. The daily high and low now name the day. [See the change](https://github.com/OpenVoiceOS/ovos-skill-weather/commit/c21c656)

### Stop now clears waiting speech too

When `ovos-audio` gets a stop, it now drops speech and sounds that were still waiting to play. When you stop one skill, `ovos-core` sends the audio stop first. This way, you still hear the skill's spoken reply. [See the change](https://github.com/OpenVoiceOS/ovos-audio/commit/eb17c6a)

## From you

> A visual warning before an audible one is a nice touch too!
>
> – [ayzonsmoke, in Discussions](https://github.com/emkay-voice/emkay/discussions/432#discussioncomment-20666425)

## Fixed

- Saying “start karaoke” could end up with the media player instead of karaoke. Now the media player steps aside when another skill knows that sentence. [See the fix](https://github.com/emkay-voice/emkay/commit/e1de932)
- A newly installed skill had no settings page until Emkay was started again. Now its page is there as soon as you install it. [See the fix](https://github.com/emkay-voice/emkay/commit/06f49e3)
- The first question after a start was not always understood. That is fixed: Emkay now counts itself ready when it understands common questions. [See the fix](https://github.com/emkay-voice/emkay-home/commit/ad015d7)
- What skills remember, such as the children’s progress, could get lost in an update. Now it stays. [See the fix](https://github.com/emkay-voice/emkay-home/commit/9f3ab47)
