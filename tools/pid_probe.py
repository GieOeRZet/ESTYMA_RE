"""Kto czyta/pisze parametry regulatora mocy (Pwr reg Kp/Ki/Kd, 0x20020FF2..0x20021003) w pelnym cyklu palnika."""
import sys,struct,collections;sys.path.insert(0,'/home/user/estyma_re/tools')
from burner_full_cycle import *
from unicorn import UC_HOOK_MEM_READ,UC_HOOK_MEM_WRITE
from unicorn.arm_const import *
sm=Sim();u=sm.e.uc
u.mem_write(0x20020f5b,bytes([1]))
sm.run_estyma(2500)
R=collections.defaultdict(collections.Counter);W=collections.defaultdict(collections.Counter)
names={0x20020ff2:'MinP',0x20020ff3:'MaxP',0x20020ff4:'Kp',0x20020ff6:'Ki',0x20020ff8:'Kd',0x20020ffa:'Kp2',0x20020ffc:'Ki2',0x20020ffe:'Kd2',0x20021000:'speed',0x20021002:'PowerReg%'}
def hr(uc,acc,a,s,v,ud): R[names.get(a&~0,hex(a))][hex(uc.reg_read(UC_ARM_REG_PC))]+=1
def hw(uc,acc,a,s,v,ud): W[names.get(a,hex(a))][hex(uc.reg_read(UC_ARM_REG_PC))]+=1
u.hook_add(UC_HOOK_MEM_READ,hr,begin=0x20020ff2,end=0x20021003)
u.hook_add(UC_HOOK_MEM_WRITE,hw,begin=0x20020ff2,end=0x20021003)
def tk(T):
    sm.inject(0x756,b'\x05',1)
    sm.inject(0x2d6,struct.pack('<4H',raw(T),0,0,raw(100)))
    sm.inject(0x3d6,struct.pack('<4H',raw(300),0,raw(250),0))
    sm.inject(0x4d6,struct.pack('<4H',0,0,0,3000))
    sm.run_estyma(1000,maxins=4_000_000_000)
sm.sdo_write(8194,3);sm.sdo_write(8453,1);sm.sdo_write(8292,3)
for _ in range(5): tk(300)
u.mem_write(BO+0x1cb,bytes([0]));u.mem_write(BO+0x11c,bytes([0]))
sm.sdo_write(10655,int(__import__('os').environ.get('BT','1')))
for i in range(1000): tk(300+min(i,300))
print('READ');[print(k,dict(v.most_common(6))) for k,v in R.items()]
print('WRITE');[print(k,dict(v.most_common(6))) for k,v in W.items()]
print('PowerReg',sm.sdo_read(0x4006),'state',u.mem_read(BO+0x11c,1)[0])
