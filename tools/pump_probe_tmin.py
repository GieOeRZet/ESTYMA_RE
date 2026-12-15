"""Pompy CWU/kociola: stan w funkcji temperatury kotla przy stalym zadaniu CWU (zasobnik zimny). Sweep kotla w gore i w dol."""
import sys,struct;sys.path.insert(0,'/home/user/estyma_re/tools')
from burner_full_cycle import *
sm=Sim();u=sm.e.uc
u.mem_write(0x20020f5b,bytes([1]))
sm.run_estyma(2500)
sm.sdo_write(8454,1); sm.sdo_write(8212,3); sm.sdo_write(8711,int(sys.argv[1]))
def tk(Tb,Tcwu):
    sm.inject(0x756,b'\x05',1)
    sm.inject(0x2d6,struct.pack('<4H',raw(Tb*10),0,0,raw(100)))
    sm.inject(0x3d6,struct.pack('<4H',raw(Tcwu*10),0,raw(250),0))
    sm.inject(0x4d6,struct.pack('<4H',0,0,0,3000))
    sm.run_estyma(1000,maxins=4_000_000_000)
def s16(x): return x-65536 if x>32767 else x
seq=list(range(20,100,5))
for Tb in seq:
    for _ in range(6): tk(Tb,30)
    print('wej',Tb,'kociol=%.1f'%(s16(sm.sdo_read(8193))/10),'CWU=%.1f'%(s16(sm.sdo_read(8464))/10),'pompaCWU',sm.sdo_read(8824),'pompaKociol',sm.sdo_read(8823),'cons',tuple(u.mem_read(0x2002214e,1)),flush=True)
