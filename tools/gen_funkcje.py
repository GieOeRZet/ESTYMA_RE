"""Generuje docs/FUNKCJE.md z docs/func_param_xref.json (funkcje firmware i parametry ktore czytaja/zapisuja; zrodlo: emulacja, tools/func_xref.py)."""
import json,csv
x=json.load(open('/home/user/estyma_re/docs/func_param_xref.json'))
n={int(r['id']):r['name'] or 'param_%x'%int(r['id']) for r in csv.DictReader(open('/home/user/estyma_re/docs/parametry.csv'))}
o=['# Katalog funkcji firmware (wg dostępu do parametrów)','','Źródło: `tools/func_xref.py` – hook kodu w emulatorze, 4 scenariusze (jałowy, palnik 150/500/800 dC), 20000 ticków każdy; adres efektywny instrukcji ldr/str porównany z adresami RAM parametrów. **Pokrywa tylko kod wykonany w tych scenariuszach** (pewność: wysoka co do dostępu, niska co do kompletności). R = czyta, W = zapisuje.','',
'| Funkcja | Zapisuje (W) | Czyta (R) |','|---|---|---|']
for f,v in sorted(x.items(),key=lambda t:int(t[0],16)):
    w=', '.join('%s(0x%x)'%(n[i],i) for i in v['W'][:12])+(' …+%d'%(len(v['W'])-12) if len(v['W'])>12 else '')
    r=', '.join('%s(0x%x)'%(n[i],i) for i in v['R'][:12])+(' …+%d'%(len(v['R'])-12) if len(v['R'])>12 else '')
    o.append('| `%s` | %s | %s |'%(f,w or '–',r or '–'))
open('/home/user/estyma_re/docs/FUNKCJE.md','w').write('\n'.join(o)+'\n')
