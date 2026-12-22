#!/usr/bin/env python3
"""Macierz pokrycia RE -> docs/MACIERZ_POKRYCIA.md (liczona z danych, bez szacunkow).

Wejscia: docs/klasyfikacja_funkcji_v4.tsv, docs/static_param_access.json, docs/parametry.csv, docs/ALARMY.md,
dokumenty .md (adresy funkcji i identyfikatory parametrow wymienione w tekscie).
Definicje:
- funkcja 'opisana' = jakikolwiek adres z jej zakresu [start, start+rozmiar) wystepuje w dokumentach opisowych (kropka: SPEC, PSEUDO, LOGIKA,
  ALARMY, PROTOKOL_CAN, ANALIZA_FUNKCJI, REGULATORY_PID, MAPA_*, AUDYT);
- parametr 'opisany kanonicznie' = jego PID wystepuje w SPEC/PSEUDO/ALARMY/PROTOKOL_CAN (zakresy 0xA-0xB rozwijane);
- 'czytany' = ma odczyt w static_param_access.json (statyka v2).
Uzycie: python3 tools/coverage_matrix.py (z katalogu repo)."""
import csv, re, json, bisect, collections, os
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

DESC = ['SPECYFIKACJA_ZAMIENNIKA', 'PSEUDOKOD_STEROWNIKA', 'LOGIKA_PALNIKA', 'ALARMY', 'PROTOKOL_CAN', 'ANALIZA_FUNKCJI',
        'REGULATORY_PID', 'MAPA_POL_OBIEKTOW', 'MAPA_SYSTEMU', 'PARAMETRY_KONFIGURACJE', 'AUDYT_SPOJNOSCI']
CANON = ['SPECYFIKACJA_ZAMIENNIKA', 'PSEUDOKOD_STEROWNIKA', 'ALARMY', 'PROTOKOL_CAN']
rd = lambda n: open(f'docs/{n}.md', encoding='utf-8').read()
TXT = {n: rd(n) for n in DESC}

def pids(text):
    s = set()
    for a, b in re.findall(r'0x([0-9A-Fa-f]{4})\s*(?:–|-|\.\.)\s*(?:0x)?([0-9A-Fa-f]{4})\b', text):
        a, b = int(a, 16), int(b, 16)
        if 0 < b - a < 40: s |= set(range(a, b + 1))
    s |= {int(x, 16) for x in re.findall(r'0x([0-9A-Fa-f]{4})\b', text)}
    return s
CAN_PIDS = set().union(*(pids(TXT[n]) for n in CANON))
ANY_PIDS = set().union(*(pids(TXT[n]) for n in DESC))
ADDRS = sorted({int(a, 16) for t in TXT.values() for a in re.findall(r'0x(08[0-9a-fA-F]{6})', t)})
def doc_cov(a, size):
    i = bisect.bisect_left(ADDRS, a); return i < len(ADDRS) and ADDRS[i] < a + size

PAR = list(csv.DictReader(open('docs/parametry.csv')))
NAME = {int(p['id_hex'], 16): p['name'] for p in PAR}
SPA = json.load(open('docs/static_param_access.json'))
READ_BY = collections.defaultdict(set)   # funkcja -> {pid}
READERS = {}                              # pid -> {funkcje}
for p, v in SPA.items():
    for f, a, mn, rw in v:
        if rw == 'R':
            READ_BY[int(f, 16)].add(int(p, 16)); READERS.setdefault(int(p, 16), set()).add(int(f, 16))
FN = list(csv.DictReader(open('docs/klasyfikacja_funkcji_v4.tsv'), delimiter='\t'))

# ---------- 1. podsystemy (przedzialy adresow = kotwice z PSEUDOKOD §0a / katalogu) ----------
ANCH = [
    (0x08010000, 'Start systemu, konstruktory, tabela rejestracji parametrów'),
    (0x0801D000, 'Kanały I/O modułów CAN, nadzór węzłów, timery programowe'),
    (0x08020000, 'SDO serwer (0x604/0x584)'),
    (0x080204A4, 'Kaskada'),
    (0x08020640, 'Zapalarka, detektor płomienia, filtr temperatury kotła/spalin'),
    (0x08020CD2, 'Agregator odbiorników ciepła'),
    (0x08020FCE, 'Rozsyłanie zmienionych parametrów (param_push)'),
    (0x08021664, 'Tabela parametrów: odczyt/zapis/EEPROM'),
    (0x08024E6C, 'Menedżer alarmów'),
    (0x080258D8, 'Dmuchawa/wentylator spalin, biblioteka PID'),
    (0x080264F4, 'Bufor'),
    (0x08026384, 'Wyjścia dwustanowe, tryby testowe'),
    (0x080280FC, 'Autokonfiguracja modułów, wyjścia wykonawcze'),
    (0x08028F18, 'RTC / czas / pomocnicze'),
    (0x0802A000, None),                      # koniec obszaru logiki 1 (dalej GUI)
    (0x08061000, 'Obszar przed palnikiem (nierozpoznany)'),
    (0x08062B0C, 'Palnik: tik, selektor stanów, handlery stanów'),
    (0x08064010, 'Podajniki, paliwo (księgowanie, alarmy 50/51)'),
    (0x08066000, 'Warstwa dostępu do parametrów dla GUI (BOOT+GUI)'),
    (0x08068A68, 'Kocioł: mode, pompa kotła, regulator mocy, mieszacz powrotu'),
    (0x0806E3C4, 'Obiegi CO 1–4'),
    (0x0806EA62, 'Temperatura zewnętrzna, lato/zima'),
    (0x0806F000, 'HAL / RTC / pomocnicze (0x0806F–0x08071)'),
    (0x08071D38, 'CWU, pompa CWU, cyrkulacja, antylegionella'),
    (0x08073798, 'Solar'),
    (0x08073B80, 'CAN RX: dekodery PDO/SDO, moduły lambda/przepływomierze'),
    (0x08075630, 'Magazyn paliwa zewnętrzny, czyszczenie wymiennika'),
    (0x08076000, 'Reszta (0x08076000–0x08080000)'),
    (0x08080000, None),
]
starts = [a for a, _ in ANCH]
def sub_of(a):
    i = bisect.bisect_right(starts, a) - 1
    return ANCH[i][1] if i >= 0 else None
ROW = collections.OrderedDict()
for f in FN:
    if not f['klasa_v4'].startswith(('APP', 'INNE')): continue
    a = int(f['addr'], 16); n = sub_of(a)
    if n is None: continue
    r = ROW.setdefault(n, dict(a0=a, fn=0, B=0, dfn=0, dB=0, pids=set(), big=[]))
    sz = int(f['size']); c = doc_cov(a, sz)
    r['fn'] += 1; r['B'] += sz
    if c: r['dfn'] += 1; r['dB'] += sz
    elif sz >= 120: r['big'].append((sz, a))
    r['pids'] |= READ_BY.get(a, set())

L = ['# Macierz pokrycia RE (runda 89; liczona: `python3 tools/coverage_matrix.py`)', '',
     '**Co to jest.** Zestawienie, gdzie wiedza jest, a gdzie jej brak, policzone z danych (adresy funkcji i identyfikatory parametrów wymienione w dokumentach vs. katalog funkcji i statyczna mapa odczytów). To nie jest ocena „procent gotowości” – brak szacunków.',
     '', '**Poziomy dowodu** używane w całej dokumentacji: **[W kod]** = przeczytane w deasemblacji; **[W emul.]** = zmierzone w emulatorze Unicorn; **[W kocioł]** = odczytane z realnego kotła użytkownika (odczyt parametrów 2026-12-16, tylko wartości, brak ramek PDO poza skanem SDO); **[Ś]** wnioskowane; **[N]** niepewne. **Sprzęt: żadna część nie została zweryfikowana na sprzęcie w ruchu** (brak podsłuchu CAN).', '']

# ---------- 2. funkcje ----------
tot = [sum(r['fn'] for r in ROW.values()), sum(r['dfn'] for r in ROW.values()), sum(r['B'] for r in ROW.values()), sum(r['dB'] for r in ROW.values())]
BEH = {0x080200d0: 'serwer SDO opisany **behawioralnie** (bez adresów funkcji): PROTOKOL_CAN §2 [W], `sdo_scan.csv`, emulacja – do zamiennika wystarcza',
       0x0802906e: 'RTC: akcesory czasu/daty `0x08028F18`/`0x08028FF8` opisane w ANALIZA_FUNKCJI (leżą w obszarze 0x080280FC); reszta obszaru bez opisu [Ś]',
       0x080666ee: 'warstwa GUI (BOOT+GUI): zachowanie w DRZEWO_USTAWIEN / EKRANY_ZASOBY; nie wpływa na sterowanie – niski priorytet'}
L += ['## 1. Funkcje logiki aplikacji vs dokumentacja', '',
      f'Zakres: funkcje sklasyfikowane jako logika aplikacji (`klasyfikacja_funkcji_v4.tsv`, klasy APP_LOGIKA, APP_LOGIKA?, INNE?) w obszarach logiki (0x08010000–0x0802A000 i 0x08061000–0x08080000; obszar 0x0802A–0x08061 to GUI/TouchGFX, poza zakresem). '
      f'**Razem {tot[0]} funkcji, {tot[2]} B; opisanych {tot[1]} funkcji ({100*tot[1]//tot[0]} %), {tot[3]} B ({100*tot[3]//tot[2]} % bajtów).** '
      'Klasyfikator ma szum (klasa „?”), a podział na podsystemy to przedziały adresów od kotwic z PSEUDOKOD §0a – wiersz = obszar, nie dowód przynależności [Ś].', '',
      '| obszar (od adresu) | podsystem | funkcji | opisanych | bajtów | opisanych B | pokrycie | PID czytane statycznie | największe nieopisane (rozmiar@adres) | opis behawioralny (poza adresami) |',
      '|---|---|---|---|---|---|---|---|---|---|']
for n, r in ROW.items():
    big = ', '.join(f'{s}@{a:#010x}' for s, a in sorted(r['big'], reverse=True)[:3])
    L.append(f"| `{r['a0']:#010x}` | {n} | {r['fn']} | {r['dfn']} | {r['B']} | {r['dB']} | {100*r['dB']//max(r['B'],1)} % | {len(r['pids'])} | {big} | {BEH.get(r['a0'],'')} |")
L.append('')

# ---------- 3. stany palnika x parametry ----------
SPEC3 = TXT['SPECYFIKACJA_ZAMIENNIKA']
s3 = SPEC3[SPEC3.index('## 3. '):SPEC3.index('## 4. ')]
P3 = TXT['PSEUDOKOD_STEROWNIKA']; p3 = P3[P3.index('## 3. '):P3.index('## 4. ')]
S3 = pids(s3) | pids(p3)
HAND = [('0x08063240', 'selektor stanów (pellet)'), ('0x080633C6', 'stan 7 Czyszczenie'), ('0x080634FE', 'stan 1 Rozpalanie'),
        ('0x08063C04', 'stan 2 Rozżarzanie'), ('0x0806391C', 'stan 5 Modulacja (dozowanie, limiter)'), ('0x08063B42', 'stan 8 Podtrzymanie (pellet)'),
        ('0x080636D2', 'stan 6 Wygaszanie'), ('0x08063F24', 'dmuchawa w modulacji'), ('0x08063E5C', 'krzywa dmuchawy'),
        ('0x08062B0C', 'tik palnika (limit pracy, alarmy)'), ('0x08063FC2', 'zimny start (BKPSRAM)'), ('0x08062E76', 'alarmy/przełączanie typu paliwa'),
        ('0x080631C6', 'drewno: stan 1'), ('0x08063026', 'drewno: stan 2'), ('0x080630D4', 'drewno: stan 5'), ('0x08063174', 'drewno: stan 8'),
        ('0x08063D44', 'moc %: próbkowanie dozowania'), ('0x08063DD8', 'moc %: średnia ważona'), ('0x08063AB8', 'watchdog płomienia'),
        ('0x08063804', 'przejście do alarmu 140'), ('0x08063840', 'stan 10 (alarm) – wejście'), ('0x08063690', 'reset do stanu 0')]
L += ['## 2. Handlery palnika: parametry czytane vs opis w SPEC §3 / PSEUDOKOD §3', '',
      'Kolumna „nieopisane” to parametry, które funkcja **czyta** (statyka v2), a których PID nie pada w SPEC §3 ani PSEUDOKOD §3 – kandydaci na luki w specyfikacji (część może być opisana w innej sekcji, np. PID w §4/§6).', '',
      '| funkcja | rola | czyta PID | w SPEC/PSEUDO §3 | nieopisane w §3 (PID – nazwa; opisane gdzie indziej: *) |', '|---|---|---|---|---|']
GAPS = {}
for ad, role in HAND:
    ps = sorted(READ_BY.get(int(ad, 16), set()))
    inn = [p for p in ps if p in S3]; out = [p for p in ps if p not in S3]
    for p in out: GAPS.setdefault(p, []).append(ad)
    txt = '; '.join(f"{p:#06x} {NAME.get(p,'?')}{'*' if p in CAN_PIDS else ''}" for p in out)
    L.append(f'| `{ad}` | {role} | {len(ps)} | {len(inn)} | {txt} |')
L.append('')

# ---------- 4. parametry ----------
allp = [int(p['id_hex'], 16) for p in PAR]
rd_set = {int(p, 16) for p, v in SPA.items() if any(x[3] == 'R' for x in v)}
cls = collections.Counter()
rd_nodesc = []; nr_desc = []; inst = []
CANON_NAMES = {NAME[p] for p in CAN_PIDS if p in NAME and NAME[p]}
for p in allp:
    r = p in rd_set; d = p in CAN_PIDS
    if r and not d and NAME.get(p) in CANON_NAMES:   # instancja (CO2-4, kolejne pompy...) parametru opisanego pod ta sama nazwa
        inst.append(p); d = True
    cls[(r, d)] += 1
    if r and not d: rd_nodesc.append(p)
    if d and not r: nr_desc.append(p)
L += ['## 3. Parametry (655)', '',
      '| | wymieniony w SPEC/PSEUDO/ALARMY/PROTOKOL (to nie dowód poprawności, zob. `auto/AUDYT_W.md`) | niewymieniony tam |', '|---|---|---|',
      f'| **czytany przez logikę** (statyka v2) | {cls[(True,True)]} (w tym {len(inst)} instancji o tej samej nazwie, np. CO2–CO4) | **{cls[(True,False)]}** (luka specyfikacji) |',
      f'| **nieczytany** w statyce | {cls[(False,True)]} (RO/wyjścia/CAN lub tablice poza trackerem) | {cls[(False,False)]} (głównie GUI, harmonogramy, Wi-Fi, liczniki – `PARAMETRY_MARTWE.md`) |', '',
      f'Dowolny dokument (także LOGIKA/MAPA/KONFIGURACJE) wymienia {len(ANY_PIDS & set(allp))} z 655 parametrów.', '',
      '### 3a. Czytane przez logikę, nieopisane kanonicznie – lista luk', '',
      'Najpierw te czytane w funkcjach palnika/kotła (priorytet dla zamiennika), potem reszta. Format: PID nazwa – funkcje czytające.', '']
def prio(p):
    fs = READERS.get(p, set())
    return (0 if any(0x08062000 <= f < 0x08064200 or 0x08068A00 <= f < 0x0806A000 for f in fs) else 1, p)
for p in sorted(rd_nodesc, key=prio):
    fs = sorted(READERS.get(p, set()))
    L.append(f"- `{p:#06x}` {NAME.get(p,'?')} – {', '.join(f'{f:#010x}' for f in fs[:4])}{' …' if len(fs) > 4 else ''}")
L.append('')

# ---------- 5. alarmy ----------
tags = collections.Counter(); rows = []
for ln in open('docs/ALARMY.md', encoding='utf-8'):
    m = re.match(r'^\| (\d+) \|', ln)
    if not m or ln.count('|') < 7: continue
    c = [x.strip() for x in ln.strip().strip('|').split('|')]
    last = c[-1]
    t = 'W kod' if re.search(r'W kod|^W$|W emul|W\b', last) and 'Ś' not in last and '[N]' not in last else ('N' if 'N' in last and 'W' not in last else ('Ś' if 'Ś' in last else 'inne'))
    rows.append((int(m.group(1)), c[1][:40], last[:50])); tags[t] += 1
L += ['## 4. Alarmy (tabela zbiorcza `ALARMY.md`)', '',
      f'Wiersze: {len(rows)}; wg kolumny „pewność”: ' + ', '.join(f'{k}: {v}' for k, v in tags.most_common()) + '. Alarmy z oznaczeniem Ś/N/„inne” (warunek wnioskowany lub niepełny):', '']
for c, t, last in rows:
    if not re.fullmatch(r'W( kod| emul\.?)?', last.strip()) and 'W kod' not in last[:6]:
        L.append(f'- {c} {t} — pewność: {last}')
L.append('')

# ---------- 6. podsumowanie luk ----------
L += ['## 5. Co zostaje (stan na rundę 92)', '',
      '**Z kodu (bez kotła):** zob. §1 (największe nieopisane funkcje), §2 (parametry czytane w handlerach, nieopisane w §3), §3a (parametry czytane, nieopisane w ogóle). '
      'Otwarte konkretne pytania: `AUDYT_SPOJNOSCI.md` §C (C6, C7).', '',
      '**Wymaga podsłuchu / sprzętu** (kod tego nie rozstrzyga; procedury: `PLAN_TESTOW_SPRZET.md`): które z trzech sterowań dmuchawy jest fizycznie użyte (0x201 / 0x556 / 0x356); rozbieżność odczytu u8 przez SDO (256+v vs 0..255); znaczenie nieudokumentowanych słów PDO modułu IO BIG; heartbeat i okresowy ruch modułów; zachowanie przy utracie modułu na żywym obiegu; przebiegi czasowe na realnym kotle (czas stanów 1/2/7, moc %, dmuchawa) do porównania z modelem.', '']
open('docs/MACIERZ_POKRYCIA.md', 'w', encoding='utf-8').write('\n'.join(L) + '\n')
print('OK', tot, dict(cls), len(rd_nodesc))
