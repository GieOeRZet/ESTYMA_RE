"""Sonda logiki trybu palnika w boiler_main_tick (0x8068f44..0x8068fb0): rejestry w momencie decyzji."""
import sys,struct;sys.path.insert(0,'/home/user/estyma_re/tools')
from burner_full_cycle import *
from unicorn import UC_HOOK_CODE
from unicorn.arm_const import *
sm=Sim();u=sm.e.uc
u.mem_write(0x20020f5b,bytes([1]));u.mem_write(0x200210b6,struct.pack('<H',80))
sm.run_estyma(2500);sm.sdo_write(10655,int(__import__('os').environ.get('BT','1')))
for _ in range(10): tick(sm,flame=False)
u.mem_write(BO+0x1cb,bytes([0]));u.mem_write(BO+0x11c,bytes([0]))
for _ in range(5): tick(sm,flame=True)
u.mem_write(BO+0x11c,bytes([5]))
snap=[]
def sh(s,a):
    return struct.unpack('<h',u.mem_read(a,2))[0]
def h(uc,addr,size,ud):
    if addr in (0x8068f52,0x8068f88,0x8068f3e,0x8068f00):
        r=lambda x:uc.reg_read(x)
        sb=r(UC_ARM_REG_SB)
        snap.append((hex(addr),'r0=%d'%(r(UC_ARM_REG_R0)&0xffff),'r2=%d'%struct.unpack('<i',struct.pack('<I',r(UC_ARM_REG_R2)))[0],
          'hystLow=%d'%struct.unpack('<H',uc.mem_read(sb+0x2a,2))[0],'hystHigh=%d'%struct.unpack('<H',uc.mem_read(sb+0x2c,2))[0],
          'fp1=%d'%uc.mem_read(r(UC_ARM_REG_FP)+1,1)[0],'r8ac=%d'%uc.mem_read(r(UC_ARM_REG_R8)+0xac,1)[0]))
u.hook_add(UC_HOOK_CODE,h,begin=0x8068f00,end=0x8068fb0)
for T in [15,20,22,25,30]:
    snap.clear()
    for _ in range(3): tick(sm,flame=True,boiler_c=T,ticks=1000)
    print('T',T,'st/mode',u.mem_read(BO+0x11c,1)[0],u.mem_read(BO+0xf2,1)[0]);
    for x in snap[-4:]: print('  ',x)
