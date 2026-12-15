"""Odbiornik CWU: zadanie/flaga/temperatura w funkcji temperatury zasobnika (komfort 45, histereza 5). Sweep w dol i w gore."""
import sys,struct;sys.path.insert(0,'/home/user/estyma_re/tools')
from burner_full_cycle import *
sm=Sim();u=sm.e.uc
u.mem_write(0x20020f5b,bytes([1]))
sm.run_estyma(2500)
sm.sdo_write(8454,1)          # Hot water configuration
prog=int(sys.argv[1]) if len(sys.argv)>1 else 3
sm.sdo_write(8212,prog)       # Hot water 1 program
def tk(Tb,Tcwu):
    sm.inject(0x756,b'\x05',1)
    sm.inject(0x2d6,struct.pack('<4H',raw(Tb*10),0,0,raw(100)))
    sm.inject(0x3d6,struct.pack('<4H',raw(Tcwu*10),0,raw(250),0))
    sm.inject(0x4d6,struct.pack('<4H',0,0,0,3000))
    sm.run_estyma(1000,maxins=4_000_000_000)
def cons(): d=u.mem_read(0x2002214e,6);return d[0],struct.unpack('<H',d[2:4])[0],d[5]
TB=int(sys.argv[2]) if len(sys.argv)>2 else 40
seq=list(range(80,10,-5))+list(range(10,85,5))
for Tc in seq:
    for _ in range(4): tk(TB,Tc)
    r=sm.sdo_read(8464);r=r-65536 if r>32767 else r
    print('wej',Tc,'CWU odczyt=%.1f'%(r/10),'cons',cons(),'need',sm.sdo_read(8465),'res',sm.sdo_read(8218),'pompa',sm.sdo_read(8278 if False else 8824),'Tzad',sm.sdo_read(8196),flush=True)
