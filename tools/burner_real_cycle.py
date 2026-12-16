"""Naturalny pelny cykl palnika z realna zadana kotla (Boiler program=3 manual, zadana 65 C) i modelem temperatury.
Bez pokowania stanu. Jednorazowa inicjalizacja jak w burner_natural_start (BO+0x1CB=0, stan=0). Loguje przejscia i procenty.
Uzycie: burner_real_cycle.py [kroki] [plomien_od_kroku]"""
import sys,struct,json;sys.path.insert(0,'/home/user/estyma_re/tools')
from burner_full_cycle import *
from unicorn import UC_HOOK_MEM_WRITE
from unicorn.arm_const import UC_ARM_REG_PC
STEPS=int(sys.argv[1]) if len(sys.argv)>1 else 4000
FLAME_FROM=int(sys.argv[2]) if len(sys.argv)>2 else 5
sm=Sim();u=sm.e.uc
u.mem_write(0x20020f5b,bytes([1]))
sm.run_estyma(2500)
sm.sdo_write(8194,3); sm.sdo_write(8195,65)
def tk(Tin,flame):
    rb=3000 if flame else 4500
    sm.inject(0x756,b'\x05',1)
    sm.inject(0x2d6,struct.pack('<4H',raw(Tin*10),0,0,raw(100)))
    sm.inject(0x3d6,struct.pack('<4H',raw(400),0,raw(250),0))
    sm.inject(0x4d6,struct.pack('<4H',0,0,0,rb))
    sm.run_estyma(1000,maxins=4_000_000_000)
# kalibracja wejscie->odczyt (dC)
tab=[]
for Tin in range(10,141,5):
    for _ in range(3): tk(Tin,False)
    r=sm.sdo_read(8193); r=r-65536 if r>32767 else r; tab.append((r,Tin))
def inp(rdC):
    for (r0,t0),(r1,t1) in zip(tab,tab[1:]):
        if r0<=rdC<=r1: return t0+(t1-t0)*(rdC-r0)/(r1-r0) if r1>r0 else t0
    return tab[-1][1] if rdC>tab[-1][0] else tab[0][1]
print('cal',tab[:3],tab[-3:],flush=True)
sm.sdo_write(10655,int(__import__('os').environ.get('BT','1')))
for _ in range(10): tk(inp(300),False)
u.mem_write(BO+0x1cb,bytes([0]));u.mem_write(BO+0x11c,bytes([0]))
ev=[];last={}
def hk(uc,acc,addr,size,val,ud):
    v=val&0xff
    if last.get(addr)!=v: last[addr]=v;ev.append((sm.t,'st' if addr==BO+0x11c else 'mode',hex(uc.reg_read(UC_ARM_REG_PC)),v))
u.hook_add(UC_HOOK_MEM_WRITE,hk,begin=BO+0x11c,end=BO+0x11c)
u.hook_add(UC_HOOK_MEM_WRITE,hk,begin=BO+0xf2,end=BO+0xf2)
T=30.0
P=[('moc',16389),('dm',8788),('pod1',8785),('pod2',8786),('zap',8787),('jasn',8784),('Tzad',8196)]
for step in range(STEPS):
    st=u.mem_read(BO+0x11c,1)[0]
    T+= 0.03 if st==5 else (0.015 if st in(1,2) else -0.01)
    T=max(T,20)
    tk(inp(T*10),step>=FLAME_FROM)
    if step%100==0:
        print(step,'T=%.1f'%T,'st',st,'mode',u.mem_read(BO+0xf2,1)[0],{n:sm.sdo_read(i) for n,i in P},flush=True)
json.dump(ev,open('/home/user/estyma_re/docs/real_cycle_events.json','w'))
print(ev)
