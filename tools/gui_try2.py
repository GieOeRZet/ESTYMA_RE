import sys;sys.path.insert(0,'/home/user/estyma_re/tools')
from sched import *
import collections,time
sm=Sim();u=sm.e.uc
sm.run_estyma(2000)
ctx=u.context_save()
st={'q':0}
def qr(uc,a,sz,ud):
    st['q']+=1
    uc.reg_write(UC_ARM_REG_R0,1);uc.reg_write(UC_ARM_REG_PC,uc.reg_read(UC_ARM_REG_LR)|1)
    if st['q']>=int(sys.argv[2]): uc.emu_stop()
u.hook_add(UC_HOOK_CODE,qr,begin=0x080673b4,end=0x080673b5)
u.context_restore(ctx)
u.reg_write(UC_ARM_REG_LR,0x08001001)
t=time.time()
try: u.emu_start(0x08072c8b|1,0x08001000,count=int(float(sys.argv[1])))
except UcError as e: print('ERR',e,hex(u.reg_read(UC_ARM_REG_PC)))
print(hex(u.reg_read(UC_ARM_REG_PC)),st,round(time.time()-t,1),"svc",sm.e.svc,getattr(sm.e,"last_intr",None),"lr",hex(u.reg_read(UC_ARM_REG_LR)))
# LTDC regs
for off in (0x84,0x88,0xAC,0xB0,0x98,0x28,0x2c):
    print(hex(0x40016800+off),hex(sm.e.u32(0x40016800+off)))
fb=sm.e.u32(0x40016800+0xAC) 
print('fb',hex(fb))
import pickle;pickle.dump((ctx,),open('/tmp/ctx.pkl','wb')) if False else None
if fb:
    d=sm.e.rd(fb,480*272*2);print('nonzero',sum(1 for b in d if b))
