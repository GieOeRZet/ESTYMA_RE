import sys,struct;sys.path.insert(0,'/home/user/estyma_re/tools')
from burner_full_cycle import *
sm=Sim();u=sm.e.uc
u.mem_write(0x20020f5b,bytes([1]));sm.run_estyma(2500)
sm.sdo_write(8194,3);sm.sdo_write(8453,1);sm.sdo_write(8292,3);sm.sdo_write(8195,65)
def tk(T=30,fl=1):
    sm.inject(0x756,b'\x05',1)
    sm.inject(0x2d6,struct.pack('<4H',raw(T*10),0,0,raw(100)))
    sm.inject(0x3d6,struct.pack('<4H',raw(300),0,raw(250),0))
    sm.inject(0x4d6,struct.pack('<4H',0,0,0,3000 if fl else 4500))
    sm.run_estyma(1000,maxins=4_000_000_000)
bt=int(sys.argv[1])
for _ in range(5): tk(30,0)
u.mem_write(BO+0x1cb,bytes([0]));u.mem_write(BO+0x11c,bytes([0]))
sm.sdo_write(10655,bt)
prev=-1
for t in range(1500):
    if t==200: u.mem_write(BO+0x15a,bytes([1]));print('poke 15a=1 at',t)
    tk(30,0)
    s=u.mem_read(BO+0x11c,1)[0];ty=u.mem_read(BO+0x1c4,1)[0];ac=sm.sdo_read(0x4008)
    if (s,ty,ac)!=prev: print('t',t,'stan',s,'typ1c4',ty,'aktywny',ac,'dm',sm.sdo_read(0x4007),'flag15a',u.mem_read(BO+0x15a,1)[0],'param10655',sm.sdo_read(10655),flush=True);prev=(s,ty,ac)
