import sys;sys.path.insert(0,'/home/user/estyma_re/tools')
from sched import *
import collections,time
sm=Sim();u=sm.e.uc
sm.run_estyma(2000)
ctx=u.context_save()
st={'q':0};qlog=[]
def qr(uc,a,sz,ud):
    st['q']+=1;qlog.append((hex(uc.reg_read(UC_ARM_REG_LR)),hex(uc.reg_read(UC_ARM_REG_R0))))
    uc.reg_write(UC_ARM_REG_R0,1);uc.reg_write(UC_ARM_REG_PC,uc.reg_read(UC_ARM_REG_LR)|1)
u.hook_add(UC_HOOK_CODE,qr,begin=0x080673b4,end=0x080673b5)
u.context_restore(ctx)
u.reg_write(UC_ARM_REG_LR,0x08001001)
pc=0x08072c8b|1
for k in range(12):
    try: u.emu_start(pc,0x08001000,count=5_000_000)
    except UcError as e: print('ERR',e,hex(u.reg_read(UC_ARM_REG_PC)));break
    pc=u.reg_read(UC_ARM_REG_PC)|1
    print(k,hex(pc),'lr',hex(u.reg_read(UC_ARM_REG_LR)),'q',st['q'])
print(collections.Counter(qlog).most_common(8))
r4=u.reg_read(UC_ARM_REG_R4);print('r4',hex(r4),'r5',hex(u.reg_read(UC_ARM_REG_R5)))
o=sm.e.u32(r4+4);print('obj',hex(o),[hex(sm.e.u32(o+i*4)) for i in range(8)]); print('vtbl',[hex(sm.e.u32(sm.e.u32(o)+i*4)) for i in range(6)])
