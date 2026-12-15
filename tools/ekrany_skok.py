"""Render ekranu przez bezposrednie wywolanie goto...Impl (r0=FrontendApplication 0x20020784) zamiast sekwencji dotkniec.
Uzycie: ekrany_skok.py <cfg.json|-> <out.json> [indeksy goto ...]  -> zapis zrzutow /tmp/cr/skok/<cfgname>_<n>.png"""
import sys,json,collections,os,zlib;sys.path.insert(0,'/home/user/estyma_re/tools')
from menucrawl import *
from unicorn import UC_HOOK_MEM_READ,UC_HOOK_CODE
E=json.load(open('/home/user/estyma_re/docs/ekrany_statyczne.json'))
VIEW={e['view_ctor']:i for i,e in enumerate(E)}
T=0x8064450;N=188
cfgf=sys.argv[1];outf=sys.argv[2];sel=[int(x) for x in sys.argv[3:]]
cfg=json.load(open(cfgf)) if cfgf!='-' else None
cname=os.path.basename(cfgf).replace('.json','') if cfgf!='-' else 'domyslna'
os.makedirs('/tmp/cr/skok',exist_ok=True)
c=Crawl(cfg,400,7,False);g=c.g
bm=[];vh=[]
g.u.hook_add(UC_HOOK_MEM_READ,lambda uc,a,ad,sz,v,ud:bm.append((ad-T)//20),begin=T,end=T+N*20-1)
for v in VIEW: g.u.hook_add(UC_HOOK_CODE,lambda uc,a,sz,ud:vh.append(VIEW[a&~1]),begin=v,end=v+1)
g.tap(0,0,down=0,after=1);root=g.snap()
APP=0x20020784
# weryfikacja: render po dotknieciu main>(35,250) (instancja 3)
g.restore(root);g.tap(35,250,down=4,after=3);g.settle2();print('TAP main>(35,250) fb',g.fbhash())
res=[]
for i,e in enumerate(E):
    if sel and i not in sel: continue
    for gt in e['goto']:
        g.restore(root);bm.clear();vh.clear();g.drawn.clear()
        g.u.mem_write(0x20020894,struct.pack('<4I',0x809f848,APP,gt|1,0));g.u.mem_write(0x20020890,struct.pack('<I',0x20020894))
        g.run(8_000_000);g.settle2()
        for _ in range(int(os.environ.get('EXTRA','0'))): g.run(8_000_000);g.settle2()
        dr=collections.Counter(g.drawn);key=sorted(k for k in dr if not isph(k))
        h=g.fbhash();g.png('/tmp/cr/skok/%s_%02d.png'%(cname,i+1),0xc0000000)
        res.append(dict(idx=i+1,goto=hex(gt),view=hex(e['view_ctor']),views_built=sorted(set(vh)),text_ids=key,bitmaps=sorted(set(bm)),fb=h))
        print(cname,i+1,hex(gt),'built',sorted(set(vh)),'texts',key[:6],'bm',len(set(bm)),'fb',h,flush=True)
json.dump(res,open(outf,'w'),ensure_ascii=False)
