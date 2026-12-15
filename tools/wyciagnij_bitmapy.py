"""Eksport bitmap TouchGFX z FW2213TK: tablica BitmapData @0x08064450 (188 wpisow x 20 B):
 {data*, extraData* (A8 alfa lub 0), szer|wys<<16 (u32), solidRect/pakowane, szer|wys}.
Pikseli RGB565 LE (2 B/px), alfa A8 (1 B/px) - ustalone z roznic adresow sasiednich wskaznikow (wszystkie 188: 2.0 B/px).
Wyjscie: zasoby/bitmapy/bmp_NNN_WxH.png + zasoby/bitmapy.tsv + zasoby/arkusz_bitmap.png"""
import struct,sys
from PIL import Image,ImageDraw
D=open('/home/user/estyma_re/docs/FW2213TK.bin','rb').read();B=0x08010000
A0=0x8064450;N=188
E=[struct.unpack_from('<5I',D,A0-B+20*i) for i in range(N)]
ptrs=sorted({p for e in E for p in (e[0],e[1]) if p});nxt=dict(zip(ptrs,ptrs[1:]+[B+len(D)]))
out='/home/user/estyma_re/zasoby/'
tsv=['id\tdata\textra\tszer\twys\talfa\tpiksele_B\twspolne_z']
imgs=[];seen={}
for i,e in enumerate(E):
    w,h=e[2]&0xFFFF,e[2]>>16
    px=D[e[0]-B:e[0]-B+w*h*2]
    im=Image.new('RGBA',(w,h))
    P=im.load()
    al=D[e[1]-B:e[1]-B+w*h] if e[1] else None
    for k in range(w*h):
        v=px[2*k]|px[2*k+1]<<8
        r=(v>>11)&31;g=(v>>5)&63;b=v&31
        P[k%w,k//w]=((r<<3)|(r>>2),(g<<2)|(g>>4),(b<<3)|(b>>2),al[k] if al else 255)
    key=(e[0],e[1],w,h);dup=seen.get(key,'');seen.setdefault(key,i)
    im.save(out+'bitmapy/bmp_%03d_%dx%d.png'%(i,w,h))
    tsv.append('%d\t%#x\t%#x\t%d\t%d\t%s\t%d\t%s'%(i,e[0],e[1],w,h,'A8' if al else '-',w*h*2,dup))
    imgs.append(im)
open(out+'bitmapy.tsv','w').write('\n'.join(tsv)+'\n')
# arkusz: siatka 12 kolumn, podpis = id
cw=max(min(im.width,280) for im in imgs)+8;ch=0
cols=10;rowsh=[]
for r in range(0,N,cols): rowsh.append(max(min(im.height,160) for im in imgs[r:r+cols])+18)
sheet=Image.new('RGB',(cols*cw,sum(rowsh)),(40,40,48));d=ImageDraw.Draw(sheet);y=0
for ri,r in enumerate(range(0,N,cols)):
    for c,im in enumerate(imgs[r:r+cols]):
        t=im.copy();t.thumbnail((cw-8,160));x=c*cw+4
        bg=Image.new('RGB',t.size,(40,40,48));bg.paste(t,mask=t.split()[3]);sheet.paste(bg,(x,y+14));d.text((x,y),str(r+c),fill=(255,255,0))
    y+=rowsh[ri]
sheet.save(out+'arkusz_bitmap.png');print('OK',N,sheet.size)
