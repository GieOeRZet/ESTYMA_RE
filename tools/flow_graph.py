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
AA = [a for a, _ in ANCH]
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
json.dump(G, open('docs/flow/flow_graph.json', 'w'), indent=1, ensure_ascii=False)
L += ['', '## 4. Wyjścia fizyczne: parametr testowy → ramka TX → nadawca [W, emulacja]', '',
      'Wymuszenie „… test” = 2 (ON) w emulatorze; kolumna „zmieniona ramka” to COB-ID, którego zawartość się zmieniła względem bazy (`tools/tx_chains_tests.py`). Zgodne z PSEUDOKOD §15. Brak zmian = wyjście nie reaguje w spoczynku/bez wymaganej konfiguracji.', '',
      '| test (PID) | zmieniona ramka | nadawca |', '|---|---|---|']
for t, d in CT.items():
    L.append(f"| {t} | {', '.join(d) or '— brak zmian'} | {', '.join(sorted({f for v in d.values() for f in v if f != '0x08072c94'})) } |")
L += ['', '## 5. Podsystemy logiki → grupy TX (stos wywołań w CanSend, stan jałowy) [W]', '', '```mermaid', 'flowchart LR']
for g, v in sorted(txsub.items()):
    for sb, n in v.items(): L.append(f'  {mid(sb)}["{sb}"] --> {mid(g)}["{g}"]')
L += ['```', '', '## 6. Ograniczenia i luki grafu', '',
      f'- Przepływ RAM: rozwiązano {NOBJ} z {sum(1 for a in acc if a[3]=="a0")} dostępów `argN+off` (obiekt znany tylko dla wywołań z `r0=stała` / wejść obiektów; `mov r0,r8` itp. gubi bazę) — **większość krawędzi dane-wewnątrz-obiektu brakuje** [Ś].',
      '- Wywołania wirtualne (`blx rN`, vtable obiektów wyjść `0x08028D68`→`[vtbl+8]`) i kolejka zadań nie są w grafie wywołań; łącznik logika → wyjście idzie przez pole obiektu wyjścia (+6/+8), którego statyka nie śledzi. W zamian §4 daje mapę dynamiczną parametr/wyjście → ramka.',
      '- Handlery RX: zasięg liczony tylko po bezpośrednich `bl` (≤3), bez dekoderów wołanych przez tablicę; kolumna „PID zapisane” pusta, bo zapisy są przez wskaźnik po obiekcie węzła.',
      '- Następny krok (jeśli zgoda): śledzenie dynamiczne wskaźników (hook na każdy `str` do RAM obiektów w teście ramki) zamiast statyki — daje pełny RX → pole RAM → konsument.']
open('docs/FLOW_GRAF.md', 'w', encoding='utf-8').write('\n'.join(L) + '\n')
print('a0 rozwiazane', NOBJ, '/', sum(1 for a in acc if a[3]=='a0')); print('flow', len(flow), 'call', len(cflow), 'rx', sum(1 for r in RX if r['handler']), 'txgrp', len(txrows))
