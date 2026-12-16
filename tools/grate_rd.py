import sys,struct;sys.path.insert(0,'/home/user/estyma_re/tools')
from burner_full_cycle import *
from unicorn import UC_HOOK_MEM_READ
from unicorn.arm_const import *
sm=Sim();u=sm.e.uc
R={}
for o in (0x14a,0x14c,0x14e,0xbc,0x146):
    u.hook_add(UC_HOOK_MEM_READ,lambda uc,a,ad,s,v,ud:R.setdefault((hex(ad-BO),hex(uc.reg_read(UC_ARM_REG_PC))),0),begin=BO+o,end=BO+o)
u.mem_write(0x20020f5b,bytes([1]));sm.run_estyma(2500)
sm.sdo_write(8194,3);sm.sdo_write(8453,1);sm.sdo_write(8292,3);sm.sdo_write(8195,65);sm.sdo_write(0x3003,50)
def tk(T=30,fl=1):
    sm.inject(0x756,b'\x05',1)
    sm.inject(0x2d6,struct.pack('<4H',raw(T*10),0,0,raw(100)))
    sm.inject(0x3d6,struct.pack('<4H',raw(300),0,raw(250),0))
    sm.inject(0x4d6,struct.pack('<4H',0,0,0,3000 if fl else 4500))
    sm.run_estyma(1000,maxins=4_000_000_000)
for _ in range(5): tk(30,0)
u.mem_write(BO+0x1cb,bytes([0]));u.mem_write(BO+0x11c,bytes([0]))
for t in range(800): tk(30,t>=450)
print(sorted(R))
