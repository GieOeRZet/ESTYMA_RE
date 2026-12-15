"""Jeden boot; dla param pid i listy wartosci -> teksty ekranu (instancja idx). Uzycie: ekrany_stany.py <pid> <idx0> v1,v2,... [pid2=val,...baza]"""
import sys,json,collections,struct;sys.path.insert(0,'/home/user/estyma_re/tools')
from menucrawl import *
E_=json.load(open('/home/user/estyma_re/docs/ekrany_statyczne.json'))
pid=int(sys.argv[1]);idx=int(sys.argv[2]);vals=[int(x) for x in sys.argv[3].split(',')]
base=json.loads(sys.argv[4]) if len(sys.argv)>4 else {}
c=Crawl({"8454":0},400,7,False);g=c.g
g.tap(0,0,down=0,after=1);root=g.snap();APP=0x20020784;gt=E_[idx]['goto'][0]
import tekstyUI
S=getattr(tekstyUI,'S',None)
res={}
for v in vals:
    g.restore(root)
    for k,x in base.items(): c.poke(int(k),x)
    c.poke(pid,v);g.drawn.clear()
    g.u.mem_write(0x20020894,struct.pack('<4I',0x809f848,APP,gt|1,0));g.u.mem_write(0x20020890,struct.pack('<I',0x20020894))
    g.run(8_000_000);g.settle2();g.run(8_000_000);g.settle2()
    key=sorted(k for k in collections.Counter(g.drawn) if not isph(k))
    res[v]=key;print(v,key,[S[k] if S and k<len(S) else '?' for k in key if k not in(0,1,2,5,10,36,37,213)],flush=True)
