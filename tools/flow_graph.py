#!/usr/bin/env python3
"""Graf funkcjonalny FW2213TK: CAN RX -> handler -> RAM/parametry -> podsystemy logiki -> nadawcy TX -> ramki TX.
Wejscia (wszystkie z repo): all.asm (deasemblacja; ARGV[1]), tools/static_access.run (dostepy abs/argN, wywolania z obiektem),
docs/PROTOKOL_CAN.md §3 (handlery RX), docs/flow/tx_callers.json (tools/tx_callers.py), docs/parametry.csv (PID<->adres RAM),
docs/static_param_access.json. Wyjscie: docs/flow/flow_graph.json (wezly/krawedzie z dowodem) + docs/FLOW_GRAF.md (Mermaid + statystyki).
Krawedzie: call (bl z analizy), W/R (strh/ldr do adresu bezwzglednego RAM), rx (tabela §3), tx (hook CanSend, LR). Dowod = typ krawedzi [W]/[Ś]."""
import sys, re, csv, json, bisect, collections, os
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, 'tools')
import static_access as sa
ASM = sys.argv[1] if len(sys.argv) > 1 else '/tmp/claude-0/s/997974345281/scratchpad/all.asm'
src = open('tools/coverage_matrix.py', encoding='utf-8').read()
i = src.index('ANCH = ['); ns = {}; exec(src[i:src.index(']\n', i) + 2], ns); ANCH = ns['ANCH']
ANCH = sorted(ANCH, key=lambda x: x[0]); AA = [a for a, _ in ANCH]
def sub(addr):
    k = bisect.bisect_right(AA, addr) - 1
    return ANCH[k][1] if 0 <= k < len(ANCH) and ANCH[k][1] else None
SHORT = {'Start systemu, konstruktory, tabela rejestracji parametrów': 'Start/rejestracja', 'Kanały I/O modułów CAN, nadzór węzłów, timery programowe': 'Kanały CAN IO',
         'SDO serwer (0x604/0x584)': 'SDO serwer', 'Rozsyłanie zmienionych parametrów (param_push)': 'param_push', 'Tabela parametrów: odczyt/zapis/EEPROM': 'Tabela parametrów',
         'Zapalarka, detektor płomienia, filtr temperatury kotła/spalin': 'Zapalarka/płomień', 'Agregator odbiorników ciepła': 'Agregator ciepła',
         'Wyjścia dwustanowe, tryby testowe': 'Wyjścia dwustanowe', 'Autokonfiguracja modułów, wyjścia wykonawcze': 'Autokonfig/wyj.wykonawcze',
         'Palnik: tik, selektor stanów, handlery stanów': 'Palnik', 'Podajniki, paliwo (księgowanie, alarmy 50/51)': 'Podajniki/paliwo',
         'Kocioł: mode, pompa kotła, regulator mocy, mieszacz powrotu': 'Kocioł', 'CWU, pompa CWU, cyrkulacja, antylegionella': 'CWU',
         'CAN RX: dekodery PDO/SDO, moduły lambda/przepływomierze': 'CAN RX dekodery', 'Dmuchawa/wentylator spalin, biblioteka PID': 'Dmuchawa/PID',
         'Warstwa dostępu do parametrów dla GUI (BOOT+GUI)': 'Dostęp GUI', 'Magazyn paliwa zewnętrzny, czyszczenie wymiennika': 'Magazyn zewn./wymiennik',
         'Obszar przed palnikiem (nierozpoznany)': 'Przed palnikiem', 'HAL / RTC / pomocnicze (0x0806F–0x08071)': 'HAL/RTC', 'Menedżer alarmów': 'Alarmy',
         'Temperatura zewnętrzna, lato/zima': 'Temp. zewn.', 'Reszta (0x08076000–0x08080000)': 'Reszta 0x0807x'}
def S(addr):
    n = sub(addr); return SHORT.get(n, n) if n else None

acc, calls = sa.run(ASM)
# RAM <-> PID
PAR = list(csv.DictReader(open('docs/parametry.csv')))
RAM2PID = {}
for p in PAR:
    try: RAM2PID[int(p['ram'], 16)] = (p['id_hex'], p['name'])
    except: pass
# --- RX z PROTOKOL_CAN §3
pc = open('docs/PROTOKOL_CAN.md', encoding='utf-8').read()
t3 = pc[pc.index('## 3. Ramki odbierane'):]; t3 = t3[:t3.index('\n## ', 5)]
RX = []
for l in t3.splitlines():
    if not l.startswith('|') or l.startswith('|---') or 'Klasa' in l: continue
    c = [x.strip() for x in l.strip('|').split('|')]
    m = re.search(r'`0x(8[0-9A-Fa-f]{6}|08[0-9A-Fa-f]{6})`', c[0])
    h = int(m.group(1), 16) if m else None
    if h and h < 0x08000000: h += 0x08000000 if h >= 0x800000 else 0
    RX.append({'klasa': re.sub(r'`[^`]*`', '', c[0]).strip(' ()'), 'handler': h, 'node': c[1], 'cob': c[2]})
TX = json.load(open('docs/flow/tx_callers.json'))
def txgrp(cob):
    v = int(cob, 16)
    if v == 0x584: return 'SDO push 0x584'
    if v == 0x704: return 'heartbeat 0x704'
    if v == 0x201: return 'dmuchawa węzeł1 0x201'
    if 0x240 <= v < 0x248 or 0x340 <= v < 0x348 or 0x440 <= v < 0x448 or 0x540 <= v < 0x548: return 'RPDO CAN IO 0x40-47'
    if v in (0x256, 0x356, 0x456, 0x556): return f'RPDO IO BIG {cob}'
    if v == 0x250 or v in (0x254, 0x255): return 'RPDO lambda/przepł. 0x250/254/255'
    if 0x26f <= v <= 0x271: return 'RPDO SLAVE 0x26F-271'
    if 0x278 <= v <= 0x27f or 0x378 <= v <= 0x37f: return 'RPDO Mini 0x78,7A-7F'
    if v >= 0x600: return 'inne 0x6xx'
    return f'inne {cob}'
G = {'nodes': {}, 'edges': []}
def node(i, typ, label=None, **kw):
    G['nodes'].setdefault(i, {'type': typ, 'label': label or i, **kw}); return i
def edge(a, b, kind, n=1, ev='W'):
    G['edges'].append({'from': a, 'to': b, 'kind': kind, 'n': n, 'ev': ev})
# call graph
callee = collections.defaultdict(set); caller = collections.defaultdict(set)
for f, ad, tg, r0, r1 in calls:
    callee[f].add(tg); caller[tg].add(f)
# propagacja baz obiektow: a0 funkcji = {adresy obiektow} z wywolan z r0=('abs',obj) lub r0=('a0',off) (punkt staly)
A0 = collections.defaultdict(set)
SEED = {0x08062B0C: 'BO', 0x08068A68: 'kociol', 0x08071D38: 'CWU', 0x08073798: 'solar', 0x080264F4: 'bufor', 0x08064104: 'paliwo', 0x0806E3C4: 'CO1'}  # wejscia obiektow (PSEUDOKOD §0a)
for fa, on in SEED.items(): A0[fa].add(sa.OBJ[on])
for _ in range(6):
    ch = False
    for f, ad, tg, r0, r1 in calls:
        if not r0: continue
        new = {r0[1]} if r0[0] == 'abs' else ({b + r0[1] for b in A0.get(f, ())} if r0[0] == 'a0' else set())
        if new - A0[tg]: A0[tg] |= new; ch = True
    if not ch: break
# RAM W/R per podsystem (abs bezposrednio + a0 przez propagowane obiekty)
W = collections.defaultdict(set); Rd = collections.defaultdict(set)   # ram -> {sub}
NOBJ = 0
for f, ad, mn, base, off in acc:
    s = S(f)
    if not s: continue
    if base == 'abs': rams = [off]
    elif base == 'a0': rams = [b + off for b in A0.get(f, ())]; NOBJ += bool(rams)
    else: continue
    for ram in rams: (W if mn.startswith('st') else Rd)[ram].add(s)
SKIP_SUBS = {'Tabela parametrów', 'param_push', 'Dostęp GUI', 'SDO serwer', 'Start/rejestracja'}   # infrastruktura (rejestr parametrów) - nie dane sterowania
# PID: zapis/odczyt per podsystem (static_param_access, obiekty rozwiazane)
SPA = json.load(open('docs/static_param_access.json')); PW = collections.defaultdict(set); PR = collections.defaultdict(set)
for pid, v in SPA.items():
    for f, a, mn, rw in v:
        sb = S(int(f, 16))
        if sb: (PW if rw == 'W' else PR)[pid].add(sb)
PIDFLOW = collections.defaultdict(set)   # (A,B) -> {pid}
for pid, ws in PW.items():
    for r in PR.get(pid, ()):
        for w in ws:
            if w != r: PIDFLOW[(w, r)].add(pid)
# podsystem -> podsystem (RAM)
flow = collections.Counter()
for ram, ws in W.items():
    for r in Rd.get(ram, ()):
        for w in ws:
            if w != r and w not in SKIP_SUBS and r not in SKIP_SUBS: flow[(w, r)] += 1
for k, v in PIDFLOW.items():
    if k[0] not in SKIP_SUBS and k[1] not in SKIP_SUBS: flow[k] += len(v)
# call podsystem -> podsystem
cflow = collections.Counter()
for f, ad, tg, _, _ in calls:
    a, b = S(f), S(tg)
    if a and b and a != b and a not in SKIP_SUBS and b not in SKIP_SUBS: cflow[(a, b)] += 1
# RX -> podsystem handlera i podsystemy osiagalne (BFS po wywolaniach, glebokosc 3)
def reach(h, d=3):
    seen = {h}; fr = {h}
    for _ in range(d):
        fr = {t for f in fr for t in callee.get(f, ()) if t not in seen}; seen |= fr
    return seen
rows = []
for r in RX:
    if not r['handler']: continue
    fs = reach(r['handler']); subs = collections.Counter(S(x) for x in fs if S(x))
    wrote = collections.Counter(); pids = set()
    for f, ad, mn, base, off in acc:
        if base == 'abs' and mn.startswith('st') and f in fs:
            if off in RAM2PID: pids.add(RAM2PID[off][0])
    r['reach_subs'] = dict(subs.most_common(6)); r['pid_zapis'] = sorted(pids)
# TX: nadawca -> grupa; upstream BFS (callers) 3 poziomy -> podsystemy logiki
txrows = collections.defaultdict(lambda: {'cob': [], 'senders': collections.Counter()})
for cob, d in TX.items():
    g = txgrp(cob); txrows[g]['cob'].append(cob)
    for fn, n in d.items(): txrows[g]['senders'][fn] += n
def up(f, d=4):
    seen = {f}; fr = {f}
    for _ in range(d):
        fr = {c for x in fr for c in caller.get(x, ()) if c not in seen}; seen |= fr
    return seen
for g, v in txrows.items():
    ups = set()
    for fn in v['senders']: ups |= up(int(fn, 16))
    v['up_subs'] = dict(collections.Counter(S(x) for x in ups if S(x) and S(x) not in SKIP_SUBS).most_common(8))
G['rx'] = RX; G['tx'] = {g: {'cob': v['cob'], 'senders': dict(v['senders']), 'up_subs': v['up_subs']} for g, v in txrows.items()}
G['flow_ram'] = [[a, b, n] for (a, b), n in flow.most_common()]; G['flow_pid'] = {f'{a} -> {b}': sorted(v) for (a, b), v in PIDFLOW.items()}
G['flow_call'] = [[a, b, n] for (a, b), n in cflow.most_common()]
os.makedirs('docs/flow', exist_ok=True)
json.dump(G, open('docs/flow/flow_graph.json', 'w'), indent=1, ensure_ascii=False)

# ---------- Markdown + Mermaid ----------
def mid(s): return 'n' + re.sub(r'\W', '_', s)
L = ['# Graf funkcjonalny FW2213TK (CAN RX → logika → TX)', '',
     'Generowany: `python3 tools/flow_graph.py` (dane: deasemblacja, `static_access`, PROTOKOL_CAN §3, `tx_callers.json`). Krawedz „RAM” = podsystem A **zapisuje**, B **czyta** ten sam adres RAM (statyka, adresy bezwzgledne z puli literalow) [Ś]; „call” = bezposrednie `bl`; RX/TX = [W] (tabela §3 / hook CanSend). **Nie obejmuje** wywolan wirtualnych/przez wskazniki i dostepow przez wskaznik w obiekcie (zob. §3 „Ograniczenia”). Infrastruktura rejestru parametrow pominieta, zeby nie zaslaniala sterowania.', '',
     '## 1. Podsystemy: przepływ danych (RAM) i wywołań', '', '```mermaid', 'flowchart LR']
used = set()
def add(a):
    if a not in used: used.add(a); L.append(f'  {mid(a)}["{a}"]')
for (a, b), n in sorted(flow.items(), key=lambda x: -x[1])[:60]:
    add(a); add(b); L.append(f'  {mid(a)} -->|{n}| {mid(b)}')
L += ['```', '', f'Pokazano {min(60,len(flow))} z {len(flow)} par (liczba = adresów RAM wspólnych: zapis→odczyt). Pełne dane: `docs/flow/flow_graph.json`.', '',
      '## 2. Wejścia CAN → handler → zasięg', '', '| klasa RX | handler | COB-ID | podsystemy osiągalne z handlera (≤3 wywołania) | PID zapisane (bezpośr. adres RAM) |', '|---|---|---|---|---|']
for r in RX:
    if r['handler']:
        L.append(f"| {r['klasa']} | `{r['handler']:#010x}` | {r['cob'][:60]} | {', '.join(f'{k} ({v})' for k, v in r['reach_subs'].items())} | {', '.join(r['pid_zapis'][:8])}{'…' if len(r['pid_zapis'])>8 else ''} |")
L += ['', '## 3. Wyjścia TX → nadawca → podsystemy powyżej (≤4 poziomy wywołań wstecz)', '', '| grupa TX | COB-ID | nadawcy (LR) | podsystemy „powyżej” |', '|---|---|---|---|']
for g, v in sorted(txrows.items()):
    cb = v['cob']; cs = f'{cb[0]}..{cb[-1]} ({len(cb)})' if len(cb) > 2 else ', '.join(cb)
    L.append(f"| {g} | {cs} | {', '.join(f'`{k}`' for k in list(v['senders'])[:4])} | {', '.join(f'{k} ({n})' for k, n in v['up_subs'].items())} |")
# --- TX: podsystemy z lancuchow wywolan (stan jalowy) + wyjscia testowe
CH = json.load(open('docs/flow/tx_chains.json')); CT = json.load(open('docs/flow/tx_chains_tests.json'))
txsub = collections.defaultdict(collections.Counter)
for cob, d in CH.items():
    for f in d:
        sb = S(int(f, 16))
        if sb and sb not in SKIP_SUBS and int(f, 16) != 0x08072c94: txsub[txgrp(cob)][sb] += 1
G['tx_podsystemy'] = {k: dict(v) for k, v in txsub.items()}; G['tx_testy'] = CT
# --- RX dynamicznie: COB -> zapis RAM (rx_writes) -> odczyt (rx_readers)
RW = json.load(open('docs/flow/rx_writes.json')); RRd = json.load(open('docs/flow/rx_readers.json'))
def rxclass(cob):
    v = int(cob, 16); n = v & 0x7f if v >= 0x580 else v & 0xff
    if v >= 0x700: return 'heartbeat 0x70x'
    if v >= 0x580: return 'obecność 0x58x'
    if 0x240 <= v < 0x258: return 'obecność panelu 0x24x'
    n &= 0x7f if n >= 0xC0 else 0xff
    n = {0xC0: 0, 0xD0: 0}.get(n, n)
    n = (v & 0xff) - 0x80 if (v & 0xff) >= 0xC0 else (v & 0xff)
    if 0x40 <= n <= 0x47: return f'CAN IO {n-0x40}'
    if 0x48 <= n <= 0x4C: return 'czujniki radiowe 0x48-4C'
    if n == 0x50: return 'moduł lambda 0x50'
    if n in (0x54, 0x55): return 'przepływomierze 0x54/55'
    if n in (0x56, 0x57): return 'IO BIG 0x56/57'
    if n == 0x5b: return 'radio gateway 0x5B'
    if 0x64 <= n <= 0x67: return 'VIDE ROOM 0x64-67'
    if n in (0x6f, 0x70, 0x71): return 'SLAVE 0x6F-71'
    if n in (0x78,) or 0x7a <= n <= 0x7f: return 'CAN IO Mini 0x78,7A-7F'
    return f'inne {cob}'
RXD = collections.defaultdict(lambda: {'cob': set(), 'writers': collections.Counter(), 'addr': {}})
for cob, d in RW.items():
    c = rxclass(cob)
    for a, e in d.items():
        if int(a, 16) < 0x20014000: continue
        r = RXD[c]; r['cob'].add(cob)
        for f in e['fn']: r['writers'][f] += 1
        r['addr'][a] = e['size']
RXUP = {}; DERIVED = {}
RXFLOW = collections.defaultdict(collections.Counter)   # klasa -> podsystem czytajacy -> adresy
RXREAD = {}
for c, r in RXD.items():
    wr = set(r['writers']); consumers = collections.defaultdict(set)
    for a, sz in r['addr'].items():
        for k in range(sz):
            for f, n in RRd.get(f'0x{int(a,16)+k:08x}', {}).items():
                if f in wr or int(f, 16) in (0x08073b80, 0x08025328): continue   # sam handler/dyspozytor
                consumers[f].add(a)
    for f, ads in consumers.items():
        sb = S(int(f, 16))
        if sb and sb not in SKIP_SUBS: RXFLOW[c][sb] += len(ads)
    UPS = collections.Counter()
    for f in consumers:
        if int(f, 16) in (0x080215f6,): continue
        for u in up(int(f, 16), 2) - {int(f, 16)}:
            sb = S(u)
            if sb and sb not in SKIP_SUBS and sb != 'Kanały CAN IO' and sb != 'CAN RX dekodery': UPS[sb] += 1
    # hop 2: konsument zapisuje parametr (static_param_access W) -> kto go czyta (R) = logika za polem pochodnym [Ś]
    DER = collections.Counter(); DP = set()
    for f in consumers:
        fa = f'0x{int(f,16):08X}'
        for pid, v in SPA.items():
            if any(x[0].upper() == fa and x[3] == 'W' for x in v):
                DP.add(pid)
                for sb in PR.get(pid, ()):
                    if sb not in SKIP_SUBS: DER[sb] += 1
    DERIVED[c] = {'pid': sorted(DP)[:12], 'podsystemy': dict(DER.most_common(6))}
    RXUP[c] = dict(UPS.most_common(6))
    RXREAD[c] = {f: len(a) for f, a in sorted(consumers.items(), key=lambda x: -len(x[1]))[:6]}
G['rx_dynamic'] = {c: {'cob': sorted(r['cob']), 'handlery': dict(r['writers']), 'adresy': len(r['addr']), 'konsumenci_podsystemy': dict(RXFLOW[c]), 'konsumenci_funkcje': RXREAD[c], 'logika_za_konsumentem': RXUP[c], 'pochodne': DERIVED[c]} for c, r in RXD.items()}
json.dump(G, open('docs/flow/flow_graph.json', 'w'), indent=1, ensure_ascii=False)
L += ['', '## 4. Wyjścia fizyczne: parametr testowy → ramka TX → nadawca [W, emulacja]', '',
      'Wymuszenie „… test” = 2 (ON) w emulatorze; kolumna „zmieniona ramka” to COB-ID, którego zawartość się zmieniła względem bazy (`tools/tx_chains_tests.py`). Zgodne z PSEUDOKOD §15. Brak zmian = wyjście nie reaguje w spoczynku/bez wymaganej konfiguracji.', '',
      '| test (PID) | zmieniona ramka | nadawca |', '|---|---|---|']
for t, d in CT.items():
    L.append(f"| {t} | {', '.join(d) or '— brak zmian'} | {', '.join(sorted({f for v in d.values() for f in v if f != '0x08072c94'})) } |")
L += ['', '## 5. Podsystemy logiki → grupy TX (stos wywołań w CanSend, stan jałowy) [W]', '', '```mermaid', 'flowchart LR']
for g, v in sorted(txsub.items()):
    for sb, n in v.items(): L.append(f'  {mid(sb)}["{sb}"] --> {mid(g)}["{g}"]')
L += ['```', '', '## 5b. RX → zapis RAM → konsument (dynamicznie, emulacja) [W]', '',
      'Handler zapisuje pola RAM (hook zapisu podczas obslugi ramki; wartosci rozne od poprzednich), a konsument to funkcja czytajaca te adresy w normalnej pracy (hook odczytu 6 s, `tools/rx_trace.py`, `tools/rx_readers.py`). Pominieto samego handlera i dyspozytor. Konsument = *odczyt* adresu — nie dowodzi wplywu na sterowanie, ale wskazuje, gdzie sygnal jest uzywany.', '',
      '| klasa RX | COB-ID | handler (pisze) | zapisanych slow | podsystemy-konsumenci (adresow) | top konsumenci (fn: adresow) | logika wołająca konsumentów (≤2 wywołania wstecz) | parametry zapisane przez konsumentów → czytający podsystemy [Ś] |', '|---|---|---|---|---|---|---|---|']
for c, v in sorted(G['rx_dynamic'].items()):
    cb = v['cob']; cs = f'{cb[0]}..{cb[-1]} ({len(cb)})' if len(cb) > 2 else ', '.join(cb)
    L.append(f"| {c} | {cs} | {', '.join(f'`{h}`' for h in list(v['handlery'])[:2])} | {v['adresy']} | {', '.join(f'{k} ({n})' for k, n in sorted(v['konsumenci_podsystemy'].items(), key=lambda x: -x[1])[:5]) or '—'} | {', '.join(f'`{f}`:{n}' for f, n in list(v['konsumenci_funkcje'].items())[:3])} | {', '.join(f'{k} ({n})' for k, n in v['logika_za_konsumentem'].items()) or '—'} | {', '.join(v['pochodne']['pid'][:5])} → {', '.join(f'{k} ({n})' for k, n in v['pochodne']['podsystemy'].items()) or '—'} |")
L += ['', '```mermaid', 'flowchart LR']
for c, v in sorted(G['rx_dynamic'].items()):
    for sb, n in sorted(v['konsumenci_podsystemy'].items(), key=lambda x: -x[1])[:4]:
        L.append(f'  {mid("RX "+c)}["RX {c}"] -->|{n}| {mid(sb)}["{sb}"]')
# --- 5c: skazenie roznicowe: slowo ramki RX -> parametr -> czytajacy podsystem
TF = json.load(open('docs/flow/rx_taint_fine.json')); PN = {p['id_hex']: p['name'] for p in PAR}
PRF = collections.defaultdict(set)
for pid, v in SPA.items():
    for f, a, mn, rw in v:
        if rw == 'R': PRF[pid].add(f)
L += ['```', '', '## 5c. Słowo ramki RX → parametr → logika (skażenie różnicowe, emulacja) [W]', '',
      'Zmiana jednego słowa TPDO (500 → 1500) w rozgrzanej symulacji i porównanie wartości **wszystkich 655 parametrów** po 1,2 s (`tools/rx_taint.py`; wynik `docs/flow/rx_taint_fine.json`). To domyka skok kanał → parametr, którego nie widzi statyka ani hook zapisu. Czytelnicy parametru = statyka v2 (`static_param_access.json`). Węzły bez zależności (0x7A–0x7F, brak odpowiedzi w tej konfiguracji) pominięte.', '',
      '| węzeł/COB/słowo | zmienione parametry (PID nazwa) | czytają (podsystem: funkcje) |', '|---|---|---|']
G['rx_taint'] = {}
for k, d in TF.items():
    pids = list(d)
    rd = collections.defaultdict(set)
    for q in pids:
        for f in PRF.get(q, ()): rd[S(int(f, 16)) or '?'].add(f.lower())
    G['rx_taint'][k] = {q: {'nazwa': PN.get(q), 'czytaja': {a: sorted(b) for a, b in rd.items()}} for q in pids}
    L.append(f"| {k} | {'; '.join(f'`{q}` {PN.get(q,'')}' for q in pids[:4])}{'…' if len(pids)>4 else ''} | {', '.join(f'{a}: {len(b)}' for a, b in sorted(rd.items(), key=lambda x: -len(x[1]))[:4]) or '— (brak odczytu statycznego)'} |")
json.dump(G, open('docs/flow/flow_graph.json', 'w'), indent=1, ensure_ascii=False)
# --- 7: strona wyjsc: zaburzenie wejscia -> ramka TX -> wyjscie fizyczne (scenariusz pracujacego kotla, stan 5)
import glob
TT = {}
for fp in sorted(glob.glob('docs/flow/tx_taint2_*.json')):
    TT[os.path.basename(fp)[len('tx_taint2_'):-5]] = json.load(open(fp))
OUTD = {('0x256', 0): 'pompy: CO1 / CWU(bufora) / kotła + mieszacz CO1 (B0 0x02,0x04,0x08,0x10,0x20,0x40)', ('0x256', 1): 'mieszacz CO2, pompa CO2, ruszt, zapalarka (B1 0x02..0x20)',
        ('0x356', 0): 'triak dmuchawy / podajnik palnika', ('0x356', 1): 'triak dmuchawy (opóźnienie)', ('0x356', 2): 'podajnik palnika (B2 0x01)',
        ('0x456', 0): 'podajnik zasobnika', ('0x456', 2): 'wentylator spalin (triak)', ('0x456', 3): 'wentylator spalin (triak)', ('0x556', 0): 'PWM dmuchawy (lo)', ('0x556', 1): 'PWM dmuchawy (hi)',
        ('0x201', 2): 'dmuchawa %·36 (lo)', ('0x201', 3): 'dmuchawa %·36 (hi)', ('0x240', 0): 'mieszacz CO3/CO4', ('0x340', 2): 'pompa CO3', ('0x440', 0): 'pompa CO4',
        ('0x445', 2): 'pompa solarna', ('0x27e', 0): 'czyszczenie wymiennika / cyrkulacja CWU', ('0x27f', 0): 'magazyn zewn., silnik 1', ('0x245', 0): 'mieszacz powrotu', ('0x27d', 0): 'moduł Mini (powrót)'}
PNAME = {int(q['id']): q['name'] for q in PAR}
L += ['', '## 7. Strona wyjść: zaburzenie wejścia → ramka TX/bajt → wyjście fizyczne (kocioł pellet pracujący, stan 5) [W, emulacja]', '',
      'Scenariusz bazowy: pellet, stan 5 (modulacja), płomień, kocioł 65 °C, IO BIG 0x56 obecny (`tools/tx_taint2.py`; rozgrzewka jak `pellet_cycle.py`). `fork()` na dzieci, każde stosuje **jedno** zaburzenie (słowo TPDO 0x2D6/0x3D6/0x4D6 albo zapis SDO min/max parametru) i pracuje 6 s; porównuję ładunki wszystkich ramek TX z dzieckiem-bazą. Scenariusz „bufor” dodaje moduł 0x45 (bufor T1/góra/dół, solar) i `0x2107` = 1; wiersze tego scenariusza pokazuję **tylko gdy różnią się** od pellet-bazy. **Wynik: ramki bazowe obu scenariuszy są identyczne** (pompa bufora dzieli bit 0x256 B0 0x10 z pompą CWU; bufor działa na zapotrzebowanie `0x2211` = 85 i żądanie mocy, nie na osobne wyjście). Scenariusz „CO1–4”: `0x2105`=4, `0x3502`=1, programy CO 0x2064–0x2067 = 3, węzeł 0x40 z temperaturami 30 °C; **ramki bazowe się różnią**: pompa CO2 = 0x256 B1 0x04, pompa CO3 = 0x340 B2 0x01, pompa CO4 = 0x440 B0 0x01 (włączone). Mapa parametrów per obwód: program CO2/3/4 (`0x2065`/`0x2066`/`0x2067`) → 0x256 B1 / 0x340 B2 / 0x440 B0; „Min CH temp for pump” (`0x22ea`/`0x22eb`/`0x22ec`) → te same pompy; typ czujnika pokojowego (`0x22a2`/`0x22a3`) → CO2/CO3. Mieszacze CO3/4 (0x240 B0) w tej bazie stoją w kierunku A (zasilanie zimne); dynamika mieszaczy i solara: §7b.', '',
      '| scenariusz | zaburzenie | zmienione ramki → bajty | wyjście (PSEUDOKOD §15) |', '|---|---|---|---|']
G['tx_taint'] = {}
for kind, d in TT.items():
    for k, v in d['zaburzenia'].items():
        a = k.split(':')
        if a[0] == 'sdo': pid = int(a[1], 16); nm = f"SDO `{pid:#06x}` {PNAME.get(pid, '')} = {int(a[2], 16)}"
        else: nm = f"TPDO `{a[1]}` słowo {a[2]} = {int(a[3], 16)}"
        fr = '; '.join(f"{c}: B{','.join(map(str, x['bajty']))}" for c, x in v.items())
        outs = sorted({OUTD.get((c, b), '') for c, x in v.items() for b in x['bajty']} - {''})
        G['tx_taint'][kind + '/' + k] = {'zaburzenie': nm, 'ramki': {c: x['bajty'] for c, x in v.items()}}
        if kind.startswith(('bufor', 'co4')):
            ref = {}
            for kk in ('tpdo', 'sdo'):
                if kk in TT: ref.update(TT[kk]['zaburzenia'])
            if k in ref and {c: x['bajty'] for c, x in ref[k].items()} == {c: x['bajty'] for c, x in v.items()}: continue   # bez zmian wzgledem scenariusza pellet
        scn = 'bufor (+0x45, 0x2107=1)' if kind.startswith('bufor') else ('CO1–4 (0x2105=4, 0x3502=1, programy 3, +węzeł 0x40)' if kind.startswith('co4') else 'pellet stan 5')
        if kind.startswith('bufor') and k in TT.get(kind.split('_')[-1], {}).get('zaburzenia', {}) and False: pass
        L.append(f"| {scn} | {nm} | {fr} | {'; '.join(outs)} |")
json.dump(G, open('docs/flow/flow_graph.json', 'w'), indent=1, ensure_ascii=False)
MS = json.load(open('docs/flow/mix_solar.json')) if os.path.exists('docs/flow/mix_solar.json') else None
if MS:
    L += ['', '## 7b. Mieszacze CO1–4 i solar: temperatura wejściowa → impulsy/bity wyjść [W, emulacja]', '',
          'Scenariusz: pellet stan 5 + CO1–4 (`0x2105`=4, `0x3502`=1, programy 3) + bufor/solar (`0x2107`=`0x2108`=1) + czujniki zasilania mieszaczy `0x22A5..A8`=1; węzły 0x40, 0x45, 0x56 z heartbeatem (`tools/mix_solar.py`, `docs/flow/mix_solar.json`; próbka co 1 s, widoczne tylko zmiany).', '',
          '**Mieszacze** – wejście: temperatura zasilania obiegu (parametr `0x4001..4004`; słowa: CO1 `0x2D6` w1, CO2 `0x3D6` w3, CO3/CO4 węzeł 0x40 `0x2C0..0x4C0`). Wyjście: dwa bity kierunku na mieszacz.', '',
          '| obieg | kierunek A (zasilanie za zimne → „otwieraj”) | kierunek B (za gorące → „zamykaj”) |', '|---|---|---|',
          '| CO1 | 0x256 B0 0x04 | 0x256 B0 0x08 |', '| CO2 | 0x256 B0 0x40 | 0x256 B1 0x02 |',
          '| CO3 | 0x240 B0 0x08 | 0x240 B0 0x10 |', '| CO4 | 0x240 B0 0x20 | 0x240 B0 0x40 |', '',
          'Zasilanie 11,7 °C (zimne, poniżej celu 60 °C): wszystkie kierunki A włączone **ciągle** (0x240 B0 = 0x28, 0x256 B0 = 0x76), brak impulsów B. Zasilanie 59,4 °C (blisko/ponad celem): A wyłączone, **impulsy kierunku B** co **31 s** (starty w s 19, 50, 80), czas impulsu zależny od odchyłki (8 s → 16 s) – zgodnie z §7 PSEUDOKOD (impuls = |dT|·czas_otwarcia/1000, okres 31 s); w czasie impulsu 0x240 B0 = 0x50, 0x256 B0 = 0x3A, B1 = 0x06.', '',
          '**Solar** – wejście: węzeł 0x45 TPDO3 `0x3C5`: w1 = T1 kolektor (`0x2109`), w2 = T2 zasobnik (`0x2102`), w3 = T3 (`0x2103`). Wyjście: 0x445 B2 0x01 = pompa solarna (B6 0x01 stałe w tym scenariuszu [N]).', '',
          '| test | T1 / T2 [°C] | 0x445 | status `0x3120` | moc `0x2101` |', '|---|---|---|---|---|']
    for n,lab in (('baza','T1 73,3 / T2 28,2'),('solar_T1>T2','T1 73,3 / T2 28,2 (kolektor gorętszy)'),('solar_T1<T2','T1 17,1 / T2 37,3'),('solar_zasobnik>80_T1<T2','T1 55,5 / T2 65,8'),('solar_mroz','T1 −30,3 / T2 28,2')):
        r=MS[n]; fr=r['ramki'].get('0x445',[]); sd=r['sonda']
        L.append(f"| {n} | {lab} | {' → '.join('s'+str(a)+':B2='+('1' if b[4:6]=='01' else '0') for a,b in fr)} | {sd['0x3120']} | {sd['0x2101']} |")
    L += ['', 'Wnioski: (1) T1 > T2 + 10·`0x3116` → pompa ON, status 1, moc `0x2101` ≈ 9383 [W]; (2) T1 < T2 → pompa OFF po ~7–12 s (filtr/opóźnienie), status 0, moc 0 [W]; (3) mróz (T1 ≈ −30 °C, próg `0x311B`+5) → status 3, pompa ON po ~43 s [W]; (4) statusy 5/7 (T2 > `0x3119` ≥ 70 °C) i 4 (T1 > `0x311A`−10) **nieosiągalne w emulacji**: tablica NTC wejścia obcina odczyt (maks. ≈ 76 °C kolektor, ≈ 66 °C zasobnik) – tylko z kodu (PSEUDOKOD §10) [Ś].', '']
CS = json.load(open('docs/flow/cascade.json')) if os.path.exists('docs/flow/cascade.json') else None
if CS:
    L += ['', '## 7c. Kaskada (master): energia bufora → stopień `0x3519` → komendy SDO do slave [W, emulacja]', '',
          'Scenariusz: bufor (`0x2107`=1, węzeł 0x45), `0x350C`=1 (master), `0x351A`=3 (3 slave), `0x3517`=`0x3518`=1 min (domyślnie 30), pellet stan 5 (`tools/cascade.py`, `docs/flow/cascade.json`, do 420 s na wariant).', '',
          '**Wyjście kaskady = zapis SDO do slave:** COB `0x600+n` (n = 5, 6, 7 = SLAVE 1–3), ramka `20 04 30 01 <u32>` = **zapis `0x3004:01`** (komenda/zadana slave). Wartość **`0x55` (85 = `0x2211` Buffer needed temp)** = „pracuj z zadaną”, **`0x07` = stop** (zgodnie z `FUN_080204A4`). Dodatkowo cyklicznie odczyt `40 01 20 01` = **`0x2001:01` (temperatura kotła slave)**. Master (własny kocioł) dostaje komendę wewnętrznie. Pełny skan węzłów `0x601..0x67F` (`40 18 10 02` = odczyt `0x1018:02`) idzie zawsze, także bez kaskady (przy starcie).', '',
          '| wariant | energia bufora `0x3174` | stopień `0x3519` na końcu | slave 1 (0x605) | slave 2 (0x606) | slave 3 (0x607) |', '|---|---|---|---|---|---|',
          '| bez kaskady (`0x350C`=0) | 0 | 0 | brak zapisów | brak | brak |',
          '| bufor zimny | 0 % | **4** | 0x55 od s 1 | 0x07, **0x55 od s 63** | 0x07, **0x55 od s 125** |',
          '| bufor gorący | 70 % (między min 50 a max 80) | **2** (stoi) | 0x55 od s 1 | 0x07 | 0x07 |', '',
          'Wnioski: (1) stopień rośnie co 62 s przy `0x3517`=1 min, do limitu `0x351A`+1 [W]; (2) przy energii 70 % i górze bufora 63,6 °C (> `0x2280` = 45) licznik `0x351B` zatrzymał się na 10 i stał do końca próby, stopień 2 bez zmian [W]; warunkiem jest i energia, i temperatura góry; (3) **w dół** (`0x3516` obniżone do 55 %): 4→3→2→1 co 62 s, slave dostają `0x07` w kolejności 3, 2, 1 (s 216, 278, 340) [W]; (4) pierwszy krok zaraz po włączeniu kaskady, bo `0x351B` miał wartość początkową 5678; bez ładowania bufora liczniki są zerowane, więc efekt dotyczy tylko włączenia kaskady w trakcie ładowania [W emulacja, N na sprzęcie]; (5) **ścieżka zwrotna** (`0x0807369E`): odpowiedź SDO `0x584+n` na `0x2001:01` → `0x200A+n−1` (zadane 612 → odczyt 612); bez odpowiedzi SDO działa TPDO1 `0x1EE+n` (słowo 0 = surowe NTC); po 10 odpytaniach bez odpowiedzi i bez TPDO wartość 19990 = brak czujnika [W]; (6) panel nie wysyła dla kaskady żadnych PDO.', '']
L += ['', '## 6. Ograniczenia i luki grafu', '',
      f'- Przepływ RAM statyczny: rozwiązano {NOBJ} z {sum(1 for a in acc if a[3]=="a0")} dostępów `argN+off` (obiekt znany tylko dla wywołań z `r0=stała` / wejść obiektów; `mov r0,r8` itp. gubi bazę) [Ś].',
      '- §5b (dynamika zapisów/odczytów) kończy się na polach kanału; skok kanał → parametr domyka §5c (skażenie różnicowe). Hook zapisu RAM na 0x20020000–0x20025000 destabilizuje emulator (Unicorn, derailment ~t=3000 ms), więc **funkcji pośredniczącej** (kto kopiuje pole kanału do parametru) nie znamy z adresu — [N]; znamy tylko zależność wartości [W].',
      '- §7 (wyjścia) = zależność wartości, nie ścieżka wywołań; bufor, CO2–4, mieszacze i solar pokryte w §7/§7b; kaskada w §7c; niepokryte: statusy solara 4/5/7 (nieosiągalne w emulacji, tylko z kodu).',
      '- Wywołania wirtualne (`blx rN`, vtable obiektów wyjść `0x08028D68`→`[vtbl+8]`) i kolejka zadań nie są w grafie wywołań; łącznik logika → wyjście idzie przez pole obiektu wyjścia (+6/+8). W zamian §4 daje mapę dynamiczną parametr/wyjście → ramka.',
      '- Wnioski robocze: (a) wartości z modułów trafiają do pól kanału (`0x2002132x`, `0x20023f7x`…), są czytane przez `0x0801E508` (getter kanału) i publikowane przez `param_push 0x080215F6`; (b) lambda: `0x08073E10` zapisuje `0x371F`, czyta go regulator lambda `0x08073D38`/palnik (PSEUDOKOD „Regulacja lambda”).',
      '- Następny krok: zapis kanał → parametr przez śledzenie *instrukcji* (hook CODE tylko w oknie jednego ticku) albo statyczne rozwiązanie wskaźnika kanału w `0x0801E508`.']
open('docs/FLOW_GRAF.md', 'w', encoding='utf-8').write('\n'.join(L) + '\n')
print('a0 rozwiazane', NOBJ, '/', sum(1 for a in acc if a[3]=='a0')); print('flow', len(flow), 'call', len(cflow), 'rx', sum(1 for r in RX if r['handler']), 'txgrp', len(txrows))
