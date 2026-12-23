#!/usr/bin/env python3
"""Mapa wejsc i wyjsc panelu dla wariantow sprzetu wybieranych PRZY STARCIE: 0x3500 (modul glowny), 0x3502 (rozszerzenie CO), 0x350B (profil).
Konfiguracja jest wpisywana do RAM w konstruktorze (0x08010EC0 po odczycie ustawien, 0x08010F5C po rejestracji parametrow), czyli zanim obiekty
zostana podpiete do modulow. Kazda proba to osobny proces od tego samego stanu; porownanie z przebiegiem kontrolnym jest dokladne.
Uzycie: python3 tools/variant_map.py M R P [M R P ...]  (potem: czujniki M R P ...)  -> docs/auto/warianty/M_R_P.json ;  python3 tools/variant_map.py raport -> docs/WARIANTY_MODULOW.md
Modul moze tez sluzyc innym testom: start(cfg) zwraca World z konfiguracja obecna od startu."""
import sys, os, json, glob, struct, csv; sys.path.insert(0, '/home/user/estyma_re/tools')
import boot as B, sched as S
from unicorn import UC_HOOK_CODE
R0 = '/home/user/estyma_re/docs/'; CFG = {}; OE = B.Emu
RAMP = {int(p['id_hex'], 16): (int(p['ram'], 16), {'u8': 1, 'u16': 2, 's16': 2, 'u32': 4}.get(p['type'], 1)) for p in csv.DictReader(open(R0 + 'parametry.csv')) if p['ram'].startswith('0x2')}
class E2(OE):
    def __init__(s):
        OE.__init__(s)
        def h(uc, a, sz, u):
            for p, v in CFG.items(): uc.mem_write(RAMP[p][0], int(v).to_bytes(RAMP[p][1], 'little'))
        for a in (0x08010ec0, 0x08010f5c): s.uc.hook_add(UC_HOOK_CODE, h, begin=a, end=a)
B.Emu = E2; S.boot = B.boot
from verify_dyn3 import *
def start(cfg):
    CFG.clear(); CFG.update(cfg); w = World(); CFG.clear(); return w
ALL = {0x3501: 0, 0x2105: 4, 0x2106: 1, 0x2107: 1, 0x2108: 1, 0x350a: 1, 0x350d: 1, 0x3525: 1, 0x3529: 1, 0x374c: 5, 0x3505: 1, 0x2005: 0, **{0x22a1 + n: 3 for n in range(4)}}
NODES = [*range(0x40, 0x48), 0x50, 0x56, 0x57, 0x78, *range(0x7a, 0x80), 1]
TST = {0x229d: 'pompa CO1', 0x229e: 'pompa CO2', 0x229f: 'pompa CO3', 0x22a0: 'pompa CO4', 0x214a: 'mieszacz CO1', 0x214b: 'mieszacz CO2', 0x214c: 'mieszacz CO3', 0x214d: 'mieszacz CO4',
       0x2296: 'pompa CWU', 0x2286: 'pompa kotła', 0x216d: 'mieszacz powrotu', 0x2284: 'zapalarka', 0x2295: 'podajnik palnika', 0x2259: 'podajnik zasobnika', 0x2279: 'ruszt', 0x2283: 'dmuchawa',
       0x2293: 'wentylator spalin', 0x2285: 'czyszczenie wymiennika', 0x374a: 'cyrkulacja CWU', 0x311f: 'pompa solarna', 0x351e: 'magazyn silnik 1', 0x351f: 'magazyn silnik 2'}
OUTN = lambda i: 0x201 <= i <= 0x57f and i not in (0x250, 0x254, 0x255, 0x26f, 0x270, 0x271)
SKIP = lambda i: 0x3730 <= i <= 0x373b or i == 0x2170 or i in RADIO
RADIO = set()
def child(f):
    r, k = os.pipe(); pid = os.fork()
    if pid == 0:
        os.close(r); os.write(k, json.dumps(f()).encode()); os._exit(0)
    os.close(k); b = b''
    while (x := os.read(r, 65536)): b += x
    os.close(r); os.waitpid(pid, 0); return json.loads(b)
def wariant(m, r, p):
    w = start({**ALL, 0x3500: m, 0x3502: r, 0x350b: p}); w.nodes = set(NODES); w.B = {}
    for n in NODES:
        for k in (0x280, 0x380, 0x480): w.B[k + n] = [2500] * 4
        w.B[0x180 + n] = [0] * 4
    w.B[0x1d7] = [2000] * 4; w.step(150)
    def out(par, v):
        def f():
            for _ in range(14):
                if par: w.set((par, v))
                w.step()
            return {f'{i:03X}': d.hex() for i, d in w.out.items() if OUTN(i)}
        return f
    base = child(out(0, 0)); O = {}
    for par, nm in TST.items():
        for v in (1, 2):
            x = child(out(par, v)); d = []
            for i in sorted(set(x) | set(base)):
                a, b = bytes.fromhex(base.get(i, '00' * 8)), bytes.fromhex(x.get(i, '00' * 8))
                d += [f'0x{i} B{k} {"+" if y & ~z else "-"}0x{(y ^ z):02X}' for k, (z, y) in enumerate(zip(a, b)) if y != z]
            O.setdefault(nm, {})[v] = d
    ids = [i for i in PAR if not SKIP(i) and PAR[i]['ram'].startswith('0x')]
    def inp(c, n, v):
        def f():
            if c: w.B[c][n] = v
            for _ in range(3): w.step(10)
            return {f'{i:04X}': w.P(i) for i in ids}
        return f
    b0 = child(inp(0, 0, 0)); I = {}
    for nd in [*range(0x40, 0x48), 0x56, 0x57, 0x78, *range(0x7a, 0x80)]:
        for k in (0x180, 0x280, 0x380, 0x480):
            for n in range(4):
                x = child(inp(k + nd, n, 700)); d = [q for q in x if x[q] != b0[q]]
                if d: I[f'0x{k + nd:03X} w{n}'] = d
    os.makedirs(R0 + 'auto/warianty', exist_ok=True)
    json.dump(dict(wariant=[m, r, p], baza=base, wyjscia=O, wejscia=I, potrzebne=sorted(hex(w.m(o + 8)) for o in [0x2000ff08, 0x2000ff80, 0x2000fff8, 0x20010070, 0x200100e8, 0x20010160, 0x20024170, 0x20023f54] + [0x20021310 + 0x170 * n for n in range(8)] if w.m(o + 6))),
              open(R0 + f'auto/warianty/{m}_{r}_{p}.json', 'w'), ensure_ascii=False, indent=0, sort_keys=True)
    print(m, r, p, 'wejsc', len(I), flush=True)
def czujniki(m, r, p):
    """drugi przebieg wejsc: czujniki zasilania CO (0x22A5 = 1), pokojowe przewodowe (0x22A1 = 1), jasnosc plomienia, STB"""
    w = start({**ALL, 0x3500: m, 0x3502: r, 0x350b: p, 0x3505: 0, **{0x22a1 + n: 1 for n in range(4)}, **{0x22a5 + n: 1 for n in range(4)}}); w.nodes = set(NODES); w.B = {}
    for n in NODES:
        for k in (0x280, 0x380, 0x480): w.B[k + n] = [2500] * 4
        w.B[0x180 + n] = [0] * 4
    w.B[0x1d7] = [2000] * 4; w.step(150); f0 = R0 + f'auto/warianty/{m}_{r}_{p}.json'; D = json.load(open(f0)); need = {int(x, 16) for x in D['potrzebne']} | {0x57 if m == 0 else 0x47, 0x40, 0x7d}
    Q = [*range(0x4001, 0x4005), *range(0x2016, 0x201a), 0x2250]
    def inp(c, n, v):
        def f():
            if c: w.B[c][n] = v
            w.step(70); return [[w.P(i) for i in Q], 5 in w.act]
        return f
    b = child(inp(0, 0, 0)); I = {}
    for nd in sorted(need):
        for k in (0x280, 0x380, 0x480):
            for n in range(4):
                x = child(inp(k + nd, n, 1500)); d = [f'{q:04X}' for q, y, z in zip(Q, x[0], b[0]) if y != z]
                if d: I[f'0x{k + nd:03X} w{n}'] = d
        x = child(inp(0x180 + nd, 0, 1))
        if x[1] and not b[1]: I[f'0x{0x180 + nd:03X} B0 bit0'] = ['STB']
    D['czujniki'] = I; json.dump(D, open(f0, 'w'), ensure_ascii=False, indent=0, sort_keys=True); print(m, r, p, I, flush=True)
def uzup(m, r, p):
    """trzeci przebieg: jasnosc plomienia (4500 = ciemno -> 3000 = plomien, dlugi czas ustalania) i bity bajtow cyfrowych (zezwolenie zewnetrzne 0x2006)"""
    w = start({**ALL, 0x3500: m, 0x3502: r, 0x350b: p}); w.nodes = set(NODES); w.B = {}
    for n in NODES:
        for k in (0x280, 0x380, 0x480): w.B[k + n] = [4500] * 4
        w.B[0x180 + n] = [0] * 4
    w.B[0x1d7] = [2000] * 4; w.step(300); I = {}; f0 = R0 + f'auto/warianty/{m}_{r}_{p}.json'
    M = [0x56, 0x57] if m == 0 else [0x46, 0x47]
    def inp(c, n, v, t=150):
        def f():
            if c: w.B[c][n] = v
            w.step(t); return [w.P(0x2250), w.P(0x2006)]
        return f
    b = child(inp(0, 0, 0))
    for nd in M:
        for k in (0x280, 0x380, 0x480):
            for n in range(4):
                x = child(inp(k + nd, n, 3000))
                if x[0] != b[0]: I.setdefault(f'0x{k + nd:03X} w{n}', []).append('2250')
    w.B = {k: ([2000] * 4 if k >> 7 != 3 else [0] * 4) for k in w.B}; w.B[0x1d7] = [2000] * 4
    if m == 0: w.B[0x2d7] = [2000, 0, 0, 0]
    w.step(200); b = child(inp(0, 0, 0))
    def bity(c, n, v): return child(inp(c, n, v, 100))[1] != b[1]
    for nd in M if m == 0 else ():                          # najpierw cale slowo, bity tylko w slowie, ktore dziala; 0x3500 = 1 ma zezwolenie w slowie analogowym (pierwszy przebieg)
        for k in (0x180, 0x280, 0x380, 0x480):
            c = k + nd
            if c == 0x1d7 or c not in w.B: continue
            for n in range(4):
                old = w.B[c][n]; cyf = k == 0x180 or (c == 0x2d7 and n)
                if cyf and bity(c, n, old ^ 0xffff):
                    for z in range(16):
                        if bity(c, n, old ^ (1 << z)): I.setdefault(f'0x{c:03X} w{n} bit {z}', []).append('2006')
                elif not cyf and any(bity(c, n, v) for v in (100, 4000)): I.setdefault(f'0x{c:03X} w{n}', []).append('2006')
    D = json.load(open(f0)); D['uzup'] = I; D['uzup_baza'] = b; json.dump(D, open(f0, 'w'), ensure_ascii=False, indent=0, sort_keys=True); print(m, r, p, b, I, flush=True)
def alarmy():
    """alarmy braku modulu dla 48 kombinacji (warianty x liczba obiegow CO); obecny tylko BIG 0x56"""
    W = ['p3500,p3502,p350B,obiegi_CO,alarmy']
    for m in (0, 1):
        for r in (0, 1):
            for p in (1, 2, 3):
                for c in (1, 2, 3, 4):
                    def f():
                        w = start({0x3500: m, 0x3502: r, 0x350b: p, 0x2105: c}); w.sm.run_estyma(4000); w.nf = len(w.sm.frames); w.step(700); return sorted(a for a in w.act if 100 <= a < 125)
                    W.append(f"{m},{r},{p},{c},{' '.join(map(str, child(f)))}")
    open(R0 + 'auto/warianty/alarmy.csv', 'w').write('\n'.join(W) + '\n')
def raport():
    D = {tuple(json.load(open(f))['wariant']): json.load(open(f)) for f in glob.glob(R0 + 'auto/warianty/*.json')}; K = sorted(D, key=lambda k: (k != (0, 0, 2), k)); b = D[(0, 0, 2)]
    NAZ = {int(p['id_hex'], 16): p['name'] for p in csv.DictReader(open(R0 + 'parametry.csv'))}
    POMIN = {'2122', '2277', '4011', '3174', '311C', '3120', '2101'}      # liczniki i wartosci wtorne zmieniajace sie same
    def we(d):
        r = {}
        for z in ('wejscia', 'czujniki', 'uzup'):
            for c, v in d.get(z, {}).items():
                for q in v:
                    if q not in POMIN: r.setdefault(q, set()).add(c)
        return {q: ', '.join(sorted(c)) for q, c in r.items()}
    wy = lambda d, n: ' / '.join(', '.join(d['wyjscia'][n].get(x, [])) or '–' for x in ('1', '2'))
    kom = lambda x, y: x if x == y else f'**{x}**'
    gl = [f'{m}/{r}/{p}' for m, r, p in K]
    A = {(r['p3500'], r['p3502'], r['p350B'], r['obiegi_CO']): r['alarmy'].replace(' ', ', ') for r in csv.DictReader(open(R0 + 'auto/warianty/alarmy.csv'))}
    L = ['# Warianty modułów: które wyjście i czujnik siedzi w której ramce', '',
         'Plik generowany: `python3 tools/variant_map.py M R P`, potem `czujniki M R P`, `uzup M R P`, `alarmy`, na końcu `raport`. Pewność: [W emulacja r.99], sprzęt niesprawdzony.', '',
         'Układ zależy od trzech parametrów czytanych **tylko przy starcie panelu** (zmiana w trakcie pracy niczego nie przepina): `0x3500` moduł główny (0 = CAN IO BIG 0x56, 1 = CAN IO 6 0x46), `0x3502` rozszerzenie CO (0 = CAN IO 0 0x40, 1 = moduły Mini), `0x350B` numer profilu (1, 2, 3). Zmapowane wszystkie 12 kombinacji.',
         'Nagłówek kolumny = `0x3500`/`0x3502`/`0x350B`. **0/0/2 = układ kotła użytkownika.** Pogrubione = inaczej niż tam.', '',
         '## Moduły wymagane i alarm przy braku', '', '| wariant | moduły włączane przy pełnej konfiguracji (CO1–4, solar, magazyn) |', '|---|---|',
         *[f"| {g} | {', '.join(D[k]['potrzebne'])} |" for g, k in zip(gl, K)], '',
         'Lista powyżej to komplet przy CO1–4. Zmierzone alarmy braku modułu zależnie od liczby obiegów CO (moduły odłączone od startu, 70 s):', '',
         '| wariant | CO1 | CO1–2 | CO1–3 | CO1–4 |', '|---|---|---|---|---|',
         *[f"| {g} | " + ' | '.join(A[(*map(str, k), str(c))] or '–' for c in range(1, 5)) + ' |' for g, k in zip(gl, K)], '',
         'Moduł BIG (0x56) był w tej próbie obecny; jego brak → 110 przy `0x3500` = 0. Dodatkowo 0x45 przy solarze → 105, 0x7F przy magazynie → 123.',
         '**Pułapka 0/0/1:** gdy zginie moduł 0x40, a są tylko dwa obiegi, panel nie zgłosi alarmu i dalej wysyła rozkazy CO2 w pustkę. W zamienniku wymagać modułu, na którym siedzi używana funkcja.',
         'Położenie CO2: 0/0/1 i 1/0/x → CAN IO 0 (0x40); 0/0/2, 0/0/3, 0/1/2, 0/1/3 → BIG (0x56); 0/1/1 i 1/1/x → Mini 2 (0x7A).', '',
         '## Wyjścia: bity po wymuszeniu testu (1 = WYŁ / 2 = ZAŁ)', '', 'Zapis `B0 +0x04` = bajt i ustawiany bit; `-` = bit zdejmowany względem stanu spoczynkowego. Mieszacz powrotu w spoczynku domyka się, więc test pokazuje tylko zdjęcie tego bitu.', '',
         '| wyjście | ' + ' | '.join(gl) + ' |', '|---' * (len(K) + 1) + '|']
    L += [f'| {n} | ' + ' | '.join(kom(wy(D[k], n), wy(b, n)) for k in K) + ' |' for n in b['wyjscia']]
    W = {k: we(D[k]) for k in K}
    L += ['', '## Wejścia: słowo ramki TPDO → parametr', '', 'Puste (–) = w tym wariancie próba nie wykryła wpływu żadnego słowa. Dla wejść cyfrowych podany bit słowa, np. `0x2D7 w1 bit 1` = bajt B2 bit 1.', '', '| parametr | ' + ' | '.join(gl) + ' |', '|---' * (len(K) + 1) + '|']
    for q in sorted(set().union(*W.values())):
        L.append(f"| {'wejście STB (alarm 5)' if q == 'STB' else f'`0x{q}` ' + NAZ.get(int(q, 16), '')} | " + ' | '.join(kom(W[k].get(q, '–'), W[(0, 0, 2)].get(q, '–')) for k in K) + ' |')
    open(R0 + 'WARIANTY_MODULOW.md', 'w').write('\n'.join(L) + '\n')
if __name__ == '__main__':
    a = sys.argv[1:]
    if a[0] in ('raport', 'alarmy'): globals()[a[0]]()
    else:
        f = wariant
        if a[0] in ('czujniki', 'uzup'): f = globals()[a[0]]; a = a[1:]
        for k in range(0, len(a), 3): f(*map(int, a[k:k + 3]))
