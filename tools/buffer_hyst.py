"""Histereza bufora: wstrzykniecie temperatur bufora (CAN IO 0x45: TPDO2 w0 T1, w1 top, w2 bottom; TPDO3 w0 T2; TPDO4 w1 T3) - rampa gora/dol.
Log: 0x2211 Buffer needed, 0x2004 zadana kotla, 0x3174 energia, 0x2112/0x2113, RPDO 0x256/0x445."""
import sys,struct;sys.path.insert(0,'/home/user/estyma_re/tools')
from burner_full_cycle import *
sm=Sim();u=sm.e.uc
u.mem_write(0x20020f5b,bytes([1]));sm.run_estyma(2500)
for p,v in ((0x2107,1),(0x2105,1),(8194,3),(8195,65)): sm.sdo_write(p,v)
L={}
def tk(top,bot,Tk=60):
    for n in (0x56,0x45): sm.inject(0x700+n,b'\x05',1)
    sm.inject(0x2d6,struct.pack('<4H',raw(Tk*10),0,0,raw(100)))
    sm.inject(0x3d6,struct.pack('<4H',raw(300),0,raw(250),0))
    sm.inject(0x4d6,struct.pack('<4H',0,0,0,4500))
    mid=(top+bot)/2
    sm.inject(0x2c5,struct.pack('<4H',raw(int(top*10)),raw(int(top*10)),raw(int(bot*10)),2500))
    sm.inject(0x3c5,struct.pack('<4H',raw(int(mid*10)),2500,2500,2500))
    sm.inject(0x4c5,struct.pack('<4H',2500,raw(int(bot*10)),2500,2500))
    sm.frames.clear();sm.run_estyma(1000,maxins=4_000_000_000)
    for (ts,fid,dlc,d) in sm.frames: L[fid]=bytes(d[:dlc]).hex()
seq=[t for t in range(30,91,2)]+[t for t in range(90,29,-2)]
for _ in range(5): tk(40,30)
prev=None
for top in seq:
    for k in range(10): tk(top,top-15)
    st=u.mem_read(BO+0x11c,1)[0]
    r=(sm.sdo_read(0x2112),sm.sdo_read(0x2113),sm.sdo_read(0x3174),sm.sdo_read(0x2211),sm.sdo_read(0x2004),L.get(0x256),L.get(0x445))
    print('top',top,'stanPal',st,'mode',u.mem_read(BO+0xf2,1)[0],'odczyt top/bot',r[0],r[1],'energia%',r[2],'needed',r[3],'zad_kotla',r[4],'0x256',r[5],'0x445',r[6],flush=True)
