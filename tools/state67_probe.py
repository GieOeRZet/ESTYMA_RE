"""Wymuszenie flag wejscia do stanu 6/7: argv: stan_docelowy_do_zalozenia(1|2|5) offset_flagi(hex) ; po osiagnieciu stanu ustawia BO+offset=1 i loguje stany 600 s + log zapisow stanu (PC)."""
import sys,struct;sys.path.insert(0,'/home/user/estyma_re/tools')
from burner_full_cycle import *
from unicorn import UC_HOOK_MEM_WRITE
from unicorn.arm_const import *
sm=Sim();u=sm.e.uc
u.mem_write(0x20020f5b,bytes([1]));sm.run_estyma(2500)
want=int(sys.argv[1]);off=int(sys.argv[2],16)
sm.sdo_write(8194,3);sm.sdo_write(8453,1);sm.sdo_write(8292,3);sm.sdo_write(8195,65)
def tk(T=40):
    sm.inject(0x756,b'\x05',1)
    sm.inject(0x2d6,struct.pack('<4H',raw(T*10),0,0,raw(100)))
    sm.inject(0x3d6,struct.pack('<4H',raw(300),0,raw(250),0))
    sm.inject(0x4d6,struct.pack('<4H',0,0,0,3000))
    sm.run_estyma(1000,maxins=4_000_000_000)
for _ in range(5): tk(30)
u.mem_write(BO+0x1cb,bytes([0]));u.mem_write(BO+0x11c,bytes([0]))
sm.sdo_write(10655,1)
t=0
while u.mem_read(BO+0x11c,1)[0]!=(2 if want>=5 else want) and t<1300:
    tk();t+=1
if want>=5: sm.sdo_write(10655,0);[tk() for _ in range(5)]
print('stan',want,'osiagniety t=',t,flush=True)
W=[]
u.hook_add(UC_HOOK_MEM_WRITE,lambda uc,a,ad,s,v,ud:W.append((hex(uc.reg_read(UC_ARM_REG_PC)),v)),begin=BO+0x11c,end=BO+0x11c)
W2=[]
for o in (0x1c6,0x1d4,0x1da,0x1db,0x1ee,0x1f6,0x1f7):
    u.hook_add(UC_HOOK_MEM_WRITE,lambda uc,a,ad,s,v,ud:W2.append((hex(ad-BO),hex(uc.reg_read(UC_ARM_REG_PC)),v)),begin=BO+o,end=BO+o)
if len(sys.argv)>3: sm.sdo_write(10655,0)
u.mem_write(BO+off,bytes([1]));prev=-1;ev=[]
for i in range(int(sys.argv[4]) if len(sys.argv)>4 else 700):
    tk()
    s=u.mem_read(BO+0x11c,1)[0]
    if s!=prev: ev.append((i,s));prev=s
print('flaga +0x%x=1 ->'%off,ev,'zapisy stanu (PC,val):',sorted(set(W)),'zapisy flag',sorted(set(W2))[:20],flush=True)
