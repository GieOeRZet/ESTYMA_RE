"""Sweep temperatury kotla w stanie 5: sprawdza mode(BO+0xF2) i stan palnika. Weryfikuje logike 0x8068f44 (histereza zadana +/-)."""
import sys;sys.path.insert(0,'/home/user/estyma_re/tools')
from burner_full_cycle import *
sm=Sim();u=sm.e.uc
u.mem_write(0x20020f5b,bytes([1]));u.mem_write(0x200210b6,struct.pack('<H',80))
sm.run_estyma(2500);sm.sdo_write(10655,int(__import__('os').environ.get('BT','1')))
for _ in range(10): tick(sm,flame=False)
u.mem_write(BO+0x1cb,bytes([0]));u.mem_write(BO+0x11c,bytes([0]))
for _ in range(5): tick(sm,flame=True)
u.mem_write(BO+0x11c,bytes([5]))
from unicorn import UC_HOOK_MEM_WRITE
ev=[]
def hk(uc,acc,addr,size,val,ud): ev.append((sm.t,'st' if addr==BO+0x11c else 'mode',hex(uc.reg_read(15)),val&0xff))
u.hook_add(UC_HOOK_MEM_WRITE,hk,begin=BO+0x11c,end=BO+0x11c)
u.hook_add(UC_HOOK_MEM_WRITE,hk,begin=BO+0xf2,end=BO+0xf2)
def rd(): return u.mem_read(BO+0x11c,1)[0],u.mem_read(BO+0xf2,1)[0]
seq=[15,40,60,70,75,80,85,90,70,60,50,40,30,15]
if len(sys.argv)>1: seq=[int(x) for x in sys.argv[1].split(',')]
for T in seq:
    for _ in range(6): tick(sm,flame=True,boiler_c=T,ticks=1000)
    st,mode=rd()
    print(ev[-6:]);ev.clear()
    print('T=%d st=%d mode=%d blower=%s power=%s'%(T,st,mode,sm.sdo_read(8788),sm.sdo_read(16389)),flush=True)
