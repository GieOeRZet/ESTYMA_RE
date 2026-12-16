"""Wyjscie pompy/zaworu bufora: kociol goracy, bufor zimny vs goracy; porownanie wszystkich RPDO 0x200-0x5FF i parametrow pomp."""
import sys,struct;sys.path.insert(0,'/home/user/estyma_re/tools')
from burner_full_cycle import *
def run(Tk,top,cfg):
    sm=Sim();u=sm.e.uc
    u.mem_write(0x20020f5b,bytes([1]));sm.run_estyma(2500)
    for p,v in cfg: sm.sdo_write(p,v)
    L={}
    for k in range(60):
        for n in (0x56,0x45): sm.inject(0x700+n,b'\x05',1)
        sm.inject(0x2d6,struct.pack('<4H',raw(Tk*10),0,0,raw(100)))
        sm.inject(0x3d6,struct.pack('<4H',raw(300),0,raw(250),0))
        sm.inject(0x4d6,struct.pack('<4H',0,0,0,4500))
        sm.inject(0x2c5,struct.pack('<4H',raw(top*10),raw(top*10),raw((top-15)*10),2500))
        sm.inject(0x3c5,struct.pack('<4H',raw((top-8)*10),2500,2500,2500))
        sm.inject(0x4c5,struct.pack('<4H',2500,raw((top-15)*10),2500,2500))
        sm.frames.clear();sm.run_estyma(1000,maxins=4_000_000_000)
        if k>=40:
            for (ts,fid,dlc,d) in sm.frames:
                if 0x200<=fid<0x600: L.setdefault(hex(fid),set()).add(bytes(d[:dlc]).hex())
    P={hex(p):sm.sdo_read(p) for p in (0x2004,0x2211,0x2112,0x3174,0x2277,0x2278,0x2299,0x22fd,0x2007)}
    return L,P,u.mem_read(BO+0x11c,1)[0]
import os
cfg=[(0x2107,1),(0x2105,1),(8194,int(os.environ.get('PROG','3'))),(8195,65),(0x2005,1)]
import json
res={}
for name,Tk,top in (('kociol80_bufor30',80,30),('kociol80_bufor85',80,85),('kociol40_bufor30',40,30),('kociol40_bufor85',40,85)):
    L,P,st=run(Tk,top,cfg);res[name]=(L,P,st)
    print(name,'stan',st,P,flush=True)
ids=sorted(set().union(*[set(r[0]) for r in res.values()]))
for i in ids:
    vals=[sorted(res[n][0].get(i,[])) for n in res]
    if len(set(map(tuple,vals)))>1: print(i,[ (n,v) for n,v in zip(res,vals)])
