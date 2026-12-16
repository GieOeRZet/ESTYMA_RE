"""Krzywa pogodowa CO obwod 1: temp zewn. (0x215F, dC) -> CH temp calc (0x22AD). tryb pogodowy 0x2142=1, program 2065 argv."""
import sys,struct;sys.path.insert(0,'/home/user/estyma_re/tools')
from burner_full_cycle import *
sm=Sim();u=sm.e.uc
u.mem_write(0x20020f5b,bytes([1]));sm.run_estyma(2500)
prog=int(sys.argv[1]) if len(sys.argv)>1 else 1
sm.sdo_write(8453,1);sm.sdo_write(0x2142,1);sm.sdo_write(0x2065,prog)
def tk(T=30):
    sm.inject(0x756,b'\x05',1)
    sm.inject(0x2d6,struct.pack('<4H',raw(int(T*10)),0,0,raw(100)))
    sm.inject(0x3d6,struct.pack('<4H',raw(300),0,raw(250),0))
    sm.inject(0x4d6,struct.pack('<4H',0,0,0,4500))
    sm.run_estyma(1000,maxins=4_000_000_000)
for _ in range(5): tk()
for T in (-250,-200,-150,-100,-50,0,50,100,150,200):
    for k in range(25):
        sm.sdo_write(0x215f,T&0xffff) if False else sm.sdo_write(0x215f,T)
        tk()
    print('Tzewn',T/10,'calc22AD',sm.sdo_read(0x22ad),'res2167',sm.sdo_read(0x2167),'zad1(0x2146)',sm.sdo_read(0x2146),'wartosc215f',sm.sdo_read(0x215f),flush=True)
