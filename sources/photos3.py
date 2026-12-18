from PIL import Image
import os
def save(im,n,w,q=80):
    for suf,ww in(('',w),('-s',800)):
        i=im.copy(); i.thumbnail((ww,9999),Image.LANCZOS); i.save(f'site/img/{n}{suf}.webp',quality=q,method=6)
    print(n,im.size,os.path.getsize(f'site/img/{n}.webp')//1024)
def c(i,l=0,t=0,r=1,b=1):
    im=Image.open(f'n/{i}.jpg'); W,H=im.size; return im.crop((int(l*W),int(t*H),int(r*W),int(b*H)))
save(c(3),'domaine',1440,84)
save(c(0,0,.28,1,.95),'vendange-rang',1440)
save(c(2,0,.36,1,1),'tshirts',1200,84)
save(c(4),'tracteur-vert',1440)
save(c(5),'grappe',1440)
save(c(7,0,.115,1,1),'rang-saone',1536,76)
save(c(8,0,.22,1,1),'caisse-pleine',2048)
save(c(1,0,.2,1,.95),'caisse-matin',1440)
