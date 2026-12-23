#!/usr/bin/env python3
"""Generuje TOC.md: pelny spis tresci repozytorium z adnotacjami (pliki sledzone przez git).

Zrodla adnotacji (w kolejnosci): RECZNE (slownik ponizej) > tabela docs/README.md > tabela tools/README.md
> docstring/pierwszy komentarz .py > tytul .md > struktura pliku danych.
Dla plikow danych: ktory skrypt tools/ je tworzy/czyta i ktore dokumenty je cytuja.
Dla dokumentow .md: pelna lista naglowkow ## / ### z kotwicami.
Uzycie: python3 tools/gen_toc.py   (z katalogu repo; nadpisuje TOC.md)."""
import os, re, json, csv, subprocess, collections, ast

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)
FILES = sorted(subprocess.check_output(['git', 'ls-files'], text=True).split('\n'))
FILES = [f for f in FILES if f and os.path.exists(f)]
for extra in ('TOC.md', '.graphifyignore', 'tools/gen_toc.py', 'docs/AUDYT_SPOJNOSCI.md'):
    if os.path.exists(extra) and extra not in FILES: FILES.append(extra)
FILES = sorted(set(FILES))

# katalogi zwijane do jednej linii (duzo jednorodnych plikow)
COLLAPSE = {
    'zasoby/bitmapy/': 'bitmapy wyciągnięte z firmware (PNG), opis i wyzwalacze: `docs/EKRANY_ZASOBY.md`, `docs/bitmapy_*.json`',
    'docs/menu_shots/': 'zrzuty ekranów menu z emulacji GUI (`tools/ekrany_*.py`, opis `docs/EMULACJA_GUI.md`)',
    'docs/param_reads/': 'surowe odczyty parametrów per scenariusz (`tools/param_reads.py`, wynik w `docs/PARAMETRY_MARTWE.md`)',
    'zasoby/ekrany/': 'wyrenderowane ekrany GUI (PNG) – `docs/KATALOG_EKRANOW.md`',
    'zasoby/fonty/': 'fonty TouchGFX wyciągnięte z firmware',
    'tools/__pycache__/': '(cache Pythona – śmieć)',
}
GROUP = [(re.compile(r'^docs/bm_\d+\.json$'), 'docs/bm_*.json', 'opis bitmap per ekran (id bitmapy → plik, rozmiar, użycie) – `docs/EKRANY_ZASOBY.md`')]

RECZNE = {
    'docs/OPIS_FUNKCJI.md': 'opis ok. 390 funkcji: logika, moduły CAN, konstruktory, EEPROM, SDO, sprzęt, GUI, RTOS (rundy 94–95)',
    'tools/re_auto.py': 'automat RE: karty funkcji, kolejka luk, drzewa od wyjścia wstecz, audyt [W]; `--wszystko` odświeża też macierz, graf i TOC',
    'tools/dyn_cov.py': 'emulator: które funkcje się wykonują i z jakimi argumentami (15 scenariuszy, ok. 3 min) → docs/auto/dyn_cov.json',
    'tools/fn_list.py': 'pełny spis funkcji: klasyfikacja v4 + 507 funkcji ukrytych w blokach danych',
    'docs/auto/KARTY_FUNKCJI.md': 'generowane: karta każdej funkcji logiki',
    'docs/auto/KOLEJKA.md': 'generowane: funkcje bez opisu wg wagi',
    'docs/auto/WSTECZ.md': 'generowane: wyjścia i alarmy → logika → parametry → źródła danych',
    'docs/auto/AUDYT_W.md': 'generowane: sprawdzenie wpisów [W] z kodem',
    'docs/auto/karty.json': 'dane kart', 'docs/auto/stan.json': 'liczniki postępu', 'docs/auto/dyn_cov.json': 'wynik tools/dyn_cov.py',
    'docs/auto/ram.bin.gz': 'zrzut RAM z emulatora (Wi-Fi i PIN wyzerowane)',
    'docs/PLAN_TESTOW_SPRZET.md': 'plan testów na sprzęcie: fazy A (podsłuch) – D (cykl zamknięty), kryteria, otwarte pytania [Ś]/[N]',
    'tools/cascade.py': 'kaskada master: energia bufora → stopień 0x3519 → zapisy SDO 0x3004:01 do slave (fork) → docs/flow/cascade.json',
    'docs/flow/cascade.json': 'wynik tools/cascade.py',
    'tools/mix_solar.py': 'dynamika mieszaczy CO1-4 i solara: temperatura wejściowa → bity TX (fork z rozgrzanego kotła) → docs/flow/mix_solar.json',
    'docs/flow/mix_solar.json': 'wynik tools/mix_solar.py (przebiegi 0x240/0x256/0x445 + sonda parametrów)',
    'docs/PROMPTY_GUI_PER_EKRAN.md': 'osobne prompty dla Gemini na każdy ekran GUI + wspólny wstęp stylu',
    'tools/gen_gui_prompts.py': 'generator docs/PROMPTY_GUI_PER_EKRAN.md',
    'docs/SPEC_GUI_DLA_GEMINI.md': 'brief GUI dla Gemini: ekran→widget→warunek→parametry, wytyczne wizualne, gotowy prompt',
    'tools/gen_gui_spec.py': 'generator docs/SPEC_GUI_DLA_GEMINI.md (źródło: DRZEWO_USTAWIEN.md, tools/gui_spec_head.md, gui_spec_tail.md)',
    'tools/gui_spec_head.md': 'część ręczna briefu GUI (wytyczne, ekrany)',
    'tools/gui_spec_tail.md': 'prompt dla Gemini (część ręczna)',
    'docs/flow/tx_taint2_co4_all.json': 'jak tx_taint2_*, scenariusz CO1-4 (0x2105=4, 0x3502=1, programy=3): zaburzenia TPDO/SDO -> ramki TX',
    'docs/flow/tx_taint2_bufor_all.json': 'jak tx_taint2_*, scenariusz z buforem (modul 0x45 + 0x2107=1): zaburzenia TPDO/SDO -> ramki TX',
    'tools/tx_taint2.py': 'emulacja (fork): skazenie roznicowe wejscie (TPDO/SDO) -> ramki TX w scenariuszu pracujacego kotla pellet (stan 5) -> docs/flow/tx_taint2_*.json',
    'docs/flow/tx_taint2_tpdo.json': 'zaburzenia slow TPDO 0x56 -> zmienione ramki TX/bajty (kociol pracuje)',
    'docs/flow/tx_taint2_sdo.json': 'zapisy SDO (min/max) parametrow -> zmienione ramki TX/bajty (kociol pracuje)',
    'tools/rx_taint.py': 'emulacja (fork): skazenie roznicowe - zmiana slowa TPDO i porownanie 655 parametrow -> docs/flow/rx_taint*.json',
    'docs/flow/rx_taint.json': 'wezel CAN -> parametry zalezne od jego TPDO (skazenie roznicowe)',
    'docs/flow/rx_taint_fine.json': 'wezel/COB/slowo TPDO -> parametry zmienione (skazenie roznicowe, dokladnosc do slowa)',
    'tools/rx_trace.py': 'emulacja: zapisy RAM przy obsludze kazdej ramki RX (hook MEM_WRITE w inject) -> docs/flow/rx_writes.json',
    'tools/rx_readers.py': 'emulacja: kto czyta adresy RAM zapisane przez handlery RX -> docs/flow/rx_readers.json',
    'docs/flow/rx_writes.json': 'zapisy RAM per COB-ID RX (funkcja, adres, stara/nowa wartosc)',
    'docs/flow/rx_readers.json': 'odczyty adresow zapisanych przez RX per funkcja (normalna praca, 6 s)',
    'docs/FLOW_GRAF.md': 'graf funkcjonalny CAN RX -> logika -> TX (Mermaid, tabele, ograniczenia); generowany `tools/flow_graph.py`',
    'docs/flow/flow_graph.json': 'dane grafu funkcjonalnego (przeplyw podsystemow, RX, TX, testy wyjsc)',
    'docs/flow/tx_callers.json': 'kto (funkcja) wywoluje CanSend dla kazdego COB-ID TX (emulacja, tools/tx_callers.py)',
    'docs/flow/tx_chains.json': 'lancuchy wywolan do CanSend per COB-ID (stan jalowy, skan stosu)',
    'docs/flow/tx_chains_tests.json': 'parametr testowy wyjscia -> zmieniona ramka TX -> nadawca (tools/tx_chains_tests.py)',
    'tools/flow_graph.py': 'generator grafu funkcjonalnego FW (RX->logika->TX) -> docs/FLOW_GRAF.md',
    'tools/tx_callers.py': 'emulacja: hook CanSend, LR i lancuch stosu per COB-ID -> docs/flow/tx_callers.json, tx_chains.json',
    'tools/tx_chains_tests.py': 'emulacja: wymuszenie kazdego wyjscia testowego (=2) i rejestracja zmienionej ramki TX oraz nadawcy',
    'docs/MACIERZ_POKRYCIA.md': 'macierz pokrycia RE: podsystemy × funkcje/parametry/alarmy, lista luk (generowana: `tools/coverage_matrix.py`)',
    'tools/coverage_matrix.py': 'generator `docs/MACIERZ_POKRYCIA.md` (funkcje logiki vs opis w dokumentach, parametry czytane vs opisane, luki)',
    'README.md': 'opis repozytorium',
    'TOC.md': 'TEN PLIK – pełny spis treści z adnotacjami (generowany: `tools/gen_toc.py`)',
    '.gitignore': 'ignorowane: cache, build',
    '.graphifyignore': 'wykluczenia dla graphify (bitmapy, binarki, zrzuty)',
    'analiza/FW2213TK_kopia.bin': '**ORYGINAŁ firmware – tylko do odczytu**',
    'docs/FW2213TK.bin': 'kopia robocza obrazu firmware (baza 0x08010000, sha256 w docs/README.md)',
    'docs/WERYFIKACJA_EMULACJA.md': 'sprawdzenie treści opisów w emulatorze (r.96): teza, wartość oczekiwana, zmierzona, wynik',
    'docs/auto/weryfikacja_emulacja.json': 'surowe wyniki `tools/verify_dyn.py`',
    'tools/verify_dyn4.py': 'czwarta część (r.99): warianty modułów od startu, 0x57, Wi-Fi, bramka nadawania, korekta pokojowa, alarmy 1/36/201/250, cisza rusztu (ok. 3,5 min)',
    'tools/variant_map.py': 'mapa wejść i wyjść dla wariantów 0x3500/0x3502/0x350B ustawionych przy starcie (r.99)',
    'docs/WARIANTY_MODULOW.md': 'które wyjście i czujnik siedzi w której ramce, zależnie od wariantu modułów (generowany)',
    'docs/auto/warianty/': 'surowe wyniki `tools/variant_map.py`',
    'tools/verify_dyn3.py': 'trzecia część: ramki CAN, kocioł podrzędny, rzadkie alarmy, harmonogramy, czyszczenie, magazyn (ok. 4 min)',
    'tools/verify_dyn2.py': 'druga część: mieszacze, bufor, solar, kaskada, drewno (dopisuje wyniki do tego samego raportu, ok. 6 min)',
    'tools/verify_dyn.py': 'sprawdza progi, czasy i warunki z PSEUDOKOD w emulatorze (po 3 procesy, ok. 9 min całość; z nazwą testu szybciej)',
    'docs/AUDYT_SPOJNOSCI.md': '**audyt sprzeczności (r.89)**: rozstrzygnięcia, tezy obalone w LOGIKA, otwarte',
    'docs/SPECYFIKACJA_ZAMIENNIKA.md': '**ŹRÓDŁO PRAWDY nr 1** – zwarta specyfikacja algorytmów zamiennika (wartości, progi, stany)',
    'docs/PSEUDOKOD_STEROWNIKA.md': '**ŹRÓDŁO PRAWDY nr 2** – pseudokod całości w kolejności pętli 10 Hz',
    'docs/LOGIKA_PALNIKA.md': 'dziennik dochodzenia rund 1–89 (dowody, adresy); tezy obalone: AUDYT §B',
    'docs/SPECYFIKACJA_STEROWANIA.md': 'NIEAKTUALNY indeks z rund ≤ 30',
    'docs/ALARMY.md': 'alarmy: tabela zbiorcza 72 kodów (warunek, czas, kasowanie, reakcja, adres)',
    'docs/PROTOKOL_CAN.md': 'protokół CAN: SDO, PDO, moduły, mapa wejść/wyjść, heartbeat',
    'docs/PARAMETRY.md': 'tabela 655 parametrów (PID, nazwa, typ, zakres, domyślna, RAM)',
    'docs/parametry.csv': 'rejestr 655 parametrów: id_hex,id,name,type,min,max,default,flags,writable,ram – baza dla narzędzi',
    'docs/parametry_pelne.csv': 'parametry z dodatkowymi kolumnami (opis, ekrany)',
    'docs/parametry_rejestracja.csv': 'surowa tabela rejestracji parametrów z konstruktora (0x08011xxx–0x08018xxx)',
    'docs/PARAMETRY_MARTWE.md': 'parametry czytane / nieczytane (hooki + analiza statyczna v2, r.88)',
    'docs/PARAMETRY_KONFIGURACJE.md': 'które parametry działają w jakiej konfiguracji (CO/CWU/bufor/solar/moduły)',
    'docs/PRESETY_MODELI.md': '23 presety modeli kotłów (zestawy nastaw), m.in. 180 Draco Bio Compact',
    'docs/presety_modeli.csv': 'wartości 23 presetów (kolumna = numer zestawu) – `pellet_cycle.py PRESET=`',
    'docs/REGULATORY_PID.md': 'regulator mocy PID: wzór, nastawy, pomiary; charakterystyki dmuchawy',
    'docs/MAPA_POL_OBIEKTOW.md': 'mapa pól obiektów (BO+offset → parametr/znaczenie)',
    'docs/MAPA_SYSTEMU.md': 'mapa obiektów systemu, planista, kolejność tików',
    'docs/static_param_access.json': 'statyczne dostępy do parametrów: PID → [funkcja, instrukcja, mnem, R/W] (`static_this.py`, r.88)',
    'docs/func_param_xref.json': 'dynamiczne (emulacja) odczyty/zapisy parametrów per funkcja',
    'docs/insn_param_map.json': 'instrukcja → parametr (hook emulatora)',
    'docs/KATALOG_FUNKCJI.tsv': 'statyczny katalog 1353 funkcji (rozmiar, callees, stringi, peryferia)',
    'docs/nazwy_funkcji.tsv': 'nadane nazwy funkcji (adres → nazwa) – używane w dekompilacji Ghidry',
    'docs/dekompilacja/FW2213TK_ghidra.c': 'pełna dekompilacja Ghidra (85 tys. linii) z nadanymi nazwami; graf wywołań: `graphify callers/callees <nazwa>`',
    'docs/ntc_cal.json': 'krzywa NTC czujników kotła/podajnika (raw → °C)',
    'docs/ntc2_cal.json': 'krzywa NTC czujników CWU/bufora/solara/CO (−30..150 °C)',
    'docs/dmuchawa_triak_tabele.csv': 'tabele opóźnienia triaka dmuchawy wg typu 0x3712',
    'docs/TEKSTY_UI.tsv': 'teksty GUI (id → PL/EN/…)',
    'docs/napisy.tsv': '962 stringi z adresami',
    'docs/kociol_real/params_2026-12-16.json': '**realny kocioł użytkownika**: 449 parametrów (FW 2213; PIN/SSID/KEY usunięte)',
    'docs/kociol_real/POROWNANIE.md': 'realny kocioł vs domyślne vs preset 180 (`real_compare.py`)',
    'docs/kociol_real/skale_wyswietlania.csv': 'skale wyświetlania 655 PID (z device_model TeklaPellet)',
    'docs/kociol_real/ZRODLA_TEKLAPELLET.md': 'co wzięto z TeklaPellet/HA: FW 2213, jednostki, PDO BIG, statystyki',
    'docs/zewnetrzne_teklapellet/README.md': 'kopia materiałów TeklaPelletCANv2 (commity 4335420 i 1b0e62a; repo tylko do czytania, bez zmian w nim)',
    'tools/static_access.py': 'statyczny tracker dostępów v2 (CFG, IT, tbb) → acc/calls',
    'tools/static_this.py': 'ustala „this” funkcji (planista + propagacja) → docs/static_param_access.json',
    'tools/real_compare.py': 'porównanie realny kocioł / domyślne / preset 180 → docs/kociol_real/POROWNANIE.md',
    'tools/gen_toc.py': 'generator TOC.md',
    'docs/alarm_raise_clear_sites.csv': 'miejsca zgłoszenia/kasowania alarmów w kodzie: rodzaj, adres, kod, tekst PL (`alarm_scan.py`)',
    'docs/bitmapy_pokrycie.json': 'które bitmapy firmware zostały zobaczone w emulacji GUI, a które nie',
    'docs/bitmapy_wyzwalacze.json': 'bitmapa → warunek/parametr, który ją pokazuje (ikony stanu)',
    'docs/bm_trigger.json': 'wcześniejsza wersja bitmapy_wyzwalacze.json (duplikat)',
    'docs/gateway_sweep_raw.json': 'surowe wyniki testu bramy SDO w emulatorze (3 scenariusze)',
    'esp32/estyma_gateway/platformio.ini': 'ESP32 brama CAN/TWAI 125 kbit/s, SDO węzeł 4 (wcześniejsza praca; „nie budujemy softu”)',
    'esp32/estyma_gateway/src/can_bus.cpp': 'warstwa TWAI: RX z cache ramek, TX, log, tryb listen-only',
    'esp32/estyma_gateway/src/can_bus.h': 'API warstwy TWAI',
    'esp32/estyma_gateway/src/config.h': 'piny transceivera CAN i konfiguracja bramy',
    'esp32/estyma_gateway/src/main.cpp': 'brama: konsola szeregowa + HTTP, odczyt/zapis parametrów',
    'esp32/estyma_gateway/src/params_gen.h': 'tabela parametrów generowana z docs/parametry.csv (`gen_esp32_params.py`)',
    'esp32/estyma_gateway/src/sdo_client.cpp': 'klient SDO: kolejka, ponowienia, cache (też push 0x584)',
    'esp32/estyma_gateway/src/sdo_client.h': 'API klienta SDO',
    'esp32/estyma_gateway/src/sdo_proto.h': 'czysta logika ramek SDO panelu (0x604/0x584), testowalna na hoście',
    'esp32/estyma_gateway/test/test_proto.cpp': 'test hostowy protokołu SDO (wektory zgodne z tools/sdo_client.py)',
    'esp32/panel_bridge/panel_bridge.ino': 'prosty mostek ESP32: R/W parametru przez SDO z konsoli (wersja wcześniejsza)',
    'tools/boot.py': 'boot firmware w emulatorze (SP, VTOR, reset) – używany przez emu/sched',
    'tools/bt2_fallback.py': 'r.44: Burning type 2 → pellet po fladze błędu BO+0x15A',
    'tools/bt2_probe.py': 'r.44: porównanie Burning type 1/2',
    'tools/buffer_hold.py': 'r.61–62: bufor – utrzymanie temperatury góry, czasy ładowania',
    'tools/buffer_thresh.py': 'r.62: progi ładowania bufora (0x2114/0x2115)',
    'tools/ekrany_menu_koniec.py': 'crawler GUI: domknięcie gałęzi menu (ekrany_statyczne.json)',
    'tools/func_xref2_shared.py': 'wspólne: mapa RAM → parametr dla xref funkcji',
    'tools/gen_konf.py': 'generator PARAMETRY_KONFIGURACJE.md z docs/param_reads/*.json',
    'tools/gen_martwe.py': 'generator PARAMETRY_MARTWE.md (część dynamiczna)',
    'tools/grate_rd.py': 'r.52–55: kto czyta pola rusztu BO+0x14A/0x14C/0x14E/0xBC/0x146',
    'tools/gui_try.py': 'eksperyment GUI (wczesny): ślad zdarzeń dotyku',
    'tools/gui_try2.py': 'eksperyment GUI: kolejka zdarzeń',
    'tools/gui_try3.py': 'eksperyment GUI: log kolejki',
    'tools/gui_try4.py': 'eksperyment GUI: log operacji',
    'tools/gui_try5.py': 'eksperyment GUI: lista operacji ekranu',
    'tools/hw_thresh.py': 'r.63: progi ładowania CWU (0x2212, program 0x2014)',
    'tools/vt_probe.py': 'odczyt vtable obiektu palnika (BO+0/4/8)',
    'tools/ghidra/seeds.txt': 'adresy startowe funkcji dla skryptów Ghidry',
    'zasoby/arkusz_bitmap.png': 'arkusz poglądowy wszystkich bitmap',
    'tools/pellet_cycle.py': 'harness cyklu pellet (env SETP, PRESET, BT, FREL, FOFF, TMAX, TSTEP, TDN, HOFF)',
}

def table_annot(path, col_file=0, col_desc=-1, prefix=''):
    d = {}
    if not os.path.exists(path): return d
    for ln in open(path, encoding='utf-8'):
        if not ln.startswith('| `'): continue
        c = [x.strip() for x in ln.strip().strip('|').split('|')]
        names = re.findall(r'`([^`]+)`', c[col_file])
        desc = c[col_desc] if len(c) > 1 else ''
        if desc in ('–', '-', ''): continue
        for n in names:
            d.setdefault(prefix + n, desc)
    return d

DOCS_T = table_annot('docs/README.md', col_desc=1, prefix='docs/')   # kolumny: Plik | Zawartość | Pewność
TOOLS_T = table_annot('tools/README.md', prefix='tools/')

def py_doc(f):
    try:
        src = open(f, encoding='utf-8', errors='replace').read()
        d = ast.get_docstring(ast.parse(src))
        if d: return d.strip().split('\n')[0]
    except Exception:
        src = open(f, encoding='utf-8', errors='replace').read()
    for ln in src.split('\n')[:15]:
        if ln.startswith('#') and not ln.startswith('#!'): return ln.lstrip('# ').strip()
    return ''

def md_title(f):
    for ln in open(f, encoding='utf-8', errors='replace'):
        if ln.startswith('#'): return ln.lstrip('# ').strip()
    return ''

def data_shape(f):
    try:
        if f.endswith('.json'):
            j = json.load(open(f))
            if isinstance(j, dict):
                ks = list(j)[:4]
                return f"JSON obiekt, {len(j)} kluczy (np. {', '.join(map(str, ks))[:50]})"
            if isinstance(j, list): return f'JSON lista, {len(j)} elementów'
        if f.endswith(('.csv', '.tsv')):
            with open(f, encoding='utf-8', errors='replace') as h:
                head = h.readline().strip(); n = 1 + sum(1 for _ in h)
            return f'{n} wierszy; kolumny: {head[:90]}'
    except Exception as e:
        return ''
    return ''

# kto tworzy/czyta plik danych i kto go cytuje
TOOL_SRC = {f: open(f, encoding='utf-8', errors='replace').read() for f in FILES if f.startswith('tools/') and f.endswith('.py') and f != 'tools/gen_toc.py'}
MD_SRC = {f: open(f, encoding='utf-8', errors='replace').read() for f in FILES if f.endswith('.md') and f != 'TOC.md'}
def refs(f):
    b = os.path.basename(f)
    if len(b) < 6: return '', ''
    tl = [os.path.basename(t) for t, s in TOOL_SRC.items() if b in s and t != f]
    dl = [d for d, s in MD_SRC.items() if b in s and d != f]
    return ', '.join(tl[:4]) + (' …' if len(tl) > 4 else ''), ', '.join(dl[:4]) + (' …' if len(dl) > 4 else '')

PATT = [
    (r'^docs/skok_\w+\.json$', 'sweep struktury ekranów GUI przy zmianie konfiguracji (porównanie z bazą) – `docs/KATALOG_EKRANOW.md`'),
    (r'^docs/menu_tree_\w+\.json$', 'drzewo menu z crawlera GUI w emulacji dla danej konfiguracji – `docs/EMULACJA_GUI.md`, `docs/DRZEWO_USTAWIEN.md`'),
    (r'^docs/klasyfikacja_funkcji(_v\d)?\.tsv$', 'klasyfikacja funkcji firmware (GUI/logika/biblioteka) – kolejne wersje klasyfikatora `klasyfikuj_*.py`'),
    (r'^docs/zewnetrzne_teklapellet/', 'materiał zewnętrzny TeklaPelletCANv2 (kopia; model UI/rejestrów)'),
]
def annot(f):
    if f in RECZNE: return RECZNE[f]
    for rx, d in PATT:
        if re.match(rx, f) and not f.endswith('.md'):
            sh = data_shape(f) if f.endswith(('.json', '.csv', '.tsv')) else ''
            return d + (f' ({sh})' if sh else '')
    if f in DOCS_T: return DOCS_T[f]
    if f in TOOLS_T: return TOOLS_T[f]
    if f.endswith('.py'): return py_doc(f) or '–'
    if f.endswith('.md'): return md_title(f) or '–'
    if f.endswith(('.json', '.csv', '.tsv')): return data_shape(f) or '–'
    return '–'

def anchor(h):
    a = h.strip().lower()
    a = re.sub(r'[^\w\- ]', '', a, flags=re.U)
    return a.replace(' ', '-')

def headings(f):
    out = []; inside = False
    for ln in open(f, encoding='utf-8', errors='replace'):
        if ln.startswith('```'): inside = not inside; continue
        if inside: continue
        m = re.match(r'^(#{2,3}) (.+)', ln)
        if m: out.append((len(m.group(1)), m.group(2).strip()))
    return out

# ---- budowa ----
L = ['# TOC – pełny spis treści repozytorium ESTYMA_RE (z adnotacjami)', '',
     'Generowany: `python3 tools/gen_toc.py` (po każdej zmianie plików – uruchomić i zacommitować).',
     'Zasada: **najpierw ten plik**, potem konkretny dokument/sekcja; nie przeszukiwać repo w ciemno.',
     'Graf kodu i dekompilacji: `graphify-out/` (patrz „Graphify” na końcu).', '',
     '## 0. Od czego zacząć', '',
     '| Pytanie | Gdzie |', '|---|---|',
     '| Jak działa sterownik (do zamiennika)? | `docs/SPECYFIKACJA_ZAMIENNIKA.md`, `docs/PSEUDOKOD_STEROWNIKA.md` |',
     '| Co jest pewne, co obalone, co otwarte? | `docs/AUDYT_SPOJNOSCI.md`, SPEC §10 |',
     '| Dowód / adres dla twierdzenia | `docs/LOGIKA_PALNIKA.md` (dziennik rund), `docs/dekompilacja/FW2213TK_ghidra.c` |',
     '| Parametr: nazwa, zakres, RAM | `docs/parametry.csv`, `docs/PARAMETRY.md`; kto czyta: `docs/static_param_access.json` |',
     '| Alarm: warunek i reakcja | `docs/ALARMY.md` |',
     '| Ramki CAN, wejścia/wyjścia | `docs/PROTOKOL_CAN.md` |',
     '| Realny kocioł użytkownika | `docs/kociol_real/` |',
     '| Menu / ekrany / widgety | `docs/zewnetrzne_teklapellet/ui_model/`, `docs/KATALOG_EKRANOW.md` |',
     '| Emulator i harnessy | `tools/README.md`; rdzeń `tools/emu.py`, `tools/sched.py`, `tools/fwlib.py` |',
     '| Kto woła funkcję firmware | `graphify callers <nazwa>` / `callees` (nazwy z `docs/nazwy_funkcji.tsv`) |', '']

L += ['## 1. Dokumenty – spis sekcji', '']
mds = [f for f in FILES if f.endswith('.md') and f != 'TOC.md' and not any(f.startswith(c) for c in COLLAPSE)]
order = ['docs/SPECYFIKACJA_ZAMIENNIKA.md', 'docs/PSEUDOKOD_STEROWNIKA.md', 'docs/AUDYT_SPOJNOSCI.md']
mds = order + [m for m in mds if m not in order]
for f in mds:
    hs = headings(f)
    L.append(f'### `{f}`')
    L.append(f'{annot(f)}' + (f' — {sum(1 for _ in open(f, encoding="utf-8", errors="replace"))} linii' ))
    for lvl, h in hs:
        L.append(('  ' if lvl == 3 else '') + f'- [{h}]({f}#{anchor(h)})')
    L.append('')

L += ['## 2. Wszystkie pliki (katalog → plik → adnotacja)', '',
      'Dla plików danych: **tworzy/czyta** = skrypty w `tools/`, **cytowany w** = dokumenty.', '']
bydir = collections.OrderedDict()
seen_coll = set(); grouped = collections.defaultdict(list)
for f in FILES:
    c = next((c for c in COLLAPSE if f.startswith(c)), None)
    if c: seen_coll.add(c); grouped[c].append(f); continue
    g = next((g for g in GROUP if g[0].match(f)), None)
    if g: grouped[g[1]].append(f); continue
    bydir.setdefault(os.path.dirname(f) or '.', []).append(f)
for c in COLLAPSE:
    if c in grouped: bydir.setdefault(c.rstrip('/'), []).insert(0, ('COLL', c))
for g in GROUP:
    if g[1] in grouped: bydir.setdefault(os.path.dirname(g[1]), []).append(('GRP', g))
for d in sorted(bydir):
    L.append(f'### `{d}/`'); L.append('| plik | adnotacja | tworzy/czyta | cytowany w |'); L.append('|---|---|---|---|')
    for f in bydir[d]:
        if isinstance(f, tuple) and f[0] == 'COLL':
            L.append(f'| `{f[1]}` ({len(grouped[f[1]])} plików) | {COLLAPSE[f[1]]} | | |'); continue
        if isinstance(f, tuple) and f[0] == 'GRP':
            g = f[1]; L.append(f'| `{g[1]}` ({len(grouped[g[1]])} plików) | {g[2]} | | |'); continue
        a = annot(f).replace('|', '\\|')
        t, m = refs(f) if f.endswith(('.json', '.csv', '.tsv', '.bin', '.c')) else ('', '')
        if t and re.match(r'^(JSON|\d+ wierszy)', a):   # sam ksztalt danych -> dopisz opis skryptu, ktory je tworzy
            t0 = 'tools/' + t.split(',')[0].strip(' …')
            d0 = annot(t0) if os.path.exists(t0) else ''
            if d0 and d0 != '–': a = f'wynik `{os.path.basename(t0)}`: {d0[:140]} — {a}'.replace('|', '\\|')
        L.append(f'| `{os.path.basename(f)}` | {a} | {t} | {m} |')
    L.append('')

L += ['## 3. Graphify (graf kodu)', '',
      '- Instalacja (kontener jest ulotny): `pip install graphifyy` (oficjalne repo: github.com/Graphify-Labs/graphify).',
      '- Odświeżenie grafu bez LLM: `graphify update . && graphify cluster-only . --no-label` (z katalogu repo; wykluczenia `.graphifyignore`).',
      '- Zakres: `tools/*.py`, `esp32/`, **dekompilacja `docs/dekompilacja/FW2213TK_ghidra.c`** (graf wywołań firmware) i nagłówki `.md`. '
      'Ekstrakcja semantyczna dokumentów (LLM) **wyłączona** – wymagałaby wysłania danych do zewnętrznego API; zastępuje ją ten TOC.',
      '- Zapytania: `graphify def NAZWA`, `callers NAZWA`, `callees NAZWA`, `chain A B`, `outline PLIK`, `query "pytanie"`, `god-nodes`; raport: `graphify-out/GRAPH_REPORT.md`.',
      '- W repo: `graphify-out/graph.json`, `GRAPH_REPORT.md`, `manifest.json`; `graph.html` i cache – lokalnie (ignorowane).', '']
open('TOC.md', 'w', encoding='utf-8').write('\n'.join(L) + '\n')
print('TOC.md:', len(L), 'linii,', len(FILES), 'plików')
