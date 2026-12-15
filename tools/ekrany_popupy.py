"""Dla instancji (jump) tapuje siatke CAND; raportuje otwarte okna/popupy (nowe teksty) + zmiany parametrow. Zapis: /tmp/cr/o/pop_<idx>.json + png.
Uzycie: ekrany_popupy.py <idx0> [cfgjson]"""
import sys,json,collections,struct;sys.path.insert(0,'/home/user/estyma_re/tools')
from menucrawl import *
E_=json.load(open('/home/user/estyma_re/docs/ekrany_statyczne.json'))
idx=int(sys.argv[1]);cfg=json.loads(sys.argv[2]) if len(sys.argv)>2 else {"8454":0}
c=Crawl(cfg,400,7,False);g=c.g
g.tap(0,0,down=0,after=1);root=g.snap();APP=0x20020784;gt=E_[idx]['goto'][0]
g.restore(root)
g.u.mem_write(0x20020894,struct.pack('<4I',0x809f848,APP,gt|1,0));g.u.mem_write(0x20020890,struct.pack('<I',0x20020894))
g.run(8_000_000);g.settle2();g.run(8_000_000);g.settle2()
sn=g.snap();bl=c.baseline(sn);key=c.key(bl);print('BASE',idx+1,key,flush=True)
out=[]
for pos in CAND:
    g.restore(sn);b=read_all(g.u)
    cnt=c.act(*pos);k2=c.key(cnt);a=read_all(g.u)
    d={hex(k):v for k,v in a.items() if v!=b.get(k)}
    new=sorted(set(k2)-set(key))
    if new or d:
        png='/tmp/cr/o/pop_%d_%d_%d.png'%(idx+1,pos[0],pos[1]);g.png(png,0xc0000000)
        out.append(dict(tap=pos,new=new,params=d,png=png));print(pos,new,d,flush=True)
json.dump(dict(base=key,hits=out),open('/tmp/cr/o/pop_%d.json'%(idx+1),'w'))
