#!/usr/bin/env python3
"""Porownanie realnego zrzutu parametrow kotla (HA pelletcan.probe, tylko odczyt)
z wartosciami domyslnymi (parametry.csv) i presetem modelu (presety_modeli.csv).
Uzycie: real_compare.py [zrzut.json] [model=180]  -> docs/kociol_real/POROWNANIE.md
"""
import csv, json, sys, collections, os
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
dump = sys.argv[1] if len(sys.argv) > 1 else f'{R}/docs/kociol_real/params_2026-12-16.json'
model = sys.argv[2] if len(sys.argv) > 2 else '180'
real = {k.upper().replace('0X', '0x'): v for k, v in json.load(open(dump)).items()}
par = {r['id_hex'].upper().replace('0X', '0x'): r for r in csv.DictReader(open(f'{R}/docs/parametry.csv'))}
pre = {}
for r in csv.DictReader(open(f'{R}/docs/presety_modeli.csv'), delimiter=';'):
    pre[r['PID'].upper().replace('0X', '0x')] = r.get(model)

SC = {}
_sp = f'{R}/docs/kociol_real/skale_wyswietlania.csv'
if os.path.exists(_sp):
    SC = {r['pid']: float(r['scale'] or 1) for r in csv.DictReader(open(_sp))}

def to_raw(pid, v):
    # modul TeklaPellet v2 podaje nastawy w jednostkach wyswietlanych (skala z UI panelu); live bez formatu = raw
    try: return round(float(v) / SC.get(pid, 1.0))
    except Exception: return None

def num(x):
    try: return float(x)
    except: return None

rows, diff_pre, diff_def = [], [], []
for pid in sorted(set(real) | set(par), key=lambda p: int(p, 16)):
    p = par.get(pid, {})
    rv = real.get(pid)
    dv = p.get('default')
    pv = pre.get(pid)
    exp = pv if pv not in (None, '') else dv
    rows.append((pid, p.get('name', '?'), rv, dv, pv, p.get('flags'), p.get('writable')))
    if rv is None or exp is None: continue
    e, r = num(exp), to_raw(pid, rv)
    if e is None or r is None: continue
    if r != e:
        (diff_pre if pv not in (None, '') else diff_def).append((pid, p.get('name', '?'), f'{rv} (raw {r})' if SC.get(pid, 1.0) != 1.0 else rv, dv, pv))

served = [r for r in rows if r[2] is not None]
unserved = [r for r in rows if r[2] is None and r[0] in par]
fl = collections.Counter((r[5], r[6]) for r in served)
fu = collections.Counter((r[5], r[6]) for r in unserved)
out = [f'# Kociol uzytkownika: realne nastawy vs domyslne vs preset {model}\n',
       f'Zrodlo: `{os.path.relpath(dump, R)}` (HA `pelletcan.probe`, wylacznie odczyt). '
       'Generator: `tools/real_compare.py`.\n',
       f'- PID-y w parametry.csv: {len(par)}; podane przez panel: {len(served)}; niepodane: {len(unserved)}.\n',
       '- Modul TeklaPellet v2 podaje nastawy w jednostkach wyswietlanych panelu (skala z `skale_wyswietlania.csv`, zrodlo: TeklaPelletCANv2 `data/device_model.json`); porownanie na wartosciach raw = wartosc/skala. Domyslne i presety sa raw.\n',
       '- Ponizej: wartosci rozne od presetu (lub od domyslnej, gdy preset nie nadpisuje). '
       'To sa nastawy uzytkownika/serwisu albo pomiary (liczniki, czasy, temperatury).\n',
       f'\n## Rozne od presetu {model} ({len(diff_pre)})\n', '| PID | nazwa | realna | domyslna | preset |', '|---|---|---|---|---|']
out += [f'| {a} | {b} | {c} | {d} | {e} |' for a, b, c, d, e in diff_pre]
out += [f'\n## Rozne od domyslnej, preset nie nadpisuje ({len(diff_def)})\n', '| PID | nazwa | realna | domyslna |', '|---|---|---|---|']
out += [f'| {a} | {b} | {c} | {d} |' for a, b, c, d, e in diff_def]
out += ['\n## Rozklad (flags, writable): podane vs niepodane\n', '| flags | writable | podane | niepodane |', '|---|---|---|---|']
for k in sorted(set(fl) | set(fu), key=str):
    out.append(f'| {k[0]} | {k[1]} | {fl.get(k, 0)} | {fu.get(k, 0)} |')
out += [f'\n## Niepodane przez panel ({len(unserved)})\n', ', '.join(f'{r[0]} {r[1]}' for r in unserved)]
open(f'{R}/docs/kociol_real/POROWNANIE.md', 'w').write('\n'.join(out) + '\n')
print(len(served), len(unserved), len(diff_pre), len(diff_def)); print(dict(fl)); print(dict(fu))
