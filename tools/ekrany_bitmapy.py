"""Dla widoku (instancja idx0): baseline + kazdy parametr z ekrany_wiazania.json ustawiany na kilka wartosci -> nowe bitmapy (odczyt tablicy BitmapData).
Wyjscie /tmp/cr/o/bm_<idx+1>.json {param:{wartosc:[nowe id bitmap]}}. Uzycie: ekrany_bitmapy.py <idx0...>"""
import sys,json,struct,csv,collections;sys.path.insert(0,'/home/user/estyma_re/tools')
from menucrawl import *
from unicorn import UC_HOOK_MEM_READ
E_=json.load(open('/home/user/estyma_re/docs/ekrany_statyczne.json'))
BW=json.load(open('/home/user/estyma_re/docs/ekrany_wiazania.json'))
MAXV={int(r['id']):(r['max'],r['type']) for r in csv.DictReader(open('/home/user/estyma_re/docs/parametry.csv'))}
T=0x8064450;bm=[]
c=Crawl({"8454":0},400,7,False);g=c.g
g.u.hook_add(UC_HOOK_MEM_READ,lambda uc,t,ad,sz,v,ud:bm.append((ad-T)//20),begin=T,end=T+188*20-1)
g.tap(0,0,down=0,after=1);root=g.snap();APP=0x20020784
def render(idx,pokes):
    gt=E_[idx]['goto'][0];g.restore(root);bm.clear()
    for p,v in pokes.items():
        try: c.poke(int(p),v)
        except Exception: pass
    g.u.mem_write(0x20020894,struct.pack('<4I',0x809f848,APP,gt|1,0));g.u.mem_write(0x20020890,struct.pack('<I',0x20020894))
    g.run(8_000_000);g.settle2();g.run(4_000_000);g.settle2();return set(bm)
for idx in map(int,sys.argv[1:]):
    key=str(idx+1)
    if key not in BW: key=None
    base=render(idx,{});out={'base':sorted(base)};print('VIEW',idx+1,'base',len(base),flush=True)
    params=BW.get(str(idx+1),[])
    for p in params:
        if p in(5,): continue
        try: mx=int(MAXV.get(p,('1','u8'))[0])
        except: mx=1
        vals=sorted({v for v in (1,2,3,mx if 0<mx<=1000 else 100) if v<=max(mx,1) or mx<=0})
        for v in vals:
            s=render(idx,{p:v});new=sorted(s-base)
            if new: out.setdefault(str(p),{})[str(v)]=new;print(' param',p,'=',v,'nowe bm',new,flush=True)
    json.dump(out,open('/tmp/cr/o/bm_%d.json'%(idx+1),'w'))
