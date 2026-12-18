import glob,os,numpy as np
from PIL import Image
D="/mnt/user-data/uploads/LES VINS DE MANO/Photos/"
a=Image.open(glob.glob(D+'*tout_beau*')[0]).convert('RGB'); b=Image.open(glob.glob(D+'*chainon*')[0]).convert('RGB')
# unités = carte ramenée à 1624 de large
k=b.width/1624; X0,Y0,X1,Y1=330,150,1330,1150
c=b.crop((round(X0*k),round(Y0*k),round(X1*k),round(Y1*k)))
def fondu(im,m):
    w,h=im.size; x=np.minimum(np.arange(w),np.arange(w)[::-1])/(m*w); y=np.minimum(np.arange(h),np.arange(h)[::-1])/(m*h)
    al=np.clip(np.minimum.outer(y,x),0,1); al=al*al*(3-2*al); o=im.convert('RGBA'); o.putalpha(Image.fromarray((al*255).astype(np.uint8))); return o
m=6; ka=a.width/1624; a=a.crop((round(m*ka),round(m*ka),a.width-round(m*ka),a.height-round(m*ka)))
for suf,wa,wb in(('',1900,2036),('-s',1200,1300)):
    i=a.resize((wa,round(a.height*wa/a.width)),Image.LANCZOS); i.save(f'site/img/terroirs{suf}.webp',quality=72,method=6)
    j=fondu(c.resize((wb,wb),Image.LANCZOS),.12); j.save(f'site/img/chainon{suf}.webp',quality=74,method=6,alpha_quality=80)
    print(i.size,j.size,os.path.getsize(f'site/img/terroirs{suf}.webp')//1024,os.path.getsize(f'site/img/chainon{suf}.webp')//1024)
