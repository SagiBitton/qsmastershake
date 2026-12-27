import re
# builds site/*.html. Run from the project folder: python3 site-src/build.py
import json,html,datetime
D=json.load(open('site-src/data.json',encoding='utf8'));e=html.escape
MAIL='qsmastershake@gmail.com';IOS='https://apps.apple.com/app/id6828295199'
PLAY=''   # when the game is live on Google Play: 'https://play.google.com/store/apps/details?id=com.mastershake.game'
INSTA='https://www.instagram.com/master.shake.io/'
SITE='https://qsmastershake.com'
UPD='December 23, 2026'
APPLE='<svg viewBox="0 0 24 24" width="30" height="30" fill="#fff" aria-hidden="true"><path d="M16.4 12.6c0-2.4 2-3.6 2.1-3.7-1.1-1.7-2.9-1.9-3.5-1.9-1.5-.2-2.9.9-3.7.9-.8 0-1.9-.9-3.2-.8-1.6 0-3.1 1-4 2.4-1.7 3-.4 7.4 1.2 9.8.8 1.2 1.8 2.5 3 2.4 1.2 0 1.7-.8 3.1-.8 1.5 0 1.9.8 3.2.8 1.3 0 2.1-1.2 2.9-2.4.9-1.4 1.3-2.7 1.3-2.8 0 0-2.4-1-2.4-3.9zM14 5.4c.7-.8 1.1-1.9 1-3-1 0-2.1.7-2.8 1.5-.6.7-1.2 1.8-1 2.9 1.1.1 2.1-.6 2.8-1.4z"/></svg>'
GP='<svg viewBox="0 0 24 24" width="28" height="28" aria-hidden="true"><path d="M4 2.5l10.5 9.5L4 21.5c-.4-.2-.6-.6-.6-1.1V3.6c0-.5.2-.9.6-1.1z" fill="#34a853"/><path d="M14.5 12l3.2 2.9-11.8 6.7c-.6.3-1.2.3-1.9-.1z" fill="#ea4335"/><path d="M14.5 12L4 2.5c.6-.4 1.3-.4 1.9-.1l11.8 6.7z" fill="#4285f4"/><path d="M17.7 9.1l3.3 1.9c.9.5.9 1.6 0 2.1l-3.3 1.8L14.5 12z" fill="#fbbc04"/></svg>'
NBL=35
def stores():
    g=(f'<a class="store" href="{PLAY}" target="_blank" rel="noopener" aria-label="Get it on Google Play">' if PLAY else '<span class="store off" role="img" aria-label="Google Play, coming soon">')+GP+'<span><small>GET IT ON</small><strong>Google Play</strong></span>'+('</a>' if PLAY else '<em>Coming soon</em></span>')
    return f'<div class="stores"><a class="store" href="{IOS}" target="_blank" rel="noopener" aria-label="Download on the App Store">{APPLE}<span><small>Download on the</small><strong>App Store</strong></span></a>{g}</div>'
CSS='''@font-face{font-family:Puff;src:url(dynapuff.woff) format('woff');font-weight:400 700;font-display:swap}
@font-face{font-family:Fredoka;src:url(fredoka.woff) format('woff');font-weight:300 700;font-display:swap}
:root{color-scheme:light;--ink:#4a2a14;--cream:#fff6dc;--sun:#ffc62e;--leaf:#46b035;--coral:#ff6b3d;--sea:#12b5c4;--deep:#0b7f95}
*{box-sizing:border-box;min-width:0}html{scroll-behavior:smooth;-webkit-text-size-adjust:100%}
body{margin:0;background:var(--cream);color:var(--ink);font:500 18px/1.6 Fredoka,system-ui,sans-serif;overflow-x:clip}
img{max-width:100%;height:auto;display:block}a{color:#0a6c80}h1,h2,h3{font-family:Puff,Fredoka,sans-serif;font-weight:700;line-height:1.08;margin:0;text-wrap:balance}
h2{font-size:clamp(32px,5vw,50px)}.in{max-width:1180px;margin:auto}.band{padding:clamp(44px,7vw,88px) max(5vw,18px)}
.lead{font-size:clamp(17px,2vw,20px);max-width:620px;margin:12px 0 0}
:focus-visible{outline:4px solid var(--coral);outline-offset:3px;border-radius:8px}
footer{background:#7a4520;color:#fff3dc;padding:34px max(5vw,18px) calc(30px + env(safe-area-inset-bottom));text-align:center;border-top:10px solid #d2904c}
footer nav{display:flex;flex-wrap:wrap;justify-content:center;gap:4px 22px}footer a{color:#fff;display:inline-block;padding:8px 0}footer p{margin:14px 0 0;font-size:15px}
@media(max-width:420px){.stores{gap:9px}.store{min-width:0;padding:9px 11px;gap:7px}.store strong{font-size:17px}.store small{font-size:10px}}
@media(prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important;transition:none!important}html{scroll-behavior:auto}}
'''
DOC='''.doc{background:linear-gradient(rgba(255,220,140,.1),rgba(20,160,200,.25)),url(bg_maya.webp) center/cover fixed #6fd3f2;padding:0 16px 48px}.aw{height:64px;margin:0 -16px;background:url(aw_main.webp) center top/auto 64px repeat-x}
.dt{max-width:800px;margin:18px auto 14px;display:flex;flex-wrap:wrap;gap:12px;align-items:center}.dt img{width:150px}.dt nav{display:flex;flex-wrap:wrap;gap:8px}
.dt nav a{background:var(--cream);border:3px solid var(--ink);border-radius:99px;padding:6px 15px;color:var(--ink);text-decoration:none;font-weight:600;font-size:15px}.dt nav a[aria-current]{background:var(--sun)}
.paper{max-width:800px;margin:auto;background:var(--cream);border:5px solid var(--ink);border-radius:28px;padding:clamp(22px,4vw,44px);box-shadow:0 10px 0 rgba(74,42,20,.35)}
.paper h1{font-size:clamp(34px,6vw,46px)}.paper h2{font-size:24px;margin:30px 0 6px;color:#b34a16}.paper p,.paper ul{margin:8px 0}.paper ul{padding-inline-start:22px}.upd{opacity:.8;font-size:15px}
.paper .box{background:#fff;border:3px solid #ecd6a8;border-radius:18px;padding:12px 20px;margin:16px 0}.paper details{background:#fff;border:3px solid #ecd6a8;border-radius:16px;padding:12px 18px;margin:10px 0}.paper summary{cursor:pointer;font-weight:600}
.wrap{overflow-x:auto}table{border-collapse:collapse;width:100%}td,th{border-bottom:2px solid #ecd6a8;padding:8px 10px 8px 0;text-align:left;vertical-align:top}td{overflow-wrap:anywhere}
.mail{display:inline-block;background:var(--leaf);color:#fff;border:4px solid var(--ink);border-radius:99px;padding:10px 22px;text-decoration:none;font-weight:700;overflow-wrap:anywhere}
'''
STO='''.stores{display:flex;gap:12px;flex-wrap:wrap;justify-content:center}
.store{position:relative;display:flex;align-items:center;gap:10px;min-width:176px;padding:10px 18px 10px 14px;border-radius:16px;background:#16100b;color:#fff;text-decoration:none;border:3px solid #fff;box-shadow:0 6px 0 rgba(74,42,20,.45);transition:transform .15s}
a.store:hover{transform:translateY(-3px)}.store span{display:flex;flex-direction:column;line-height:1.08;text-align:left;font-family:-apple-system,Helvetica,Arial,sans-serif;font-weight:400}
.store small{font-size:11px}.store strong{font-size:21px;font-weight:600}.store em{position:absolute;top:-19px;right:-10px;background:#ffd23f;color:#3b2416;font:600 14px Fredoka,sans-serif;padding:3px 10px;border-radius:99px;border:2.5px solid #3b2416}
@media(max-width:420px){.stores{gap:9px}.store{min-width:0;padding:9px 11px;gap:7px}.store strong{font-size:17px}.store small{font-size:10px}}
'''
open('site/a/stores.css','w').write(STO);open('site/a/site.css','w').write(CSS);open('site/a/doc.css','w').write(DOC)
LEGAL=[('terms.html','Terms of use'),('privacy.html','Privacy policy'),('support.html','Support'),('support.html#delete','Delete my data'),('accessibility.html','Accessibility')]
FOOT='<footer><nav aria-label="Legal and support">'+''.join(f'<a href="{h}">{t}</a>' for h,t in LEGAL)+f'<a href="{INSTA}" target="_blank" rel="noopener">Instagram</a></nav><p>© 2026 QSMaster Shake.io · Manono &amp; Play<br><a href="mailto:{MAIL}">{MAIL}</a></p></footer>'
def head(t,d,css,search,f='index.html'):return f'''<!doctype html>
<html lang="en"><head><meta charset="utf-8"><title>{t}</title>
<meta name="claude:search" content="{search}">
<meta name="viewport" content="width=device-width,initial-scale=1"><meta name="description" content="{d}">
<meta property="og:title" content="{t}"><meta property="og:description" content="{d}"><meta property="og:type" content="website"><meta property="og:image" content="{SITE}/a/share.jpg"><meta property="og:url" content="{SITE}/{"" if f=="index.html" else f}"><meta name="twitter:card" content="summary_large_image">
<link rel="canonical" href="{SITE}/{"" if f=="index.html" else f}">
<meta name="theme-color" content="#ffb52e"><link rel="icon" href="a/icon.png"><link rel="apple-touch-icon" href="a/icon.png">
<link rel="stylesheet" href="a/site.css">{css}</head>'''
from PIL import Image
def wave(c,o=1):
    svg=f"%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 480 100' preserveAspectRatio='none'%3E%3Cpath d='M0 26C60 26 60 4 120 4S180 26 240 26 300 4 360 4 420 26 480 26V100H0z' fill='{c.replace('#','%23')}' fill-opacity='{o}'/%3E%3Cpath d='M0 26C60 26 60 4 120 4S180 26 240 26 300 4 360 4 420 26 480 26' fill='none' stroke='white' stroke-opacity='.75' stroke-width='5'/%3E%3C/svg%3E"
    return f'url(&quot;data:image/svg+xml,{svg}&quot;)'
def layer(hp,t,c,o=1):return f'<i class="wv" style="height:{hp}%;--t:{t}s;background-image:{wave(c,o)}"></i>'
SEA=layer(100,9,'#35c6de',.9)+layer(67,7,'#1fb2d2',.95)+layer(41,5.5,'#0fa3c9')
POST=[('maya','Maya Bay','Thailand','#2f4fc4'),('santorini','Santorini','Greece','#d8261a'),('rio','Copacabana','Brazil','#1f8f4a')]
STOPS=''.join(f'<article class="st" style="--p:url(a/b_{i}.webp);--c:{c}"><h3 class="out">{n}<small>{w}</small></h3><i class="pm"><small>★ {w.upper()} ★</small><b>COLLECTED</b><small>{n.upper()}</small></i><img class="so" src="a/ps_{i}.webp" alt="Three souvenirs from {n}"></article>' for i,n,w,c in POST)+f'<a class="st fm dl" href="{IOS}" style="--p:url(a/bg_seychelles.webp)" aria-label="Find more beaches in the game"><b class="out">???</b><span class="fmb">Find more</span></a>'
def cup(c):return f'<a class="q dl" href="{IOS}" aria-label="A secret shake. Find it in the game"><img src="a/cup_sig_{c[1:]}.webp" alt=""><b class="out">?</b></a>' if c[0]=='?' else f'<button class="cp" aria-label="A special shake"><img src="a/cup_sig_{c}.webp" alt=""></button>'
IGS='<svg viewBox="0 0 24 24"><rect x="3.5" y="3.5" width="17" height="17" rx="5"/><circle cx="12" cy="12" r="4"/><circle cx="17" cy="7" r=".6" fill="currentColor"/></svg>'
tap=lambda n,d=0:f'<button class="tap" style="animation-delay:{d:.2f}s" aria-label="{n.replace("f_","").capitalize()}"><img src="a/{n}_2.webp" data-j="a/{n}_0.webp" alt=""></button>'
from PIL import Image
def blender(i):
    q=i<0;i=abs(i);w,h=Image.open(f'site/a/bls_{i}.webp').size;x=f'<i style="aspect-ratio:{w/3:.0f}/{h};background-image:url(a/bls_{i}.webp)"></i>'
    return f'<a class="q dl" href="{IOS}" aria-label="A secret blender. Find it in the game">{x}<b class="out">?</b></a>' if q else f'<button class="bd" aria-label="Blender: switch it on">{x}</button>'
CARD={'f_pineapple':('×4','#ffd84a'),'f_strawberry':('×3','#ff9a9a'),'f_dragon':('×2','#ff9ad5'),'f_watermelon':('×2.5','#a8ec8c')}
SAY={'f_pineapple':'Pays 4× the coins!','f_strawberry':'Pays 3× the coins!','f_dragon':'Makes shakes by magic!','f_watermelon':'Always orders the biggest!'}
POW={f[0]:[f[1],SAY[f[0]]] for f in D['fruits'] if f[0] in CARD}
def fruit(f):
    q=f not in POW;return f'<button data-f="{f}"{" class=q" if q else ""} aria-label="{"A secret fruit" if q else POW[f][0]}"><img src="a/{f}_2.webp" alt="">'+('<b class="out">?</b>' if q else '')+'</button>'
CONT=[('asia','Asia',['bali','halong','maya']),('europe','Europe',['venice','amalfi','santorini']),('oceania','Oceania',['bondi','whitehaven','borabora']),('americas','Americas',['pier39','cancun','rio']),('africa','Africa',['paje','capetown','seychelles']),('mideast','Middle East',['dubaimarina','telaviv','dubai'])]
SHIP="""<div class="ship" aria-hidden="true"><div class="in"><svg viewBox="0 0 300 190"><g class="foam" fill="#fff"><circle cx="8" cy="160" r="15"/><circle cx="-18" cy="166" r="11"/><circle cx="-42" cy="162" r="8"/><circle cx="-62" cy="168" r="5"/></g><g stroke="#3b2416" stroke-width="6" stroke-linejoin="round" stroke-linecap="round"><path d="M96 112V40M200 112V40"/><path d="M82 42C88 20 100 12 116 12H184C200 12 210 22 216 42z" fill="#fff"/><path d="M109 14L104 42H126L130 12zM150 12V42H172L168 12zM190 13L194 42H216C210 22 202 14 190 13z" fill="#ff6b57" stroke-width="0"/><path d="M82 42C88 20 100 12 116 12H184C200 12 210 22 216 42z" fill="none"/></g></svg><img src="a/otter_2.webp" alt=""><svg viewBox="0 0 300 190"><g stroke="#3b2416" stroke-width="6" stroke-linejoin="round" stroke-linecap="round"><path d="M206 108L232 80H244L240 108z" fill="#bff1ff"/><path d="M12 106H206C244 106 274 92 294 74C286 130 256 168 206 168H54C28 168 14 142 12 106z" fill="#ff6b57"/><path d="M18 128H270C276 120 281 112 285 102" stroke="#fff" stroke-width="11" fill="none"/><path d="M2 96H24V134H2z" fill="#ffd23f"/></g><path class="foam" d="M20 172C60 158 90 182 130 170S210 182 270 160C250 186 200 192 130 190S40 190 20 172z" fill="#fff"/></svg></div></div>"""
SEA2=layer(100,7,'#8be4e6',.9)+layer(70,5.5,'#3cc4dc',.95)+layer(42,4.5,'#1fa9cf')
T={'SEA2':SEA2,'RING':''.join(map(fruit,['f_pineapple','f_mango','f_strawberry','f_dragon','f_cherry','f_watermelon'])),'POW':json.dumps(POW,ensure_ascii=False),'SHELF':''.join(blender(x) if isinstance(x,int) else cup(x) for x in ['cairns',18,'?rio','whitehaven',16,-23,'halong',5,'?bali',17,'komodo',-20,14,'waikiki',12]),'SHIP':SHIP,
'MEDALS':''.join(f'<div class="cl"><img src="a/badge_{i}.webp" alt="" width="170" height="176"><b class="out">{n}</b></div>' for i,n,v in CONT),
'STORES':stores(),'MAIL':MAIL,'IOS':IOS,'PLAY':PLAY,'SEA':SEA,'STOPS':STOPS,'FANS':''.join(map(tap,['tiger','bear','otter'])),
'INSTA':f'<a class="rb" href="{INSTA}" target="_blank" rel="noopener" aria-label="Instagram">{IGS}</a>' if INSTA else f'<span class="ig"><button class="rb" id="ig" aria-label="Instagram, coming soon">{IGS}</button><span class="tip" role="status">Coming soon!</span></span>',
'CROWD':''.join(tap(n,k*.16) for k,n in enumerate(['bear','flamingo','penguin','cat','capybara','fox','surfer','monkey'])),
'LEGAL':''.join(f'<a href="{h}">{t}</a>' for h,t in LEGAL)}
body=open('site-src/index.html',encoding='utf8').read()
import base64,io
def lq(m):
    im=Image.open(f'site/a/{m[1]}.webp').convert('RGB').resize((32,18),Image.LANCZOS);o=io.BytesIO();im.save(o,'WEBP',quality=60);return 'background:url(data:image/webp;base64,'+base64.b64encode(o.getvalue()).decode()+') center/cover'
body=re.sub(r'\{\{LQ:(\w+)\}\}',lq,body)
for k,v in T.items():body=body.replace('{{'+k+'}}',v)
assert '{{' not in body,body[body.index('{{'):][:40]
APPLE=''.join(f'<link rel="preload" as="image" href="a/{x}.webp" fetchpriority="high">' for x in ['bg_maya','logo','tiger_0','sunnies_0','shirt_0'])+'<link rel="preload" as="font" type="font/woff" href="a/dynapuff.woff" crossorigin><meta name="apple-itunes-app" content="app-id=6828295199">'  # Safari on iPhone shows its own small download strip
index=head('QSMaster Shake.io','Blend fruit shakes for funny customers on real beaches around the world. A free game for kids and families.',APPLE,'Short, playful landing page of QSMaster Shake.io, a free smoothie-stand game for kids. A giant logo with store buttons over a playable beach stand, an adventure around the continents, postcards with passport stamps, secret shakes and blenders. Bright summer cartoon look.').replace('<link rel="stylesheet" href="a/site.css">','<link rel="stylesheet" href="a/stores.css">')+body
open('site/index.html','w',encoding='utf8').write(index)
WHO=f'Manono &amp; Play (Sagi Oz Bitton)';ML=f'<a href="mailto:{MAIL}">{MAIL}</a>'
def page(f,t,d,body):
    tabs=''.join(f'<a href="{h}"{" aria-current=page" if h==f else ""}>{n}</a>' for h,n in [('index.html','Home'),('terms.html','Terms'),('privacy.html','Privacy'),('support.html','Support'),('accessibility.html','Accessibility')])
    open('site/'+f,'w',encoding='utf8').write(head(f'{t} · QSMaster Shake.io',d,'<link rel="stylesheet" href="a/doc.css">',f'{t} page of the QSMaster Shake.io game website.',f)+f'<body><div class="doc"><div class="aw"></div><div class="dt"><a href="index.html"><img src="a/logo.webp" alt="QSMaster Shake.io home"></a><nav aria-label="Site">{tabs}</nav></div><main class="paper">{body}</main></div>{FOOT}</body></html>')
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
open('site/app-ads.txt','w').write(open('game/app-ads.txt').read());open('site/robots.txt','w').write(f'User-agent: *\nAllow: /\nSitemap: {SITE}/sitemap.xml\n')
open('site/sitemap.xml','w').write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'+''.join(f'<url><loc>{SITE}/{f}</loc></url>' for f in ['','terms.html','privacy.html','support.html','accessibility.html'])+'</urlset>\n')
print('ok')
