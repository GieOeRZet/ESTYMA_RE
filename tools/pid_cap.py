"""Odpowiedz regulatora PID mocy na uchyb: po wejsciu w stan 5 trzymamy temperature kotla na stalych poziomach (zadana 65), log co 60 s: PV, rampa+0x24, wyjscie 0x4006, stan."""
import sys,struct;sys.path.insert(0,'/home/user/estyma_re/tools')
from burner_full_cycle import *
sm=Sim();u=sm.e.uc
u.mem_write(0x20020f5b,bytes([1]))
sm.run_estyma(2500)
sm.sdo_write(8194,3);sm.sdo_write(8453,1);sm.sdo_write(8292,3);sm.sdo_write(8195,65);sm.sdo_write(12303,30)
def tk(T):
    sm.inject(0x756,b'\x05',1)
    sm.inject(0x2d6,struct.pack('<4H',raw(T*10),0,0,raw(100)))
    sm.inject(0x3d6,struct.pack('<4H',raw(300),0,raw(250),0))
    sm.inject(0x4d6,struct.pack('<4H',0,0,0,3000))
    sm.run_estyma(1000,maxins=4_000_000_000)
def s16(x): return x-65536 if x>32767 else x
for _ in range(5): tk(30)
u.mem_write(BO+0x1cb,bytes([0]));u.mem_write(BO+0x11c,bytes([0]))
sm.sdo_write(10655,1)
t=0
while u.mem_read(BO+0x11c,1)[0]!=5 and t<1200:
    tk(40);t+=1
print('stan5 po',t,'s',flush=True)
sm.sdo_write(10655,0)
for T in (55,70,80):
    for i in range(240):
        tk(T)
        if i%60==59:
            ru=lambda a,n=2:int.from_bytes(bytes(u.mem_read(a,n)),'little')
            print('wej',T,'t',i+1,'PV=%.1f'%(s16(sm.sdo_read(8193))/10),'rampa',ru(0x20020fec+0x24),'zad',ru(0x20020fec+0x1c,4),'PID%',ru(0x20020fec+0x16),'stan',u.mem_read(BO+0x11c,1)[0],'dmuchawa',sm.sdo_read(0x4007),'moc',sm.sdo_read(16389),'flaga18',u.mem_read(0x20020fec+0x18,1)[0],flush=True)
