import sys,struct;sys.path.insert(0,'/home/user/estyma_re/tools')
from burner_full_cycle import *
from unicorn import UC_HOOK_MEM_WRITE
from unicorn.arm_const import *
sm=Sim();u=sm.e.uc
u.mem_write(0x20020f5b,bytes([1]));sm.run_estyma(2500)
sm.sdo_write(8194,3);sm.sdo_write(8453,1);sm.sdo_write(8292,3);sm.sdo_write(8195,65)
L=[]
for o in (0x1c4,0x1c5):
    u.hook_add(UC_HOOK_MEM_WRITE,lambda uc,a,ad,s,v,ud:L.append((ad-BO,hex(uc.reg_read(UC_ARM_REG_PC)),v)),begin=BO+o,end=BO+o)
def tk(T=30,fl=1):
    sm.inject(0x756,b'\x05',1)
    sm.inject(0x2d6,struct.pack('<4H',raw(T*10),0,0,raw(100)))
    sm.inject(0x3d6,struct.pack('<4H',raw(300),0,raw(250),0))
    sm.inject(0x4d6,struct.pack('<4H',0,0,0,3000 if fl else 4500))
    sm.run_estyma(1000,maxins=4_000_000_000)
for _ in range(5): tk()
u.mem_write(BO+0x1cb,bytes([0]));u.mem_write(BO+0x11c,bytes([0]))
bt=int(sys.argv[1]);sm.sdo_write(10655,bt)
for t in range(300):
    tk()
print('bt',bt,'1c4',u.mem_read(BO+0x1c4,1)[0],'1c5',u.mem_read(BO+0x1c5,1)[0],'4008',sm.sdo_read(0x4008))
seen=set()
for x in L:
    if x not in seen: seen.add(x);print(x)
