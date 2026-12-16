"""Zadana 41 C (limity 40..50), histereza ON/OFF=0. Spadek temperatury do odpalenia, po stanie 5 wzrost temperatury ponad 50 C i dalej: co robi palnik (gaszenie, 0)."""
import sys,struct,json;sys.path.insert(0,'/home/user/estyma_re/tools')
from burner_full_cycle import *
from unicorn import UC_HOOK_MEM_WRITE
from unicorn.arm_const import UC_ARM_REG_PC
sm=Sim();u=sm.e.uc
u.mem_write(0x20020f5b,bytes([1]))
sm.run_estyma(2500)
sm.sdo_write(8194,3)
u.mem_write(0x200210b2,struct.pack('<H',50))   # gorny limit zadanej
u.mem_write(0x200210b4,struct.pack('<H',40))   # dolny limit zadanej
u.mem_write(0x200210b6,struct.pack('<H',41))   # zadana reczna
u.mem_write(0x200210da,struct.pack('<H',0))   # Boiler on histeresis
u.mem_write(0x200210dc,struct.pack('<H',0))   # Boiler off histeresis
def tk(Tin,flame):
    rb=3000 if flame else 4500
    sm.inject(0x756,b'\x05',1)
    sm.inject(0x2d6,struct.pack('<4H',raw(Tin*10),0,0,raw(100)))
    sm.inject(0x3d6,struct.pack('<4H',raw(400),0,raw(250),0))
    sm.inject(0x4d6,struct.pack('<4H',0,0,0,rb))
    sm.run_estyma(1000,maxins=4_000_000_000)
tab=[]
for Tin in range(5,141,5):
    for _ in range(3): tk(Tin,False)
    r=sm.sdo_read(8193); r=r-65536 if r>32767 else r; tab.append((r,Tin))
def inp(rdC):
    for (r0,t0),(r1,t1) in zip(tab,tab[1:]):
        if r0<=rdC<=r1: return t0+(t1-t0)*(rdC-r0)/(r1-r0) if r1>r0 else t0
    return tab[-1][1] if rdC>tab[-1][0] else tab[0][1]
print('cal low',tab[:4],flush=True)
sm.sdo_write(10655,int(__import__('os').environ.get('BT','1')))
for _ in range(10): tk(inp(580),False)
u.mem_write(BO+0x1cb,bytes([0]));u.mem_write(BO+0x11c,bytes([0]))
ev=[];last={}
def hk(uc,acc,addr,size,val,ud):
    v=val&0xff
    if last.get(addr)!=v: last[addr]=v;ev.append((sm.t,'st' if addr==BO+0x11c else 'mode',hex(uc.reg_read(UC_ARM_REG_PC)),v))
u.hook_add(UC_HOOK_MEM_WRITE,hk,begin=BO+0x11c,end=BO+0x11c)
u.hook_add(UC_HOOK_MEM_WRITE,hk,begin=BO+0xf2,end=BO+0xf2)
T=56.0;phase='down';hold=0;rise_from=None
P=[('Tzad',8196),('dm',8788),('moc',16389),('jasn',8784)]
for step in range(4500):
    st=u.mem_read(BO+0x11c,1)[0]
    if phase=='down':
        T=max(8.0,T-0.05)
        if st==5: phase='rise';rise_from=step;print('>> stan 5 w kroku',step,flush=True)
    else:
        T=T+0.15
    tk(inp(T*10) if inp(T*10)<=140 else 140,True)
    if step%50==0:
        rd=sm.sdo_read(8193);rd=rd-65536 if rd>32767 else rd
        print(step,phase,'odczyt=%.1f'%(rd/10),'st',st,'mode',u.mem_read(BO+0xf2,1)[0],{n:sm.sdo_read(i) for n,i in P},flush=True)
    if phase=='rise' and step-rise_from>1500: break
print(ev)
