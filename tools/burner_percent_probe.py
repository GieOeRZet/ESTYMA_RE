"""Procenty w stanie 5: moc palnika %, dmuchawa %, podajniki % w funkcji temperatury i czasu."""
import sys,struct;sys.path.insert(0,'/home/user/estyma_re/tools')
from burner_full_cycle import *
sm=Sim();u=sm.e.uc
u.mem_write(0x20020f5b,bytes([1]));u.mem_write(0x200210b6,struct.pack('<H',80))
sm.run_estyma(2500);sm.sdo_write(10655,int(__import__('os').environ.get('BT','1')))
for _ in range(10): tick(sm,flame=False)
u.mem_write(BO+0x1cb,bytes([0]));u.mem_write(BO+0x11c,bytes([0]))
for _ in range(5): tick(sm,flame=True)
u.mem_write(BO+0x11c,bytes([5]))
from unicorn import UC_HOOK_MEM_WRITE
from unicorn.arm_const import UC_ARM_REG_PC
w={}
def hk(uc,acc,addr,size,val,ud):
    k=(hex(uc.reg_read(UC_ARM_REG_PC)),size);w.setdefault(k,set()).add(val)
u.hook_add(UC_HOOK_MEM_WRITE,hk,begin=0x20020d3c,end=0x20020d3d)
P=[('moc%',16389),('dmuch%',8788),('podaj_mag',8785),('podaj_pal',8786),('dkW',14086),('jasn',8784)]
for T in [15,15,15,20,20,22,22]:
    for _ in range(5): tick(sm,flame=True,boiler_c=T,ticks=1000)
    print('T',T,'st',u.mem_read(BO+0x11c,1)[0],'mode',u.mem_read(BO+0xf2,1)[0],{n:sm.sdo_read(i) for n,i in P},flush=True)

for k,v in w.items(): print(k,sorted(v)[:10])
