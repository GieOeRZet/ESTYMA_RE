"""Runda 72: CWU i bufor skonfigurowane jednoczesnie - ktore wyjscie dostaje pompa CWU, a ktore pompa bufora."""
import sys,struct;sys.path.insert(0,'/home/user/estyma_re/tools')
from burner_full_cycle import *
sm=Sim();u=sm.e.uc
u.mem_write(0x20020f5b,bytes([1]));sm.run_estyma(2500)
for p,v in ((0x2107,1),(0x2106,1),(0x2014,1),(0x2105,1),(8194,2),(8195,65)): sm.sdo_write(p,v)
last={};n0=0
for cwu,top in [(50,70)]*5+[(50,40)]*7+[(50,70)]*14:
    for n in (0x56,0x45,0x40,0x7e,0x7d): sm.inject(0x700+n,b'\x05',1)
    sm.inject(0x2d6,struct.pack('<4H',raw(700),0,0,raw(100)))
    sm.inject(0x3d6,struct.pack('<4H',raw(cwu*10),0,raw(250),0))
    sm.inject(0x4d6,struct.pack('<4H',0,0,0,4500))
    sm.inject(0x2c5,struct.pack('<4H',raw(top*10),raw(top*10),raw(300),2500))
    sm.inject(0x3c5,struct.pack('<4H',raw(350),2500,2500,2500))
    sm.inject(0x4c5,struct.pack('<4H',2500,raw(300),2500,2500))
    sm.run_estyma(1000,maxins=4_000_000_000)
    fr={}
    for _,i,d,dat in sm.frames[n0:]:
        if 0x200<=i<0x600 and i not in (0x201,0x356,0x456,0x556): fr[hex(i)]=bytes(dat[:3]).hex()
    n0=len(sm.frames);ch={k:v for k,v in fr.items() if last.get(k)!=v};last.update(fr)
    print((cwu,top),'pompaCWU',sm.sdo_read(0x2278),'HWneed',sm.sdo_read(0x2111),'pompaBuf',u.mem_read(0x20022138,1)[0],'lad',u.mem_read(0x200220f8,1)[0],ch,flush=True)
