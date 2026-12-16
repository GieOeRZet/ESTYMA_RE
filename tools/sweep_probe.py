"""Runda 67: tryb kominiarza 0x3750 – zachowanie zadanej, mocy, pomp, czas trwania (pole 0x20021108)."""
import sys,struct,os;sys.path.insert(0,'/home/user/estyma_re/tools')
from burner_full_cycle import *
sm=Sim();u=sm.e.uc
u.mem_write(0x20020f5b,bytes([1]));sm.run_estyma(2500)
sm.sdo_write(8194,3);sm.sdo_write(8453,1);sm.sdo_write(8292,3);sm.sdo_write(8195,65)
def tk(T=30,fl=1):
    sm.inject(0x756,b'\x05',1)
    sm.inject(0x2d6,struct.pack('<4H',raw(int(T*10)),0,0,raw(100)))
    sm.inject(0x3d6,struct.pack('<4H',raw(300),0,raw(250),0))
    sm.inject(0x4d6,struct.pack('<4H',0,0,0,3000 if fl else 4500))
    sm.run_estyma(1000,maxins=4_000_000_000)
for _ in range(5): tk(30,0)
u.mem_write(BO+0x1cb,bytes([0]));u.mem_write(BO+0x11c,bytes([0]))
N=int(sys.argv[1]);TS=int(sys.argv[2]);T=float(sys.argv[3])
prev=None;n0=0;last={}
for t in range(N):
    if t==TS: sm.sdo_write(0x3750,1)
    tk(T,t>=450)
    m=u.mem_read(0x20021104,6)
    r=(u.mem_read(BO+0x11c,1)[0],m[0],struct.unpack('<H',m[4:6])[0],sm.sdo_read(0x2004),sm.sdo_read(0x4005),sm.sdo_read(0x2277))
    fr={}
    for _,i,d,dat in sm.frames[n0:]:
        if i in (0x256,0x240,0x27d,0x245): fr[hex(i)]=bytes(dat[:3]).hex()
    n0=len(sm.frames);ch={k:v for k,v in fr.items() if last.get(k)!=v};last.update(fr)
    if r!=prev or ch: print(t,'stan,sweep,licz,Z,moc,pompaK=',r,ch,flush=True)
    prev=r
