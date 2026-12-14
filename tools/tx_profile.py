"""Profil okresowych ramek TX panelu: symulacja EstymaTask przez N ms; wynik docs/tx_profile.md"""
import sys,collections;sys.path.insert(0,'/home/user/estyma_re/tools')
from sched import *
N=int(sys.argv[1]) if len(sys.argv)>1 else 60000
sm=Sim();sm.run_estyma(N)
by=collections.defaultdict(list)
for t,i,dlc,d in sm.frames: by[i].append((t,dlc,d))
L=['# Profil ramek TX panelu (symulacja EstymaTask, %d ms, stan po inicjalizacji — bez zewnętrznych modułów)'%sm.t,'',
'Uwaga: emulacja bez magistrali: moduły nie odpowiadają, więc część ramek (np. reakcje na dane modułów) może być niewidoczna. [Ś]','',
'| ID | liczba | okres ms (mediana) | DLC | przykładowe dane | różne payloady |','|---|---|---|---|---|---|']
for i in sorted(by):
    ts=[x[0] for x in by[i]];dl=sorted(set(x[1] for x in by[i]))
    per=sorted(b-a for a,b in zip(ts,ts[1:]))
    med=per[len(per)//2] if per else ''
    pl=collections.Counter(x[2].hex(' ') for x in by[i])
    L.append(f'| 0x{i:03x} | {len(ts)} | {med} | {dl} | `{by[i][0][2].hex(" ")}` | {len(pl)} |')
open('/home/user/estyma_re/docs/tx_profile.md','w').write('\n'.join(L)+'\n')
print('\n'.join(L))
