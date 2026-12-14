"""Pelny fuzz odbioru: ID 0..0x7FF x wzorce danych -> zmiany RAM (adres, stare, nowe) + ramki TX. Wynik: docs/rx_fuzz.json"""
import sys,json,time;sys.path.insert(0,'/home/user/estyma_re/tools')
from fuzz_rx import *
import objmap
e,_=boot();snap=snapshot(e);fr=[];attach(e,fr);P=load_params()
objs=objmap.objects()
def owner(a):
    for lit,h in objs:
        if lit<=a<lit+0x170: return (lit,h)
    return None
pats={'seq':bytes([0x11,0x22,0x33,0x44,0x55,0x66,0x77,0x88]),'ff':b'\xff'*8,'zero':b'\0'*8,'one':bytes([1,2,3,4,5,6,7,8])}
res={};t=time.time()
for fid in range(0,0x800):
    for pn,pat in pats.items():
        restore(e,snap);fr.clear();before=e.rd(0x20000000,0x40000)
        err=inject(e,fid,pat,8,maxins=400000)
        after=e.rd(0x20000000,0x40000)
        d=[x for x in diff(before,after) if not (0x20013000<=x[0]<0x20014000)]
        if (d or fr):
            res.setdefault(hex(fid),{})[pn]={'tx':[fmt(f) for f in fr[:6]],'chg':[(hex(a),o.hex(),n.hex()) for a,o,n in d[:40]]}
json.dump(res,open('/home/user/estyma_re/docs/rx_fuzz.json','w'))
print(len(res),round(time.time()-t))
print(sorted(res)[:200])
