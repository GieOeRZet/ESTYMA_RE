#!/usr/bin/env python3
"""Spójność dokumentacji: wartości parametrów podane w tekście vs parametry.csv (domyślne)
i presety_modeli.csv (zestaw 10 = domyślne emulatora, 180 = kocioł użytkownika).

Szuka wzorców  0xNNNN = V,  0xNNNN (V ...),  0xNNNN: V  i zgłasza wartości, które nie są
ani wartością domyślną, ani wartością z presetu 10/180, ani granicą min/max.
Użycie: python3 tools/doc_consistency.py [plik.md ...]  (domyślnie SPECYFIKACJA + PSEUDOKOD + ALARMY)
"""
import csv, re, sys, os
R = os.path.join(os.path.dirname(__file__), '..', 'docs')
par = {}
for r in csv.DictReader(open(os.path.join(R, 'parametry.csv'))):
    par[int(r['id_hex'], 16)] = r
pre = {}
for r in csv.DictReader(open(os.path.join(R, 'presety_modeli.csv')), delimiter=';'):
    pre[int(r['PID'], 16)] = {k: r[k] for k in r if k not in ('PID', 'nazwa')}

PAT = re.compile(r'\b0x([0-9A-Fa-f]{4})\b(?:\s*„[^”]{0,60}”)?\s*(?:=|\(|:)\s*\**\s*(-?\d+(?:[.,]\d+)?)')
files = sys.argv[1:] or [os.path.join(R, f) for f in
                         ('SPECYFIKACJA_ZAMIENNIKA.md', 'PSEUDOKOD_STEROWNIKA.md', 'ALARMY.md')]
nbad = 0
for fn in files:
    for ln, line in enumerate(open(fn), 1):
        for m in PAT.finditer(line):
            pid = int(m.group(1), 16)
            if pid not in par:
                continue
            v = float(m.group(2).replace(',', '.'))
            p = par[pid]
            ok = set()
            for k in ('default', 'min', 'max', 'value_after_init'):
                try: ok.add(float(p[k]))
                except (ValueError, KeyError): pass
            for z in ('10', '180'):
                s = pre.get(pid, {}).get(z, '')
                if s.strip():
                    try: ok.add(float(s))
                    except ValueError: pass
            # jednostki x10 / x0,1 / minuty->s często w tekście
            ext = ok | {x * 10 for x in ok} | {x / 10 for x in ok} | {x * 60 for x in ok}
            if v not in ext:
                nbad += 1
                print(f'{os.path.basename(fn)}:{ln}: 0x{pid:04X} {p["name"]!r} tekst={m.group(2)} '
                      f'dom={p["default"]} min={p["min"]} max={p["max"]} '
                      f'p10={pre.get(pid,{}).get("10","")} p180={pre.get(pid,{}).get("180","")}')
print(f'# podejrzanych: {nbad}', file=sys.stderr)
