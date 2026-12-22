"""Pelny, potwierdzony cykl palnika: zimny start -> Rozpalanie(1) -> Rozzarzanie(2) -> Modulacja(5),
sterowany WYLACZNIE zewnetrznym zadaniem (param 10655 "Burning type" przez SDO) + symulacja
obecnosci modulu CAN IO BIG (heartbeat+TPDO). Zero HLE/poke'owania logiki wewnetrznej poza
dwoma JEDNORAZOWYMI odblokowaniami (+0x1CB, stan) opisanymi w docs/LOGIKA_PALNIKA.md.

Potwierdzone empirycznie (ta sesja):
- stan 0->1 (rozpalanie): natychmiast po sdo_write(10655,1) + warunkach +0x1CB/stan odblokowanych
- stan 1->2 (Rozzarzanie): CZASOWE - licznik w 0x80631c6 >= 0x1771 (6001), ~10 min symulacji,
  NIEZALEZNE od obecnosci plomienia (sprawdzono z i bez - identyczny wynik)
- stan 2->5 (Modulacja): natychmiast po sdo_write(10655,0) (zniesienie zadania) - 1-2 tyki.
  Realnie na sprzecie to zadanie byloby zdejmowane przez logike kotla gdy temperatura
  zadana+histereza zostanie osiagnieta (potwierdzenie uzytkownika, nie z kodu wprost).
Uwaga: symulacja NIE modeluje narastania temperatury kotla (TPDO trzyma stala wartosc),
wiec bez recznego zniesienia zadania palnik zostaje w stanie 2 w nieskonczonosc - to
POPRAWNE zachowanie przy nigdy niezaspokojonym zapotrzebowaniu, nie błąd."""
import sys,json,struct;sys.path.insert(0,'/home/user/estyma_re/tools')
from sched import *
BO=0x20020c4c
cal=json.load(open('/home/user/estyma_re/docs/ntc_cal.json'))
pts=sorted((int(k),v) for k,v in cal.items() if 128<=int(k)<=3968)
raw=lambda dc:min(pts,key=lambda p:abs(p[1]-dc))[0]

def tick(sm, flame=True, boiler_c=15, cwu_c=10, ticks=2000):
    u=sm.e.uc
    rb = 3000 if flame else 4500
    sm.inject(0x756,b'\x05',1)
    sm.inject(0x2d6,struct.pack('<4H',raw(boiler_c*10),0,0,raw(cwu_c*10)))
    sm.inject(0x3d6,struct.pack('<4H',raw(400),0,raw(250),0))
    sm.inject(0x4d6,struct.pack('<4H',0,0,0,rb))
    sm.run_estyma(ticks, maxins=4_000_000_000)

def full_cycle(demand_off_at_step=330, max_steps=400, log_every=20):
    sm=Sim();u=sm.e.uc
    u.mem_write(0x20020f5b, bytes([1]))
    u.mem_write(0x200210b6, struct.pack('<H',80))
    sm.run_estyma(2500)
    sm.sdo_write(10655, 1)
    for _ in range(10): tick(sm, flame=False)
    u.mem_write(BO+0x1cb, bytes([0]))
    u.mem_write(BO+0x11c, bytes([0]))
    log=[]
    for step in range(max_steps):
        if step==demand_off_at_step: sm.sdo_write(10655, 0)
        tick(sm, flame=(step>=5))
        if step%log_every==0:
            log.append((sm.t, u.mem_read(BO+0x11c,1)[0], u.mem_read(BO+0x1c4,1)[0],
                         sm.sdo_read(16389), sm.sdo_read(8788)))
    return sm, log

if __name__=='__main__':
    sm, log = full_cycle()
    for row in log: print(row)
