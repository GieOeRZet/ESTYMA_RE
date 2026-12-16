"""Runda 75: obieg CO1 – krzywa pogodowa, korekta pokojowa, lato, obnizenie. Temperatura zewn. wymuszana hookiem
w 0x0806EAB6 (po odczycie czujnika, przed kalibracja) -> omija filtr; temp. pokojowa wymuszana na wejsciu 0x0806E3C4.
argv: scenariusz A|B|C|D"""
import sys,struct;sys.path.insert(0,'/home/user/estyma_re/tools')
from burner_full_cycle import *
from unicorn import UC_HOOK_CODE
from unicorn.arm_const import *
sc=sys.argv[1]
sm=Sim();u=sm.e.uc;OUT=[None];ROOM=[None]
def ho(uc,a,s,d):
    if OUT[0] is not None:
        r4=uc.reg_read(UC_ARM_REG_R4);v=struct.pack('<h',int(OUT[0]*10));uc.mem_write(r4+0xc,v);uc.mem_write(r4+0xe,v)
def hr(uc,a,s,d):
    if ROOM[0] is not None: uc.mem_write(0x20020914,struct.pack('<h',int(ROOM[0]*10)))
u.hook_add(UC_HOOK_CODE,ho,begin=0x806eab6,end=0x806eab6)
u.hook_add(UC_HOOK_CODE,hr,begin=0x806e3d2,end=0x806e3d2)
u.mem_write(0x20020f5b,bytes([1]));sm.run_estyma(2500)
cfg={'A':[(0x2105,1),(0x2142,1),(0x2064,3)],
     'B':[(0x2105,1),(0x2142,1),(0x2064,3),(0x22a1,1)],
     'C':[(0x2105,1),(0x2142,1),(0x2064,1)],
     'E':[(0x2105,1),(0x2142,1),(0x2064,3),(0x3505,1)],
     'F':[(0x2105,1),(0x2142,0),(0x2064,3),(0x3505,1)],
     'D':[(0x2105,1),(0x2142,0),(0x2064,3)]}[sc]
for p,v in cfg: sm.sdo_write(p,v); print('cfg',hex(p),v,sm.sdo_read(p))
def tk(n=3):
    for _ in range(n):
        for nd in (0x56,0x64): sm.inject(0x700+nd,b'\x05',1)
        sm.inject(0x2d6,struct.pack('<4H',raw(500),0,0,raw(100)))
        sm.run_estyma(1000,maxins=4_000_000_000)
def rd(): return dict(Tz=sm.sdo_read(0x3721),lato=sm.sdo_read(0x3729),room=sm.sdo_read(0x2016),res=sm.sdo_read(0x2166),calc=sm.sdo_read(0x22ad),need=sm.sdo_read(0x22f5),term=sm.sdo_read(0x2301),pompa=sm.sdo_read(0x2299))
if sc in 'ACDEF':
    for T in list(range(-26,26,2)):
        OUT[0]=T;tk();print(T,rd(),flush=True)
if sc=='B':
    OUT[0]=0
    for R in [21,21,15,17,19,20,20.5,21,21.5,22,23,25,27,21,20.6,20.4,20.0,16.0]:
        ROOM[0]=R;tk();print('room',R,rd(),flush=True)
