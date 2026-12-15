"""Kto pisze zadanie pompy (+0x15) w obiektach pomp: lista obiektow z 0x080696D6 i PC zapisow."""
import sys,struct;sys.path.insert(0,'/home/user/estyma_re/tools')
from burner_full_cycle import *
from unicorn import UC_HOOK_CODE,UC_HOOK_MEM_WRITE
from unicorn.arm_const import *
sm=Sim();u=sm.e.uc
callers={};objs=set();wr={}
def hc(uc,a,s,ud):
    if a==0x80696c6: callers.setdefault((hex(uc.reg_read(UC_ARM_REG_R0)),hex(uc.reg_read(UC_ARM_REG_LR))),set()).add(uc.reg_read(UC_ARM_REG_R1))
    if a==0x80696d6: objs.add(uc.reg_read(UC_ARM_REG_R0))
u.mem_write(0x20020f5b,bytes([1]))
sm.run_estyma(2500)
u.hook_add(UC_HOOK_CODE,hc,begin=0x8069600,end=0x8069800)
print('obiekty',[hex(o) for o in objs],flush=True)
def hw(uc,acc,addr,size,val,ud):
    for o in objs:
        if addr==o+0xd: wr.setdefault((hex(o),hex(uc.reg_read(UC_ARM_REG_PC))),set()).add(val)
sm.sdo_write(8454,1); sm.sdo_write(8212,3)
for _ in range(3): pass
def tk(Tb,Tcwu):
    sm.inject(0x756,b'\x05',1)
    sm.inject(0x2d6,struct.pack('<4H',raw(Tb*10),0,0,raw(100)))
    sm.inject(0x3d6,struct.pack('<4H',raw(Tcwu*10),0,raw(250),0))
    sm.inject(0x4d6,struct.pack('<4H',0,0,0,3000))
    sm.run_estyma(1000,maxins=4_000_000_000)
def tk0():
    sm.inject(0x756,b'\x05',1); sm.run_estyma(1000,maxins=4_000_000_000)
for _ in range(15): tk(20,30)
print('obiekty',[hex(o) for o in objs],flush=True)
for o in objs: u.hook_add(UC_HOOK_MEM_WRITE,hw,begin=o+0xd,end=o+0xd)
for Tb in (20,30,36,40,46,50,60,70,50,40,30,20):
    for _ in range(8): tk(Tb,30)
print('obiekty',[hex(o) for o in objs])
for k,v in sorted(wr.items()): print(k,sorted(v))

for k,v in sorted(callers.items()): print('wywolanie',k,sorted(v))
