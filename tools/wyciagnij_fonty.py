"""Eksport fontow TouchGFX (ConstFont) z FW2213TK.
Deskryptory 4-slowowe @0x08051920..: {RAM obj*, kerning*(0x080A5B3C+), glyphNodeArray*, pixelData*}.
GlyphNode (14 B): u32 dataOffset, u16 unicode, u8 w, u8 h, u8 top, i8 left, u8 advance, u8 0xFF, u16 0.
Piksele: A4 (4 bit alfa, ciasno upakowane wierszami, 0.5 B/px), nizszy nibble = pierwszy piksel (potwierdzone wizualnie).
Wyjscie: zasoby/fonty/font_N_hXX.png (arkusz) + fonty.tsv (glify)."""
import struct,sys
from PIL import Image,ImageDraw
D=open('/home/user/estyma_re/docs/FW2213TK.bin','rb').read();B=0x08010000
NIB=int(sys.argv[1]) if len(sys.argv)>1 else 0   # 0 = nizszy nibble pierwszy (potwierdzone wizualnie)
FONTS=[(1,0x8068218,0x8037978),(2,0x806dcd0,0x80319b4),(3,0x806eafc,0x8029490),(4,0x806f030,0x806d598),(5,0x8074730,0x8039e20),(6,0x807483c,0x802d90c)]
out='/home/user/estyma_re/zasoby/'
tsv=['font\tunicode\tznak\tszer\twys\ttop\tleft\tadvance\toffset\tbajty']
def glyphs(t):
    g=[];p=t;prev=0
    while True:
        off,uni,w,h,top,left,adv,fl,x=struct.unpack_from('<IHBBBbBBH',D,p-B)
        if fl!=0xff or x!=0: break
        g.append((off,uni,w,h,top,left,adv));p+=14
    return g
def pix(data,g,nxt):
    off,uni,w,h,top,left,adv=g
    n=(w*h+1)//2;b=D[data+off-B:data+off-B+n]
    px=[]
    for i in range(w*h):
        v=b[i//2];hi=(v>>4)&15;lo=v&15
        px.append((hi if (i%2==0)==bool(NIB) else lo)*17)
    return px
for fid,t,data in FONTS:
    G=[x for x in glyphs(t) if x[1]>=0x20]
    H=max(g[3] for g in G);asc=max(g[4] for g in G)
    cell=(max(g[2] for g in G)+6,H+10)
    cols=24;rows=(len(G)+cols-1)//cols
    sheet=Image.new('RGB',(cols*cell[0]*2,rows*cell[1]*2),(30,30,38))
    for i,g in enumerate(G):
        off,uni,w,h,top,left,adv=g
        nb=(w*h+1)//2
        tsv.append('%d\t%#x\t%s\t%d\t%d\t%d\t%d\t%d\t%#x\t%d'%(fid,uni,chr(uni) if uni>=0x20 else '',w,h,top,left,adv,off,nb))
        if not w*h: continue
        im=Image.new('L',(w,h));im.putdata(pix(data,g,None))
        im=im.resize((w*2,h*2),Image.NEAREST)
        x=(i%cols)*cell[0]*2+4;y=(i//cols)*cell[1]*2+4
        sheet.paste(Image.merge('RGB',(im,im,im)),(x,y))
    sheet.save(out+'fonty/font_%d_h%d.png'%(fid,H))
    print('font',fid,'glifow',len(G),'h',H,'dane',hex(data),'zakres',hex(G[0][1]),hex(G[-1][1]),'koniec danych',hex(data+G[-1][0]+(G[-1][2]*G[-1][3]+1)//2))
open(out+'fonty.tsv','w').write('\n'.join(tsv)+'\n')
