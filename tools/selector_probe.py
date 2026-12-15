"""Kto czyta/zapisuje 0x370A Boiler image selector (RAM 0x20021fa6)."""
import sys;sys.path.insert(0,'/home/user/estyma_re/tools')
from burner_full_cycle import *
from unicorn import UC_HOOK_MEM_READ,UC_HOOK_MEM_WRITE
from unicorn.arm_const import *
sm=Sim();u=sm.e.uc
R={};Wr={}
u.hook_add(UC_HOOK_MEM_READ,lambda uc,a,ad,s,v,ud:R.__setitem__(hex(uc.reg_read(UC_ARM_REG_PC)),R.get(hex(uc.reg_read(UC_ARM_REG_PC)),0)+1),begin=0x20021fa6,end=0x20021fa6)
u.hook_add(UC_HOOK_MEM_WRITE,lambda uc,a,ad,s,v,ud:Wr.__setitem__(hex(uc.reg_read(UC_ARM_REG_PC)),v),begin=0x20021fa6,end=0x20021fa6)
u.mem_write(0x20020f5b,bytes([1]));sm.run_estyma(3000)
print('reads',R);print('writes',Wr)
