"""Czasy przejsc stanow palnika (s) w zaleznosci od parametru: argv = PID_dec wartosc [PID_dec wartosc ...]. Zadanie 10655=1 trzymane, plomien 3000."""
import sys,struct;sys.path.insert(0,'/home/user/estyma_re/tools')
from burner_full_cycle import *
sm=Sim();u=sm.e.uc
u.mem_write(0x20020f5b,bytes([1]));sm.run_estyma(2500)
sm.sdo_write(8194,3);sm.sdo_write(8453,1);sm.sdo_write(8292,3);sm.sdo_write(8195,65)
a=sys.argv[1:]
for i in range(0,len(a),2): sm.sdo_write(int(a[i]),int(a[i+1]))
def tk(T=40):
    sm.inject(0x756,b'\x05',1)
    sm.inject(0x2d6,struct.pack('<4H',raw(T*10),0,0,raw(100)))
    sm.inject(0x3d6,struct.pack('<4H',raw(300),0,raw(250),0))
    sm.inject(0x4d6,struct.pack('<4H',0,0,0,3000))
    sm.run_estyma(1000,maxins=4_000_000_000)
for _ in range(5): tk(30)
u.mem_write(BO+0x1cb,bytes([0]));u.mem_write(BO+0x11c,bytes([0]))
sm.sdo_write(10655,int(__import__('os').environ.get('BT','1')));prev=-1;ev=[]
for t in range(1500):
    tk()
    s=u.mem_read(BO+0x11c,1)[0]
    if s!=prev: ev.append((t,s));prev=s
print(a,ev,flush=True)
