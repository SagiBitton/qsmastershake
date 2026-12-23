# makes site/a/ (small pictures for the landing page) from the game's own art. Run from the project folder: python3 site-src/assets.py <folder with screenshots>
import re,sys,shutil,json
from PIL import Image
G='game/a/';O='site/a/';src=open('game/index.html',encoding='utf8').read()
strip={k:list(map(int,v.split(','))) for k,v in re.findall(r'"?(\w+)"?:\[(\d+,\s*\d+,\s*\d+)\]',src[src.index('const CSTRIP={'):][:9000])}
def pose(n,k,h=230):
    w=strip[n];im=Image.open(G+f'cs_{n}.webp').convert('RGBA');x=sum(w[:k]);c=im.crop((x,0,x+w[k],im.height));c=c.crop(c.getbbox());c=c.resize((round(c.width*h/250),round(c.height*h/250)),Image.LANCZOS);c.save(O+f'{n}_{k}.webp',quality=84,method=6)
for n in ['bear','otter','flamingo','penguin','tiger','cat','parrot','capybara','octopus','monkey']:
    pose(n,0);pose(n,2)
fr=re.findall(r"\{id:'(f_\w+)',name:'([^']+)',pow:'\w+',tag:'([^']+)',col:'([^']+)',desc:'((?:[^'\\]|\\.)*)'",src);assert len(fr)==16
for f in fr:pose(f[0],2,200)
b=re.findall(r"\{id:'\w+',name:(?:'([^']*)'|\"([^\"]*)\"),where:(?:'([^']*)'|\"([^\"]*)\"),bg:'bg_(\w+)'",src);assert len(b)==67
b=[(x[0] or x[1],x[2] or x[3],x[4]) for x in b]
pick=['maya','bali','bondi','borabora','waikiki','pier39','venicebeach','cancun','miami','rio','capetown','seychelles','maldives','dubai','telaviv','santorini','venice','brighton']
sel=[next(x for x in b if x[2]==p) for p in pick]
for n,w,i in sel:
    im=Image.open(G+f'bg_{i}.webp').convert('RGB');im.thumbnail((640,640));im.save(O+f'b_{i}.webp',quality=78,method=6)
im=Image.open(G+'bg_splash.webp').convert('RGB');print('splash',im.size);im.save(O+'sky.webp',quality=82,method=6)
im=Image.open(G+'logo.webp');print('logo',im.size);im.thumbnail((820,820));im.save(O+'logo.webp',quality=88)
for n in ['aw_main','u_star','u_coin','cup_rainbow','lcup_full','i_strawberry','i_mango','i_banana','i_kiwi','i_blueberry','i_orange','i_pineapple','i_watermelon']:
    shutil.copy(G+n+'.webp',O+n+'.webp')
print('aw',Image.open(G+'aw_main.webp').size)
for f in ['font_lilita','font_nunito700','font_nunito900']:shutil.copy(G+f+'.woff',O+f+'.woff')
Image.open('game/icon-512.png').convert('RGB').resize((192,192),Image.LANCZOS).save(O+'icon.png')
im=Image.open('branding/feature_graphic_1024x500.png').convert('RGB');im.save(O+'share.jpg',quality=86)
for s in ['p1','p2','p3','p4','p5','shop','souv','map']:
    im=Image.open(f'{sys.argv[1]}/{s}.png').convert('RGB').resize((1100,507),Image.LANCZOS);im.save(O+f's_{s}.webp',quality=82,method=6)
json.dump({'fruits':fr,'beaches':sel},open('site-src/data.json','w'),ensure_ascii=False,indent=0)
