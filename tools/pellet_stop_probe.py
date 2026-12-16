"""Runda 87: PELLET (0x299F=0) - wyjscie ze stanu 5 przy osiagnieciu zadanej: mode 1/2 -> stan 6 czy 8?
Start jak burnoff_probe; od stanu 1 plomien obecny -> 2 -> 5 (naturalnie, 150 s).
argv: T_kotla_po_ustaleniu [0x3715 pauza min] ; loguje (t, mode BO+0xF2, stan) i PC zapisow stanu."""
import sys,struct;sys.path.insert(0,'/home/user/estyma_re/tools')
from burner_full_cycle import *
from unicorn import UC_HOOK_MEM_WRITE
from unicorn.arm_const import UC_ARM_REG_PC
sm=Sim();u=sm.e.uc
u.mem_write(0x20020f5b,bytes([1]));sm.run_estyma(2500)
Th=int(sys.argv[1]);pz=int(sys.argv[2]) if len(sys.argv)>2 else None
sm.sdo_write(8194,3);sm.sdo_write(8453,1);sm.sdo_write(8292,3);sm.sdo_write(8195,65);sm.sdo_write(10655,0)
if pz is not None: sm.sdo_write(0x3715,pz)
T=[40];fl=[4500]
def tk():
    sm.inject(0x756,b'\x05',1)
    sm.inject(0x2d6,struct.pack('<4H',raw(T[0]*10),0,0,raw(100)))
    sm.inject(0x3d6,struct.pack('<4H',raw(300),0,raw(250),0))
    sm.inject(0x4d6,struct.pack('<4H',0,0,0,fl[0]))
    sm.run_estyma(1000,maxins=4_000_000_000)
for _ in range(5): tk()
u.mem_write(BO+0x1cb,bytes([0]));u.mem_write(BO+0x11c,bytes([0]));t=0
while u.mem_read(BO+0x11c,1)[0]!=1 and t<300: tk();t+=1
fl[0]=3000   # naturalnie: plomien -> 2 -> 5 (flaga BO+0x1DA w pellecie daje 1 -> 6)
EV=[]
u.hook_add(UC_HOOK_MEM_WRITE,lambda uc,a,ad,sz,v,d:EV.append((sm.t//1000,'stan',v&0xff,hex(uc.reg_read(UC_ARM_REG_PC)))),begin=BO+0x11c,end=BO+0x11c)
u.hook_add(UC_HOOK_MEM_WRITE,lambda uc,a,ad,sz,v,d:EV.append((sm.t//1000,'mode',v&0xff)),begin=BO+0xf2,end=BO+0xf2)
for i in range(150): tk()
print('przed: stan',u.mem_read(BO+0x11c,1)[0],'mode',u.mem_read(BO+0xf2,1)[0],'0x3715=',sm.sdo_read(0x3715),flush=True)
T[0]=Th
for i in range(int(sys.argv[3]) if len(sys.argv)>3 else 240): tk()
ev2=[];[ev2.append(e) for e in EV if not ev2 or ev2[-1][1:3]!=e[1:3]]
print('T=%d zdarzenia:'%Th,ev2[:40])
