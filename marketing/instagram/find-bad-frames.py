import cv2,sys,glob,json,numpy as np
from scipy.ndimage import label
def load(src):
    if src.endswith('.mp4'):
        c=cv2.VideoCapture(src);o=[]
        while 1:
            k,f=c.read()
            if not k:break
            h,w=f.shape[:2];o.append(cv2.resize(f,(240,round(240*h/w)),interpolation=cv2.INTER_AREA))
        return np.array(o)
    return np.array([cv2.resize(cv2.imread(f,cv2.IMREAD_REDUCED_COLOR_4),(240,111 if 'rp' in src else 180),interpolation=cv2.INTER_AREA) for f in sorted(glob.glob(src+'/*.jpg'))])
for s in sys.argv[1:]:
    a=load(s).astype(np.int16);n=len(a);bad=[]
    for i in range(n):
        ix=[j for j in range(i-4,i+5) if 0<=j<n and j!=i]
        m=np.median(a[ix],0); d=np.abs(a[i]-m).max(2)>45
        d=cv2.morphologyEx(d.astype(np.uint8),cv2.MORPH_OPEN,np.ones((13,13),np.uint8))
        r=d.mean()
        if r>.025: bad.append((i,round(float(r),3)))
    print(s.split('/')[-1],n,'bad',len(bad),bad[:70])
