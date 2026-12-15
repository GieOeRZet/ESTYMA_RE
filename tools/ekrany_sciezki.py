"""Celowane sciezki: jump do widoku idx0, potem kroki [['tap',x,y],['swipe',n],['run']] z hookiem BitmapData po kazdym kroku.
Uzycie: ekrany_sciezki.py <nazwa> <cfgjson> <idx0> '<kroki json>'  -> /tmp/cr/o/sc_<nazwa>.json {krok:[bitmapy nowe wzgl. wczesniejszych]} + png"""
import sys,json,struct;sys.path.insert(0,'/home/user/estyma_re/tools')
from menucrawl import *
from unicorn import UC_HOOK_MEM_READ
nm=sys.argv[1];cfg=json.loads(sys.argv[2]);idx=int(sys.argv[3]);steps=json.loads(sys.argv[4])
E_=json.load(open('/home/user/estyma_re/docs/ekrany_statyczne.json'))
c=Crawl(cfg,400,7,False);g=c.g;T=0x8064450;cur=[]
g.u.hook_add(UC_HOOK_MEM_READ,lambda uc,t,ad,sz,v,ud:cur.append((ad-T)//20),begin=T,end=T+188*20-1)
g.tap(0,0,down=0,after=1);root=g.snap();APP=0x20020784;gt=E_[idx]['goto'][0];g.restore(root)
g.u.mem_write(0x20020894,struct.pack('<4I',0x809f848,APP,gt|1,0));g.u.mem_write(0x20020890,struct.pack('<I',0x20020894))
g.run(8_000_000);g.settle2();g.run(4_000_000);g.settle2()
seen=set(cur);out={'start':sorted(seen)};print('start',len(seen),flush=True)
for n,s in enumerate(steps):
    cur.clear()
    if s[0]=='tap': g.tap(s[1],s[2],down=4,after=3);g.settle2()
    elif s[0]=='swipe':
        for k in range(s[1]): g.swipe(240,230,240,60,steps=6,chunk=2_000_000,after=2);g.settle2()
    g.run(3_000_000);g.settle2()
    new=sorted(set(cur)-seen);seen|=set(cur);out['%d:%s'%(n,s)]=new
    g.png('/tmp/cr/o/sc_%s_%d.png'%(nm,n),0xc0000000);print(n,s,'nowe',new,flush=True)
json.dump(out,open('/tmp/cr/o/sc_%s.json'%nm,'w'))
