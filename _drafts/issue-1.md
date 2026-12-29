---
title: Got a new phone for Christmas? Give the old one a new life.
excerpt: An old phone has a screen, a microphone and a speaker. That is all a voice assistant needs.
date: 2027-01-08
number: Issue 1
month: January 2027
news_from: 2026-12-01
news_until: 2026-12-29
hello: Hi, I’m Emkay! This month I learned to teach, and to tell you what’s on tonight.
photo: phone.jpg
article: the-door-is-a-web-page
shelf:
  - {skill: ovos-skill-chess, name: Chess, say: play chess}
  - {skill: ovos-skill-pixman, name: Pixman, say: play Pixman}
  - {skill: ovos-skill-dance-teacher, name: Dance Teacher, say: teach me to dance}
  - {skill: ovos-skill-code-breaker, name: Code Breaker, say: play Code Breaker}
  - {skill: ovos-skill-star-patrol, name: Star Patrol, say: play Star Patrol}
  - {skill: ovos-skill-tooth-teacher, name: Tooth Teacher, say: let’s brush our teeth}
  - {skill: ovos-skill-ai-teacher, name: AI Teacher, say: teach me about artificial intelligence}
---

It has a screen, a microphone and a speaker, and it is lying in a drawer. That is all a voice assistant needs. Open a web page on it, and it wakes up as an Emkay.

## From drawer to kitchen shelf
say: Hey Emkay, who are you?
face: happy

1. Open [app.emkay.ai](https://app.emkay.ai/) in the browser on the old phone or tablet. There is nothing to install and no account.
2. Tap the screen when it says so. Browsers only allow sound and the microphone after a tap.
3. Wait a little. The first time, it has to fetch everything, and on a phone that takes some minutes.
4. Put it where you need it, and say hello.

***

An old tablet is fine, but it thinks more slowly than a new one. Emkay chooses a lighter way of listening on small devices by itself.

**Before you leave it on the charger:** look at the back. If the battery has begun to swell, the phone has done its duty. Take it to recycling.

#### How it works

The whole assistant lives in one browser tab. It hears its name, understands what you say and talks back on the phone itself, so nothing you say leaves it unless you choose something else.

You can check that. Tap the listening icon and choose “What was sent out?”, and you see every site Emkay has been in touch with, and who asked for it. Or say “go offline”, and it closes the door.

Emkay is still early alpha. It will get things wrong now and then.

#### Under the hood

It is a stock OpenVoiceOS on the alpha channel, running on Pyodide in a Web Worker: ovos-core with its pipeline, ovos-gui and the PHAL plugins on an in-process bus. The page draws the face with [ovos-gui-web](https://github.com/emkay-voice/ovos-gui-web).

Wake word by openWakeWord, speech by Whisper, voice by Piper, all on the device. Settings and skills live in IndexedDB. Browsers have no threads here, and native packages get small Python stand-ins.

[The code](https://github.com/emkay-voice/emkay) · [Technical manual](https://emkay.ai/technical-manual/) · [OVOS Atlas](https://emkay.ai/atlas/)

## New this month

### A teacher, not just an answer
tag: Learning · alpha
picture: column.svg
alt: Column addition on Emkay’s board: 361 plus 55, with the tens marked and the words Write 1 and carry 1
wide: yes
say: Teach me column addition
face: happy

Ask most voice assistants what something means, and you get a line from an encyclopedia. Emkay’s teachers explain it, show it on the board, do one together with you and let you try. When you get it wrong, they tell you what went wrong.

#### How it works

There are seventeen of them, from maths, reading and languages to space, cooking and dance. Ask for a lesson, bring your homework, or just ask what a denominator is. The right teacher answers, and offers to show you how. If the teacher isn’t there yet, Emkay offers to fetch it.

A topic comes back a few days later, so it sticks.

**Good to know:** none of the teachers has been read through by a professional yet, and most languages are machine translated. They can be wrong, so children should use them with a grown-up.

#### Under the hood

All of them build on [ovos-teacher-core](https://github.com/emkay-voice/ovos-teacher-core): problem engines, levels, learner profiles and the shared safety layer. A teacher pipeline knows every teacher from a catalogue and gets a question before Wikipedia and the calculator do. [Meet them all](https://emkay.ai/teachers/).

### Your house, one tap away
tag: Smart home · alpha
picture: home.png
alt: Emkay beside the home’s buttons: who is home, the car’s charge, a ceiling light that has been on for four hours, and an open front door
color: #000000
wide: yes
say: Show the buttons in the kitchen
face: wink

The lights, blinds and heat of the room you’re in, right on the screen. Swipe on to what is worth a look right now: who is home, a door left open, or a lamp that has been on for hours.

#### How it works

For this one you need Emkay Home, the part of the family that looks after the house. Emkay asks it for the rooms and what is in them.

It learns what you usually press at a certain time by counting, on the device, and you can make it forget with one button.

#### Under the hood

[ovos-skill-home-panel](https://github.com/emkay-voice/ovos-skill-home-panel), drawn by ovos-gui-web. The home itself is behind one bus contract, [ovos-PHAL-plugin-home](https://github.com/emkay-voice/ovos-PHAL-plugin-home), with a plugin for each brand. No model decides what is shown, only rules you can read.

### What’s on tonight?
tag: TV and radio · alpha
icon: ovos-skill-tv
color: #1565C0
say: What is on TV tonight?
face: singing

Ask what is on, and Emkay tells you what is worth staying up for: the films, the match, the big show. Then ask it to put a channel on. It does the same for the radio, and it can tell you when your programme is on next.

#### How it works

Emkay could already play thousands of radio stations. It uses a big catalogue that knows a station’s name and address, and that is all you need to press play. What it can’t tell you is what the station is sending. The two new skills, Television and Radio, know the programmes: what is on now, what comes next, and when something is on. The catalogue is still there.

No channels come inside the skills. You add them in small packages, one for each source, such as old films from the Internet Archive, or KEXP in Seattle. Many broadcasters have terms of their own, so those packages are off until you have read the terms and said yes.

**Good to know:** both are early alphas. The TV guide can tell you about many channels that Emkay can’t show. In a browser, Emkay can only read some stations’ programmes by itself; for the rest it needs an Emkay Home. And if you only want some radio, say “play the radio”, and you get the station you heard last.

#### Under the hood

The catalogue is ovos-media-provider-pyradios, which looks stations up at radio-browser.info. [ovos-media-provider-radio](https://github.com/emkay-voice/ovos-media-provider-radio) and [ovos-media-provider-tv](https://github.com/emkay-voice/ovos-media-provider-tv) sit beside it as MediaProviders and get their stations from provider plugins. [ovos-skill-radio](https://github.com/emkay-voice/ovos-skill-radio) and [ovos-skill-tv](https://github.com/emkay-voice/ovos-skill-tv) are the guides on top. Everything plays through OCP, and a question like “when is Barnaby?” goes through common query.

### How loud are we, really?
tag: Home and school
icon: ovos-skill-inside-voice
color: #3949AB
say: How loud are we?
face: surprised

Ask, and Emkay tells you, with something to compare it to. Or let it keep an eye on the noise: first it makes a face, then a soft “shh”, and only then does it say something. It always says *we*, because it can’t tell who is shouting.

#### How it works

Emkay turns the sound in the room into one number, on the device, and drops the sound. Nothing is recorded or sent. A slammed door doesn’t count, and neither does its own voice.

There are three limits for a class: inside voices, group work and silent work. At home you can say “use inside voices after 8”, and then it only makes a face.

**Good to know:** the decibels are a guess until you calibrate them against a real meter. Don’t use them to judge whether a noise is harmful.

#### Under the hood

The listening is an audio transformer, [noise-level](https://github.com/emkay-voice/ovos-audio-transformer-plugin-noise-level), and the talking is [ovos-skill-inside-voice](https://github.com/emkay-voice/ovos-skill-inside-voice). Default limits are 62, 70 and 48 dB, with steps after 3, 8 and 18 seconds. Both work on any OpenVoiceOS, but there you name the plugin in `mycroft.conf` yourself.

### The brick you’re missing
tag: Play · alpha
icon: ovos-skill-bricks
color: #FFB300
say: I need a red two by four brick
face: happy

Describe a LEGO® brick, and Emkay shows it with its picture, its colour and the number to look for in Pick a Brick. Put it on your brick list, and print the list when you’re ready to order.

#### How it works

Tell it which sets you have, and it looks for other sets you can build, or almost build, with the same bricks.

The first versions are out, and we haven’t tried it on every kind of Emkay yet. You get it from the store.

#### Under the hood

[ovos-skill-bricks](https://github.com/emkay-voice/ovos-skill-bricks). The catalogue is Rebrickable’s free download, cut into small files every week by [bricks-data](https://github.com/emkay-voice/bricks-data), so the device only fetches the part or set you ask about.

### An Emkay made of bricks
tag: Make it yourself
picture: brick.jpg
alt: A drawing of an Emkay built from LEGO bricks: a black face on a white base
color: #ffffff
wide: yes

We drew a home for Emkay that you can build yourself, with a screen and a Raspberry Pi inside, or your old phone. There are building steps and a list of every brick.

#### How it works

It comes in two sizes: one for a 5-inch screen with a Raspberry Pi 5, and one that holds a phone.

It is a drawing so far. If you build it, we would love to see a photo.

#### Under the hood

The LDraw model, the part numbers and the instructions are in [emkay-brick](https://github.com/emkay-voice/emkay-brick). LEGO® is a trademark of the LEGO Group, which has nothing to do with this.

## From OpenVoiceOS, and into Emkay

### The weather in the city you asked about

Ask about another city, and you now get that city’s forecast. [See the change](https://github.com/OpenVoiceOS/ovos-skill-weather/commit/c21c656)

### Stop means stop

Say stop, and what was still waiting to be said is dropped as well. [See the change](https://github.com/OpenVoiceOS/ovos-audio/commit/eb17c6a)

### Better Norwegian

Alarms, date and time, volume, Wikipedia and more now speak Norwegian Bokmål. The texts are machine translated, so corrections are welcome. [See one of them](https://github.com/OpenVoiceOS/ovos-skill-alerts/commit/df514bc)

## From you

> Wow it works! I built my first Emkay skill!
>
> – [JoergZ2, in Discussions](https://github.com/orgs/emkay-voice/discussions/130)

Thank you to goldyfruit and mikejgray, who took the time to tell us exactly what went wrong when Emkay works together with a hub. All four things they found were fixed within three days: [one](https://github.com/emkay-voice/emkay/issues/123), [two](https://github.com/emkay-voice/emkay/issues/124), [three](https://github.com/emkay-voice/emkay/issues/129) and [four](https://github.com/emkay-voice/emkay/issues/131).

## Fixed

- “Put on some music” set an alarm. Now it plays music. [See the fix](https://github.com/emkay-voice/emkay/pull/445)
- “New version” could show up again and again on a busy day. Now it waits until the new one is really there. [See the fix](https://github.com/emkay-voice/emkay/pull/392)
- What you ask in Home Assistant’s Assist is answered there, and no longer said out loud by Emkay as well. [See the fix](https://github.com/emkay-voice/emkay/pull/429)

## Coming up

- **“Play some music”** that plays music *you* like: your styles, your artists, and else more of what you heard last. [Follow it](https://github.com/emkay-voice/ovos-skill-my-music)
- **Teachers checked by teachers.** We are looking for people who know their subject to read what Emkay’s teachers say. [Could it be you?](https://github.com/orgs/emkay-voice/discussions/353)
