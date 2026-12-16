"""Stan 5: log BO+0xEE,0xF0,0x276,0x270,0xFA,0x114 i czasow ON/OFF (BO+0x10/+0x30). argv: feederRate(0x2272) flame(1/0) temp"""
import sys,struct;sys.path.insert(0,'/home/user/estyma_re/tools')
from burner_full_cycle import *
sm=Sim();u=sm.e.uc
u.mem_write(0x20020f5b,bytes([1]));sm.run_estyma(2500)
fr=int(sys.argv[1]);fl=int(sys.argv[2]);T=int(sys.argv[3])
sm.sdo_write(8194,3);sm.sdo_write(8453,1);sm.sdo_write(8292,3);sm.sdo_write(8195,65);sm.sdo_write(0x2272,fr)
import os,csv
if os.environ.get('PRESET'):
    rows=list(csv.reader(open('/home/user/estyma_re/docs/presety_modeli.csv'),delimiter=';'));col=rows[0].index(os.environ['PRESET'])
    for r in rows[1:]:
        if r[col]!='':
            try: sm.sdo_write(int(r[0],16),int(r[col]))
            except Exception as e: pass
def tk(T,flame=1):
    sm.inject(0x756,b'\x05',1)
    sm.inject(0x2d6,struct.pack('<4H',raw(T*10),0,0,raw(100)))
    sm.inject(0x3d6,struct.pack('<4H',raw(300),0,raw(250),0))
    sm.inject(0x4d6,struct.pack('<4H',0,0,0,3000 if flame else 4500))
    sm.run_estyma(1000,maxins=4_000_000_000)
for _ in range(5): tk(30)
u.mem_write(BO+0x1cb,bytes([0]));u.mem_write(BO+0x11c,bytes([0]))
sm.sdo_write(10655,1);t=0
while u.mem_read(BO+0x11c,1)[0]!=5 and t<1200: tk(40);t+=1
sm.sdo_write(10655,0)
w=lambda a,n=2:int.from_bytes(bytes(u.mem_read(a,n)),'little')
for i in range(420):
    tk(T,fl if i>=30 else 1)
    if i%30==29: print(i+1,'stan',u.mem_read(BO+0x11c,1)[0],'EE',w(BO+0xee),'F0',w(BO+0xf0),'zad276',w(BO+0x276),'cykl270',w(BO+0x270),'FA',w(BO+0xfa),'114',w(BO+0x114),'ON1',w(BO+0x12),'OFF1',w(BO+0x16),'ON2',w(BO+0x32),'OFF2',w(BO+0x36),'alarm140flag',u.mem_read(BO+0x15a,1)[0],'15C',w(BO+0x15c),flush=True)
