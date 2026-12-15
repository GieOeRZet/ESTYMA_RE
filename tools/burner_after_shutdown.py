"""Co dzieje sie PO zniesieniu zadania: stany 5 -> ? (8 Podtrzymanie / 0). Haki zapisu na BO+0x11C (adres+wartosc)."""
import sys;sys.path.insert(0,'/home/user/estyma_re/tools')
from burner_full_cycle import *
from unicorn import UC_HOOK_MEM_WRITE
sm=Sim();u=sm.e.uc
u.mem_write(0x20020f5b,bytes([1]));u.mem_write(0x200210b6,struct.pack('<H',80))
sm.run_estyma(2500);sm.sdo_write(10655,1)
for _ in range(10): tick(sm,flame=False)
u.mem_write(BO+0x1cb,bytes([0]));u.mem_write(BO+0x11c,bytes([0]))
ev=[]
def h(uc,acc,addr,size,val,ud): ev.append((sm.t,hex(uc.reg_read(15)),val&0xff))
u.hook_add(UC_HOOK_MEM_WRITE,h,begin=BO+0x11c,end=BO+0x11c)
off=int(sys.argv[1]) if len(sys.argv)>1 else 340
for step in range(off+int(sys.argv[2]) if len(sys.argv)>2 else off+400):
    if step==off: sm.sdo_write(10655,0)
    tick(sm,flame=(step>=5))
    if step%50==0: print(step,sm.t,u.mem_read(BO+0x11c,1)[0],flush=True)
print(ev)
