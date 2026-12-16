"""Runda 87: stan 6 'Wygaszanie' (0x080636D2) z gasnacym plomieniem - weryfikacja 0x226B 'Burning off time'.
argv: burnoff_min(0x226B) flame_off_s(po wejsciu w stan 6) [max_s] [burning_type 0x299F: 0 pellet (domyslnie w runach), 1 drewno - drewno nie ma stanu 6]
Wejscie w stan 6: po stanie 1 bezposredni zapis BO+0x11C=6, BO+0x11D=1 (flaga inicjalizacji). Loguje stan, dmuchawe (8788), BO+0x1F6, licznik BO+0x1F4/0x1F8."""
import sys,struct;sys.path.insert(0,'/home/user/estyma_re/tools')
from burner_full_cycle import *
sm=Sim();u=sm.e.uc
u.mem_write(0x20020f5b,bytes([1]));sm.run_estyma(2500)
bo_min=int(sys.argv[1]);off_s=int(sys.argv[2]);mx=int(sys.argv[3]) if len(sys.argv)>3 else 900
sm.sdo_write(8194,3);sm.sdo_write(8453,1);sm.sdo_write(8292,3);sm.sdo_write(8195,65)
sm.sdo_write(0x226B,bo_min)
fl=[4500]
def tk(T=40):
    sm.inject(0x756,b'\x05',1)
    sm.inject(0x2d6,struct.pack('<4H',raw(T*10),0,0,raw(100)))
    sm.inject(0x3d6,struct.pack('<4H',raw(300),0,raw(250),0))
    sm.inject(0x4d6,struct.pack('<4H',0,0,0,fl[0]))
    sm.run_estyma(1000,maxins=4_000_000_000)
for _ in range(5): tk(30)
u.mem_write(BO+0x1cb,bytes([0]));u.mem_write(BO+0x11c,bytes([0]))
sm.sdo_write(10655,1);t=0
while u.mem_read(BO+0x11c,1)[0]!=1 and t<1300: tk();t+=1
print('0x226B =',sm.sdo_read(0x226B),'stan 1 t=',t,flush=True)
D0=int(sys.argv[4]) if len(sys.argv)>4 else 0
sm.sdo_write(10655,D0);u.mem_write(BO+0x11c,bytes([6,1]))
prev=None;t6=None
for i in range(mx):
    if t6 is not None: fl[0]=3000 if i-t6<off_s else 4500
    tk()
    st=u.mem_read(BO+0x11c,1)[0]
    if st==6 and t6 is None: t6=i
    c=struct.unpack('<HHBB',bytes(u.mem_read(BO+0x1f4,6)))
    row=(st,sm.sdo_read(8788),u.mem_read(BO+0x1f6,1)[0],sm.sdo_read(8784)>0 if sm.sdo_read(8784) is not None else None)
    if row!=prev: print('t6+%s'%(i-t6 if t6 is not None else '-'),'stan=%d dmuch=%s flaga1F6=%d plomien=%s'%row,'licz=',c[0],'bezpl=',c[1],flush=True);prev=row
    if t6 is not None and st!=6 and i-t6>5:
        tend=locals().get("tend") or i
        if i-tend>400 or st==0: print("koniec: stan",st,"t6+%d"%(i-t6),flush=True);break
