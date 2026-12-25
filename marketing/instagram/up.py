# enlarge the game's cartoon art cleanly: Lanczos on premultiplied colour, then a gentle edge sharpen
import cv2,numpy as np,re,glob,os
G='/home/claude/qsmastershake/game/a/';O='/home/claude/ig/up/'
src=open('/home/claude/qsmastershake/game/index.html',encoding='utf8').read()
strip={k:list(map(int,v.split(','))) for k,v in re.findall(r'"?(\w+)"?:\[(\d+,\s*\d+,\s*\d+)\]',src[src.index('const CSTRIP={'):][:9000])}
def big(im,z,sh=.55):
    im=im.astype(np.float32)
    if im.shape[2]==4:
        a=im[:,:,3:]/255;im[:,:,:3]*=a
    h,w=im.shape[:2];o=cv2.resize(im,(round(w*z),round(h*z)),interpolation=cv2.INTER_LANCZOS4)
    b=cv2.GaussianBlur(o,(0,0),z*.8);d=(o-b)*sh*2
    if o.shape[2]==4:
        k=int(z*3)|1;d*=cv2.GaussianBlur(cv2.erode(o[:,:,3],np.ones((k,k)))/255,(0,0),z)[:,:,None]
    o=np.clip(o+d,0,255)
    if o.shape[2]==4:
        a=np.clip((o[:,:,3:]/255-.5)*1.5+.5,0,1);m=np.maximum(o[:,:,3:]/255,1e-3);o[:,:,:3]=np.clip(o[:,:,:3]/m,0,255);o[:,:,3:]=a*255
    return o.astype(np.uint8)
def rd(f):
    im=cv2.imread(f,cv2.IMREAD_UNCHANGED)
    if im.shape[2]==4:
        b,g,r=[im[:,:,k].astype(int) for k in range(3)];edge=cv2.dilate((im[:,:,3]<250).astype(np.uint8),np.ones((5,5)))>0
        bad=edge&(r>g+28)&(b>g+28);im[bad,:3]=(24,38,62)
    return im
def crop(im):
    ys,xs=np.where(im[:,:,3]>8);return im[ys.min():ys.max()+1,xs.min():xs.max()+1]
for n in ['tiger','bear','koala2','flamingo','otter','capybara','parrot','cat','penguin','fox','monkey','surfer','shirt','sunnies','beard','bunny','sheep','panda','redpanda','f_strawberry','f_pineapple','f_dragon','f_watermelon','f_mango','f_cherry','f_coconut','f_blueberry']:
    if n not in strip:print('no',n);continue
    w=strip[n];im=rd(G+f'cs_{n}.webp')
    for k in (0,1,2):x=sum(w[:k]);cv2.imwrite(O+f'{n}_{k}.png',big(crop(im[:,x:x+w[k]].copy()),2.4))
for f in glob.glob(G+'cup_sig_*.webp')+[G+f'cup_{c}.webp' for c in ('red','orange','mint','purple')]:cv2.imwrite(O+os.path.basename(f)[:-5]+'.png',big(crop(rd(f)),2.2))
for f in glob.glob(G+'i_*.webp')+glob.glob(G+'badge_*.webp')+glob.glob(G+'ps_*.webp')+[G+f'blend_{x}.webp' for x in ('empty','run','full')]+[G+'sign_chalk.webp']:
    im=rd(f)
    if im.shape[2]==4:cv2.imwrite(O+os.path.basename(f)[:-5]+'.png',big(im,2))
for i in [18,12,23,20,16,7,9,14,22,17,21,5]:
    im=rd(f'/home/claude/keep/a/bls_{i}.webp') if os.path.exists(f'/home/claude/keep/a/bls_{i}.webp') else rd(f'/home/claude/qsmastershake/site/a/bls_{i}.webp');w=im.shape[1]//3
    for k in (0,1,2):cv2.imwrite(O+f'bl{i}_{k}.png',big(im[:,k*w:(k+1)*w].copy(),2.2))
for b in ['maya','bali','rio','santorini','borabora','waikiki','venicebeach','seychelles','halong','dubai','venice','capetown','cancun','map','load','bondi','telaviv','whitehaven','pier39','miami']:
    im=cv2.imread(G+f'bg_{b}.webp');cv2.imwrite(O+f'bg_{b}.jpg',big(im,2.5,.4),[1,90])
print(len(os.listdir(O)),im.shape)
