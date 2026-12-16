import json,glob,csv,sys
read={};allp={}
for f in glob.glob('/tmp/dead_*_*.json'):
    d=json.load(open(f))
    for k,v in d['read'].items():
        if k in read: read[k]['pcs']=sorted(set(read[k]['pcs'])|set(v['pcs'])); read[k]['sc']+=[f.split('/')[-1].split('_')[1]]
        else: read[k]=dict(v);read[k]['sc']=[f.split('/')[-1].split('_')[1]]
    allp.update(d['all'])
rows={r['id_hex']:r for r in csv.DictReader(open('/home/user/estyma_re/docs/parametry.csv'))}
dead=[(k,allp[k],rows[k]['writable']) for k in sorted(allp) if k not in read]
rw=[x for x in dead if x[2]=='1']
open('/home/user/estyma_re/docs/PARAMETRY_MARTWE.md','w').write("# Parametry czytane / nieczytane przez logikę (hook odczytu RAM)\n\nMetoda: `tools/dead_params.py` + `tools/gen_martwe.py`; pominięte odczyty przez tabelę `0x08021664`. Scenariusze: 0 = pellet, 1 = drewno (Burning type) – każdy 1300 s, zestaw 10. **Uwaga (użytkownik): zachowanie kotła zależy od konfiguracji i funkcji – parametr „nieczytany” w danym scenariuszu może działać w innej konfiguracji (CO/CWU/solar/kaskada/bufor/moduły), więc to lista kandydatów, nie dowód martwoty.**\n\nPrzebadano %d z 639; czytane: %d; nieczytane: %d (zapisywalnych %d).\n\n## Zapisywalne, nieczytane w testowanych scenariuszach\n| PID | nazwa |\n|---|---|\n"%(len(allp),len(read),len(dead),len(rw))+"\n".join('| %s | %s |'%(k,n) for k,n,w in rw)+"\n\n## Czytane przez logikę\n| PID | nazwa | scenariusze | PC |\n|---|---|---|---|\n"+"\n".join('| %s | %s | %s | %s |'%(k,v['name'],','.join(sorted(set(v['sc']))),', '.join(v['pcs'][:3])) for k,v in sorted(read.items()))+"\n")
print(len(allp),len(read),len(dead),len(rw))
