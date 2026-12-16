import json,csv,glob,os
S={os.path.basename(f)[:-5]:json.load(open(f)) for f in sorted(glob.glob('/home/user/estyma_re/docs/param_reads/*.json'))}
rows=list(csv.DictReader(open('/home/user/estyma_re/docs/parametry.csv')))
R={r['id_hex']:r for r in rows}
names=list(S)
allread=set().union(*[set(v) for v in S.values()])
only={n:sorted(set(S[n])-set().union(*[set(S[m]) for m in names if m!=n])) for n in names}
common=set.intersection(*[set(v) for v in S.values()])
unread=[r for r in rows if r['id_hex'] not in allread]
unread_rw=[r for r in unread if r['writable']=='1']
o=["# Parametry a konfiguracje – które czyta logika (hook odczytu RAM, `tools/param_reads.py`)\n",
"Scenariusze (preset 180, 1300 s): P180 = pellet; W180 = drewno (Burning type 1); C180 = 2 obwody CO + CWU + bufor + solar (0x2105=2, 0x2106/7/8=1); K180 = kaskada master (0x350c=1, 0x351a=2, 0x2105=1); D/E/F180 – patrz runda 56; B180/S180/X180 = z modułem bufora/solara 0x45 (MOD45, runda 64); M1/M2/M3_180 = heartbeat+TPDO wszystkich modułów (MODS) dla P180 / pełnej instalacji / kaskady.\n",
"Zakres: hook na 8 zakresach RAM parametrów (bez 0x20023F6A..0x200246CA – pamięć zewn. magazynu/zdalnych kotłów, hook psuje emulację; sprawdzane statycznie). Odczyty w blokach IT (3 parametry) dopisane ręcznie z analizy statycznej.\n",
"Scenariusze: "+', '.join('%s=%d'%(n,len(S[n])) for n in names)+"; wspólne dla wszystkich: %d; razem czytane: %d z %d; nieczytane w żadnym: %d (zapisywalnych %d).\n"%(len(common),len(allread),len(rows),len(unread),len(unread_rw))]
for n in names:
    o.append("\n## Czytane tylko w %s (%d)\n| PID | nazwa | PC |\n|---|---|---|"%(n,len(only[n])))
    for k in only[n]: o.append("| %s | %s | %s |"%(k,R[k]['name'],', '.join(S[n][k][:3])))
o.append("\n## Nieczytane w żadnym scenariuszu – zapisywalne (kandydaci na martwe/zależne od funkcji)\n| PID | nazwa |\n|---|---|")
for r in unread_rw: o.append("| %s | %s |"%(r['id_hex'],r['name']))
open('/home/user/estyma_re/docs/PARAMETRY_KONFIGURACJE.md','w').write('\n'.join(o)+'\n')
print({n:len(S[n]) for n in names},len(common),len(allread),len(unread),len(unread_rw),{n:len(v) for n,v in only.items()})
