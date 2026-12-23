# builds site/*.html. Run from the project folder: python3 site-src/build.py
import json,html,datetime
D=json.load(open('site-src/data.json',encoding='utf8'));e=html.escape
MAIL='qsmastershake@gmail.com';IOS='https://apps.apple.com/app/id6828295199'
PLAY=''   # when the game is live on Google Play: 'https://play.google.com/store/apps/details?id=com.mastershake.game'
UPD='December 23, 2026'
APPLE='<svg viewBox="0 0 24 24" width="30" height="30" fill="#fff" aria-hidden="true"><path d="M16.4 12.6c0-2.4 2-3.6 2.1-3.7-1.1-1.7-2.9-1.9-3.5-1.9-1.5-.2-2.9.9-3.7.9-.8 0-1.9-.9-3.2-.8-1.6 0-3.1 1-4 2.4-1.7 3-.4 7.4 1.2 9.8.8 1.2 1.8 2.5 3 2.4 1.2 0 1.7-.8 3.1-.8 1.5 0 1.9.8 3.2.8 1.3 0 2.1-1.2 2.9-2.4.9-1.4 1.3-2.7 1.3-2.8 0 0-2.4-1-2.4-3.9zM14 5.4c.7-.8 1.1-1.9 1-3-1 0-2.1.7-2.8 1.5-.6.7-1.2 1.8-1 2.9 1.1.1 2.1-.6 2.8-1.4z"/></svg>'
GP='<svg viewBox="0 0 24 24" width="28" height="28" aria-hidden="true"><path d="M4 2.5l10.5 9.5L4 21.5c-.4-.2-.6-.6-.6-1.1V3.6c0-.5.2-.9.6-1.1z" fill="#34a853"/><path d="M14.5 12l3.2 2.9-11.8 6.7c-.6.3-1.2.3-1.9-.1z" fill="#ea4335"/><path d="M14.5 12L4 2.5c.6-.4 1.3-.4 1.9-.1l11.8 6.7z" fill="#4285f4"/><path d="M17.7 9.1l3.3 1.9c.9.5.9 1.6 0 2.1l-3.3 1.8L14.5 12z" fill="#fbbc04"/></svg>'
def stores():
    g=(f'<a class="store" href="{PLAY}" target="_blank" rel="noopener" aria-label="Get it on Google Play">' if PLAY else '<span class="store off" role="img" aria-label="Google Play, coming soon">')+GP+'<span><small>GET IT ON</small><strong>Google Play</strong></span>'+('</a>' if PLAY else '<em>Coming soon</em></span>')
    return f'<div class="stores"><a class="store" href="{IOS}" target="_blank" rel="noopener" aria-label="Download on the App Store">{APPLE}<span><small>Download on the</small><strong>App Store</strong></span></a>{g}</div>'
CSS='''@font-face{font-family:Lilita;src:url(font_lilita.woff) format('woff');font-display:swap}
@font-face{font-family:Nunito;src:url(font_nunito700.woff) format('woff');font-weight:400 700;font-display:swap}
@font-face{font-family:Nunito;src:url(font_nunito900.woff) format('woff');font-weight:800 900;font-display:swap}
:root{color-scheme:light;--ink:#4a2a14;--cream:#fff6dc;--sun:#ffc62e;--leaf:#46b035;--coral:#ff6b3d;--sea:#12b5c4;--deep:#0b7f95}
*{box-sizing:border-box;min-width:0}html{scroll-behavior:smooth;-webkit-text-size-adjust:100%}
body{margin:0;background:var(--cream);color:var(--ink);font:700 17px/1.6 Nunito,system-ui,sans-serif;overflow-x:clip}
img{max-width:100%;height:auto;display:block}a{color:#0a6c80}h1,h2,h3{font-family:Lilita,Nunito,sans-serif;font-weight:400;line-height:1.08;margin:0;text-wrap:balance}
h2{font-size:clamp(32px,5vw,50px)}.in{max-width:1180px;margin:auto}.band{padding:clamp(44px,7vw,88px) max(5vw,18px)}
.lead{font-size:clamp(17px,2vw,20px);max-width:620px;margin:12px 0 0}
:focus-visible{outline:4px solid var(--coral);outline-offset:3px;border-radius:8px}
.stores{display:flex;gap:12px;flex-wrap:wrap;justify-content:center}
.store{position:relative;display:flex;align-items:center;gap:10px;min-width:176px;padding:10px 18px 10px 14px;border-radius:16px;background:#16100b;color:#fff;text-decoration:none;border:3px solid #fff;box-shadow:0 6px 0 rgba(74,42,20,.45);transition:transform .15s}
a.store:hover{transform:translateY(-3px)}.store span{display:flex;flex-direction:column;line-height:1.08;text-align:left;font-family:-apple-system,Helvetica,Arial,sans-serif;font-weight:400}
.store small{font-size:11px}.store strong{font-size:21px;font-weight:600}.store em{position:absolute;top:-19px;right:-10px;background:var(--sun);color:var(--ink);font:800 13px Nunito,sans-serif;padding:3px 10px;border-radius:99px;border:2.5px solid var(--ink)}
footer{background:#5b3417;color:#ffe9c4;padding:34px max(5vw,18px) calc(30px + env(safe-area-inset-bottom));text-align:center;border-top:12px solid #a8672e}
footer nav{display:flex;flex-wrap:wrap;justify-content:center;gap:4px 22px}footer a{color:#fff3da;display:inline-block;padding:8px 0}footer p{margin:14px 0 0;font-size:15px}
@media(max-width:420px){.stores{gap:9px}.store{min-width:0;padding:9px 11px;gap:7px}.store strong{font-size:17px}.store small{font-size:10px}}
@media(prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important;transition:none!important}html{scroll-behavior:auto}}
'''
DOC='''.doc{background:url(sky.webp) center/cover fixed #ffcf6a;padding:0 16px 48px}.aw{height:64px;margin:0 -16px;background:url(aw_main.webp) center top/auto 64px repeat-x}
.dt{max-width:800px;margin:18px auto 14px;display:flex;flex-wrap:wrap;gap:12px;align-items:center}.dt img{width:150px}.dt nav{display:flex;flex-wrap:wrap;gap:8px}
.dt nav a{background:var(--cream);border:3px solid var(--ink);border-radius:99px;padding:6px 15px;color:var(--ink);text-decoration:none;font-weight:800;font-size:15px}.dt nav a[aria-current]{background:var(--sun)}
.paper{max-width:800px;margin:auto;background:var(--cream);border:5px solid var(--ink);border-radius:28px;padding:clamp(22px,4vw,44px);box-shadow:0 10px 0 rgba(74,42,20,.35)}
.paper h1{font-size:clamp(34px,6vw,46px)}.paper h2{font-size:24px;margin:30px 0 6px;color:#b34a16}.paper p,.paper ul{margin:8px 0}.paper ul{padding-inline-start:22px}.upd{opacity:.8;font-size:15px}
.paper .box{background:#fff;border:3px solid #ecd6a8;border-radius:18px;padding:12px 20px;margin:16px 0}.paper details{background:#fff;border:3px solid #ecd6a8;border-radius:16px;padding:12px 18px;margin:10px 0}.paper summary{cursor:pointer;font-weight:800}
.wrap{overflow-x:auto}table{border-collapse:collapse;width:100%}td,th{border-bottom:2px solid #ecd6a8;padding:8px 10px 8px 0;text-align:left;vertical-align:top}td{overflow-wrap:anywhere}
.mail{display:inline-block;background:var(--leaf);color:#fff;border:4px solid var(--ink);border-radius:99px;padding:10px 22px;text-decoration:none;font-weight:900;overflow-wrap:anywhere}
'''
open('site/a/site.css','w').write(CSS);open('site/a/doc.css','w').write(DOC)
LEGAL=[('terms.html','Terms of use'),('privacy.html','Privacy policy'),('support.html','Support'),('support.html#delete','Delete my data'),('accessibility.html','Accessibility')]
FOOT='<footer><nav aria-label="Legal and support">'+''.join(f'<a href="{h}">{t}</a>' for h,t in LEGAL)+f'</nav><p>© 2026 QSMaster Shake.io · Manono &amp; Play · Sagi Oz Bitton<br><a href="mailto:{MAIL}">{MAIL}</a></p></footer>'
def head(t,d,css,search):return f'''<!doctype html>
<html lang="en"><head><meta charset="utf-8"><title>{t}</title>
<meta name="claude:search" content="{search}">
<meta name="viewport" content="width=device-width,initial-scale=1"><meta name="description" content="{d}">
<meta property="og:title" content="{t}"><meta property="og:description" content="{d}"><meta property="og:type" content="website"><meta property="og:image" content="a/share.jpg">
<meta name="theme-color" content="#ffb52e"><link rel="icon" href="a/icon.png"><link rel="apple-touch-icon" href="a/icon.png">
<link rel="stylesheet" href="a/site.css">{css}</head>'''
STEPS=[('p1','See the order','Every customer shows the fruits they want in a bubble.'),('p2','Tap the fruits','Pick the same fruits from the stand.'),('p3','Press BLEND','Watch the blender mix it all up.'),('p4','Serve the shake','Tap the customer. Be quick for a PERFECT!')]
CH=['bear','flamingo','otter','tiger','penguin'];CH2=['capybara','parrot','octopus','cat','monkey']
def chars(l):return ''.join(f'<button class="ch" aria-label="{n.capitalize()} customer: tap for a happy dance"><img src="a/{n}_0.webp" alt="" height="230"><img src="a/{n}_2.webp" alt="" height="230"></button>' for n in l)
index=head('QSMaster Shake.io','Blend fruit shakes for funny customers on 67 real beaches around the world. A free game for kids and families.','','Landing page of QSMaster Shake.io, a free smoothie-stand game for kids on iPhone, iPad and Android. Shows how to play, the beaches, the MEGA fruits, facts for parents and store links. Bright cartoon beach look. Also: juice bar game, shake master.')+f'''
<body>
<style>.hero{{position:relative;min-height:min(100svh,900px);display:flex;flex-direction:column;align-items:center;text-align:center;background:url(a/sky.webp) center 30%/cover #ffcf6a;overflow:hidden}}
.aw{{align-self:stretch;height:clamp(58px,8vw,96px);background:url(a/aw_main.webp) center top/auto 100% repeat-x;filter:drop-shadow(0 5px 0 rgba(74,42,20,.3))}}
.top{{position:absolute;z-index:3;top:14px;right:max(16px,3vw);display:flex;gap:8px}}.top a{{background:var(--cream);border:3px solid var(--ink);border-radius:99px;padding:7px 16px;color:var(--ink);text-decoration:none;font-weight:900;font-size:15px}}
@media(max-width:560px){{.top a.x{{display:none}}}}
.hero h1{{width:min(560px,80vw,56svh);margin:clamp(14px,3vh,34px) 0 0;animation:sway 5s ease-in-out infinite}}@keyframes sway{{50%{{transform:rotate(-1.5deg) translateY(-6px)}}}}
.hero p{{margin:12px 18px 18px;font:400 clamp(21px,3vw,30px)/1.2 Lilita,sans-serif;color:#fff;-webkit-text-stroke:7px var(--ink);paint-order:stroke fill}}
.line{{margin-top:auto;padding-top:26px;display:flex;justify-content:center;align-items:flex-end;gap:clamp(4px,3vw,44px);height:clamp(170px,27vw,270px);width:100%}}
.ch{{position:relative;border:0;background:none;padding:0;cursor:pointer;height:100%;flex:0 1 220px;display:flex;align-items:flex-end;justify-content:center}}.ch img{{max-height:100%;height:auto;width:auto;object-fit:contain;object-position:bottom}}
.ch img+img{{display:none}}.ch.joy img{{display:none}}.ch.joy img+img{{display:block;animation:hop .5s ease-out 2}}@keyframes hop{{40%{{transform:translateY(-22px)}}}}
.ch b{{position:absolute;z-index:2;top:0;left:50%;font:400 30px Lilita,sans-serif;color:var(--sun);-webkit-text-stroke:6px var(--ink);paint-order:stroke fill;animation:pay 1.1s forwards}}@keyframes pay{{from{{transform:translate(-50%,20px)}}to{{transform:translate(-50%,-46px);opacity:0}}}}
.bar{{align-self:stretch;background:#a8672e;border-top:7px solid #d08a45;box-shadow:inset 0 6px 0 #7b4519;padding:18px 10px;display:flex;justify-content:center;gap:clamp(6px,2.4vw,30px)}}.bar img{{width:clamp(36px,8vw,92px)}}
@media(max-width:560px){{.line .ch:nth-child(n+4){{display:none}}}}</style>
<header class="hero"><div class="aw"></div><nav class="top" aria-label="Page"><a class="x" href="#play">How to play</a><a class="x" href="#beaches">Beaches</a><a href="#parents">For parents</a></nav>
<h1><img src="a/logo.webp" alt="QSMaster Shake.io" width="820" height="366"></h1><p>Blend your way around the world’s beaches!</p>{stores()}
<div class="line">{chars(CH)}</div>
<div class="bar" aria-hidden="true">{''.join(f'<img src="a/i_{i}.webp" alt="">' for i in ['strawberry','mango','banana','kiwi','blueberry','orange','pineapple','watermelon'])}</div></header>
<style>.steps{{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,430px),1fr));gap:34px 30px;margin-top:34px;list-style:none;padding:0}}.steps img,.big img{{width:100%;border:7px solid #2b1a0e;border-radius:30px;box-shadow:0 9px 0 rgba(74,42,20,.25)}}.steps h3{{font-size:27px;margin:16px 0 0}}.steps p{{margin:4px 0 0}}</style>
<section class="band" id="play"><div class="in"><h2>Four taps to a perfect shake</h2><p class="lead">Your stand is open for 40 seconds. How many customers can you serve?</p>
<ol class="steps">{''.join(f'<li><img src="a/s_{i}.webp" width="1100" height="507" alt="{e(t)}: game screen"><h3>{t}</h3><p>{p}</p></li>' for i,t,p in STEPS)}</ol></div></section>
<style>.sea{{background:var(--sea);color:#fff}}.sea h2{{-webkit-text-stroke:9px var(--ink);paint-order:stroke fill}}.sea .lead{{color:#04333c}}.hd{{display:flex;flex-wrap:wrap;gap:16px;align-items:end;justify-content:space-between}}
.nav button{{width:52px;height:52px;border-radius:50%;border:4px solid var(--ink);background:var(--sun);color:var(--ink);font:400 26px/1 Lilita,sans-serif;cursor:pointer;margin-left:8px}}
.row{{display:flex;gap:22px;overflow-x:auto;scroll-snap-type:x mandatory;margin:26px calc(-1*max(5vw,18px)) 0;padding:10px max(5vw,18px) 22px;scroll-padding-inline:max(5vw,18px)}}
.pc{{flex:0 0 min(78vw,330px);scroll-snap-align:start;margin:0;background:#fff;border:5px solid var(--ink);border-radius:20px;padding:9px 9px 13px;color:var(--ink);box-shadow:0 7px 0 rgba(4,51,60,.35)}}.pc img{{width:100%;aspect-ratio:16/10;object-fit:cover;border-radius:11px}}.pc b{{display:block;font:400 23px/1.15 Lilita,sans-serif;margin:11px 4px 0}}.pc span{{margin:0 4px;font-size:15px}}
.nums{{display:grid;grid-template-columns:repeat(auto-fit,minmax(140px,1fr));gap:14px;margin:26px 0 0}}.nums div{{display:flex;flex-direction:column}}.nums b{{font:400 clamp(44px,6vw,64px)/1 Lilita,sans-serif;color:var(--sun);-webkit-text-stroke:9px var(--ink);paint-order:stroke fill}}.nums span{{color:#04333c;font-weight:800}}</style>
<section class="band sea" id="beaches"><div class="in"><div class="hd"><div><h2>A tour of 67 real beaches</h2><p class="lead">Win stars, open the next beach and bring home three souvenirs from each one.</p></div><div class="nav"><button id="prev" aria-label="Previous beaches">←</button><button id="next" aria-label="More beaches">→</button></div></div>
<div class="row" id="row" tabindex="0" role="region" aria-label="Some of the beaches">{''.join(f'<figure class="pc"><img src="a/b_{i}.webp" alt="" loading="lazy" width="640" height="360"><figcaption><b>{e(n)}</b><span>{e(w)}</span></figcaption></figure>' for n,w,i in D['beaches'])}</div>
<div class="nums"><div><b>201</b><span>levels</span></div><div><b>201</b><span>souvenirs to win</span></div><div><b>104</b><span>shakes to collect</span></div><div><b>64</b><span>customers to meet</span></div></div></div></section>
<style>.mega{{background:var(--sun)}}.fr{{display:grid;grid-template-columns:repeat(8,minmax(0,1fr));gap:14px;margin-top:30px}}@media(max-width:1000px){{.fr{{grid-template-columns:repeat(4,minmax(0,1fr))}}}}@media(max-width:560px){{.fr{{grid-template-columns:repeat(2,minmax(0,1fr))}}}}.fr button{{background:var(--cream);border:4px solid var(--ink);border-radius:22px;padding:14px 8px 12px;font:inherit;color:inherit;cursor:pointer;box-shadow:0 6px 0 rgba(74,42,20,.3);transition:transform .15s}}.fr button:hover{{transform:translateY(-4px)}}.fr button[aria-pressed=true]{{background:#fff;outline:5px solid var(--coral)}}.fr img{{height:110px;width:auto;margin:0 auto 8px;object-fit:contain}}.fr b{{font:400 19px/1.1 Lilita,sans-serif;display:block}}
.say{{margin-top:22px;background:var(--ink);color:#fff;border-radius:20px;padding:16px 24px;font-size:19px;min-height:62px}}.say b{{font:400 23px Lilita,sans-serif;color:var(--sun);margin-right:8px}}</style>
<section class="band mega" id="mega"><div class="in"><h2>16 MEGA fruits with super-powers</h2><p class="lead">They hide along the Beach Tour. Serve one a shake and it joins your Challenge games. Tap a fruit to see its power.</p>
<div class="fr" id="fr">{''.join(f'<button data-d="{e(f[4].replace(chr(92),""))}" aria-pressed="{"true" if k==0 else "false"}"><img src="a/{f[0]}_2.webp" alt="" loading="lazy" height="110"><b>{e(f[1])}</b></button>' for k,f in enumerate(D['fruits']))}</div>
<div class="say" id="say" aria-live="polite"><b>{D['fruits'][0][1]}</b>{D['fruits'][0][4]}</div></div></section>
<style>.big{{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,430px),1fr));gap:34px 30px;margin-top:34px}}.big figure{{margin:0}}.big figcaption{{margin-top:14px}}.big b{{display:block;font:400 26px/1.15 Lilita,sans-serif}}</style>
<section class="band"><div class="in"><h2>Make the stand your own</h2><div class="big"><figure><img src="a/s_shop.webp" alt="The blender shop" loading="lazy" width="1100" height="507"><figcaption><b>Blenders with a face</b>Shark, dragon, kitty and more. Better blenders mix faster.</figcaption></figure><figure><img src="a/s_souv.webp" alt="The souvenir collection" loading="lazy" width="1100" height="507"><figcaption><b>A collection to be proud of</b>Souvenirs, shakes and world badges from every trip.</figcaption></figure></div></div></section>
<style>.par{{background:#d9f3df}}.par ul{{list-style:none;padding:0;margin:28px 0 0;display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,300px),1fr));gap:24px 36px}}.par li b{{display:block;font:400 24px/1.15 Lilita,sans-serif;margin-bottom:4px;color:#1c6a2a}}.par .more{{margin:30px 0 0}}</style>
<section class="band par" id="parents"><div class="in"><h2>For parents</h2><ul>
<li><b>Free to play</b>There is nothing to buy with real money in the phone app.</li>
<li><b>No pop-up ads</b>A short video plays only when a player taps a green video button to earn a bonus.</li>
<li><b>Ads made for children</b>Every ad request is marked as child-directed, not personalized and rated G.</li>
<li><b>No accounts, no chat</b>We never ask for a name, an email, a photo or a location.</li>
<li><b>Progress stays on the device</b>Stars, coins and souvenirs are saved on your phone only.</li>
<li><b>Works without internet</b>Only the bonus videos need a connection.</li></ul>
<p class="more"><a href="privacy.html">Read the privacy policy</a> or <a href="support.html">write to us</a>.</p></div></section>
<style>.end{{background:url(a/sky.webp) center/cover #ffcf6a;text-align:center;padding-bottom:0}}.end h2{{color:#fff;-webkit-text-stroke:9px var(--ink);paint-order:stroke fill;margin-bottom:24px}}</style>
<section class="band end"><h2>The next customer is waiting!</h2>{stores()}<div class="line">{chars(CH2)}</div></section>
{FOOT}
<script>{{const $=i=>document.getElementById(i),row=$('row'),go=d=>row.scrollBy({{left:d*row.clientWidth*.8,behavior:'smooth'}});
$('prev').onclick=()=>go(-1);$('next').onclick=()=>go(1);row.onkeydown=e=>{{const d={{ArrowLeft:-1,ArrowRight:1}}[e.key];if(d){{e.preventDefault();go(d)}}}};
document.querySelectorAll('.ch').forEach(c=>c.onclick=()=>{{c.classList.add('joy');clearTimeout(c.t);c.t=setTimeout(()=>c.classList.remove('joy'),1800);const b=document.createElement('b');b.textContent='+52';c.append(b);setTimeout(()=>b.remove(),1100)}});
$('fr').onclick=e=>{{const b=e.target.closest('button');if(!b)return;$('fr').querySelectorAll('button').forEach(x=>x.setAttribute('aria-pressed',x===b));const n=document.createElement('b');n.textContent=b.textContent;$('say').replaceChildren(n,b.dataset.d)}}}}</script>
</body></html>'''
open('site/index.html','w',encoding='utf8').write(index)
WHO=f'Manono &amp; Play (Sagi Oz Bitton)';ML=f'<a href="mailto:{MAIL}">{MAIL}</a>'
def page(f,t,d,body):
    tabs=''.join(f'<a href="{h}"{" aria-current=page" if h==f else ""}>{n}</a>' for h,n in [('index.html','Home'),('terms.html','Terms'),('privacy.html','Privacy'),('support.html','Support'),('accessibility.html','Accessibility')])
    open('site/'+f,'w',encoding='utf8').write(head(f'{t} · QSMaster Shake.io',d,'<link rel="stylesheet" href="a/doc.css">',f'{t} page of the QSMaster Shake.io game website.')+f'<body><div class="doc"><div class="aw"></div><div class="dt"><a href="index.html"><img src="a/logo.webp" alt="QSMaster Shake.io home"></a><nav aria-label="Site">{tabs}</nav></div><main class="paper">{body}</main></div>{FOOT}</body></html>')
page('privacy.html','Privacy policy','How QSMaster Shake.io handles information, for parents and players.',f'''<h1>Privacy policy</h1><p class="upd">Last updated: {UPD}</p>
<p>QSMaster Shake.io ("the game") is a smoothie-stand game for children and families, made by {WHO} ("we"). This policy explains what information the game uses and why, on iPhone, iPad, Android and the web. It is written to follow the U.S. Children's Online Privacy Protection Act (COPPA), the EU and UK GDPR, Apple's App Review Guidelines and Google Play's Families Policy.</p>
<div class="box"><b>The short version</b><ul><li>We do not ask for names, emails, photos, location or any other personal information.</li><li>There are no accounts, no chat and no way to talk to other players.</li><li>Game progress is saved only on your device. We never see it.</li><li>Ads come from Google AdMob, only as optional reward videos. They are child-directed, not personalized and rated G.</li></ul></div>
<h2>1. Information we collect</h2><p>We do not collect personal information ourselves and we have no server that stores player data. The game keeps its progress (stars, coins, cups, souvenirs and settings) in the storage of your device.</p>
<h2>2. Advertising (Google AdMob)</h2><p>The game uses Google AdMob only for reward videos that the player chooses to watch, for example to get a free gift or an extra spin. There are no pop-up ads, no banners and no ads between levels. Every ad request is tagged as child-directed (COPPA) and as under the age of consent (GDPR), with a maximum content rating of G, and asks for non-personalized ads only.</p><p>To deliver and count ads and to prevent fraud, Google may process limited technical information such as the IP address, device type, operating system, app version and ad interactions. The game does not ask for permission to track you and does not use the advertising identifier. See <a href="https://policies.google.com/technologies/partner-sites">how Google uses information from apps that use its services</a>.</p>
<h2>3. Purchases</h2><p>The current phone app has nothing to buy with real money. If a later version offers optional purchases, Google Play or the Apple App Store will handle them entirely, we will never receive payment details, and a grown-up check will come first.</p>
<h2>4. Third-party services</h2><div class="wrap"><table><tr><th>Service</th><th>Why</th><th>Their policy</th></tr><tr><td>Google AdMob</td><td>Reward videos</td><td><a href="https://policies.google.com/privacy">policies.google.com/privacy</a></td></tr><tr><td>Google Play</td><td>Delivers the Android app</td><td><a href="https://policies.google.com/privacy">policies.google.com/privacy</a></td></tr><tr><td>Apple App Store</td><td>Delivers the iPhone and iPad app</td><td><a href="https://www.apple.com/legal/privacy/">apple.com/legal/privacy</a></td></tr></table></div>
<h2>5. Children</h2><p>The game is made for children. We do not knowingly collect personal information from them. Sharing the game with a friend sits behind a question for grown-ups. If you believe a child's personal information reached us, write to us and we will delete it.</p>
<h2>6. Keeping and deleting data</h2><p>Progress stays on the device until you remove the game or clear its data. The steps are on the <a href="support.html#delete">support page</a>. If you email us, we keep the message only as long as we need it to help you, and delete it when you ask.</p>
<h2>7. Your rights</h2><p>Depending on where you live, you may have the right to see, correct or delete personal information, or to object to its use. We hold no player data, but a parent or player can write to us with any request. You can also contact your local data protection authority.</p>
<h2>8. Security</h2><p>Ad traffic is encrypted in transit (HTTPS). We store no player information on our side.</p>
<h2>9. Changes</h2><p>If we change this policy we will update the date above and, for important changes, show a notice in the game.</p>
<h2>10. Contact</h2><p>{WHO}<br>{ML}</p>''')
page('terms.html','Terms of use','The rules for using QSMaster Shake.io.',f'''<h1>Terms of use</h1><p class="upd">Last updated: {UPD}</p><p>By downloading or playing QSMaster Shake.io ("the game") you agree to these terms with {WHO} ("we"). If you are under 18, please read them with a parent or guardian, who agrees to them for you.</p>
<h2>1. Your license</h2><p>We give you a personal, non-exclusive, non-transferable license to use the game for fun on devices you own or control, as the rules of the store you got it from allow. Please do not copy, modify, sell or reverse-engineer it.</p>
<h2>2. Virtual items</h2><p>Coins, cups, power-ups, blenders and other items in the game have no real-world value. They cannot be exchanged for money or moved to another person or device, and they are lost if the app or its data is deleted.</p>
<h2>3. Ads</h2><p>The game shows child-directed reward videos. Watching them is always optional. A video may not always be available.</p>
<h2>4. Purchases</h2><p>The current phone app has nothing to buy with real money. If optional purchases are added, Google Play or the App Store will process them under their own terms and refund policies.</p>
<h2>5. Ownership</h2><p>The game, its name, characters, pictures and sounds belong to us or to those who license them to us.</p>
<h2>6. No warranty</h2><p>The game is provided "as is". We do our best to keep it working but cannot promise it will always be free of errors. As far as the law allows, we are not responsible for indirect losses from using it. Nothing here limits rights the law gives you as a consumer.</p>
<h2>7. If you got the game from Apple</h2><p>These terms are between you and us, not Apple. Apple has no duty to give support or maintenance for the game and is not responsible for claims about it, including product liability, legal compliance or intellectual property. If the game fails to meet a warranty that applies, you may notify Apple, which may refund the purchase price, if any. You confirm that you are not in a country under a U.S. embargo or on a U.S. list of restricted parties. Apple and its subsidiaries are third-party beneficiaries of these terms and may enforce them.</p>
<h2>8. Changes and ending</h2><p>We may update the game and these terms. Playing on after an update means you accept it. You can stop at any time by deleting the game.</p>
<h2>9. Contact</h2><p>{WHO}<br>{ML}</p><p>See also our <a href="privacy.html">privacy policy</a>.</p>''')
page('support.html','Support','Help, common questions and data deletion for QSMaster Shake.io.',f'''<h1>Support</h1><p>Something not working, or an idea for a new beach? Write to us. It helps to tell us your device and what you saw on the screen.</p><p><a class="mail" href="mailto:{MAIL}?subject=QSMaster%20Shake">{MAIL}</a></p>
<h2>Common questions</h2>
<details open><summary>How do I play?</summary><p>Look at the order, tap the same fruits, press BLEND and tap the customer. The question mark in Settings shows the guide again.</p></details>
<details><summary>A video did not play. Why?</summary><p>There is not always a video ready for children in every country, and videos need an internet connection. Your button stays there: try again a little later.</p></details>
<details><summary>Are there ads?</summary><p>No pop-up ads. A short video plays only when a player taps a green video button to get a bonus.</p></details>
<details><summary>Where is my progress saved?</summary><p>On your device only. Deleting the app deletes the progress too, and it does not move to a new phone.</p></details>
<details><summary>How do I open the next beach?</summary><p>Finish all three levels of the beach before it and collect the number of stars shown on its card. You can replay any level to win more stars.</p></details>
<details><summary>How do I turn off the sound?</summary><p>Open Settings (the gear) and tap the Sound or Waves button, or move its slider.</p></details>
<h2 id="delete">Delete my data</h2><p>There are no accounts and we hold no player data, so everything can be deleted on your device:</p><ul><li><b>iPhone and iPad:</b> hold the game's icon, then Remove App, then Delete App.</li><li><b>Android:</b> Settings, Apps, QSMaster Shake, Storage, Clear storage. Or uninstall the game.</li><li><b>Web:</b> clear the site's data in your browser settings.</li></ul><p>To delete an email you sent us, or for any other request, write to {ML}.</p>''')
page('accessibility.html','Accessibility','Accessibility of the QSMaster Shake.io website and game.',f'''<h1>Accessibility</h1><p class="upd">Last updated: {UPD}</p><p>We want as many children and parents as possible to enjoy the game and this website.</p>
<h2>This website</h2><ul><li>Can be used with a keyboard, with a visible focus frame.</li><li>Pictures that carry meaning have text descriptions, and pages use proper headings.</li><li>Text can be enlarged in the browser without losing content.</li><li>Movement stops when your device is set to reduce motion.</li></ul>
<h2>The game</h2><ul><li>Orders are shown as pictures, so little reading is needed.</li><li>The next fruits to tap light up on the stand.</li><li>Everything can be played without sound, and sound can be turned off.</li><li>The Easy level of Challenge gives customers much more patience.</li></ul>
<h2>Known limits</h2><p>The game is a fast picture game played by touch, so it does not fully work with a screen reader yet.</p>
<h2>Tell us</h2><p>Found something hard to use? Write to {ML} and we will do our best to fix it.</p>''')
open('site/app-ads.txt','w').write(open('game/app-ads.txt').read());open('site/robots.txt','w').write('User-agent: *\nAllow: /\n')
print('ok')
