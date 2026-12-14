import sys;sys.path.insert(0,'/home/user/estyma_re/tools')
from sched import *
import collections,time
sm=Sim();u=sm.e.uc
sm.run_estyma(2000)
ctx=u.context_save()
st={'q':0};log=[]
def qr(uc,a,sz,ud):
    uc.reg_write(UC_ARM_REG_R0,1);uc.reg_write(UC_ARM_REG_PC,uc.reg_read(UC_ARM_REG_LR)|1)
u.hook_add(UC_HOOK_CODE,qr,begin=0x080673b4,end=0x080673b5)
def dw(uc,acc,addr,size,val,ud): log.append((hex(addr),hex(val),hex(uc.reg_read(UC_ARM_REG_PC))))
u.hook_add(UC_HOOK_MEM_WRITE,dw,begin=0x4002B000,end=0x4002B0FF)
u.context_restore(ctx)
u.reg_write(UC_ARM_REG_LR,0x08001001)
try: u.emu_start(0x08072c8b|1,0x08001000,count=20_000_000)
except UcError as e: print('ERR',e,hex(u.reg_read(UC_ARM_REG_PC)))
print(len(log));print(*log[:40],sep='\n')
