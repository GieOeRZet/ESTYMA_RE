import sys;sys.path.insert(0,'/home/user/estyma_re/tools')
from sched import *
import collections
sm=Sim();u=sm.e.uc
sm.run_estyma(2000)
ctx=u.context_save()
cnt=collections.Counter();trace=[]
RT={0x080673b4:'QReceive',0x08067224:'QSend',0x080671a4:'QCreate',0x08067630:'TaskCreate',0x080677c2:'DelayUntil'}
def h(uc,a,sz,ud):
    cnt[RT[a]]+=1
    if len(trace)<40: trace.append((RT[a],[hex(uc.reg_read(r)) for r in (UC_ARM_REG_R0,UC_ARM_REG_R1,UC_ARM_REG_R2,UC_ARM_REG_R3)],hex(uc.reg_read(UC_ARM_REG_LR))))
for a in RT:
    if a!=0x080677c2: u.hook_add(UC_HOOK_CODE,h,begin=a,end=a+1)
u.context_restore(ctx)
u.reg_write(UC_ARM_REG_LR,0x08001001)
try: u.emu_start(0x08072c8b|1,0x08001000,count=30_000_000)
except UcError as e: print('ERR',e,hex(u.reg_read(UC_ARM_REG_PC)))
print(hex(u.reg_read(UC_ARM_REG_PC)),cnt);print(*trace,sep='\n')
