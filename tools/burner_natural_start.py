"""Naturalny start palnika: symulacja obecnosci modulu CAN IO BIG (heartbeat 0x756 + TPDO
czujnikow 0x2d6/0x3d6/0x4d6) zamiast recznego poke'owania mode(BO+0xF2). Dzieki temu
boiler_main_tick (0x08068A68) sam, poprawnie wyznacza mode=3 (walidacja obecnosci modulu
0x80285ac przechodzi naturalnie) - bez HLE/skip instrukcji.

Zadanie pracy (BO+0x1C4) ustawiane PRAWDZIWA ramka SDO (param 10655 "Burning type"), nie poke'iem.
Jedyne pozostale rezcne wymuszenia (jednorazowe, nie co tick): +0x1CB (blokada/zezwolenie, trzeba
wyzerowac raz zeby wyjsc poza domyslne "zablokowane") i stan (+0x11C), bo inaczej jednorazowy
efekt zimnego startu z BKPSRAM (patrz docs/LOGIKA_PALNIKA.md) trzyma stan=6 w nieskonczonosc.

Wynik (potwierdzony): stan->1 (rozpalanie), dmuchawa 20% (Fireup blower power on wood 0x3005),
potem moc palnika (0x4005=param 16389) rosnie do 30% ~t=18000-19000 - zgodnie z udokumentowana
sekwencja startowa. +0x1DA (flaga sukcesu rozpalania wg wczesniejszej hipotezy) NIE ustawia sie -
przejscie do 30% jest najwyrazniej inna sciezka (czasowa, zob. korekta w LOGIKA_PALNIKA.md)."""
import sys,json,struct;sys.path.insert(0,'/home/user/estyma_re/tools')
from sched import *
BO=0x20020c4c
cal=json.load(open('/home/user/estyma_re/docs/ntc_cal.json'))
pts=sorted((int(k),v) for k,v in cal.items() if 768<=int(k)<=3968)
raw=lambda dc:min(pts,key=lambda p:abs(p[1]-dc))[0]

def start(boiler_temp_c=15, cwu_temp_c=10, flame_after_step=5, steps=100, step_ticks=250):
    sm=Sim();u=sm.e.uc
    u.mem_write(0x20020f5b, bytes([1]))                     # boiler on/off
    u.mem_write(0x200210b6, struct.pack('<H',80))            # manual temp 80C
    sm.run_estyma(2500)
    sm.sdo_write(10655,int(__import__('os').environ.get('BT','1')))                                   # "Burning type" przez SDO 0x604
    # faza 1: tylko obecnosc modulu, bez plomienia - pozwala mode naturalnie dojsc do 3
    for _ in range(10):
        sm.inject(0x756,b'\x05',1)
        sm.inject(0x2d6,struct.pack('<4H',raw(boiler_temp_c*10),0,0,raw(cwu_temp_c*10)))
        sm.inject(0x3d6,struct.pack('<4H',raw(400),0,raw(250),0))
        sm.inject(0x4d6,struct.pack('<4H',0,0,0,4500))
        sm.run_estyma(step_ticks)
    # jednorazowe odblokowanie (nie co tick!) - patrz docstring
    u.mem_write(BO+0x1cb, bytes([0]))
    u.mem_write(BO+0x11c, bytes([0]))
    out=[]
    for step in range(steps):
        rb = 3000 if step>=flame_after_step else 4500
        sm.inject(0x756,b'\x05',1)
        sm.inject(0x2d6,struct.pack('<4H',raw(boiler_temp_c*10),0,0,raw(cwu_temp_c*10)))
        sm.inject(0x3d6,struct.pack('<4H',raw(400),0,raw(250),0))
        sm.inject(0x4d6,struct.pack('<4H',0,0,0,rb))
        sm.run_estyma(step_ticks)
        out.append((sm.t, u.mem_read(BO+0x11c,1)[0], u.mem_read(BO+0xf2,1)[0],
                     sm.sdo_read(8788), sm.sdo_read(16389)))
    return sm, out

if __name__=='__main__':
    sm, out = start(steps=100)
    for row in out[::5]: print(row)
