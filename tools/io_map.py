"""Mapowanie wyjsc metoda czarnej skrzynki: wlacz test urzadzenia (parametr *test) i porownaj ostatnie payloady RPDO do modulow."""
import sys,collections;sys.path.insert(0,'/home/user/estyma_re/tools')
from sched import *
RP=lambda i: (0x200<=i<0x600 and i not in(0x584,)) 
def last_payloads(sm,t0):
    d={}
    for t,i,dlc,data in sm.frames:
        if t>=t0 and 0x200<=i<0x600 and i!=0x584: d[i]=data.hex(' ')
    return d
if __name__=='__main__':
    tests=[(0x2284,'Igniter test'),(0x2283,'Blower test'),(0x2259,'Burner storage feeder test'),(0x2295,'Burner feeder test'),(0x2286,'Boiler pump test'),(0x2293,'Exhaust fan test'),(0x2285,'Exchanger cleaner test'),(0x2279,'Burner grate test'),(0x229d,'CH pump test'),(0x2296,'HW1 pump test'),(0x311f,'Solar pump test'),(0x216d,'Boiler return mixer test'),(0x214a,'CH mixer test')]
    sm=Sim();sm.run_estyma(8000)
    base=last_payloads(sm,sm.t-3000)
    print('baseline',{hex(k):v for k,v in base.items() if k>=0x240})
    out={}
    for idx,nm in tests:
        sm=Sim();sm.run_estyma(8000)
        sm.sdo_write(idx,1);r=sm.sdo_read(idx);t0=sm.t
        sm.run_estyma(6000)
        cur=last_payloads(sm,t0+2000)
        diff={hex(k):(base.get(k),v) for k,v in cur.items() if base.get(k)!=v}
        print(f'{idx:#06x} {nm}: odczyt po zapisie={r}',diff)
