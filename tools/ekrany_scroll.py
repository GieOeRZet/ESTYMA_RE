"""Jump do widoku, potem kolejne swipe w gore; zapis tekstow na kazdym offsecie az hash FB sie nie zmieni. Uzycie: ekrany_scroll.py <cfgjson> <idx0...>"""
import sys,json,struct;sys.path.insert(0,'/home/user/estyma_re/tools')
from menucrawl import *
import tekstyUI as T;P=T.S[5]
E_=json.load(open('/home/user/estyma_re/docs/ekrany_statyczne.json'))
cfg=json.loads(sys.argv[1]);c=Crawl(cfg,400,7,False);g=c.g
g.tap(0,0,down=0,after=1);root=g.snap();APP=0x20020784
for idx in map(int,sys.argv[2:]):
    gt=E_[idx]['goto'][0];g.restore(root)
    g.u.mem_write(0x20020894,struct.pack('<4I',0x809f848,APP,gt|1,0));g.u.mem_write(0x20020890,struct.pack('<I',0x20020894))
    g.run(8_000_000);g.settle2();g.run(8_000_000);g.settle2()
    seen=[];last=None
    for s in range(8):
        g.drawn.clear()
        if s: g.swipe(240,230,240,60,steps=6,chunk=2_000_000,after=2);g.settle2();g.run(4_000_000);g.settle2()
        else: g.run(2_000_000)
        h=g.fbhash()
        if h==last: break
        last=h;ids=sorted(k for k in set(g.drawn) if not isph(k))
        g.png('/tmp/cr/o/sc_%d_%d.png'%(idx+1,s),0xc0000000);seen.append(ids)
        print(idx+1,'offset',s,'fb',h,[P[t][:22] for t in ids if t not in(0,1,2,5,10,36,37,213)][:14],flush=True)
