"""Pelna petla z odbiornikiem: kociol program 2 (AUTO), CO1 program 3 zada 60 C.
Fazy: 1) T spada -> odpalenie; 2) po stanie 5 T rosnie -> 5->8; 3) po przekroczeniu zadanej CO1 program 0 (brak zapotrzebowania) -> 8->0;
4) T spada, CO1 program 3 -> ponowne odpalenie. Loguje stan/mode/zadana/dmuchawa/moc/CO1."""
import sys,struct,json;sys.path.insert(0,'/home/user/estyma_re/tools')
from burner_full_cycle import *
from unicorn import UC_HOOK_MEM_WRITE
from unicorn.arm_const import UC_ARM_REG_PC
sm=Sim();u=sm.e.uc
u.mem_write(0x20020f5b,bytes([1]))
sm.run_estyma(2500)
sm.sdo_write(8453,1); sm.sdo_write(8292,3)
def tk(Tin):
    sm.inject(0x756,b'\x05',1)
    sm.inject(0x2d6,struct.pack('<4H',raw(Tin*10),0,0,raw(100)))
    sm.inject(0x3d6,struct.pack('<4H',raw(400),0,raw(250),0))
    sm.inject(0x4d6,struct.pack('<4H',0,0,0,3000))
    sm.run_estyma(1000,maxins=4_000_000_000)
tab=[]
for Tin in range(5,141,5):
    for _ in range(3): tk(Tin)
    r=sm.sdo_read(8193); r=r-65536 if r>32767 else r; tab.append((r,Tin))
def inp(rdC):
    for (r0,t0),(r1,t1) in zip(tab,tab[1:]):
        if r0<=rdC<=r1: return t0+(t1-t0)*(rdC-r0)/(r1-r0) if r1>r0 else t0
    return tab[-1][1] if rdC>tab[-1][0] else tab[0][1]
sm.sdo_write(10655,int(__import__('os').environ.get('BT','1')))
for _ in range(10): tk(inp(700))
u.mem_write(BO+0x1cb,bytes([0]));u.mem_write(BO+0x11c,bytes([0]))
ev=[];last={}
def hk(uc,acc,addr,size,val,ud):
    v=val&0xff
    if last.get(addr)!=v: last[addr]=v;ev.append((sm.t//1000,'st' if addr==BO+0x11c else 'mode',hex(uc.reg_read(UC_ARM_REG_PC)),v))
u.hook_add(UC_HOOK_MEM_WRITE,hk,begin=BO+0x11c,end=BO+0x11c)
u.hook_add(UC_HOOK_MEM_WRITE,hk,begin=BO+0xf2,end=BO+0xf2)
def co(): d=u.mem_read(0x200208f2,6);return (d[0],struct.unpack('<H',d[2:4])[0])
R=70.0 # odczyt w C (sterujemy bezposrednio odczytem)
phase=1;ph_t=0;t5=None
for step in range(6000):
    st=u.mem_read(BO+0x11c,1)[0]
    if phase==1:
        R-=0.08
        if st==5: phase=2;print('>> faza2 (stan 5) krok',step,flush=True)
    elif phase==2:
        R+=0.15
        if R>=72: phase=3;ph_t=step;sm.sdo_write(8292,0);print('>> faza3: CO1 program 0 krok',step,'odczyt',R,flush=True)
    elif phase==3:
        R-=0.02
        if step-ph_t>150: phase=4;ph_t=step;sm.sdo_write(8292,3);print('>> faza4: CO1 program 3 krok',step,flush=True)
    elif phase==4:
        R-=0.1
        if st in(1,2) and step-ph_t>300: break
    tk(inp(R*10))
    if step%50==0:
        rd=sm.sdo_read(8193);rd=rd-65536 if rd>32767 else rd
        print(step,'f',phase,'odczyt=%.1f'%(rd/10),'st',st,'mode',u.mem_read(BO+0xf2,1)[0],'Tzad',sm.sdo_read(8196),'CO1',co(),'dm',sm.sdo_read(8788),'moc',sm.sdo_read(16389),flush=True)
print(ev)
