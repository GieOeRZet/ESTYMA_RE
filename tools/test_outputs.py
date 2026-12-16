"""Testy wyjsc serwisowe: ustaw parametr testu i obserwuj wyjscia. Palnik wylaczony (Boiler on/off=0)."""
import sys,struct;sys.path.insert(0,'/home/user/estyma_re/tools')
from burner_full_cycle import *
sm=Sim();u=sm.e.uc
import os
u.mem_write(0x20020f5b,bytes([int(os.environ.get("BON","1"))]));sm.run_estyma(2500)
sm.sdo_write(8194,3);sm.sdo_write(8453,1)
def tk(T=95):
    sm.inject(0x756,b'\x05',1)
    sm.inject(0x2d6,struct.pack('<4H',raw(int(T*10)),0,0,raw(100)))
    sm.inject(0x3d6,struct.pack('<4H',raw(300),0,raw(250),0))
    sm.inject(0x4d6,struct.pack('<4H',0,0,0,4500))
    sm.run_estyma(1000,maxins=4_000_000_000)
for _ in range(5): tk(95)
u.mem_write(BO+0x1cb,bytes([0]));u.mem_write(BO+0x11c,bytes([0]))
for _ in range(int(os.environ.get("WARM","150"))): tk(95)
if os.environ.get("BON")=="0": sm.sdo_write(0x2005,0)
OUT={'zap':8787,'p1':8785,'p2':8786,'dm':0x4007,'bpump':8823}
def snap(): return {k:sm.sdo_read(v) for k,v in OUT.items()}
print('baza',snap(),'stan',u.mem_read(BO+0x11c,1)[0],flush=True)
for name,pid,val in [('igniter',0x2284,2),('blower',0x2283,2),('burner feeder',0x2295,2),('storage feeder',0x2259,2),('grate',0x2279,2),('exchanger cleaner',0x2285,2),('boiler pump',0x2286,2),('HW pump',0x2296,2),('CH pump',0x229d,2)]:
    sm.sdo_write(pid,val)
    for k in range(8): tk()
    print(name,hex(pid),'=',val,snap(),'stan',u.mem_read(BO+0x11c,1)[0],flush=True)
    sm.sdo_write(pid,0)
    for k in range(5): tk()
