"""Weryfikacja mapy wyjsc CAN (PROTOKOL_CAN §7c) w NORMALNYM cyklu pellet: dekoduje ostatnie RPDO 0x256/0x356/0x456/0x201 i porownuje ze stanem palnika i parametrami 8785-8787/0x4007.
argv: kroki ; env PRESET"""
import sys,os,struct,csv;sys.path.insert(0,'/home/user/estyma_re/tools')
from burner_full_cycle import *
sm=Sim();u=sm.e.uc
u.mem_write(0x20020f5b,bytes([1]));sm.run_estyma(2500)
sm.sdo_write(8194,3);sm.sdo_write(8453,1);sm.sdo_write(8292,3);sm.sdo_write(8195,65)
if os.environ.get('PRESET'):
    rows=list(csv.reader(open('/home/user/estyma_re/docs/presety_modeli.csv'),delimiter=';'));col=rows[0].index(os.environ['PRESET'])
    for r in rows[1:]:
        if r[col]!='':
            try: sm.sdo_write(int(r[0],16),int(r[col]))
            except Exception: pass
def tk(T=30,fl=1):
    sm.inject(0x756,b'\x05',1)
    sm.inject(0x2d6,struct.pack('<4H',raw(int(T*10)),0,0,raw(100)))
    sm.inject(0x3d6,struct.pack('<4H',raw(300),0,raw(250),0))
    sm.inject(0x4d6,struct.pack('<4H',0,0,0,3000 if fl else 4500))
    sm.run_estyma(1000,maxins=4_000_000_000)
for _ in range(5): tk(30,0)
u.mem_write(BO+0x1cb,bytes([0]));u.mem_write(BO+0x11c,bytes([0]))
N=int(sys.argv[1]);prev=None;L={}
for t in range(N):
    sm.frames.clear()
    tk(30,t>=450)
    for (ts,fid,dlc,d) in sm.frames: L[fid]=bytes(d[:dlc])
    g=lambda f,i:(L.get(f,b'\0'*8)+b'\0'*8)[i]
    dec=dict(zap=int(bool(g(0x256,1)&0x20)),ruszt=int(bool(g(0x256,1)&0x10)),podP=int(bool(g(0x356,2)&1)),podZ=int(bool(g(0x456,0)&1)),dm201=(g(0x201,2)|g(0x201,3)<<8)//36,dmB=int(bool(g(0x356,0)&1)),pK=int(bool(g(0x256,0)&0x20)))
    par=dict(s=u.mem_read(BO+0x11c,1)[0],zapP=sm.sdo_read(8787),p1=sm.sdo_read(8785),p2=sm.sdo_read(8786),dmP=sm.sdo_read(0x4007))
    key=(tuple(dec.values()),par['s'],par['zapP'],par['p1'],par['p2'])
    if key!=prev:
        print(t,'RPDO',dec,'| param',par,'| ids',sorted(hex(x) for x in L if x in(0x201,0x256,0x356,0x456)),flush=True);prev=key
