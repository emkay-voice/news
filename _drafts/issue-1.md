---
stories:
- '33'
- '30'
- '31'
- '29'
- '34'
- '35'
- '18'
date: 2027-01-01
number: Issue 1
month: January 2027
news_from: 2026-12-01
news_until: 2026-12-29
hello: Hi, I’m Emkay! This month I learned to teach, and to tell you what’s on tonight.
photo: phone.jpg
shelf:
- skill: ovos-skill-chess
  name: Chess
  say: play chess
- skill: ovos-skill-pixman
  name: Pixman
  say: play Pixman
- skill: ovos-skill-dance-teacher
  name: Dance Teacher
  say: teach me to dance
- skill: ovos-skill-code-breaker
  name: Code Breaker
  say: play Code Breaker
- skill: ovos-skill-star-patrol
  name: Star Patrol
  say: play Star Patrol
- skill: ovos-skill-tooth-teacher
  name: Tooth Teacher
  say: let’s brush our teeth
- skill: ovos-skill-ai-teacher
  name: AI Teacher
  say: teach me about artificial intelligence
article: '36'
---

## News from the egg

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
