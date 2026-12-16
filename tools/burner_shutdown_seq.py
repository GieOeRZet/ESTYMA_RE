"""Sekwencja gaszenia: stan 5, temperatura przekracza zadana (mode->1). Loguje zapisy stanu (PC), dmuchawe, plomien."""
import sys,struct;sys.path.insert(0,'/home/user/estyma_re/tools')
from burner_full_cycle import *
from unicorn import UC_HOOK_MEM_WRITE
from unicorn.arm_const import UC_ARM_REG_PC
sm=Sim();u=sm.e.uc
u.mem_write(0x20020f5b,bytes([1]));u.mem_write(0x200210b6,struct.pack('<H',80))
sm.run_estyma(2500);sm.sdo_write(10655,int(__import__('os').environ.get('BT','1')))
for _ in range(10): tick(sm,flame=False)
u.mem_write(BO+0x1cb,bytes([0]));u.mem_write(BO+0x11c,bytes([0]))
for _ in range(5): tick(sm,flame=True)
u.mem_write(BO+0x11c,bytes([5]))
for _ in range(3): tick(sm,flame=True,boiler_c=15,ticks=1000)
ev=[];last={}
def hk(uc,acc,addr,size,val,ud):
    k=(addr,val&0xff)
    if last.get(addr)!=val&0xff:
        ev.append((sm.t,'st' if addr==BO+0x11c else 'mode',hex(uc.reg_read(UC_ARM_REG_PC)),val&0xff));last[addr]=val&0xff
u.hook_add(UC_HOOK_MEM_WRITE,hk,begin=BO+0x11c,end=BO+0x11c)
u.hook_add(UC_HOOK_MEM_WRITE,hk,begin=BO+0xf2,end=BO+0xf2)
from unicorn import UC_HOOK_CODE
from unicorn.arm_const import UC_ARM_REG_LR
def hc(uc,addr,size,ud):
    if addr in (0x8063690,0x8063840,0x8063804,0x8063b42,0x8063174): ev.append((sm.t,'call',hex(addr),'LR='+hex(uc.reg_read(UC_ARM_REG_LR))))
u.hook_add(UC_HOOK_CODE,hc,begin=0x8063690,end=0x8063b43)
flame_off_at=int(sys.argv[1]) if len(sys.argv)>1 else 999
for step in range(60):
    tick(sm,flame=(step<flame_off_at),boiler_c=30,ticks=200)
    if step%3==0: print(step,'st=%d mode=%d blower=%s power=%s bright=%s'%(u.mem_read(BO+0x11c,1)[0],u.mem_read(BO+0xf2,1)[0],sm.sdo_read(8788),sm.sdo_read(16389),sm.sdo_read(8784)),flush=True)
print(ev)
