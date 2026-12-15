"""Dla kazdego z 18 widokow (jump-render goto) zbiera ID parametrow czytanych przez GUI w oknie rysowania (hook odczytu RAM parametrow).
Wynik: docs/ekrany_wiazania.json {widok(instancja): [id parametrow]}"""
import sys,json,collections,struct,csv;sys.path.insert(0,'/home/user/estyma_re/tools')
from menucrawl import *
from unicorn import UC_HOOK_MEM_READ
E=json.load(open('/home/user/estyma_re/docs/ekrany_statyczne.json'))
PR={}
for r in csv.DictReader(open('/home/user/estyma_re/docs/parametry.csv')):
    try: PR[int(r['ram'],16)]=int(r['id'])
    except: pass
PR={a:i for a,i in PR.items() if 0x20000000<=a<0x20040000}
lo,hi=min(PR),max(PR)+8
print(hex(lo),hex(hi))
cfgf=sys.argv[1] if len(sys.argv)>1 else '-'
cfg=json.load(open(cfgf)) if cfgf!='-' else None
c=Crawl(cfg,400,7,False);g=c.g
rd=collections.Counter()
for a in PR: g.u.hook_add(UC_HOOK_MEM_READ,lambda uc,t,ad,sz,v,ud:rd.update([ad]),begin=a,end=a+3)
g.tap(0,0,down=0,after=1);root=g.snap();APP=0x20020784
g.restore(root);g.tap(35,250,down=4,after=3);g.settle2()
seen={};out={}
for i,e in enumerate(E):
    if e['view_ctor'] in seen: continue
    seen[e['view_ctor']]=i;gt=e['goto'][0]
    g.restore(root);rd.clear()
    g.u.mem_write(0x20020894,struct.pack('<4I',0x809f848,APP,gt|1,0));g.u.mem_write(0x20020890,struct.pack('<I',0x20020894))
    g.run(8_000_000);g.settle2()
    ids=sorted({PR[a] for a in rd if a in PR})
    out[i+1]=ids;print(i+1,hex(e['view_ctor']),len(ids),ids[:30],flush=True)
json.dump(out,open('/home/user/estyma_re/docs/ekrany_wiazania.json','w'))
