import sys,json,struct;sys.path.insert(0,'/home/user/estyma_re/tools')
from menucrawl import *
import tekstyUI as T;P=T.S[5]
E_=json.load(open('/home/user/estyma_re/docs/ekrany_statyczne.json'))
cfg={"8453":1,"8454":1,"8455":1,"8456":1,"13580":1,"13594":3,"13605":1}
c=Crawl(cfg,400,7,False);g=c.g;g.tap(0,0,down=0,after=1);root=g.snap();APP=0x20020784;gt=E_[1]['goto'][0]
g.restore(root)
g.u.mem_write(0x20020894,struct.pack('<4I',0x809f848,APP,gt|1,0));g.u.mem_write(0x20020890,struct.pack('<I',0x20020894))
g.run(8_000_000);g.settle2();g.run(8_000_000);g.settle2()
for k in range(3): g.swipe(240,230,240,60,steps=6,chunk=2_000_000,after=2);g.settle2();g.run(4_000_000);g.settle2()
sn=g.snap();g.png('/tmp/cr/o/mk_base.png',0xc0000000)
g.restore(sn);g.drawn.clear();g.run(2_000_000);base=set(k for k in g.drawn if not isph(k))
for pos in [(200,75),(200,125),(200,175),(200,225),(200,250)]:
    g.restore(sn);cnt=c.act(*pos);ids=set(c.key(cnt))
    g.png('/tmp/cr/o/mk_%d.png'%pos[1],0xc0000000)
    print(pos,[P[t][:26] for t in sorted(ids-base)][:14],flush=True)
