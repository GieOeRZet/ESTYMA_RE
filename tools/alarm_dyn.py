"""Dynamiczny test alarmow: log zgloszen/skasowan (0x8025198 / 0x8025104) z czasem. Faza A: normalnie, B: brak CAN (alarm 110 ...), C: czujniki poza zakresem."""
import sys,struct;sys.path.insert(0,'/home/user/estyma_re/tools')
from burner_full_cycle import *
from unicorn import UC_HOOK_CODE
from unicorn.arm_const import *
sm=Sim();u=sm.e.uc
log=[];seen={}
def h(uc,addr,size,ud):
    if addr in (0x8025198,0x8025104):
        c=uc.reg_read(UC_ARM_REG_R1)&0xffff
        k=('raise' if addr==0x8025198 else 'clear',c)
        if seen.get(c)!=k[0]: seen[c]=k[0]; log.append((sm.t//1000,k[0],c,'PC',hex(uc.reg_read(UC_ARM_REG_LR))))
u.hook_add(UC_HOOK_CODE,h,begin=0x8025104,end=0x80251a0)
u.mem_write(0x20020f5b,bytes([1]))
def tk(on=True,bad=False):
    if on:
        sm.inject(0x756,b'\x05',1)
        v=0 if bad else raw(300)
        sm.inject(0x2d6,struct.pack('<4H',v,0,0,v))
        sm.inject(0x3d6,struct.pack('<4H',v,0,v,0))
        sm.inject(0x4d6,struct.pack('<4H',0,0,0,3000))
    sm.run_estyma(1000,maxins=4_000_000_000)
sm.run_estyma(2500)
for _ in range(150): tk()
print('A koniec',sm.t//1000,len(log),flush=True)
for _ in range(700): tk(on=False)
print('B koniec',sm.t//1000,flush=True)
for _ in range(150): tk(on=True,bad=True)
print('C koniec',sm.t//1000,flush=True)
for l in log: print(l)
