import sys;sys.path.insert(0,'/home/user/estyma_re/tools')
from sched import *
import collections
sm=Sim();u=sm.e.uc
sm.run_estyma(2000)
ctx=u.context_save()
ops=[]
def qr(uc,a,sz,ud):
    uc.reg_write(UC_ARM_REG_R0,1);uc.reg_write(UC_ARM_REG_PC,uc.reg_read(UC_ARM_REG_LR)|1)
u.hook_add(UC_HOOK_CODE,qr,begin=0x080673b4,end=0x080673b5)
def enq(uc,a,sz,ud):
    p=uc.reg_read(UC_ARM_REG_R1);ops.append((hex(uc.reg_read(UC_ARM_REG_LR)),bytes(uc.mem_read(p,28)).hex(' ',4)))
    uc.reg_write(UC_ARM_REG_PC,uc.reg_read(UC_ARM_REG_LR)|1)  # drop
u.hook_add(UC_HOOK_CODE,enq,begin=0x08066df0,end=0x08066df1)
u.context_restore(ctx)
u.reg_write(UC_ARM_REG_LR,0x08001001)
try: u.emu_start(0x08072c8b|1,0x08001000,count=60_000_000)
except UcError as e: print('ERR',e,hex(u.reg_read(UC_ARM_REG_PC)))
print(len(ops),hex(u.reg_read(UC_ARM_REG_PC)))
print(collections.Counter(o[0] for o in ops))
for o in ops[:25]: print(*o)
import struct
c=collections.Counter();c14=collections.Counter()
for o in ops:
    b=bytes.fromhex(o[1].replace(' ',''))
    c[b[0]]+=1;c14[(b[0],struct.unpack('<I',b[0x14:0x18])[0],b[0x18])]+=1
print(c);print(c14.most_common(20))
