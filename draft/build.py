"""The approved draft of the front page, as one script: python build.py writes index.html.

It shows the look and the texts. The real paper is to be built from Markdown, with the Nugget's engine.
faces.json is Emkay's expressions, taken out of emkay-voice/design's faces/emkay-expressions.svg.
"""
import json
import markdown
from pathlib import Path

HERE = Path(__file__).parent
F=json.load(open(HERE / 'faces.json'))
def face(n,c=''): return f'<svg class="face {c}" viewBox="0 0 200 200" aria-hidden="true">{F[n]}</svg>'
G='https://github.com/emkay-voice/'
def link(u,t): return f'<a href="{u}">{t}</a>'
def say(s,mood='speaking'): return f'<p class="say">{face(mood)}<span>“{s}”</span></p>'
def deep(how,hood): return (f'<details class="how"><summary>How it works</summary><div>{how}</div></details>'
                            f'<details class="hood"><summary>Under the hood</summary><div>{hood}</div></details>')
def story(cls,pic,tag,head,text,s,how,hood,foot='',mood='speaking'):
    return f'<article class="{cls}"><div class="pic">{pic}</div><div class="txt"><p class="tag">{tag}</p><h3>{head}</h3><p>{text}</p>{say(s,mood) if s else ""}{deep(how,hood)}{foot}</div></article>'
icon=lambda n,alt='': f'<img class="ic" src="img/{n}.png" alt="{alt}" width="192" height="192" loading="lazy">'
stories=[
story('wide teach','<img src="img/column.svg" alt="Column addition on Emkay’s board: 361 plus 55, with the tens marked and the words Write 1 and carry 1" width="960" height="600">','Learning · alpha','A teacher, not just an answer',
 'Ask most voice assistants what something means, and you get a line from an encyclopedia. Emkay’s teachers explain it, show it on the board, do one together with you and let you try. When you get it wrong, they tell you what went wrong.',
 'Teach me column addition',
 '<p>There are seventeen of them, from maths, reading and languages to space, cooking and dance. Ask for a lesson, bring your homework, or just ask what a denominator is. The right teacher answers, and offers to show you how. If the teacher isn’t there yet, Emkay offers to fetch it.</p><p>A topic comes back a few days later, so it sticks.</p><p><strong>Good to know:</strong> none of the teachers has been read through by a professional yet, and most languages are machine translated. They can be wrong, so children should use them with a grown-up.</p>',
 f'<p>All of them build on {link(G+"ovos-teacher-core","ovos-teacher-core")}: problem engines, levels, learner profiles and the shared safety layer. A teacher pipeline knows every teacher from a catalogue and gets a question before Wikipedia and the calculator do. {link("https://emkay.ai/teachers/","Meet them all")}.</p>','','happy'),
story('wide house','<img src="img/home.png" alt="Emkay beside the home’s buttons: who is home, the car’s charge, a ceiling light that has been on for four hours, and an open front door" width="1260" height="896">','Smart home · alpha','Your house, one tap away',
 'The lights, blinds and heat of the room you’re in, right on the screen. Swipe on to what is worth a look right now: who is home, a door left open, or a lamp that has been on for hours.',
 'Show the buttons in the kitchen',
 '<p>For this one you need Emkay Home, the part of the family that looks after the house. Emkay asks it for the rooms and what is in them.</p><p>It learns what you usually press at a certain time by counting, on the device, and you can make it forget with one button.</p>',
 f'<p>{link(G+"ovos-skill-home-panel","ovos-skill-home-panel")} 0.1.0a7, drawn by ovos-gui-web. The home itself is behind one bus contract, {link(G+"ovos-PHAL-plugin-home","ovos-PHAL-plugin-home")}, with a plugin for each brand. No model decides what is shown, only rules you can read.</p>','','wink'),
story('voice',icon('ovos-skill-inside-voice'),'Home and school','How loud are we, really?',
 'Ask, and Emkay tells you, with something to compare it to. Or let it keep an eye on the noise: first it makes a face, then a soft “shh”, and only then does it say something. It always says <em>we</em>, because it can’t tell who is shouting.',
 'How loud are we?',
 '<p>Emkay turns the sound in the room into one number, on the device, and drops the sound. Nothing is recorded or sent. A slammed door doesn’t count, and neither does its own voice.</p><p>There are three limits for a class: inside voices, group work and silent work. At home you can say “use inside voices after 8”, and then it only makes a face.</p><p><strong>Good to know:</strong> the decibels are a guess until you calibrate them against a real meter. Don’t use them to judge whether a noise is harmful.</p>',
 f'<p>The listening is an audio transformer, {link(G+"ovos-audio-transformer-plugin-noise-level","noise-level")}, and the talking is {link(G+"ovos-skill-inside-voice","ovos-skill-inside-voice")} 0.1.1. Default limits are 62, 70 and 48 dB, with steps after 3, 8 and 18 seconds. Both work on any OpenVoiceOS, but there you name the plugin in <code>mycroft.conf</code> yourself.</p>','','surprised'),
story('amber',icon('ovos-skill-bricks'),'Play · alpha','The brick you’re missing',
 'Describe a LEGO® brick, and Emkay shows it with its picture, its colour and the number to look for in Pick a Brick. Put it on your brick list, and print the list when you’re ready to order.',
 'I need a red two by four brick',
 '<p>Tell it which sets you have, and it looks for other sets you can build, or almost build, with the same bricks.</p><p>The first versions are out, and we haven’t tried it on every kind of Emkay yet. You get it from the store.</p>',
 f'<p>{link(G+"ovos-skill-bricks","ovos-skill-bricks")} 0.1.0a5. The catalogue is Rebrickable’s free download, cut into small files every week by {link(G+"bricks-data","bricks-data")}, so the device only fetches the part or set you ask about.</p>','','happy'),
story('green',icon('ovos-media-provider-my-radio'),'Music','Just “play the radio”',
 'You no longer have to name the station. Emkay plays the one you heard last, or the one you’ve chosen as yours.',
 'Play the radio',
 '<p>Name a station once, and that is the one you get next time. Prefer the same one always? Choose it in the settings under Music.</p>',
 f'<p>{link(G+"ovos-media-provider-my-radio","ovos-media-provider-my-radio")} 0.1.1 answers only when the search is “the radio”, or a radio search with no name, and then ranks above every catalogue. Station names are looked up at radio-browser.info.</p>','','singing'),
story('wide brick','<img src="img/brick.jpg" alt="A drawing of an Emkay built from LEGO bricks: a black face on a white base" width="620" height="821" loading="lazy">','Make it yourself','An Emkay made of bricks',
 'We drew a home for Emkay that you can build yourself, with a screen and a Raspberry Pi inside, or your old phone. There are building steps and a list of every brick.',
 '',
 '<p>It comes in two sizes: one for a 5-inch screen with a Raspberry Pi 5, and one that holds a phone.</p><p>It is a drawing so far. If you build it, we would love to see a photo.</p>',
 f'<p>The LDraw model, the part numbers and the instructions are in {link(G+"emkay-brick","emkay-brick")}. LEGO® is a trademark of the LEGO Group, which has nothing to do with this.</p>'),
]
shelf=[('chess','Chess','play chess'),('pixman','Pixman','play Pixman'),('dance-teacher','Dance Teacher','teach me to dance'),('code-breaker','Code Breaker','play Code Breaker'),('star-patrol','Star Patrol','play Star Patrol'),('tooth-teacher','Tooth Teacher','let’s brush our teeth'),('ai-teacher','AI Teacher','teach me about artificial intelligence')]
O='https://github.com/OpenVoiceOS/'
M=open(HERE.parent / 'articles/the-door-is-a-web-page.md').read().split('\n',4)
essay=markdown.markdown(M[4],extensions=['smarty'])
first,_,rest=essay.partition('<h2>')
page=f'''<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><title>Emkay Out Loud</title>
<meta name="claude:search" content="Draft front page of Emkay Out Loud, a monthly magazine about the Emkay voice assistant. Emkay hosts it, and every story opens in three depths: try it, how it works, under the hood. Black, white and blue with colourful skill icons.">
<meta name="viewport" content="width=device-width,initial-scale=1">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Lexend:wght@400;600;700&family=Figtree:wght@400;600&display=swap">
<style>
:root{{color-scheme:light dark;--bg:light-dark(#fff,#05070a);--ink:light-dark(#0c1016,#f3f6fa);--soft:light-dark(#4a5563,#b4c0ce);--line:light-dark(#d9dfe6,#263140);--panel:light-dark(#eef3f7,#111821);--blue:#22a7f0;--link:light-dark(#0b69a8,#5cc0f7)}}
:root[data-theme=light]{{color-scheme:light}}:root[data-theme=dark]{{color-scheme:dark}}
*{{box-sizing:border-box;min-width:0}}html{{scroll-padding-top:72px}}
body{{margin:0;background:var(--bg);color:var(--ink);font:17px/1.55 Figtree,system-ui,sans-serif;overflow-x:clip}}
h1,h2,h3,.name,summary,.btn,.tag{{font-family:Lexend,system-ui,sans-serif}}h1,h2,h3{{line-height:1.1;margin:0;text-wrap:balance}}h2{{font-size:clamp(28px,4vw,40px)}}h3{{font-size:25px}}
p{{margin:0 0 .8em}}a{{color:var(--link)}}img{{max-width:100%;display:block;height:auto}}code{{overflow-wrap:anywhere;font-size:.9em}}
.band{{padding:clamp(36px,5vw,68px) max(5vw,18px)}}.in{{max-width:1180px;margin:auto}}
.face{{width:52px;height:52px;border-radius:26%;background:#000;flex:none}}
.btn{{display:inline-flex;align-items:center;min-height:48px;padding:0 24px;border-radius:30px;background:var(--blue);color:#04121c;font-weight:600;text-decoration:none}}
.say{{display:flex;align-items:center;gap:12px;margin:18px 0}}.say span{{font:600 19px/1.3 Lexend,sans-serif;background:var(--blue);color:#04121c;padding:12px 18px;border-radius:22px 22px 22px 5px}}
details{{border-top:1px solid var(--line)}}summary{{cursor:pointer;padding:13px 0;font-weight:600;font-size:15px;list-style:none;display:flex;justify-content:space-between;gap:12px}}summary::-webkit-details-marker{{display:none}}summary::after{{content:"+";font-size:20px;line-height:1}}details[open]>summary::after{{content:"–"}}details>div{{font-size:16px;color:var(--soft);padding-bottom:8px}}
:focus-visible{{outline:3px solid var(--blue);outline-offset:3px}}
@media (prefers-reduced-motion:reduce){{*,*::before,*::after{{animation:none!important;transition:none!important}}}}
</style></head><body>
<style>
.draft{{background:#ffcf4a;color:#1a1400;text-align:center;padding:8px 16px;font-size:14px}}
.top{{background:#05070a;color:#f3f6fa;display:grid;grid-template-columns:minmax(0,1.15fr) minmax(0,.85fr)}}
.words{{padding:clamp(24px,3.4vw,48px) clamp(20px,4vw,56px) clamp(28px,4vw,56px) max(5vw,18px);display:flex;flex-direction:column}}
.name{{display:flex;align-items:center;gap:14px;font-weight:700;font-size:clamp(24px,3vw,34px);line-height:1.05}}.name small{{display:block;font:400 14px/1.4 Figtree,sans-serif;color:#b4c0ce;margin-top:4px}}
.name .face{{width:64px;height:64px;box-shadow:0 0 0 2px #2b3644}}
.lead{{margin:auto 0;padding-top:clamp(28px,5vw,64px)}}h1{{font-size:clamp(34px,4.6vw,56px);font-weight:700}}.lead p{{font-size:19px;color:#d3dbe5;max-width:34em;margin:20px 0 26px}}
.top .btn+a{{color:#8fd4fa;margin-left:18px;display:inline-block;padding:12px 0}}
.photo{{position:relative;min-height:100%;background:url(img/phone.jpg) 50% 62%/cover}}
.hello{{position:absolute;left:clamp(14px,3vw,34px);right:clamp(14px,3vw,34px);top:clamp(16px,3vw,34px);background:#fff;color:#0c1016;border-radius:24px 24px 24px 24px;padding:16px 20px;font:600 clamp(16px,1.5vw,19px)/1.4 Lexend,sans-serif;margin:0}}
.hello::after{{content:"";position:absolute;left:36%;bottom:-22px;border:12px solid transparent;border-top-color:#fff;border-left-color:#fff}}
@media(max-width:680px){{.top{{grid-template-columns:minmax(0,1fr)}}.photo{{min-height:470px;background-position:50% 100%}}}}
</style>
<p class="draft" style="margin:0">Draft for issue 1, planned for 8 January 2027. The facts are from 23 December and will be checked again.</p>
<header class="top"><div class="words">
<div class="name">{face('happy','live')}<div>Emkay Out Loud<small>Issue 1 · January 2027 · What your voice assistant learned this month</small></div></div>
<div class="lead"><h1>Got a new phone for Christmas? Give the old one a new life.</h1>
<p>It has a screen, a microphone and a speaker, and it is lying in a drawer. That is all a voice assistant needs. Open a web page on it, and it wakes up as an Emkay.</p>
<a class="btn" href="https://app.emkay.ai/">Open Emkay</a><a href="#old-phone">Read how</a></div></div>
<div class="photo" role="img" aria-label="A phone on a wooden stand by a lamp, with Emkay's face on the screen"><p class="hello">Hi, I’m Emkay! This month I learned to teach, and to show you which lamp you forgot to turn off.</p></div></header>

<style>
.depth{{position:sticky;top:0;z-index:5;background:var(--bg);border-bottom:1px solid var(--line);padding:10px max(5vw,18px)}}.depth .in{{display:flex;align-items:center;gap:8px 16px;flex-wrap:wrap}}.depth span{{font-size:15px;color:var(--soft)}}
.seg{{display:flex;background:var(--panel);border-radius:26px;padding:4px}}.seg button{{border:0;background:none;color:inherit;font:600 14px Lexend,sans-serif;min-height:44px;padding:0 16px;border-radius:22px;cursor:pointer}}.seg button[aria-pressed=true]{{background:var(--ink);color:var(--bg)}}
@media(max-width:520px){{.depth span{{display:none}}.seg{{width:100%}}.seg button{{flex:1;padding:0 6px;font-size:13px}}}}
.old{{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:clamp(24px,5vw,72px)}}ol{{list-style:none;padding:0;margin:26px 0;counter-reset:s}}ol li{{counter-increment:s;display:grid;grid-template-columns:44px 1fr;gap:14px;padding:12px 0}}ol li::before{{content:counter(s);font:700 20px/44px Lexend,sans-serif;text-align:center;background:var(--blue);color:#04121c;border-radius:50%;height:44px}}ol li p{{margin:0;padding-top:8px}}
.old details>div{{font-size:17px}}@media(max-width:760px){{.old{{grid-template-columns:minmax(0,1fr)}}}}
</style>
<nav class="depth" aria-label="How deep"><div class="in"><span id="d">How deep do you want to go?</span><div class="seg" role="group" aria-labelledby="d"><button type="button" id="d1" aria-pressed="true">Try it</button><button type="button" id="d2" aria-pressed="false">How it works</button><button type="button" id="d3" aria-pressed="false">Under the hood</button></div></div></nav>
<section class="band" id="old-phone"><div class="in old"><div><h2>From drawer to kitchen shelf</h2>
<ol><li><p>Open <a href="https://app.emkay.ai/">app.emkay.ai</a> in the browser on the old phone or tablet. There is nothing to install and no account.</p></li>
<li><p>Tap the screen when it says so. Browsers only allow sound and the microphone after a tap.</p></li>
<li><p>Wait a little. The first time, it has to fetch everything, and on a phone that takes some minutes.</p></li>
<li><p>Put it where you need it, and say hello.</p></li></ol>
{say('Hey Emkay, who are you?','happy')}</div>
<div><p>An old tablet is fine, but it thinks more slowly than a new one. Emkay chooses a lighter way of listening on small devices by itself.</p>
<p><strong>Before you leave it on the charger:</strong> look at the back. If the battery has begun to swell, the phone has done its duty. Take it to recycling.</p>
<details class="how"><summary>How it works</summary><div><p>The whole assistant lives in one browser tab. It hears its name, understands what you say and talks back on the phone itself, so nothing you say leaves it unless you choose something else.</p><p>You can check that. Tap the listening icon and choose “What was sent out?”, and you see every site Emkay has been in touch with, and who asked for it. Or say “go offline”, and it closes the door.</p><p>Emkay is still early alpha. It will get things wrong now and then.</p></div></details>
<details class="hood"><summary>Under the hood</summary><div><p>It is a stock OpenVoiceOS on the alpha channel, running on Pyodide in a Web Worker: ovos-core with its pipeline, ovos-gui and the PHAL plugins on an in-process bus. The page draws the face with {link(G+'ovos-gui-web','ovos-gui-web')}.</p><p>Wake word by openWakeWord, speech by Whisper, voice by Piper, all on the device. Settings and skills live in IndexedDB. Browsers have no threads here, and native packages get small Python stand-ins.</p><p>{link(G+'emkay','The code')} · {link('https://emkay.ai/technical-manual/','Technical manual')} · {link('https://emkay.ai/atlas/','OVOS Atlas')}</p></div></details></div></div></section>

<style>
.grid{{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:22px;margin-top:28px}}article{{border-radius:26px;border:1px solid var(--line);overflow:hidden;background:var(--panel);display:flex;flex-direction:column}}.txt{{padding:24px 24px 14px}}.tag{{font-size:14px;color:var(--soft);margin-bottom:8px}}h3{{margin-bottom:12px}}
.pic{{display:grid;place-items:center;min-height:210px}}.ic{{width:150px}}.amber .pic{{background:#ffb300}}.green .pic{{background:#5d8233}}.house .pic{{background:#000}}
.wide{{grid-column:1/-1;display:grid;grid-template-columns:minmax(0,1.1fr) minmax(0,1fr)}}.voice .pic{{background:#3949ab}}.house img{{width:100%}}.teach .pic{{background:#05070a}}.teach img{{width:100%}}.brick .pic{{background:#fff;padding:20px}}.brick img{{max-height:430px;width:auto}}.wide .txt{{padding:34px 34px 20px;align-self:center}}.wide h3{{font-size:32px}}
@media(max-width:960px){{.grid{{grid-template-columns:minmax(0,1fr) minmax(0,1fr)}}.voice{{grid-column:1/-1}}}}
@media(max-width:680px){{.grid,.wide{{grid-template-columns:minmax(0,1fr)}}.wide .txt{{padding:24px 24px 14px}}.wide h3{{font-size:27px}}.pic{{min-height:150px}}.ic{{width:112px}}}}
</style>
<section class="band" id="new" style="padding-top:0"><div class="in"><h2>New this month</h2><div class="grid">{''.join(stories)}</div></div></section>

<style>
.think{{background:#f4efe8;color:#17130f}}.think .in{{display:grid;grid-template-columns:minmax(0,.8fr) minmax(0,1.5fr);gap:clamp(24px,5vw,80px);align-items:start}}.think h2{{font-size:clamp(32px,4.4vw,50px)}}.think .side p{{font-size:19px;margin-top:16px;color:#574c40}}.think .side .kind{{font:600 16px Lexend,sans-serif;color:#0b69a8;margin:0 0 14px}}
.essay{{font-size:19px;line-height:1.62;max-width:36em}}.essay h2{{font-size:27px;margin:40px 0 12px}}.essay a{{color:#0b5a91}}.essay ol{{margin:18px 0}}.essay ol li{{display:list-item;padding:5px 0}}.essay ol{{list-style:decimal;padding-left:1.4em}}.essay ol li::before{{content:none}}
.think details{{border:0}}.think summary{{display:inline-flex;background:#17130f;color:#fff;border-radius:30px;padding:0 24px;min-height:48px;align-items:center;font-size:16px;margin-top:10px}}.think summary::after{{content:none}}.think details[open] summary{{display:none}}.think details>div{{font-size:19px;color:inherit}}
@media(max-width:760px){{.think .in{{grid-template-columns:minmax(0,1fr)}}.essay,.think details>div{{font-size:18px}}}}
</style>
<section class="band think" id="think"><div class="in"><div class="side"><p class="kind">Thinking out loud</p><h2>The door is a web page</h2><p>Why Emkay starts in a browser, and why it doesn’t end there.</p></div><div class="essay">{first}<details><summary>Read it all, 4 minutes</summary><div><h2>{rest}</div></details></div></div></section>
<style>
.ovos{{background:#22a7f0;color:#04121c}}.ovos .in{{display:grid;grid-template-columns:minmax(0,.8fr) minmax(0,1.6fr);gap:clamp(24px,5vw,72px)}}.ovos a{{color:#04121c}}.ovos li{{padding:16px 0;border-top:2px solid #04121c33}}.ovos ul{{list-style:none;margin:0;padding:0}}.ovos h3{{font-size:21px;margin-bottom:6px}}.ovos li p{{margin:0}}
@media(max-width:760px){{.ovos .in{{grid-template-columns:minmax(0,1fr)}}}}
</style>
<section class="band ovos" id="ovos"><div class="in"><div><h2>From OpenVoiceOS, and into Emkay</h2><p style="margin-top:16px">Emkay is built on OpenVoiceOS. When something gets better there, it gets better here too. These are on their way into Emkay.</p><p>For the full story, read our sister paper, {link('https://emkay.ai/nugget/','OVOS Klondike Nugget')}.</p></div>
<ul><li><h3>The weather in the city you asked about</h3><p>Ask about another city, and you now get that city’s forecast. {link(O+'ovos-skill-weather/commit/c21c656','See the change')}</p></li>
<li><h3>Stop means stop</h3><p>Say stop, and what was still waiting to be said is dropped as well. {link(O+'ovos-audio/commit/eb17c6a','See the change')}</p></li>
<li><h3>Better Norwegian</h3><p>Alarms, date and time, volume, Wikipedia and more now speak Norwegian Bokmål. The texts are machine translated, so corrections are welcome. {link(O+'ovos-skill-alerts/commit/df514bc','See one of them')}</p></li></ul></div></section>

<style>
.shelf{{display:flex;gap:18px;overflow-x:auto;scroll-snap-type:x mandatory;padding:6px 2px 18px;margin-top:26px;list-style:none;padding-left:0}}.shelf li{{flex:0 0 156px;scroll-snap-align:start}}.shelf img{{width:156px;border-radius:24%}}.shelf b{{font:600 17px Lexend,sans-serif;display:block;margin-top:12px}}.shelf span{{color:var(--soft);font-size:15px}}
.two{{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:clamp(28px,5vw,72px)}}.two ul{{padding-left:20px;margin:18px 0 0}}.two li{{margin-bottom:12px}}.quiet{{background:var(--panel)}}
footer{{background:#05070a;color:#d3dbe5}}footer .in{{display:grid;grid-template-columns:auto minmax(0,1fr);gap:24px;align-items:start}}footer a{{color:#8fd4fa}}footer .face{{width:88px;height:88px;box-shadow:0 0 0 2px #2b3644}}footer h2{{color:#fff;font-size:26px;margin-bottom:12px}}
@media(max-width:680px){{.two,footer .in{{grid-template-columns:minmax(0,1fr)}}}}
</style>
<section class="band" id="store"><div class="in"><h2>Fresh in the store</h2><p style="margin-top:14px;max-width:40em">All of these came out in December and work on Emkay. Say what is under the icon once you have them, or go and look in the {link('https://store.emkay.ai/','Emkay Store')}.</p>
<ul class="shelf scroll" tabindex="0" aria-label="New skills">{''.join(f'<li><img src="img/ovos-skill-{a}.png" alt="" width="192" height="192" loading="lazy"><b>{b}</b><span>“{c}”</span></li>' for a,b,c in shelf)}</ul></div></section>
<style>
.you .in{{display:grid;grid-template-columns:minmax(0,1.25fr) minmax(0,1fr);gap:clamp(28px,5vw,72px);align-items:center}}blockquote{{margin:20px 0 0;font:600 clamp(26px,3.4vw,38px)/1.2 Lexend,sans-serif;text-wrap:balance}}.you cite{{display:block;font:400 16px/1.5 Figtree,sans-serif;margin-top:14px;color:var(--soft)}}@media(max-width:760px){{.you .in{{grid-template-columns:minmax(0,1fr)}}}}
</style>
<section class="band you" id="you"><div class="in"><div><h2>From you</h2><blockquote>“Wow it works! I built my first Emkay skill!”<cite>JoergZ2, in {link('https://github.com/orgs/emkay-voice/discussions/130','Discussions')}, November 2026</cite></blockquote></div>
<div><p>Thank you to goldyfruit and mikejgray, who took the time to tell us exactly what went wrong when Emkay works together with a hub. All four things they found were fixed within three days: {link(G+'emkay/issues/123','one')}, {link(G+'emkay/issues/124','two')}, {link(G+'emkay/issues/129','three')} and {link(G+'emkay/issues/131','four')}.</p><p>Where does your Emkay live? {link('https://github.com/orgs/emkay-voice/discussions/68','Show us')}, and it may end up here.</p></div></div></section>
<section class="band quiet"><div class="in two"><div><h2>Fixed</h2><ul>
<li>“Put on some music” set an alarm. Now it plays music. {link(G+'emkay/pull/445','See the fix')}</li>
<li>“New version” could show up again and again on a busy day. Now it waits until the new one is really there. {link(G+'emkay/pull/392','See the fix')}</li>
<li>What you ask in Home Assistant’s Assist is answered there, and no longer said out loud by Emkay as well. {link(G+'emkay/pull/429','See the fix')}</li></ul></div>
<div><h2>Coming up</h2><ul><li><strong>“Play some music”</strong> that plays music <em>you</em> like: your styles, your artists, and else more of what you heard last. It is being tried out now. {link(G+'ovos-skill-my-music','Follow it')}</li>
<li><strong>Teachers checked by teachers.</strong> We are looking for people who know their subject to read what Emkay’s teachers say. {link('https://github.com/orgs/emkay-voice/discussions/353','Could it be you?')}</li></ul></div></div></section>
<footer class="band"><div class="in">{face('wink')}<div><h2>That’s it from me!</h2><p>Emkay Out Loud is written by AI from code and data, and read by a human before it comes out. Did we get something wrong, or do you have an idea? {link('https://github.com/orgs/emkay-voice/discussions','Tell us')}.</p><p>{link('https://emkay.ai/','emkay.ai')} · {link('https://store.emkay.ai/','Store')} · {link('https://emkay.ai/manual/','Manual')} · {link('https://emkay.ai/nugget/','OVOS Klondike Nugget')}</p></div></div></footer>
<script>{{
const b=[1,2,3].map(i=>document.getElementById('d'+i)),K='loud-depth';
const set=(n,save)=>{{b.forEach((e,i)=>e.setAttribute('aria-pressed',i+1===n));document.querySelectorAll('.how').forEach(d=>d.open=n>1);document.querySelectorAll('.hood').forEach(d=>d.open=n>2);if(save)try{{localStorage.setItem(K,n)}}catch{{}}}};
b.forEach((e,i)=>e.addEventListener('click',()=>set(i+1,true)));
let n=1;try{{n=+localStorage.getItem(K)||1}}catch{{}}if(n>1)set(n);
const live=document.querySelector('.live'),rest=live.innerHTML,blink={json.dumps(F['blink'])};
if(!matchMedia('(prefers-reduced-motion:reduce)').matches)setInterval(()=>{{live.innerHTML=blink;setTimeout(()=>live.innerHTML=rest,140)}},4200);
}}</script></body></html>'''
open(HERE / 'index.html','w').write(page)
