"""Profil okresowych ramek TX panelu PRZY OBECNOSCI modulow (heartbeat + TPDO1-4 ze wszystkich
wezlow 0x40-0x57,0x5b,0x64-0x67,0x6f-0x71,0x78,0x7a-0x7f), aby zobaczyc tez ramki zalezne od
danych modulow (ktore w tx_profile.py/sched bez modulow mogly byc niewidoczne). Wynik docs/tx_profile2.md"""
import sys,struct,collections;sys.path.insert(0,'/home/user/estyma_re/tools')
from sched import *
N=int(sys.argv[1]) if len(sys.argv)>1 else 60000
NODES=[0x40,0x41,0x42,0x43,0x44,0x45,0x46,0x47,0x48,0x49,0x4a,0x4b,0x4c,
       0x50,0x54,0x55,0x56,0x57,0x5b,0x64,0x65,0x66,0x67,0x6f,0x70,0x71,
       0x78,0x7a,0x7b,0x7c,0x7d,0x7e,0x7f]
sm=Sim();sm.run_estyma(2000)
for step in range(N//400):
    for n in NODES:
        sm.inject(0x700+n,bytes([5]),1)
        for base in (0x180,0x280,0x380,0x480):
            sm.inject(base+n,struct.pack('<4H',500,500,500,500))
    sm.run_estyma(400)
by=collections.defaultdict(list)
for t,i,dlc,d in sm.frames: by[i].append((t,dlc,d))
L=['# Profil ramek TX panelu (symulacja EstymaTask, %d ms, z symulowanymi modulami: heartbeat+TPDO1-4 ze wszystkich znanych wezlow)'%sm.t,'',
'[Ś] – wartosci TPDO sa stale (500), wiec reakcje zalezne od konkretnej wartosci moga nie byc widoczne; cel to zobaczyc KTORE ramki w ogole sie pojawiaja, nie ich dokladna tresc.','',
'| ID | liczba | okres ms (mediana) | DLC | przykladowe dane | rozne payloady |','|---|---|---|---|---|---|']
for i in sorted(by):
    ts=[x[0] for x in by[i]];dl=sorted(set(x[1] for x in by[i]))
    per=sorted(b-a for a,b in zip(ts,ts[1:]))
    med=per[len(per)//2] if per else ''
    pl=collections.Counter(x[2].hex(' ') for x in by[i])
    L.append(f'| 0x{i:03x} | {len(ts)} | {med} | {dl} | `{by[i][0][2].hex(" ")}` | {len(pl)} |')
open('/home/user/estyma_re/docs/tx_profile2.md','w').write('\n'.join(L)+'\n')
print('\n'.join(L))
