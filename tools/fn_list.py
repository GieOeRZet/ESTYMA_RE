#!/usr/bin/env python3
"""Pelny spis funkcji: klasyfikacja_funkcji_v4.tsv + funkcje znalezione przez Ghidre wewnatrz blokow DANE (np. blok
'napisy UI' 0x08074A2C, 202 kB, zawiera kod magazynu paliwa 0x080754A8.. i czyszczenia wymiennika 0x08075D50)."""
import csv, os, re
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
def load():
    """-> lista slownikow: addr, size, nazwa, klasa_v4, osiagalna_z"""
    out = [dict(addr=int(r['addr'], 16), size=int(r['size']), nazwa=r['nazwa'], klasa_v4=r['klasa_v4'], osiagalna_z=r['osiagalna_z'])
           for r in csv.DictReader(open(f'{R}/docs/klasyfikacja_funkcji_v4.tsv'), delimiter='\t')]
    have = {r['addr'] for r in out}; dane = [(r['addr'], r['addr'] + r['size']) for r in out if r['klasa_v4'] == 'DANE']
    for m in re.finditer(r'// ===== (\S+) @ (0x[0-9a-f]+) size=(\d+)', open(f'{R}/docs/dekompilacja/FW2213TK_ghidra.c', encoding='utf-8', errors='replace').read()):
        a = int(m[2], 16)
        if a not in have and any(l <= a < h for l, h in dane): out.append(dict(addr=a, size=int(m[3]), nazwa=m[1], klasa_v4='NOWA', osiagalna_z='')); have.add(a)
    return sorted(out, key=lambda r: r['addr'])
if __name__ == '__main__':
    L = load(); print(len(L), sum(r['klasa_v4'] == 'NOWA' for r in L))
