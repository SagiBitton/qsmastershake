# makes site/a/ (small pictures for the landing page) from the game's own art. Run from the project folder: python3 site-src/assets.py <folder with screenshots>
import re,sys,shutil,json
from PIL import Image
G='game/a/';O='site/a/';src=open('game/index.html',encoding='utf8').read()
strip={k:list(map(int,v.split(','))) for k,v in re.findall(r'"?(\w+)"?:\[(\d+,\s*\d+,\s*\d+)\]',src[src.index('const CSTRIP={'):][:9000])}
def pose(n,k,h=230):
    w=strip[n];im=Image.open(G+f'cs_{n}.webp').convert('RGBA');x=sum(w[:k]);c=im.crop((x,0,x+w[k],im.height));c=c.crop(c.getbbox());c=c.resize((round(c.width*h/250),round(c.height*h/250)),Image.LANCZOS);c.save(O+f'{n}_{k}.webp',quality=84,method=6)
for n in ['bear','otter','flamingo','penguin','tiger','cat','parrot','capybara','octopus','monkey','whale','fox','jelly','crab','turtle','bshark','orca','surfer','snorkel','koala2','beard','shirt','sunnies']:
    pose(n,0);pose(n,2)
fr=re.findall(r"\{id:'(f_\w+)',name:'([^']+)',pow:'\w+',tag:'([^']+)',col:'([^']+)',desc:'((?:[^'\\]|\\.)*)'",src);assert len(fr)==16
for f in fr:pose(f[0],2,250)
b=re.findall(r"\{id:'\w+',name:(?:'([^']*)'|\"([^\"]*)\"),where:(?:'([^']*)'|\"([^\"]*)\"),bg:'bg_(\w+)'",src);assert len(b)==67
b=[(x[0] or x[1],x[2] or x[3],x[4]) for x in b]
pick=['maya','bali','bondi','borabora','waikiki','pier39','venicebeach','cancun','miami','rio','capetown','seychelles','maldives','dubai','telaviv','santorini','venice','brighton']
n_id={x:x for x in pick}
sel=[next(x for x in b if x[2]==p) for p in pick]
for n,w,i in sel:
    im=Image.open(G+f'bg_{i}.webp').convert('RGB');im.thumbnail((640,640));im.save(O+f'b_{i}.webp',quality=78,method=6)
im=Image.open(G+'bg_splash.webp').convert('RGB');print('splash',im.size);im.save(O+'sky.webp',quality=82,method=6)
im=Image.open(G+'logo.webp');print('logo',im.size);im.save(O+'logo.webp',quality=88)
for n in ['aw_main','u_star','u_coin','cup_rainbow','lcup_full','i_strawberry','i_mango','i_banana','i_kiwi','i_blueberry','i_orange','i_pineapple','i_watermelon']:
    shutil.copy(G+n+'.webp',O+n+'.webp')
print('aw',Image.open(G+'aw_main.webp').size)
# art of the playable page
for n in ['blend_empty','blend_full','blend_run','sp_red','sp_orange','sp_yellow','sp_green','sp_purple','fx_confetti','fx_burst','lcup_empty','cup_sig_maya','cup_sig_bali','cup_sig_rio','cup_sig_santorini','cup_sig_venicebeach']:
    shutil.copy(G+n+'.webp',O+n+'.webp')
for n in ['maya','bali','rio','santorini','venicebeach']:
    im=Image.open(G+f'bg_{n}.webp').convert('RGB');im.save(O+f'bg_{n}.webp',quality=74,method=6)
for n,w,i in sel:
    im=Image.open(G+f'ps_{n_id[i]}.webp').convert('RGBA');im.thumbnail((400,170));im.save(O+f'ps_{i}.webp',quality=82,method=6)
for i in [18,12,23,20,16,7,9,22,17,21,5,14]: # three frames, re-laid in equal cells
    m=re.search(r'"bls_%d":\[(\d+),\[\["[^"]+",(\d+)\],\["[^"]+",(\d+)\],\["[^"]+",(\d+)\]\]'%i,src);w=list(map(int,m.groups()[1:]));im=Image.open(G+f'bls_{i}.webp').convert('RGBA');c=max(w)+8
    o=Image.new('RGBA',(c*3,im.height));x=0
    for k,a in enumerate(w):o.paste(im.crop((x,0,x+a,im.height)),(k*c+(c-a)//2,0));x+=a
    o.resize((round(c*.8)*3,272),Image.LANCZOS).save(O+f'bls_{i}.webp',quality=84,method=6)
for n in ['boy_cheer','girl_cheer']:
    im=Image.open(G+n+'.webp').convert('RGBA');im.save(O+n+'.webp',quality=84,method=6)
for n in ['lcup_empty','lcup_full']:
    im=Image.open(G+n+'.webp');im.resize((154,260),Image.LANCZOS).save(O+n+'.webp',quality=86,method=6)
shutil.copy(G+'chest_open.webp',O+'chest_open.webp')
Image.open('game/icon-512.png').convert('RGB').resize((192,192),Image.LANCZOS).save(O+'icon.png')
im=Image.open('branding/feature_graphic_1024x500.png').convert('RGB');im.save(O+'share.jpg',quality=86)
for s in ['p1','p2','p3','p4','p5','shop','souv','map','cups']:
    im=Image.open(f'{sys.argv[1]}/{s}.png').convert('RGB').resize((1100,507),Image.LANCZOS);im.save(O+f's_{s}.webp',quality=82,method=6)
json.dump({'fruits':fr,'beaches':sel},open('site-src/data.json','w'),ensure_ascii=False,indent=0)
# the cup wall: 67 signature cups (in beach order) and the classic cups, in sheets of 30 (5 across, 6 down)
C=json.load(open('site-src/cups.json',encoding='utf8'));L=[c['cup'] for c in C['sig']]+list(dict.fromkeys(c['cup'] for c in C['reg']))
for s in range(0,len(L),30):
    o=Image.new('RGBA',(5*176,6*264))
    for k,c in enumerate(L[s:s+30]):
        im=Image.open(G+f'cup_{c}.webp').convert('RGBA');im=im.crop(im.getbbox());z=min(168/im.width,256/im.height);im=im.resize((round(im.width*z),round(im.height*z)),Image.LANCZOS);o.paste(im,(k%5*176+(176-im.width)//2,k//5*264+260-im.height))
    o.save(O+f'cups{s//30}.webp',quality=84,method=6)
for i in pick:im=Image.open(G+f'bg_{i}.webp').convert('RGB');im.thumbnail((1100,1100));im.save(O+f'b_{i}.webp',quality=76,method=6)
for n in ['load','map','bondi','waikiki','seychelles']:Image.open(G+f'bg_{n}.webp').convert('RGB').save(O+f'bg_{n}.webp',quality=76,method=6)
Image.open(G+'bg_borabora.webp').convert('RGB').save(O+'bg_bora.webp',quality=76,method=6)
for n in ['sign_chalk','postcard']+['cup_sig_'+c for c in ['cairns','rio','whitehaven','halong','bali','komodo','santorini','waikiki']]:shutil.copy(G+n+'.webp',O+n+'.webp')
shutil.copy(G+'chalk-700.woff2',O+'chalk-700.woff2')
for n in ['asia','oceania','americas','africa','mideast','europe']:shutil.copy(G+f'badge_{n}.webp',O+f'badge_{n}.webp')
for i in ['maya','santorini','rio','waikiki','borabora','venice']:shutil.copy(G+f'ps_{i}.webp',O+f'ps_{i}.webp')
for i in ['bali','halong','maya','venice','amalfi','santorini','bondi','whitehaven','borabora','pier39','cancun','rio','paje','capetown','seychelles','dubaimarina','telaviv','dubai']: # square pictures of the continents
    im=Image.open(G+f'bg_{i}.webp').convert('RGB');h=im.height;x={'maya':560,'santorini':60,'rio':520,'bali':80,'pier39':300,'telaviv':60,'dubai':60,'bondi':150}.get(i,(im.width-h)//2);im.crop((x,0,x+h,h)).resize((300,300),Image.LANCZOS).save(O+f't_{i}.webp',quality=80,method=6)
for f in ['f_strawberry','f_pineapple']:pose(f,0,250)
shutil.copy('site-src/play.mp4',O+'play.mp4') # real Super Hard gameplay; play.jpg is its first frame (ffmpeg -frames:v 1)
