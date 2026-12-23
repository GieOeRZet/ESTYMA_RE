#!/usr/bin/env python3
"""re_auto: automatyczny rozklad firmware FW2213TK (tylko analiza, bez zapisu do binarki).

Metoda: symboliczna analiza przeplywu (static_access) rozszerzona o wskazniki czytane z pamieci. Kazdy wskaznik [obiekt+k] rozwiazuje
migawka RAM po starcie (docs/auto/ram.bin.gz z tools/dyn_cov.py), wiec wywolania wirtualne (blx) i instancje obiektow maja konkretne adresy.
Od korzeni (EstymaTask 0x08072C94, dyspozytor RX 0x08073B80) program przechodzi pary (funkcja, r0, r1) i zapisuje dostepy do RAM -> PID.

Wyniki w docs/auto/: karty.json, KARTY_FUNKCJI.md, KOLEJKA.md, WSTECZ.md, AUDYT_W.md.
Ograniczenia: wskazniki = stan migawki (zmieniane w locie sa niewidoczne); r2/r3 nie sa przenoszone; brak dowodu != falsz.
Uzycie: python3 tools/re_auto.py [--wszystko]   (--wszystko: potem takze coverage_matrix, flow_graph, gen_toc)"""
import os, sys, re, csv, json, gzip, struct, bisect, collections, subprocess
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); sys.path.insert(0, 'tools')
import static_access as S
from fwlib import D as FW, BASE as FB
ROOTS = [(0x08072C94, 'petla EstymaTask'), (0x08073B80, 'dyspozytor RX CAN')]
RAISE, CLEAR, TEST = 0x08025198, 0x08025104, 0x0802516C
CTX_MAX = 300
SECRET = set(range(0x3730, 0x373C)) | {0x2170}

# ---------- dane ----------
def disasm():
    """Deasemblacja liniowa calego obrazu, w pamieci (bez zaleznosci od ulotnego pliku)."""
    import capstone as C
    md = C.Cs(C.CS_ARCH_ARM, C.CS_MODE_THUMB | C.CS_MODE_MCLASS); md.skipdata = True
    return [(a, m, o) for a, _, m, o in md.disasm_lite(FW[:0x08080000 - FB], FB)]
def alt_disasm(a, end):
    import capstone as C
    md = C.Cs(C.CS_ARCH_ARM, C.CS_MODE_THUMB | C.CS_MODE_MCLASS)
    out = []; p = a
    while p < end:                       # wznawiaj po danych i omijaj tablice tbb/tbh (inaczej bajty tablicy psuja dalszy kod)
        q = p
        for x, n, m, o in md.disasm_lite(FW[p - FB:end - FB], p):
            out.append((x, m, o)); q = x + n
            if m in ('tbb', 'tbh'):
                N = next((int(z[2].split('#')[1], 0) for z in reversed(out[-7:-1]) if z[1].startswith('cmp') and '#' in z[2]), None)
                if N is not None and N < 256: q += ((N + 2) // 2 * 2) if m == 'tbb' else 2 * (N + 1); break
        else:
            if q < end: q += 2
        p = max(q, p + 2)
    return out
import fn_list; FNL = fn_list.load(); FN = [(r['addr'], r['size'], r['nazwa'], r['klasa_v4']) for r in FNL]
STARTS = sorted(a for a, *_ in FN); INFO = {a: (s, n, k) for a, s, n, k in FN}
BOOTF = {r['addr'] for r in FNL if 'BOOT' in r['osiagalna_z']}
def owner(a):
    i = bisect.bisect_right(STARTS, a) - 1
    return STARTS[i] if i >= 0 and a < STARTS[i] + max(INFO[STARTS[i]][0], 2) else None
PAR = [r for r in csv.DictReader(open('docs/parametry.csv'))]
PNAME = {int(r['id']): r['name'] for r in PAR}
SZ = {'u8': 1, 's8': 1, 'u16': 2, 's16': 2, 'u32': 4, 's32': 4}
RAM2PID = {}
for r in PAR:
    a = int(r['ram'], 16)
    for k in range(SZ.get(r['type'], 1)): RAM2PID.setdefault(a + k, int(r['id']))
RAM = gzip.open('docs/auto/ram.bin.gz').read(); RB = 0x20000000
def rd32(a):
    if RB <= a <= RB + len(RAM) - 4: return struct.unpack_from('<I', RAM, a - RB)[0]
    if FB <= a <= FB + len(FW) - 4: return struct.unpack_from('<I', FW, a - FB)[0]

# ---------- analiza symboliczna z dereferencja ----------
_orig = S.transfer
def transfer(st, a, mn, ops, rec):
    b = mn.split('.')[0]; o = [S.R(x) for x in re.split(r',\s*', ops)] if ops else []
    if b in ('blx', 'bx') and o and o[0] != 'lr' and not ops.startswith('#'):
        rec('call', (a, st.get(o[0]), st.get('r0'), st.get('r1')))
        if b == 'bx': return dict(st)
    mm = S.mem_re.match(ops.replace('sb', 'r9').replace('sl', 'r10').replace('fp', 'r11')) if b.startswith('ldr') and b[3:] in ('',) + S.COND and '[' in ops else None
    src = st.get(S.R(mm.group(2))) if mm else None
    out = _orig(st, a, mn, ops, rec)
    if mm and src and src[0] != 'c' and mm.group(2) != 'pc':
        out[S.R(mm.group(1))] = (('D', src[0], src[1] + (int(mm.group(3), 0) if mm.group(3) else 0)), 0)
    if b.startswith(('ldrd', 'ldm', 'pop')):
        for x in re.findall(r'r\d+|sb|sl|fp|ip|lr', ops.split('[')[0]): out.pop(S.R(x), None)
    return out
S.transfer = transfer
def depth(sym): return 1 + depth(sym[1]) if isinstance(sym, tuple) and sym[0] == 'D' else 0
def ev(sym, env):
    """(baza, przesuniecie) -> adres/wartosc lub None"""
    if sym is None: return None
    b, k = sym
    if b in ('abs', 'c'): return (b == 'abs' and k or k) & 0xffffffff
    if isinstance(b, tuple):
        if depth(b) > 5: return None
        p = ev((b[1], b[2]), env); v = rd32(p) if p is not None else None
        return None if v is None else (v + k) & 0xffffffff
    v = env.get(b); return None if v is None else (v + k) & 0xffffffff
INS = disasm(); ADDR = [x[0] for x in INS]
CACHE = {}; PART = {}      # PART: fragment LUKA_ -> funkcja, do ktorej nalezy
def joined(ins, lo, hi):
    """czy kod ins skacze (warunkowo, tablica) albo wpada w [lo, hi)"""
    if not ins: return False
    for i, (a, m, o) in enumerate(ins):
        if m in ('tbb', 'tbh') and any(lo <= t < hi for t in S.jump_table(ins, i)): return True
        if (S.cond_branch(m) or m.split('.')[0] in ('b', 'cbz', 'cbnz')) and '#' in o and lo <= int(o.split('#')[-1], 16) < hi:
            if S.cond_branch(m) or m.startswith('cb'): return True
    a, m, o = ins[-1]
    return not (S.is_return(m, o) or m.split('.')[0] in ('b', 'bx', 'udf') or a + 4 < lo)
def body(f):
    """Dostepy i wywolania funkcji f; koniec = nastepny znany poczatek funkcji."""
    if f not in CACHE:
        i = bisect.bisect_left(STARTS, f + 1); end = STARTS[i] if i < len(STARTS) else f + 0x400
        o = owner(f)
        if o is not None and o != f: end = min(end, o + INFO[o][0])
        end = min(end, f + 0x4000)
        ins = alt_disasm(f, end)
        while i < len(STARTS) and STARTS[i] == end and INFO[end][1].startswith('LUKA') and end - f < 0x4000 and INFO[end][0] < 2000 and joined(ins, end, end + INFO[end][0]):
            PART[end] = f; end += INFO[end][0]; i += 1; ins = alt_disasm(f, end)   # LUKA_ = dalszy ciag funkcji pociety przez Ghidre
        try: acc, calls = S.analyse(ins) if ins else ((), ())
        except Exception as e: acc, calls = (), (); print('analiza', hex(f), repr(e))
        CACHE[f] = ([x for x in acc if x[0] == f], [x for x in calls if x[0] == f])
    return CACHE[f]
CTX = collections.defaultdict(set); EDGE = collections.defaultdict(set); BACK = collections.defaultdict(set)
ACC = collections.defaultdict(set)      # funkcja -> {(R/W, adres, obiekt)}
ALARM = collections.defaultdict(set)    # kod -> {(funkcja, obiekt, R/C/T)}
UNRES = collections.defaultdict(set)
def code_ok(t): return t is not None and FB + 0x1ac <= (t & ~1) < 0x080A6000
CEDGE = collections.defaultdict(set); CBACK = collections.defaultdict(set)   # (funkcja, r0) -> (funkcja, r0)
ACCX = collections.defaultdict(set)     # (funkcja, r0) -> {(R/W, adres)}
DYN = json.load(open('docs/auto/dyn_cov.json')) if os.path.exists('docs/auto/dyn_cov.json') else {}
keep = lambda v: v if v is not None and RB <= v < RB + len(RAM) else None
def explore():
    q = collections.deque((f, None, None) for f, _ in ROOTS)
    for sc in DYN.values():                       # konkretne argumenty zmierzone w emulatorze
        for f, prs in sc.items():
            f = int(f, 16)
            for r0, r1 in prs:
                q.append((f, keep(r0), keep(r1)))
    while q:
        f, r0, r1 = q.popleft()
        if (r0, r1) in CTX[f] or len(CTX[f]) >= CTX_MAX: continue
        CTX[f].add((r0, r1)); env = {'a0': r0, 'a1': r1}; acc, calls = body(f)
        for _, a, mn, b, off in acc:
            x = ev((b, off), env)
            if x is not None and RB <= x < RB + len(RAM): k = 'W' if mn.startswith('str') else 'R'; ACC[f].add((k, x, r0)); ACCX[f, r0].add((k, x))
        for _, a, t, s0, s1 in calls:
            tt = t if isinstance(t, int) else ev(t, env)
            if not code_ok(tt): UNRES[f].add(a); continue
            tt &= ~1; e0, e1 = ev(s0, env), ev(s1, env)
            # argument r1 bedacy liczba, a nie adresem, zostawiamy tylko dla alarmow (inaczej eksplozja kontekstow)
            if tt in (RAISE, CLEAR, TEST) and e1 is not None and e1 < 300: ALARM[e1].add((f, r0, {RAISE: 'R', CLEAR: 'C', TEST: 'T'}[tt]))
            CEDGE[f, r0].add((tt, keep(e0))); CBACK[tt, keep(e0)].add((f, r0))
            EDGE[f].add(tt); BACK[tt].add(f); q.append((tt, keep(e0), keep(e1)))
def pids_of(f, rw=None): return {RAM2PID[x] for k, x, _ in ACC[f] if x in RAM2PID and (rw is None or k == rw)}
def lvl(root, n, g):
    seen = {root: 0}; q = collections.deque([root])
    while q:
        x = q.popleft()
        if seen[x] < n:
            for y in g[x]:
                if y not in seen: seen[y] = seen[x] + 1; q.append(y)
    return seen

# ---------- opis istniejacy ----------
DESC = ['SPECYFIKACJA_ZAMIENNIKA', 'PSEUDOKOD_STEROWNIKA', 'LOGIKA_PALNIKA', 'ALARMY', 'PROTOKOL_CAN', 'ANALIZA_FUNKCJI',
        'REGULATORY_PID', 'MAPA_POL_OBIEKTOW', 'MAPA_SYSTEMU', 'PARAMETRY_KONFIGURACJE', 'AUDYT_SPOJNOSCI', 'OPIS_FUNKCJI']
TXT = {n: open(f'docs/{n}.md', encoding='utf-8').read() for n in DESC}
DOCF = collections.defaultdict(set)
for n, t in TXT.items():
    for x in re.findall(r'0x(08[0-9a-fA-F]{6})', t):
        o = owner(int(x, 16))
        if o: DOCF[o].add(n)
CLINE = {}
for i, l in enumerate(open('docs/dekompilacja/FW2213TK_ghidra.c', encoding='utf-8', errors='replace'), 1):
    m = re.match(r'// ===== (\S+) @ 0x([0-9a-f]{8})', l)
    if m: CLINE[int(m[2], 16)] = i
ALN = {int(m[1]): m[2].strip() for m in re.finditer(r'^\| (\d+) \| ([^|]*)\|', TXT['ALARMY'], re.M)}
NAMES = {int(l.split('\t')[0], 16): l.split('\t')[1] for l in open('docs/nazwy_funkcji.tsv', encoding='utf-8').read().split('\n')[1:] if l.count('\t') >= 2}
nm = lambda f: f'`0x{f:08X}`' + (f' {NAMES[f]}' if f in NAMES else '')
pn = lambda p: f'`0x{p:04X}` {PNAME.get(p, "?")}'
OBJN = {0x20020C4C: 'palnik', 0x20020ED4: 'kocioł', 0x20020FEC: 'regulator mocy', 0x200208EC: 'CO1', 0x200209C4: 'CO2', 0x20020A9C: 'CO3', 0x20020B74: 'CO4',
        0x20022148: 'CWU', 0x200221E0: 'solar', 0x20022090: 'bufor', 0x20022300: 'paliwo', 0x20021FA0: 'konfiguracja', 0x20021E90: 'alarmy', 0x20024630: 'T zewn.'}
def on(o):
    if o is None: return '–'
    b = max((x for x in OBJN if x <= o < x + 0x400), default=None)
    return f'0x{o:08X}' if b is None else OBJN[b] + (f'+0x{o - b:X}' if o != b else '')
APP = [a for a, s_, n, k in FN if k in ('APP_LOGIKA', 'APP_LOGIKA?', 'INNE?') and (0x08010000 <= a < 0x0802A000 or 0x08061000 <= a < 0x08080000)]
DYNF = {sc: {int(f, 16) for f in v} for sc, v in DYN.items()}
def add_new():
    """funkcje NOWA (ukryte w blokach DANE) dolaczane do logiki, gdy sa osiagalne albo wykonane"""
    APP.extend(a for a, _, _, k in FN if k == 'NOWA' and a not in APP and (a in CTX or any(a in v for v in DYNF.values())))
def under(node, n=3):
    """konteksty wywolywane z node do glebokosci n"""
    return lvl(node, n, CEDGE)
def cards():
    C = {}
    for f in APP: body(f)
    for f in APP:
        if f in PART: continue
        R, W = pids_of(f, 'R') - SECRET, pids_of(f, 'W') - SECRET
        C[f] = dict(rozmiar=INFO[f][0], opisana=sorted(DOCF.get(f, ())), statycznie=f in CTX, scenariusze=[k for k, v in DYNF.items() if f in v],
                    wola=sorted(EDGE[f]), wolana_przez=sorted(BACK[f]), czyta=sorted(R), pisze=sorted(W),
                    obiekty=sorted({o for _, _, o in ACC[f] if o}), alarmy=sorted({(k, t) for k, v in ALARM.items() for g, _, t in v if g == f}), c=CLINE.get(f))
    return C
def md_cards(C):
    L = ['# Karty funkcji (automat `tools/re_auto.py`)', '', 'Jedna karta na funkcję logiki. Pochodzenie: statyka z rozwiązanymi wskaźnikami + argumenty zmierzone w emulatorze. „Scenariusze” = funkcja faktycznie się wykonała. Pełne dane: `karty.json`. Pseudo-C: numer linii w `docs/dekompilacja/FW2213TK_ghidra.c`.', '']
    cut = lambda x, n=14: ', '.join(x[:n]) + (f' … (+{len(x) - n})' if len(x) > n else '')
    for f, c in sorted(C.items()):
        L += [f'### 0x{f:08X} {NAMES.get(f, INFO[f][1])}', f"{c['rozmiar']} B; opis: {', '.join(c['opisana']) or '**brak**'}; scenariusze: {', '.join(c['scenariusze']) or 'nie wykonana'}; C: {c['c'] or 'brak'}"]
        if c['wolana_przez']: L.append('- wołana przez: ' + cut([nm(x) for x in c['wolana_przez']]))
        if c['wola']: L.append('- woła: ' + cut([nm(x) for x in c['wola']]))
        if c['obiekty']: L.append('- obiekty (r0): ' + cut([on(x) for x in c['obiekty']], 8))
        if c['czyta']: L.append('- czyta: ' + cut([pn(x) for x in c['czyta']]))
        if c['pisze']: L.append('- zapisuje: ' + cut([pn(x) for x in c['pisze']]))
        if c['alarmy']: L.append('- alarmy: ' + ', '.join(f"{k} {ALN.get(k, '')} ({dict(R='zgłasza', C='kasuje', T='sprawdza')[t]})" for k, t in c['alarmy']))
        L.append('')
    open('docs/auto/KARTY_FUNKCJI.md', 'w', encoding='utf-8').write('\n'.join(L))
def md_queue(C):
    q = []
    for f, c in C.items():
        if c['opisana']: continue
        sc = len(c['scenariusze']); up = lvl(f, 2, BACK)
        w = 4 * (sc > 0) + 2 * (c['statycznie']) + 3 * len(c['alarmy']) + min(len(c['czyta']) + 2 * len(c['pisze']), 10) + min(c['rozmiar'] / 100, 5)
        q.append((round(w, 1), f, c, [x for x in up if x != f and x in DOCF][:2]))
    q.sort(key=lambda x: (-x[0], x[1])); dead = [x for x in q if not x[2]['scenariusze'] and not x[2]['statycznie']]
    live = [x for x in q if x not in dead]; boot = [x for x in dead if x[1] in BOOTF]; dead = [x for x in dead if x[1] not in BOOTF]
    L = ['# Kolejka luk (automat)', '', f'Funkcje logiki bez opisu: **{len(q)}** z {len(C)}: **{len(live)}** żywych w pętli pracy, **{len(boot)}** osiągalnych tylko z kodu startowego (konstruktory, sterowniki, RTOS; bez wpływu na logikę w pracy) i **{len(dead)}** bez dowodu użycia (nie wykonały się w żadnym scenariuszu i statyka do nich nie dochodzi; to nie dowód, że są martwe).', '',
         'Waga = wykonanie w scenariuszu, zasięg statyczny, alarmy, parametry, rozmiar.', '', '| waga | funkcja | B | scenariusze | czyta / zapisuje | wołana z opisanej | C |', '|---|---|---|---|---|---|---|']
    for w, f, c, up in live:
        L.append(f"| {w} | {nm(f)} | {c['rozmiar']} | {len(c['scenariusze'])}/{len(DYNF)} | {'; '.join([pn(p) for p in c['czyta'][:3]] + ['→ ' + pn(p) for p in c['pisze'][:3]]) or '–'} | {', '.join(nm(x) for x in up) or '–'} | {c['c'] or '–'} |")
    L += ['', '## Tylko kod startowy', '', ', '.join(f'`0x{f:08X}` ({c["rozmiar"]} B)' for _, f, c, _ in boot), '', '## Bez dowodu użycia', '', ', '.join(f'`0x{f:08X}` ({c["rozmiar"]} B)' for _, f, c, _ in dead)]
    open('docs/auto/KOLEJKA.md', 'w', encoding='utf-8').write('\n'.join(L) + '\n'); return live, boot, dead
OUTS = [('Pompa CO1', 0x229D), ('Pompa CO2', 0x229E), ('Pompa CO3', 0x229F), ('Pompa CO4', 0x22A0), ('Mieszacz CO1', 0x214A), ('Mieszacz CO2', 0x214B), ('Mieszacz CO3', 0x214C), ('Mieszacz CO4', 0x214D),
        ('Mieszacz powrotu', 0x216D), ('Pompa CWU', 0x2296), ('Pompa cyrkulacji CWU', 0x374A), ('Pompa kotła', 0x2286), ('Pompa solarna', 0x311F), ('Ruszt', 0x2279), ('Zapalarka', 0x2284), ('Dmuchawa', 0x2283),
        ('Wentylator spalin', 0x2293), ('Podajnik palnika', 0x2295), ('Podajnik zasobnika', 0x2259), ('Czyszczenie wymiennika', 0x2285), ('Magazyn: silnik 1', 0x351E), ('Magazyn: silnik 2', 0x351F)]
RAMOF = {int(r['id']): int(r['ram'], 16) for r in PAR}; WR = {int(r['id']) for r in PAR if r['writable'] == '1'}
def tree(nodes):
    """parametry i konteksty, od ktorych zalezy zbior kontekstow logiki"""
    down = set()
    for n in nodes: down |= set(under(n))
    rd = {x for n in down for k, x in ACCX[n] if k == 'R'}; ps = {RAM2PID[x] for x in rd if x in RAM2PID} - SECRET
    return down, ps, rd
WRITERS = collections.defaultdict(set)
def section(title, nodes, L):
    down, ps, rd = tree(nodes)
    up = collections.Counter()
    for x in rd:
        for f, o in WRITERS.get(x, ()):
            if (f, o) not in down: up[f, o] += 1
    L += [f'### {title}', '- logika: ' + (', '.join(sorted(f'{nm(f)} [{on(o)}]' for f, o in nodes)) or '**nie ustalono**'),
          '- nastawy: ' + (', '.join(pn(p) for p in sorted(ps & WR)) or '–'), '- pomiary i stany: ' + (', '.join(pn(p) for p in sorted(ps - WR)) or '–'),
          '- dane wejściowe zapisują: ' + (', '.join(f'{nm(f)} [{on(o)}]' for (f, o), _ in up.most_common(8)) or '–'), '']
GET = {0x0801EBA0: 'wartość (+8)', 0x0801EBB2: 'średnia (+0xC)', 0x0801EF3E: 'ciśnienie'}
def channels():
    """(obiekt kanalu, getter) -> {PID docelowy}; getter dostaje r0 = kanal, r1 = adres parametru"""
    m = collections.defaultdict(set)
    for g in GET:
        for r0, r1 in CTX[g]:
            if r0 and r1 in RAM2PID: m[r0, g].add(RAM2PID[r1])
    return m
def md_back():
    for (f, o), v in ACCX.items():
        for k, x in v:
            if k == 'W': WRITERS[x].add((f, o))
    L = ['# Od wyjścia wstecz (automat)', '', 'Dla każdego wyjścia i alarmu: logika, która nim steruje, jej parametry (do 3 poziomów wywołań) i funkcje dostarczające dane. To zależność dostępu do danych, nie dowód warunku; warunki są w PSEUDOKOD/ALARMY.', '', '## Wyjścia fizyczne', '']
    miss = []
    for t, p in OUTS:
        x = RAMOF[p]; drv = {(f, o) for (f, o), v in ACCX.items() if o and ('R', x) in v and 0 <= x - o < 0x120}
        objs = {o for _, o in drv}; nodes = set()
        # tylko sterowniki o wlasnym, malym obiekcie: polecenie przychodzi od wolajacego z innym r0
        for (g, o), callers in list(CBACK.items()):
            if o in objs: nodes |= {(f, r) for f, r in callers if r not in objs and r is not None}
        if not nodes: nodes = drv
        if not nodes: miss.append(t)
        section(f'{t} (test `0x{p:04X}`)', nodes, L)
    L += ['## Kanał wejściowy → parametr', '', 'Kod pobiera wartość czujnika funkcją `getter(kanał, &parametr)`. Dla `0x0801EBA0`/`0x0801EBB2` (kod przeczytany): gdy moduł jest obecny ([kanał+0x20]+0xA = 0), wartość trafia do parametru, a funkcja zwraca status [kanał+0x1E]; gdy modułu nie ma, parametr się nie zmienia, a status = 3.', '', '| obiekt kanału | getter | parametr |', '|---|---|---|']
    L += [f"| `0x{o:08X}` | `0x{g:08X}` {GET[g]} | {', '.join(pn(p) for p in sorted(v))} |" for (o, g), v in sorted(channels().items())] + ['', '## Alarmy', '']
    for k in sorted(ALARM):
        n = {(f, o) for f, o, t in ALARM[k] if t == 'R'}
        if n: section(f'Alarm {k} {ALN.get(k, "")}', n, L)
    open('docs/auto/WSTECZ.md', 'w', encoding='utf-8').write('\n'.join(L)); return miss
RECZNE = {   # dostep potwierdzony w kodzie recznie, statyka go nie widzi
    0x300F: 'bajt +5 odbiornika wirtualnego 0x20008CD6, czytany w petli po odbiornikach 0x08020CD2 (wskaznik z tablicy); zmierzony wplyw na BO+0x276, r.99',
    0x4010: 'rekord 0 tablicy alarmow, petla w 0x08024E6C',
    0x3629: 'odczyt w konstruktorze 0x08010E38 (0x08010F76, 0x08010FAC), poza analiza',
    0x3664: 'stala wersji, odczytana z kotla uzytkownika'}
def audit():
    """Kazdy wiersz [W] z PID w SPEC/PSEUDOKOD: czy podana funkcja (lub jej wywolania/wolajacy) naprawde siega do PID."""
    emu = set()
    for d, _, fs in os.walk('docs/flow'):
        for f in fs: emu |= {int(x, 16) for x in re.findall(r'0x([0-9a-fA-F]{4})\b', open(os.path.join(d, f), encoding='utf-8', errors='replace').read())}
    allp = set().union(*(pids_of(f) for f in list(ACC))) if ACC else set()
    old = {int(k, 16) for k in json.load(open('docs/static_param_access.json'))}
    rows, ok, seen = [], 0, 0
    for doc in ('SPECYFIKACJA_ZAMIENNIKA', 'PSEUDOKOD_STEROWNIKA'):
        head = False
        for i, l in enumerate(TXT[doc].split('\n'), 1):
            if l.startswith('#'): head = '[W' in l; hf = [owner(int(x, 16)) for x in re.findall(r'0x(08[0-9a-fA-F]{6})', l)]
            if '[W' not in l and not head: continue
            ps = {int(x, 16) for x in re.findall(r'0x([0-9A-Fa-f]{4})\b(?!–)', l)} & set(PNAME) - SECRET
            if not ps: continue
            fs = [owner(int(x, 16)) for x in re.findall(r'0x(08[0-9a-fA-F]{6})', l)] or (hf if head else [])
            reach = set()
            for f in filter(None, fs): reach |= set(lvl(f, 3, EDGE)) | BACK[f]
            near = set().union(*(pids_of(f) for f in reach)) if reach else set()
            for p in sorted(ps):
                seen += 1
                if p in RECZNE: ok += 1; continue
                q = RAM2PID.get(RAMOF.get(p), p)      # dwa PID-y moga dzielic jeden adres RAM
                if p in near or q in near: ok += 1; continue
                w = 'inna funkcja' if fs and p in (allp | old) else 'brak adresu, dostęp jest' if p in (allp | old) else 'tylko emulacja' if p in emu else '**brak dowodu**'
                if w in ('brak adresu, dostęp jest',): ok += 1; continue
                rows.append((w, doc, i, p, [f for f in fs if f]))
    rows.sort(key=lambda r: (r[0] != '**brak dowodu**', r[0], r[1], r[2])); cnt = collections.Counter(r[0] for r in rows)
    L = ['# Audyt oznaczeń [W] (automat)', '', f'Sprawdzono {seen} par (wiersz z [W], parametr) w SPEC i PSEUDOKOD. Z dostępem w kodzie zgodnym z opisem: **{ok}**. Do sprawdzenia: ' + ', '.join(f'{k}: **{v}**' for k, v in cnt.items()) + '.', '',
         '„inna funkcja” = parametr jest używany, ale nie w podanej funkcji ani jej otoczeniu (zły adres, skrót myślowy albo ślepa plamka automatu). „tylko emulacja” = dostęp niewidoczny w statyce, parametr występuje w wynikach emulacji. Audyt sprawdza **dostęp**, nie treść zdania.', '',
         '| wynik | dokument:linia | parametr | podana funkcja |', '|---|---|---|---|']
    L += [f"| {w} | {d}:{i} | {pn(p)} | {', '.join(nm(f) for f in dict.fromkeys(fs)) or '–'} |" for w, d, i, p, fs in rows]
    L += ['', '## Potwierdzone ręcznie (automat ich nie widzi)', ''] + [f'- {pn(p)}: {t}' for p, t in RECZNE.items()]
    open('docs/auto/AUDYT_W.md', 'w', encoding='utf-8').write('\n'.join(L) + '\n'); return seen, ok, cnt
if __name__ == '__main__':
    explore(); add_new(); C = cards(); md_cards(C); live, boot, dead = md_queue(C); miss = md_back(); seen, ok, cnt = audit()
    json.dump({hex(k): v for k, v in C.items()}, open('docs/auto/karty.json', 'w'), ensure_ascii=False, indent=0)
    B = sum(c['rozmiar'] for c in C.values()); d = [c for c in C.values() if c['opisana']]
    st = {'funkcje': len(C), 'opisane': len(d), 'opisane_B_%': round(100 * sum(c['rozmiar'] for c in d) / B), 'luki_zywe': len(live), 'luki_tylko_start': len(boot), 'luki_bez_uzycia': len(dead), 'kanaly': len(channels()),
          'zasieg_statyczny': sum(c['statycznie'] for c in C.values()), 'wykonane': sum(bool(c['scenariusze']) for c in C.values()),
          'PID_z_dostepem': len(set().union(*(pids_of(f) for f in list(ACC)))), 'alarmy_z_miejscem': sum(any(t == 'R' for *_, t in v) for v in ALARM.values()),
          'wyjscia_bez_logiki': miss, 'audyt_W': [seen, ok, dict(cnt)], 'nierozwiazane_wywolania': sum(map(len, UNRES.values()))}
    json.dump(st, open('docs/auto/stan.json', 'w'), ensure_ascii=False, indent=1); print(json.dumps(st, ensure_ascii=False, indent=1))
    if '--wszystko' in sys.argv:
        for t in ('coverage_matrix', 'flow_graph', 'gen_toc'): subprocess.run([sys.executable, f'tools/{t}.py'], check=True)
