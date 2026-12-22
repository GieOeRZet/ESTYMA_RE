# Graph Report - estyma_re  (2026-12-22)

## Corpus Check
- 354 files · ~924,792 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 24 file(s) not represented in the graph (top: .csv 12, .tsv 7, (none) 2)

## Summary
- 4843 nodes · 12789 edges · 143 communities (126 shown, 17 thin omitted)
- Extraction: 98% EXTRACTED · 2% INFERRED · 0% AMBIGUOUS · INFERRED: 201 edges (avg confidence: 0.91)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `341671b5`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- FW2213TK_ghidra.c
- FUN_08041134
- undefined4
- uint
- burner_full_cycle.py
- undefined8
- struct
- FUN_08068160
- Karty funkcji (automat `tools/re_auto.py`)
- FUN_08024824
- bisect
- FUN_08025260
- csv
- FUN_080413a4
- FUN_0806fd78
- csv
- sys
- EstymaTask
- FUN_080413a4
- FUN_0801dcfc
- longlong
- FUN_0803df08
- Logika palnika / kotła – ustalenia z emulacji (stan: w toku)
- byte
- FUN_08028840
- FUN_080414ba
- Analiza funkcji (pseudokod odtworzony z dezasemblacji)
- FUN_08047212
- alarm_clear
- burner_state_action
- 5. Tabela: ekran → widget → warunek → parametry
- FUN_0803eade
- 1. Dokumenty – spis sekcji
- 3b. Wyniki sondowania emulatorem (przebiegi 1–10, `tools/ekrany_skok.py`, `ekrany_stany.py`, `ekrany_popupy.py`, `ekrany_edycje.py`, `ekrany_scroll.py`, `ekrany_menu_koniec.py`)
- Protokół CAN panelu igneoTOUCH (FW2213TK) — wyniki RE
- ch_circuit_control
- Runda 52–53 – ruch rusztu w modulacji (Grate move in modulation) [W kod + emulacja]
- Probe
- FUN_0803e716
- Mapa systemu sterowania (stan po rundach RE – aktualizowana na bieżąco)
- Parametry a konfiguracje – które czyta logika (hook odczytu RAM, `tools/param_reads.py`)
- Prompty GUI per ekran (Gemini)
- FUN_0803ddca
- FUN_080529a8
- Graf funkcjonalny FW2213TK (CAN RX → logika → TX)
- sched
- Pseudokod całego sterownika (FW2213TK) – opis spójny (runda 84, audyt runda 89: `AUDYT_SPOJNOSCI.md`)
- Specyfikacja algorytmów do zamiennika sterownika (FW2213TK, igneoTOUCH) – wersja zbiorcza
- Gui
- boiler_main_tick
- FUN_08024728
- undefined2
- FUN_08027f10
- FUN_080619d4
- Ekrany (18 unikalnych)
- Emu
- tx_taint2.py
- collections
- Drzewo ustawień i powiązanie ekranów z parametrami (PID)
- sdo_proto.h
- ushort
- re_auto.py
- FUN_08049090
- sdo_client.cpp
- FUN_0801dd22
- FUN_0803d238
- Specyfikacja sterowania kotła (do wymiany sterownika) – indeks i stan RE
- Drzewo parametrów wg funkcji (wszystkie PID-y)
- Regulatory (PID) i charakterystyki wentylatora – wykaz parametrów
- FUN_080458d8
- Alarmy
- main.cpp
- can_bus.h
- Plan testów na sprzęcie (realny kocioł + moduły CAN)
- FUN_080414ba
- can_bus.cpp
- FUN_080248f2
- FUN_0806ffd8
- ulonglong
- Wyjścia fizyczne
- RE: warunki wyzwalania alarmów (z kodu binarki FW2213TK)
- fwlib.py
- RE: edytory tekstu, progi i reguly (uzupelnienie 2026-12-08)
- FUN_08047d00
- undefined1
- FUN_08043070
- Result
- alarm_test
- dyn_cov.py
- Sterowanie zdalne / zastąpienie panelu — specyfikacja dla ESP32 (z RE FW2213TK)
- RE: Kaskada, Magazyn, Info (linie 2-3), Bufor T1-T3 (uzupelnienie 2026-12-08)
- 2. Wszystkie pliki (katalog → plik → adnotacja)
- FUN_08046ff2
- FUN_08047f5c
- Opis funkcji z kolejki automatu (runda 94)
- Sprzęt panelu igneoTOUCH (z RE FW2213TK) — wyświetlacz, dotyk, pamięć, zegary
- Panel
- FUN_08057c1a
- FUN_0802534c
- Audyt spójności dokumentacji (runda 89, 2026-12-16)
- FUN_08026384
- FUN_080280ac
- FUN_080423be
- FUN_08066818
- FUN_080661f4
- Aktualizacja: naprawa limitu emulatora + zapisy do `obj+0x1C4` (runda 4, cel: logika zastępująca sterownik)
- Kociol uzytkownika: realne nastawy vs domyslne vs preset 180
- Drzewo menu (szkielet, PASS 65)
- probe_base.py
- LogEntry
- static_access.py
- `./`
- FUN_08010e34
- FUN_0805153a
- Dane z prawdziwego kotła: zrzut z HA i projekt TeklaPelletCANv2
- Mapa pól obiektów: palnik (BO) i kocioł → parametry (PID)
- FUN_08046dae
- Macierz pokrycia RE (runda 89; liczona: `python3 tools/coverage_matrix.py`)
- run
- FUN_08072b22
- FUN_08021748
- Od wyjścia wstecz (automat)
- FUN_08067a74
- Specyfikacja GUI panelu kotła – brief dla Gemini (model obrazów „banana”)
- FUN_08043434
- FUN_080731aa
- Parametry czytane / nieczytane przez logikę (hook odczytu RAM)
- FUN_08045786
- FUNKCJE.md
- PARAMETRY.md
- PERYFERIA.md
- PINY.md
- tx_profile.md
- tx_profile2.md
- zewnetrzne_teklapellet/README.md
- coverage_matrix_agent.md
- estyma_gateway/README.md
- ghidra/README.md
- TOC – pełny spis treści repozytorium ESTYMA_RE (z adnotacjami)
- FUN_0805dda4

## God Nodes (most connected - your core abstractions)
1. `Karty funkcji (automat `tools/re_auto.py`)` - 580 edges
2. `FUN_08042316()` - 223 edges
3. `FUN_080414ba()` - 189 edges
4. `FUN_08041134()` - 166 edges
5. `FUN_08040380()` - 111 edges
6. `FUN_080407bc()` - 106 edges
7. `FUN_080413a4()` - 93 edges
8. `FUN_0804475c()` - 88 edges
9. `FUN_08044780()` - 88 edges
10. `FUN_08040268()` - 86 edges

## Surprising Connections (you probably didn't know these)
- `POTWIERDZENIE EKSPERYMENTALNE [W] – `sm.sdo_write(10655, 1)` RZECZYWIŚCIE ustawia `BO+0x1C4`` --references--> `Sim`  [INFERRED]
  docs/LOGIKA_PALNIKA.md → tools/sched.py
- `Pass Ghidra #2 – rozszerzony test peryferiów (+GPIO): nadal tylko TIM2_CCR1 (pewność: S)` --references--> `build()`  [INFERRED]
  docs/ANALIZA_FUNKCJI.md → tools/func_xref2_shared.py
- ``docs/ANALIZA_FUNKCJI.md`` --references--> `alarm_test()`  [INFERRED]
  TOC.md → docs/dekompilacja/FW2213TK_ghidra.c
- ``docs/ANALIZA_FUNKCJI.md`` --references--> `FUN_080264f4()`  [INFERRED]
  TOC.md → docs/dekompilacja/FW2213TK_ghidra.c
- ``docs/ANALIZA_FUNKCJI.md`` --references--> `FUN_080266b8()`  [INFERRED]
  TOC.md → docs/dekompilacja/FW2213TK_ghidra.c

## Import Cycles
- None detected.

## Communities (143 total, 17 thin omitted)

### Community 0 - "FW2213TK_ghidra.c"
Cohesion: 0.00
Nodes (59): FUN_0801f868(), FUN_0801f8ca(), FUN_0801f91a(), FUN_080204a4(), FUN_08020530(), FUN_08020604(), FUN_080208a4(), FUN_080208ac() (+51 more)

### Community 1 - "FUN_08041134"
Cohesion: 0.03
Nodes (165): FUN_0803d044(), FUN_0803d18c(), FUN_0803d29c(), FUN_0803d2c0(), FUN_0803d2e4(), FUN_0803d344(), FUN_0803d440(), FUN_0803d48a() (+157 more)

### Community 2 - "undefined4"
Cohesion: 0.01
Nodes (198): FUN_08011a64(), FUN_0801d93a(), FUN_0801e7d0(), FUN_0801ec6e(), FUN_0801ed86(), FUN_0801ee12(), FUN_0801f13e(), FUN_0801f1ca() (+190 more)

### Community 3 - "uint"
Cohesion: 0.02
Nodes (130): FUN_0801e042(), FUN_0801e07a(), FUN_0801e0d0(), FUN_0801e11a(), FUN_0801e4cc(), FUN_0801e508(), FUN_0801e58a(), FUN_0801e5c2() (+122 more)

### Community 4 - "burner_full_cycle.py"
Cohesion: 0.03
Nodes (5): full_cycle(), tick(), run(), run(), run()

### Community 5 - "undefined8"
Cohesion: 0.08
Nodes (101): FUN_0801ecb8(), FUN_0801ed10(), FUN_0801ee60(), FUN_0801eec8(), FUN_08020b10(), FUN_08040640(), FUN_08041c9c(), FUN_08043f84() (+93 more)

### Community 6 - "struct"
Cohesion: 0.04
Nodes (29): job(), run(), run(), run(), job(), job(), job(), raw_for() (+21 more)

### Community 7 - "FUN_08068160"
Cohesion: 0.06
Nodes (82): CAN_FilterInit(), CAN_Receive(), CAN_Transmit(), CanRxTask(), CanTxTask(), FUN_080287d4(), FUN_08066a04(), FUN_08066a3a() (+74 more)

### Community 8 - "Karty funkcji (automat `tools/re_auto.py`)"
Cohesion: 0.00
Nodes (580): 0x080101AC FUN_080101ac, 0x08010E34 FUN_08010e34, 0x08010E38 FUN_08010e38, 0x08011A64 FUN_08011a64, 0x08011AD2 LUKA_08011ad2, 0x08011AE4 FUN_08011ae4, 0x08011C00 FUN_08011c00, 0x08011C28 LUKA_08011c28 (+572 more)

### Community 9 - "FUN_08024824"
Cohesion: 0.07
Nodes (57): FUN_080101ac(), FUN_0801d9ac(), FUN_0801dc44(), FUN_0801dc9c(), FUN_0801dd2c(), FUN_0801dd4c(), FUN_0801dd6c(), FUN_0801dd98() (+49 more)

### Community 10 - "bisect"
Cohesion: 0.06
Nodes (15): doc_cov(), pids(), sub_of(), kind(), refs_str(), table_funcs(), u32(), fn() (+7 more)

### Community 11 - "FUN_08025260"
Cohesion: 0.05
Nodes (63): FUN_0801df64(), FUN_0801e152(), FUN_08025260(), FUN_0804041a(), FUN_08040422(), FUN_080404e6(), FUN_08040516(), FUN_080408ac() (+55 more)

### Community 12 - "csv"
Cohesion: 0.07
Nodes (9): attach(), rows(), sg(), E2, hk_af(), hk_init(), cb(), _init() (+1 more)

### Community 13 - "FUN_080413a4"
Cohesion: 0.08
Nodes (99): FUN_0803d81e(), FUN_0803da54(), FUN_0803ddca(), FUN_0803e484(), FUN_0803e620(), FUN_0803e652(), FUN_0803ed08(), FUN_0803f104() (+91 more)

### Community 14 - "FUN_0806fd78"
Cohesion: 0.05
Nodes (66): CAN_Init(), FUN_0801dc10(), FUN_08024d88(), FUN_08024d8e(), FUN_08028980(), FUN_08028998(), FUN_080289a8(), FUN_080289b4() (+58 more)

### Community 15 - "csv"
Cohesion: 0.04
Nodes (11): run(), load(), inject(), restore(), snapshot(), load(), render(), title() (+3 more)

### Community 16 - "sys"
Cohesion: 0.04
Nodes (3): job(), cb(), _i()

### Community 17 - "EstymaTask"
Cohesion: 0.08
Nodes (28): EstymaTask(), FUN_0801d92c(), FUN_08024764(), FUN_080247c8(), FUN_08027dc4(), FUN_08046d7e(), FUN_0804921c(), FUN_0804bb36() (+20 more)

### Community 18 - "FUN_080413a4"
Cohesion: 0.23
Nodes (40): FUN_0803c294(), FUN_0803e570(), FUN_0803e99e(), FUN_0803ffec(), FUN_0804008c(), FUN_0804079a(), FUN_080407ae(), FUN_080407bc() (+32 more)

### Community 19 - "FUN_0801dcfc"
Cohesion: 0.06
Nodes (45): FUN_0801dcfc(), FUN_08042748(), FUN_08042b94(), FUN_08043432(), FUN_080434cc(), FUN_080455a0(), FUN_0804882a(), FUN_080615c6() (+37 more)

### Community 20 - "longlong"
Cohesion: 0.07
Nodes (35): FUN_0801db30(), FUN_0801db78(), FUN_08024dd0(), FUN_08026848(), FUN_080408d8(), FUN_08040912(), FUN_08040980(), FUN_080409c4() (+27 more)

### Community 21 - "FUN_0803df08"
Cohesion: 0.12
Nodes (69): FUN_0801dcd4(), FUN_0803bdf0(), FUN_0803dbf4(), FUN_0803dd4c(), FUN_0803dd76(), FUN_0803df08(), FUN_0803df80(), FUN_0803e470() (+61 more)

### Community 22 - "Logika palnika / kotła – ustalenia z emulacji (stan: w toku)"
Cohesion: 0.05
Nodes (40): Cykl 0→1→2→5→8→0 – stan wiedzy po porównaniu z opisem zewnętrznym (runda 10), Czyszczenie rusztu siedzi W stanie 1 (Rozpalanie), nie jako osobny stan 7 (runda 14) [Ś], Detektor płomienia i rozpalanie [W = emulacja/kod; Ś = interpretacja], KOREKTA NAZW STANÓW + mechanizm alarmu „max continuous work time” (runda 5), KOREKTA (runda 8): alarm po długim biegu to 140, nie „max continuous work time”; źródło zewnętrzne [Ś], Logika palnika / kotła – ustalenia z emulacji (stan: w toku), Maszyna stanów palnika – wyniki eksperymentów z wymuszaniem flag (`tools/flag_sweep.py`, `flag_sweep2.py`, `state_graph.py`; surowe: `flag_sweep*_raw.json`, `state_graph_raw.json`) [W: zachowanie w emulatorze; Ś: nazwy], Mechanizm alarmu (stan 10) – ZNALEZIONY [W] (+32 more)

### Community 23 - "byte"
Cohesion: 0.08
Nodes (36): FUN_0801e178(), FUN_0801e5fc(), FUN_0801e6d4(), FUN_0801e85a(), FUN_08025310(), FUN_08028e16(), FUN_08028e4c(), FUN_08028e94() (+28 more)

### Community 24 - "FUN_08028840"
Cohesion: 0.08
Nodes (43): FUN_080208c4(), FUN_0802478c(), FUN_08024e06(), FUN_080268c4(), FUN_080268e0(), FUN_08026912(), FUN_08026946(), FUN_08026cb8() (+35 more)

### Community 25 - "FUN_080414ba"
Cohesion: 0.11
Nodes (36): FUN_08042102(), FUN_0804211e(), FUN_0804216c(), FUN_08048008(), FUN_0804809c(), FUN_08048130(), FUN_080481e4(), FUN_08048278() (+28 more)

### Community 26 - "Analiza funkcji (pseudokod odtworzony z dezasemblacji)"
Cohesion: 0.06
Nodes (34): Analiza funkcji (pseudokod odtworzony z dezasemblacji), Biblioteka pomocnicza, Funkcja pokojowa – `0x0806E834` (odczyt czujników temperatury pokojowej), Obieg CO (grzewczy) – `0x0806E3C4` (obiekt per obieg; wywoływany co tick zadania), Pass Ghidra #2 – `13569`/`8194`/`8212`: negatyw (bez nowych ekranów), Pass Ghidra #2 – `13573` (czujnik temp. zewn.) i `13830` (IN17 config): negatyw, brak nowych ekranów, Pass Ghidra #2 – `boiler_main_tick 0x08068A68` (struktura kotła, ~100 ms) (pewność: S), Pass Ghidra #2 – centralny agregator zapotrzebowania na ciepło `FUN_080267C6` (pewność: S) (+26 more)

### Community 27 - "FUN_08047212"
Cohesion: 0.05
Nodes (44): FUN_0803d398(), FUN_0803d3f2(), FUN_0803d850(), FUN_0803d914(), FUN_0803ef32(), FUN_0803ef9c(), FUN_0803efea(), FUN_0803fa72() (+36 more)

### Community 28 - "alarm_clear"
Cohesion: 0.08
Nodes (38): Korekta: mechanizm alarmów (pewność: S), alarm_clear(), alarm_set(), burner_tick(), FUN_0801de44(), FUN_0801e878(), FUN_0801ed7e(), FUN_0801ff24() (+30 more)

### Community 29 - "burner_state_action"
Cohesion: 0.13
Nodes (27): burner_fireup(), burner_outputs_reset(), burner_state_action(), burner_state_save_load(), burner_state_transition(), burner_work_cycle(), FUN_08020640(), FUN_0802089c() (+19 more)

### Community 30 - "5. Tabela: ekran → widget → warunek → parametry"
Cohesion: 0.08
Nodes (25): 1. Parametry sprzętowe, 2. Wytyczne wizualne, 3. Nawigacja (graf), 4. Ekrany – opis widgetów i warunków, 5. Tabela: ekran → widget → warunek → parametry, 6. Gotowy prompt dla Gemini (wklej wraz z załączonymi zrzutami `ekran_01/02/05/06/08.png` jako referencją układu), Specyfikacja GUI panelu kotła – brief dla Gemini (model obrazów „banana”), Widok 11 – Ogrzewanie/CWU – tryb (A) (+17 more)

### Community 31 - "FUN_0803eade"
Cohesion: 0.11
Nodes (28): FUN_0803d336(), FUN_0803d4dc(), FUN_0803d4de(), FUN_0803d674(), FUN_0803d696(), FUN_0803d828(), FUN_0803e9a4(), FUN_0803eade() (+20 more)

### Community 32 - "1. Dokumenty – spis sekcji"
Cohesion: 0.04
Nodes (53): 1. Dokumenty – spis sekcji, `docs/ALARMY.md`, `docs/AUDYT_SPOJNOSCI.md`, `docs/auto/AUDYT_W.md`, `docs/auto/KARTY_FUNKCJI.md`, `docs/auto/KOLEJKA.md`, `docs/auto/WSTECZ.md`, `docs/DRZEWO_PARAMETROW.md` (+45 more)

### Community 33 - "3b. Wyniki sondowania emulatorem (przebiegi 1–10, `tools/ekrany_skok.py`, `ekrany_stany.py`, `ekrany_popupy.py`, `ekrany_edycje.py`, `ekrany_scroll.py`, `ekrany_menu_koniec.py`)"
Cohesion: 0.06
Nodes (30): 1. Widoki (18), 2. Warunki widoczności (sweepy; reszta konfiguracji bez wpływu na te widoki), 3b. Wyniki sondowania emulatorem (przebiegi 1–10, `tools/ekrany_skok.py`, `ekrany_stany.py`, `ekrany_popupy.py`, `ekrany_edycje.py`, `ekrany_scroll.py`, `ekrany_menu_koniec.py`), 3c. Pokrycie bitmap (przebieg GUI-1: `tools/ekrany_bitmapy.py`), 4. Niewiadome (jawnie), Aktualizacja pokrycia bitmap (dalsze sondy, `tools/ekrany_sciezki.py`), Drzewo menu (z crawla emulatora), Katalog ekranów FW2213TK (HMI igneoTOUCH) (+22 more)

### Community 34 - "Protokół CAN panelu igneoTOUCH (FW2213TK) — wyniki RE"
Cohesion: 0.07
Nodes (30): 10. CAN IO BIG (0x56) z prawdziwego kotła: konfiguracja PDO (skan SDO v1, TeklaPelletCANv2) [W], 1. Warstwa fizyczna / łącza, 2. Panel jako serwer SDO (węzeł 4) — **kluczowe dla ESP32** [W], 3. Ramki odbierane przez panel (fuzz 0x000–0x7FF, `docs/rx_fuzz.json`) [W: reakcja; Ś: znaczenie], 3a. Dodatek – potwierdzone numery węzłów SLAVE 1-3 (kaskada) [W], 3b. Dodatek – VideRoom: mapowanie bajtów TPDO1 (0x1E4-0x1E7) nieudane, wymaga parowania PIN, 3d. Potwierdzenie: węzły 0x54/0x55 to Airflowmeter 1/2 (przepływomierz powietrza spalania) [W], 3e. Węzeł 0x57 (drugi TPDO CAN IO BIG?) – efekty złożone, niejednoznaczne [N] (+22 more)

### Community 35 - "ch_circuit_control"
Cohesion: 0.14
Nodes (19): ch_circuit_control(), FUN_080281e8(), FUN_080690ba(), FUN_08069554(), FUN_0806955a(), FUN_080696c6(), FUN_0806ea24(), FUN_0806eaf0() (+11 more)

### Community 36 - "Runda 52–53 – ruch rusztu w modulacji (Grate move in modulation) [W kod + emulacja]"
Cohesion: 0.06
Nodes (31): Runda 52–53 – ruch rusztu w modulacji (Grate move in modulation) [W kod + emulacja], Runda 54 – obiekt rusztu: funkcja żądania ruchu `0x0806424C` [W kod], Runda 55 – co włącza ruszt: `[obj+0xA]` = parametr 0x218A [W], Runda 56 – parametry a konfiguracje; testy wyjść serwisowych [W/N], Runda 57 – krzywa pogodowa CO: korekta [W], Runda 58 – korekty: testy wyjść i krzywa CO [W/N], Runda 61 – bufor: energia i wyjścia przy rampie temperatur [W pomiar / N interpretacja], Runda 62 – bufor: progi ładowania i zadana kotła [W emulacja] (+23 more)

### Community 37 - "Probe"
Cohesion: 0.09
Nodes (13): Runda 83 – przegląd i przyspieszenie narzędzi; druga krzywa NTC [W], Dekompilacja Ghidra, ESTYMA_RE – indeks dokumentacji (CZYTAJ NAJPIERW), Jak odtwarzać kluczowe wyniki, Mapa dokumentów, Opis obrazu i zasady od użytkownika (punkt odniesienia), Poza zakresem (nie zlecone), Szybki start dla nowej sesji (+5 more)

### Community 38 - "FUN_0803e716"
Cohesion: 0.09
Nodes (25): FUN_0803e716(), FUN_080449f4(), FUN_08044a2c(), FUN_08044a40(), FUN_08044a54(), FUN_08044a68(), FUN_0804bf7c(), FUN_0804e5ac() (+17 more)

### Community 39 - "Mapa systemu sterowania (stan po rundach RE – aktualizowana na bieżąco)"
Cohesion: 0.08
Nodes (25): 10. Protokół CAN / SDO / parametry, 11. GUI / interfejs, 12. Otwarte wątki (do kolejnych rund), 13. Dodatek – regulacja O2 (lambda), runda 4 dynamicznego mapowania, 14. Dodatek – 3 kolejne drzewa menu z crawlera (solar/CH2/broad głębszy), 15. Dodatek – runda 2 crawlerów: pełne potwierdzenie menu zależnego od konfiguracji, 16. Dodatek – runda 3: mapa menu pogłębiona (BUFFER/CASCADE/HEATING-2/SOLAR bez scrolla domknięte), seria negatywów parametrycznych, 17. Dodatek – wyjścia fizyczne ROZWIĄZANE (22/22) + ramka 0x201 (+17 more)

### Community 40 - "Parametry a konfiguracje – które czyta logika (hook odczytu RAM, `tools/param_reads.py`)"
Cohesion: 0.08
Nodes (25): Czytane tylko w B180 (0), Czytane tylko w C180 (0), Czytane tylko w D180 (18), Czytane tylko w E180 (0), Czytane tylko w F180 (2), Czytane tylko w G1_180 (17), Czytane tylko w G2_180 (4), Czytane tylko w G3_180 (10) (+17 more)

### Community 41 - "Prompty GUI per ekran (Gemini)"
Cohesion: 0.09
Nodes (22): 01_glowny – Główny, 02_menu – MENU, 03_kociol – KOCIOŁ, 04_palnik – PALNIK, 05_palnik_serwis – PALNIK – serwis, 06_paliwo – Paliwo, 07_ogrzewanie – OGRZEWANIE 1, 08_cwu – CWU (+14 more)

### Community 42 - "FUN_0803ddca"
Cohesion: 0.19
Nodes (19): FUN_08025280(), FUN_08040484(), FUN_0804128c(), FUN_08042374(), FUN_08043c72(), FUN_080464ac(), FUN_080464d0(), FUN_08046518() (+11 more)

### Community 43 - "FUN_080529a8"
Cohesion: 0.14
Nodes (26): FUN_0803dd74(), FUN_0803de0c(), FUN_08040828(), FUN_08041b24(), FUN_080422c2(), FUN_08042334(), FUN_08042d7c(), FUN_08042f20() (+18 more)

### Community 44 - "Graf funkcjonalny FW2213TK (CAN RX → logika → TX)"
Cohesion: 0.15
Nodes (12): 1. Podsystemy: przepływ danych (RAM) i wywołań, 2. Wejścia CAN → handler → zasięg, 3. Wyjścia TX → nadawca → podsystemy powyżej (≤4 poziomy wywołań wstecz), 4. Wyjścia fizyczne: parametr testowy → ramka TX → nadawca [W, emulacja], 5. Podsystemy logiki → grupy TX (stos wywołań w CanSend, stan jałowy) [W], 5b. RX → zapis RAM → konsument (dynamicznie, emulacja) [W], 5c. Słowo ramki RX → parametr → logika (skażenie różnicowe, emulacja) [W], 6. Ograniczenia i luki grafu (+4 more)

### Community 45 - "sched"
Cohesion: 0.05
Nodes (7): probe(), start(), run(), child(), run(), h(), isret()

### Community 46 - "Pseudokod całego sterownika (FW2213TK) – opis spójny (runda 84, audyt runda 89: `AUDYT_SPOJNOSCI.md`)"
Cohesion: 0.08
Nodes (25): 0. Architektura czasowa [W], 0a. Kolejność jednego przebiegu [W, emulacja: hak na 0x080247EC, konfiguracja CO2+CWU+bufor+solar], 10. Solar [W] (`0x08073798`, wymaga 0x2108 i modułu 0x45), 11. Bufor [W] (`0x080264F4`, obj 0x20022090, wymaga modułu 0x45), 12. Kaskada, czyszczenie, ciśnienie [W], 13.1 Dodatkowy magazyn paliwa (0x3525 = 1) [W, runda 86], 13. Paliwo [W] (`0x08064104`, obj 0x20022300), 14. Alarmy [W] (`0x08025198` zgłoś, `0x08025104` kasuj, `0x0802516C` test) (+17 more)

### Community 47 - "Specyfikacja algorytmów do zamiennika sterownika (FW2213TK, igneoTOUCH) – wersja zbiorcza"
Cohesion: 0.09
Nodes (22): 10. Otwarte [N], 11. Wartości zestawu 180 dla funkcji dodatkowych, 1. Architektura, 2. Decyzja kotła: `mode` [W], 3. Maszyna stanów palnika [W], 3a. Pellet (typ 0), 3b. Drewno (typ 1), 3c. Drewno→pellet (typ 2) (+14 more)

### Community 48 - "Gui"
Cohesion: 0.06
Nodes (11): Pass Ghidra #2 – Próba dynamicznego namierzenia instancji obiektu "historii" (vtable 0x80a43dc): negatyw, Co to daje, Emulacja interfejsu (TouchGFX) w Unicorn, Narzędzia, Ograniczenia, Zasada działania, Gui, Crawl (+3 more)

### Community 49 - "boiler_main_tick"
Cohesion: 0.10
Nodes (32): Doprecyzowanie semantyki tablicy `obiekt+0x8` ("multi-source/door"), Pass Ghidra #2 – agregator źródeł/kaskady `boiler+0x8` (pewność: S), Pass Ghidra #2 – klasyfikacja alarmów `FUN_0802503C` (pewność: S), Pass Ghidra #2 – regulacja obwodu bufora (zasobnika ciepła) `FUN_080264f4`/`FUN_080266b8` (pewność: S), boiler_main_tick(), FUN_08020cd2(), FUN_08020d50(), FUN_08020d74() (+24 more)

### Community 50 - "FUN_08024728"
Cohesion: 0.15
Nodes (31): FUN_08011c00(), FUN_0801ff70(), FUN_080200d0(), FUN_08020fc2(), FUN_08020fce(), FUN_0802100c(), FUN_0802113a(), FUN_08021368() (+23 more)

### Community 51 - "undefined2"
Cohesion: 0.07
Nodes (31): FUN_0801d9ee(), FUN_0801eba0(), FUN_0801ebb2(), FUN_0801edd0(), FUN_0801ef3e(), FUN_0801f042(), FUN_0801f04e(), FUN_0801f056() (+23 more)

### Community 52 - "FUN_08027f10"
Cohesion: 0.17
Nodes (25): FUN_08027e28(), FUN_08027e94(), FUN_08027eea(), FUN_08027f10(), FUN_08027f94(), FUN_08027fdc(), FUN_08028042(), FUN_08028a8a() (+17 more)

### Community 53 - "FUN_080619d4"
Cohesion: 0.14
Nodes (21): FUN_0805de0c(), FUN_080615d4(), FUN_080615da(), FUN_080617fe(), FUN_08061824(), FUN_080618f2(), FUN_080619d4(), FUN_08061a4c() (+13 more)

### Community 54 - "Ekrany (18 unikalnych)"
Cohesion: 0.09
Nodes (21): Bitmapa → ekrany, Ekran 10: INFO, Ekran 11: Temperatura zadana  [°C] / Histereza załączenia [°C] / Histereza wyłączenia [°C], Ekran 12: Temperatura komfortowa [°C] / Temperatura ekonomiczna [°C] / Histereza [°C], Ekran 13: Temperatura komfortowa [°C] / Temperatura ekonomiczna [°C] / Histereza [°C], Ekran 14: BUFOR, Ekran 15: Temp. minimalna (góra) [°C] / Temp. maksymalna (dół) [°C], Ekran 16: KASKADA / Stopień mocy  (+13 more)

### Community 55 - "Emu"
Cohesion: 0.07
Nodes (8): boot(), Emu, Dodane po indeksie (rundy 86–87), Narzędzia (tools/) – indeks, Pozostałe skrypty, Rdzeń emulatora i bazy, Zmienne środowiska emulatora (runda 83), delay_hook()

### Community 56 - "tx_taint2.py"
Cohesion: 0.13
Nodes (14): exp(), feed2(), run(), setb(), summ(), exp(), feed2(), run() (+6 more)

### Community 57 - "collections"
Cohesion: 0.10
Nodes (18): dc(), job(), h(), build(), job(), h(), job(), h() (+10 more)

### Community 58 - "Drzewo ustawień i powiązanie ekranów z parametrami (PID)"
Cohesion: 0.10
Nodes (20): Drzewo ustawień i powiązanie ekranów z parametrami (PID), Tryb ręczny vs pogodowy obiegu CO – gdzie to wchodzi w logikę, Widok 11 – Ogrzewanie/CWU – tryb (A) (`0x804d19c`), Widok 14 – Ogrzewanie/CWU – tryb (B) (`0x804d5d0`), Widok 17 – INTERNET (zmiany zdalne, WiFi) (`0x804d8a0`), Widok 19 – BUFOR (`0x804de50`), Widok 1 – Ekran główny (kafle: Ogrzewanie 1/2, CWU, Kocioł; pasek dolny) (`0x803bdf0`), Widok 22 – SOLARY (`0x804e020`) (+12 more)

### Community 59 - "sdo_proto.h"
Cohesion: 0.18
Nodes (13): checkWrite(), find(), Frame, d, dlc, id, indexOf(), inRange() (+5 more)

### Community 60 - "ushort"
Cohesion: 0.14
Nodes (17): can_rx_dispatch(), CanSend(), FUN_0801dfc6(), FUN_0801e2d2(), FUN_0801f0d0(), FUN_0801f894(), FUN_0801feb4(), FUN_08025328() (+9 more)

### Community 61 - "re_auto.py"
Cohesion: 0.09
Nodes (23): add_new(), alt_disasm(), audit(), body(), cards(), channels(), code_ok(), depth() (+15 more)

### Community 62 - "FUN_08049090"
Cohesion: 0.25
Nodes (18): FUN_08046540(), FUN_080465d8(), FUN_08046784(), FUN_08046a26(), FUN_08049090(), FUN_080490a4(), FUN_080490ba(), FUN_080490fc() (+10 more)

### Community 63 - "sdo_client.cpp"
Cohesion: 0.16
Nodes (12): cached(), cachedAt(), onFrame(), pollTask(), read(), Req, idx, op (+4 more)

### Community 64 - "FUN_0801dd22"
Cohesion: 0.08
Nodes (35): FUN_0801dd22(), FUN_08046d60(), FUN_080473e6(), FUN_08047ca4(), FUN_080491d6(), FUN_08049394(), FUN_080493b0(), FUN_0804bae0() (+27 more)

### Community 65 - "FUN_0803d238"
Cohesion: 0.50
Nodes (4): FUN_0803d238(), FUN_0803e5d4(), FUN_08042778(), FUN_08042780()

### Community 66 - "Specyfikacja sterowania kotła (do wymiany sterownika) – indeks i stan RE"
Cohesion: 0.29
Nodes (6): Aktualizacja (rundy 21–24), Aktualizacja (rundy 25–38), Aktualizacja (rundy 39–44): model spalania pellet vs drewno [W emulacja], Najbliższe kroki, Specyfikacja sterowania kotła (do wymiany sterownika) – indeks i stan RE, Uzgodnienia między źródłami

### Community 67 - "Drzewo parametrów wg funkcji (wszystkie PID-y)"
Cohesion: 0.12
Nodes (16): Alarmy (24 PID, w tym RW: 22), Bufor (14 PID, w tym RW: 6), CO/obiegi (205 PID, w tym RW: 143), CWU (28 PID, w tym RW: 23), Drzewo parametrów wg funkcji (wszystkie PID-y), Ekran/system (6 PID, w tym RW: 5), Harmonogramy (52 PID, w tym RW: 8), Inne (121 PID, w tym RW: 66) (+8 more)

### Community 68 - "Regulatory (PID) i charakterystyki wentylatora – wykaz parametrów"
Cohesion: 0.12
Nodes (16): Charakterystyki dmuchawy i wentylatora spalin (moc % → obroty %), Dmuchawa w fazach palnika (runda 30, `tools/blower_probe.py`) [W – drewno], Dokładny wzór regulatora (runda 29: biblioteka PID `0x080262B6` / `0x08026310`, stała `0x08069420 = 10000.0f`) [W], Dozowanie paliwa, Jak wyjście PID trafia do palnika (`boiler_main_tick`, `0x08068BD8..0x08068C3A`) [W co do przepływu, Ś co do nazw], Odpowiedź PID przy uchybie ujemnym (runda 50) [W emulacja], Odpowiedź regulatora PID na uchyb (`tools/pid_step.py`, zadana 65 °C, stan 5, domyślne nastawy), Regulator mocy palnika („Pwr reg.”) (+8 more)

### Community 69 - "FUN_080458d8"
Cohesion: 0.60
Nodes (5): FUN_08045798(), FUN_08045814(), FUN_08045886(), FUN_080458d8(), FUN_080459c6()

### Community 70 - "Alarmy"
Cohesion: 0.07
Nodes (28): Alarm 115 Komunikacja z modułem Lambda, Alarm 131 Błąd wygaszania, Alarm 139 Nieudane rozpalanie, Alarm 140 Brak ognia/opału, Alarm 150 Magazyn paliwa: brak paliwa / czujnik maks., Alarm 151 Rezerwa paliwa (magazyn), Alarm 160 Wyczyść wymiennik, Alarm 161 Wyczyść palnik (+20 more)

### Community 71 - "main.cpp"
Cohesion: 0.28
Nodes (10): authed(), cli(), fmtVal(), jsonParam(), line(), loop(), resolve(), setup() (+2 more)

### Community 72 - "can_bus.h"
Cohesion: 0.14
Nodes (11): Seen, count, d, dlc, ms, WriteLog, id, ms (+3 more)

### Community 73 - "Plan testów na sprzęcie (realny kocioł + moduły CAN)"
Cohesion: 0.22
Nodes (8): 0. Wymagania i decyzje (do ustalenia z Tobą), Co mogę zrobić bez sprzętu przed testami (przygotowanie), Faza A – podsłuch pasywny (oryginalny panel steruje, my tylko słuchamy), Faza B – odczyt aktywny przez magistralę (po A, tylko SDO *read*, tylko na kotle w stanie 0 lub przy zgodzie), Faza C – stół z zamiennikiem (dopiero po A/B; bez oryginalnego panelu; kocioł w stanie 0 lub same moduły na stole), Faza D – pełny cykl zamknięty (po C, nadzór człowieka, STB sprawny), Kolejność i kryteria przejścia, Plan testów na sprzęcie (realny kocioł + moduły CAN)

### Community 74 - "FUN_080414ba"
Cohesion: 0.04
Nodes (91): FUN_0803e9ea(), FUN_0803ea1e(), FUN_0803ec32(), FUN_0803ec84(), FUN_0803fdb2(), FUN_08040380(), FUN_080414ba(), FUN_080418b4() (+83 more)

### Community 75 - "can_bus.cpp"
Cohesion: 0.16
Nodes (3): logPush(), rxTask(), send()

### Community 76 - "FUN_080248f2"
Cohesion: 0.32
Nodes (12): FUN_0801db08(), FUN_08024870(), FUN_08024888(), FUN_080248f2(), FUN_080249ca(), FUN_08024a02(), FUN_08024a70(), FUN_08024bba() (+4 more)

### Community 77 - "FUN_0806ffd8"
Cohesion: 0.23
Nodes (13): FUN_08028aae(), FUN_0806ffbe(), FUN_0806ffd8(), FUN_08070174(), FUN_08070ddc(), FUN_08070df6(), FUN_08070e92(), FUN_08070e9e() (+5 more)

### Community 78 - "ulonglong"
Cohesion: 0.08
Nodes (33): FUN_0801ede0(), FUN_0801ef4e(), FUN_0801f06a(), FUN_0801f3dc(), FUN_0801f424(), FUN_0801f556(), FUN_0801f5e2(), FUN_0801f648() (+25 more)

### Community 79 - "Wyjścia fizyczne"
Cohesion: 0.09
Nodes (23): Czyszczenie wymiennika (test `0x2285`), Dmuchawa (test `0x2283`), Magazyn: silnik 1 (test `0x351E`), Magazyn: silnik 2 (test `0x351F`), Mieszacz CO1 (test `0x214A`), Mieszacz CO2 (test `0x214B`), Mieszacz CO3 (test `0x214C`), Mieszacz CO4 (test `0x214D`) (+15 more)

### Community 80 - "RE: warunki wyzwalania alarmów (z kodu binarki FW2213TK)"
Cohesion: 0.17
Nodes (11): Alarm 36 „Uszkodzenie czujnika temp. zewnętrznej” i 250 „Słaba bateria w czujniku zewnętrznym” — `FUN_080186ae` (HARD, szczegóły INFERENCE), Alarm 52 „Zalecany coroczny przegląd” — `FUN_08018768` (HARD, znaczenie pól INFERENCE), Alarmy czujników palnika/podajnika — `FUN_08052e76` (HARD, pola struktury INFERENCE), Alarmy magazynu paliwa 150/151 — `FUN_0806423c` (HARD), Alarmy paliwa (wcześniej OPEN: „progi alarmów paliwa 0x32/0x33”) — HARD, Alarmy rozpalania i wygaszania (maszyna stanów palnika, `0x8053240`..`0x8054160`) — HARD z kodu, jednostki i PID INFERENCE/OPEN, Dezasemblacja (bez Ghidry): kolejne alarmy — HARD z kodu, nazwy pól i PID INFERENCE, Klucz do adresów (ważne, bo to myli) (+3 more)

### Community 81 - "fwlib.py"
Cohesion: 0.04
Nodes (27): 8. Odtwarzalność, scan(), run(), cstr(), dis(), lit_users(), refs_to(), u32() (+19 more)

### Community 82 - "RE: edytory tekstu, progi i reguly (uzupelnienie 2026-12-08)"
Cohesion: 0.18
Nodes (10): 1.1 Wspolny widget klawiatury rolkowej (STRONG + MEASURED), 1.2 Okno "Nazwa" obwodu CO (MEASURED + STRONG), 1.3 Ekran INTERNET: SSID i haslo (MEASURED + STRONG), 1. Edytory tekstu, 2. Progi i reguly, 3. Propozycja zmian (opis, bez edycji plikow), 4. Krok weryfikacji, 5. Czego nie udalo sie ustalic (konkretnie) (+2 more)

### Community 83 - "FUN_08047d00"
Cohesion: 0.10
Nodes (21): FUN_08046d44(), FUN_08047d00(), FUN_08047e9c(), FUN_0805152c(), FUN_080a5804(), FUN_080a5810(), FUN_080a581c(), FUN_080a5822() (+13 more)

### Community 84 - "undefined1"
Cohesion: 0.08
Nodes (28): FUN_0801ee7e(), FUN_08020966(), FUN_08020a44(), FUN_08020b6a(), FUN_08020bce(), FUN_080268ae(), FUN_080268be(), FUN_080280be() (+20 more)

### Community 85 - "FUN_08043070"
Cohesion: 0.32
Nodes (12): FUN_0803d3bc(), FUN_0803d3ce(), FUN_0803d3e0(), FUN_08043070(), FUN_080430aa(), FUN_08043102(), FUN_0804315e(), FUN_080432a4() (+4 more)

### Community 86 - "Result"
Cohesion: 0.20
Nodes (10): Result, ABORT, BAD_PARAM, DANGER_BLOCKED, LISTEN_ONLY, NO_BUS, OK, RANGE (+2 more)

### Community 87 - "alarm_test"
Cohesion: 0.13
Nodes (12): Alarmy 150, 151 (magazyn paliwa) i 115, 123 (moduły) – runda 22, Alarmy 50 „Rezerwa paliwa” i 51 „Brak paliwa” (`0x08064162`, `0x08064146`) – runda 21, Alarmy czujników: 36 (temp. zewnętrzna), 250, 40–43 (solary) – analiza statyczna (runda 21), ALARMY – mapa miejsc zgłaszania/kasowania (FW2213TK), Tabela zbiorcza wszystkich alarmów (runda 82), Weryfikacja dynamiczna alarmów (`tools/alarm_dyn.py`, runda 21), Weryfikacja progów w kodzie (runda 9) – [W] = zgodne z kodem, Dynamiczne ID (nie-literałowe) — `FUN_0806e834` (+4 more)

### Community 88 - "dyn_cov.py"
Cohesion: 0.24
Nodes (6): collect(), hit(), hooks_on(), prune(), snap(), spawn()

### Community 89 - "Sterowanie zdalne / zastąpienie panelu — specyfikacja dla ESP32 (z RE FW2213TK)"
Cohesion: 0.22
Nodes (8): 0. Dwa tryby użycia, 1. Warstwa fizyczna [W/Ś], 2. Tryb A — SDO do panelu (węzeł 4) [W] (§2), 3.1 Mapa wyjść (RPDO → fizyczne) [W, §7c], 3.2 Wejścia (TPDO → panel) [W/Ś] (§3, §9), 3. Tryb B — co panel nadaje do modułów [W/Ś], 4. Czego brakuje / ryzyka, Sterowanie zdalne / zastąpienie panelu — specyfikacja dla ESP32 (z RE FW2213TK)

### Community 90 - "RE: Kaskada, Magazyn, Info (linie 2-3), Bufor T1-T3 (uzupelnienie 2026-12-08)"
Cohesion: 0.22
Nodes (8): 1. INFO (Informacje o programie) - widok vptr 0x0808F638, konstruktor RUNTIME 0x0806F458, 2. BUFOR (wiersz 8, widok 0x0808EDB0, ctor 0x08055A8C, update 0x0804DF78), 3. KASKADA (wiersz 9, widok 0x0808EE18), 4. MAGAZYN (wiersz 10, widok 0x0808EB74), 5. Propozycja zmian (opis, bez edycji plikow produktowych), 6. Weryfikacja na emulatorze / zrzucie oryginalu, 7. Co dalej OPEN (z powodem), RE: Kaskada, Magazyn, Info (linie 2-3), Bufor T1-T3 (uzupelnienie 2026-12-08)

### Community 91 - "2. Wszystkie pliki (katalog → plik → adnotacja)"
Cohesion: 0.08
Nodes (26): 2. Wszystkie pliki (katalog → plik → adnotacja), `analiza/`, `docs/`, `docs/auto/`, `docs/dekompilacja/`, `docs/flow/`, `docs/kociol_real/`, `docs/menu_shots/` (+18 more)

### Community 92 - "FUN_08046ff2"
Cohesion: 0.18
Nodes (19): FUN_0804212c(), FUN_0804214c(), FUN_08046ff2(), FUN_080470c0(), FUN_0804716e(), FUN_0804c25c(), FUN_0804cabc(), FUN_0804cc0e() (+11 more)

### Community 93 - "FUN_08047f5c"
Cohesion: 0.32
Nodes (8): FUN_080244b4(), FUN_08028634(), FUN_08042110(), FUN_08047e74(), FUN_08047f5c(), FUN_0804c21c(), FUN_08052024(), FUN_08052328()

### Community 94 - "Opis funkcji z kolejki automatu (runda 94)"
Cohesion: 0.25
Nodes (7): Obiegi, CWU, kaskada, pogoda, Opis funkcji z kolejki automatu (runda 94), Palnik i kocioł, Panel i system, Parametry i pamięć nieulotna, Wejścia modułów CAN, Wyjścia modułów CAN

### Community 95 - "Sprzęt panelu igneoTOUCH (z RE FW2213TK) — wyświetlacz, dotyk, pamięć, zegary"
Cohesion: 0.25
Nodes (7): 1. MCU i zegary [W], 2. Wyświetlacz [W], 3. Pamięć zewnętrzna [W], 4. Dotyk [W], 5. Inne piny/peryferia (znane / nieznane), 6. Wnioski: wymiana panelu / dotyku, Sprzęt panelu igneoTOUCH (z RE FW2213TK) — wyświetlacz, dotyk, pamięć, zegary

### Community 97 - "FUN_08057c1a"
Cohesion: 0.27
Nodes (10): FUN_08057ba6(), FUN_08057c1a(), FUN_08057d64(), FUN_0805de80(), FUN_0805e354(), FUN_0805e410(), FUN_0805e454(), FUN_08061b6c() (+2 more)

### Community 98 - "FUN_0802534c"
Cohesion: 0.38
Nodes (7): FUN_0801ebc4(), FUN_0802534c(), FUN_08025358(), FUN_0802536a(), FUN_08025374(), FUN_08025704(), FUN_0807369e()

### Community 99 - "Audyt spójności dokumentacji (runda 89, 2026-12-16)"
Cohesion: 0.22
Nodes (8): A. Sprzeczności rozstrzygnięte i poprawione w SPEC/PSEUDO, Audyt spójności dokumentacji (runda 89, 2026-12-16), B. Tezy obalone w LOGIKA (dziennik), nie korzystać, C. Otwarte kwestie z pierwszego audytu – domknięte kodem (runda 89b), D. Sprawdzone, bez sprzeczności, Runda 92 – luki parametrów, Runda 93 – korekta rundy 92, Runda 94 – automat RE

### Community 100 - "FUN_08026384"
Cohesion: 0.38
Nodes (7): FUN_08026384(), FUN_08028130(), FUN_08028138(), FUN_0802813c(), FUN_08028140(), FUN_080281e0(), FUN_0806426c()

### Community 101 - "FUN_080280ac"
Cohesion: 0.15
Nodes (13): blower_output_ramp(), FUN_08025a0a(), FUN_080262b6(), FUN_08026310(), FUN_08026376(), FUN_080280ac(), FUN_080280fc(), FUN_08028148() (+5 more)

### Community 102 - "FUN_080423be"
Cohesion: 0.21
Nodes (12): FUN_0803fd2e(), FUN_0803fd62(), FUN_0803fe78(), FUN_080423be(), FUN_0805752c(), FUN_08059fd0(), FUN_0805ebc2(), FUN_08075a90() (+4 more)

### Community 103 - "FUN_08066818"
Cohesion: 0.29
Nodes (7): FUN_0806250a(), FUN_08066818(), FUN_08066876(), FUN_08066c7e(), FUN_08066d04(), FUN_080670a4(), FUN_08067102()

### Community 104 - "FUN_080661f4"
Cohesion: 0.38
Nodes (7): FUN_080661f4(), FUN_08066896(), FUN_08066ab4(), FUN_08066bfa(), FUN_08066c12(), FUN_08066c64(), FUN_0807499a()

### Community 105 - "Aktualizacja: naprawa limitu emulatora + zapisy do `obj+0x1C4` (runda 4, cel: logika zastępująca sterownik)"
Cohesion: 0.29
Nodes (6): Aktualizacja: naprawa limitu emulatora + zapisy do `obj+0x1C4` (runda 4, cel: logika zastępująca sterownik), DOMKNIĘCIE: pełny cykl 0→1→2→5 potwierdzony, sterowany WYŁĄCZNIE zewnętrznym żądaniem [W], Korekta ważna: `0x40024154`/`0x40024174` to tylko LUSTRO (persystencja), nie źródło [W], POTWIERDZENIE EKSPERYMENTALNE [W] – `sm.sdo_write(10655, 1)` RZECZYWIŚCIE ustawia `BO+0x1C4`, Powtórzenie `tools/ignite_run.py` z naprawionym `maxins` (60000 ticków zamiast ucinanych na 22500) [W], SUKCES: naturalny start palnika z symulacją modułu CAN (`tools/burner_natural_start.py`) [W]

### Community 106 - "Kociol uzytkownika: realne nastawy vs domyslne vs preset 180"
Cohesion: 0.33
Nodes (5): Kociol uzytkownika: realne nastawy vs domyslne vs preset 180, Niepodane przez panel (206), Rozklad (flags, writable): podane vs niepodane, Rozne od domyslnej, preset nie nadpisuje (159), Rozne od presetu 180 (25)

### Community 107 - "Drzewo menu (szkielet, PASS 65)"
Cohesion: 0.29
Nodes (6): Drzewo menu (szkielet, PASS 65), HOME, Krawedzie zmierzone (poziom 0), Listy NASTAWY: liczba pozycji wg poziomu 0/1/2/3, MENU (21 wierszy), OPEN

### Community 109 - "probe_base.py"
Cohesion: 0.43
Nodes (3): _inv(), raw2(), raw_b()

### Community 110 - "LogEntry"
Cohesion: 0.29
Nodes (7): logCopy(), LogEntry, d, dlc, id, ms, tx

### Community 112 - "static_access.py"
Cohesion: 0.10
Nodes (17): add(), mid(), S(), sub(), analyse(), taken_state(), cond_branch(), imm() (+9 more)

### Community 113 - "`./`"
Cohesion: 0.09
Nodes (12): Audyt oznaczeń [W] (automat), Potwierdzone ręcznie (automat ich nie widzi), Bez dowodu użycia, Kolejka luk (automat), Tylko kod startowy, Modele (numer zestawu; nazwa; moc nominalna kW), Presety – pełna tabela, Typ kotła (+4 more)

### Community 114 - "FUN_08010e34"
Cohesion: 0.29
Nodes (12): FUN_08010e34(), FUN_08010e38(), FUN_08011ae4(), FUN_0802066c(), FUN_08020690(), FUN_080208e8(), FUN_08020974(), FUN_08020adc() (+4 more)

### Community 115 - "FUN_0805153a"
Cohesion: 0.50
Nodes (5): FUN_08051376(), FUN_080513b2(), FUN_0805153a(), FUN_0805ae54(), FUN_0805ae6e()

### Community 116 - "Dane z prawdziwego kotła: zrzut z HA i projekt TeklaPelletCANv2"
Cohesion: 0.33
Nodes (5): 1. Źródła, 2. Ustalenia [W = pomiar na prawdziwym kotle], 3. CAN IO BIG (węzeł 86 = 0x56): konfiguracja PDO z prawdziwego modułu [W], 4. Rozbieżność do wyjaśnienia na magistrali [N], Dane z prawdziwego kotła: zrzut z HA i projekt TeklaPelletCANv2

### Community 117 - "Mapa pól obiektów: palnik (BO) i kocioł → parametry (PID)"
Cohesion: 0.40
Nodes (4): Mapa pól obiektów: palnik (BO) i kocioł → parametry (PID), Obiekt kotła (baza 0x20020ED4), Obiekt palnika BO (baza 0x20020C4C), Regulator mocy (pod-obiekt) (baza 0x20020FEC)

### Community 118 - "FUN_08046dae"
Cohesion: 0.29
Nodes (8): FUN_0801f958(), FUN_0801f9b2(), FUN_08046d84(), FUN_08046dae(), FUN_08046fdc(), FUN_08049238(), FUN_0805173c(), FUN_0805b746()

### Community 119 - "Macierz pokrycia RE (runda 89; liczona: `python3 tools/coverage_matrix.py`)"
Cohesion: 0.25
Nodes (7): 1. Funkcje logiki aplikacji vs dokumentacja, 2. Handlery palnika: parametry czytane vs opis w SPEC §3 / PSEUDOKOD §3, 3. Parametry (655), 3a. Czytane przez logikę, nieopisane kanonicznie – lista luk, 4. Alarmy (tabela zbiorcza `ALARMY.md`), 5. Co zostaje (stan na rundę 92), Macierz pokrycia RE (runda 89; liczona: `python3 tools/coverage_matrix.py`)

### Community 121 - "FUN_08072b22"
Cohesion: 0.29
Nodes (7): FUN_08021a20(), FUN_08024700(), FUN_08024708(), FUN_08024710(), FUN_08024718(), FUN_08024720(), FUN_08072b22()

### Community 122 - "FUN_08021748"
Cohesion: 0.40
Nodes (5): FUN_08021748(), FUN_080217b4(), FUN_080243de(), FUN_08024416(), FUN_0802446c()

### Community 124 - "FUN_08067a74"
Cohesion: 0.40
Nodes (5): FUN_08066acc(), FUN_08067a5e(), FUN_08067a74(), FUN_08068118(), FUN_080681b4()

### Community 126 - "Specyfikacja GUI panelu kotła – brief dla Gemini (model obrazów „banana”)"
Cohesion: 0.33
Nodes (5): 1. Parametry sprzętowe, 2. Wytyczne wizualne, 3. Nawigacja (graf), 4. Ekrany – opis widgetów i warunków, Specyfikacja GUI panelu kotła – brief dla Gemini (model obrazów „banana”)

### Community 127 - "FUN_08043434"
Cohesion: 0.50
Nodes (5): FUN_08043434(), FUN_080487f4(), FUN_08048e2c(), FUN_08048e80(), thunk_FUN_08043434()

### Community 131 - "FUN_080731aa"
Cohesion: 0.50
Nodes (5): FUN_08025018(), FUN_080250c8(), FUN_080472b0(), FUN_0807306c(), FUN_080731aa()

### Community 133 - "Parametry czytane / nieczytane przez logikę (hook odczytu RAM)"
Cohesion: 0.29
Nodes (6): Bez odczytu (dynamicznie i statycznie), Czytane przez logikę, Czytane statycznie (funkcja @ instrukcja), Parametry czytane / nieczytane przez logikę (hook odczytu RAM), Runda 88 – klasyfikacja listy „zapisywalne nieczytane” po analizie statycznej v2 (`tools/static_access.py` CFG, `tools/static_this.py`), Zapisywalne, nieczytane w testowanych scenariuszach

### Community 143 - "FUN_08045786"
Cohesion: 0.17
Nodes (12): FUN_0803fb04(), FUN_08042eb8(), FUN_080451c4(), FUN_08045248(), FUN_08045392(), FUN_08045786(), FUN_08050dfa(), FUN_08050e2a() (+4 more)

### Community 170 - "TOC – pełny spis treści repozytorium ESTYMA_RE (z adnotacjami)"
Cohesion: 0.67
Nodes (3): 0. Od czego zacząć, 3. Graphify (graf kodu), TOC – pełny spis treści repozytorium ESTYMA_RE (z adnotacjami)

## Knowledge Gaps
- **29 isolated node(s):** `d`, `dlc`, `id`, `ms`, `tx` (+24 more)
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 2074 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **17 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does ``./`` connect ``./`` to `Parametry czytane / nieczytane przez logikę (hook odczytu RAM)`, `FUN_08068160`, `5. Tabela: ekran → widget → warunek → parametry`, `3b. Wyniki sondowania emulatorem (przebiegi 1–10, `tools/ekrany_skok.py`, `ekrany_stany.py`, `ekrany_popupy.py`, `ekrany_edycje.py`, `ekrany_scroll.py`, `ekrany_menu_koniec.py`)`, `Probe`, `Mapa systemu sterowania (stan po rundach RE – aktualizowana na bieżąco)`, `TOC – pełny spis treści repozytorium ESTYMA_RE (z adnotacjami)`, `Graf funkcjonalny FW2213TK (CAN RX → logika → TX)`, `Pseudokod całego sterownika (FW2213TK) – opis spójny (runda 84, audyt runda 89: `AUDYT_SPOJNOSCI.md`)`, `Specyfikacja algorytmów do zamiennika sterownika (FW2213TK, igneoTOUCH) – wersja zbiorcza`, `Gui`, `Ekrany (18 unikalnych)`, `Emu`, `Specyfikacja sterowania kotła (do wymiany sterownika) – indeks i stan RE`, `Drzewo parametrów wg funkcji (wszystkie PID-y)`, `Regulatory (PID) i charakterystyki wentylatora – wykaz parametrów`, `Plan testów na sprzęcie (realny kocioł + moduły CAN)`, `RE: warunki wyzwalania alarmów (z kodu binarki FW2213TK)`, `RE: edytory tekstu, progi i reguly (uzupelnienie 2026-12-08)`, `alarm_test`, `Sterowanie zdalne / zastąpienie panelu — specyfikacja dla ESP32 (z RE FW2213TK)`, `RE: Kaskada, Magazyn, Info (linie 2-3), Bufor T1-T3 (uzupelnienie 2026-12-08)`, `2. Wszystkie pliki (katalog → plik → adnotacja)`, `Sprzęt panelu igneoTOUCH (z RE FW2213TK) — wyświetlacz, dotyk, pamięć, zegary`, `Audyt spójności dokumentacji (runda 89, 2026-12-16)`, `Kociol uzytkownika: realne nastawy vs domyslne vs preset 180`, `Drzewo menu (szkielet, PASS 65)`, `Dane z prawdziwego kotła: zrzut z HA i projekt TeklaPelletCANv2`, `Mapa pól obiektów: palnik (BO) i kocioł → parametry (PID)`, `Macierz pokrycia RE (runda 89; liczona: `python3 tools/coverage_matrix.py`)`, `Od wyjścia wstecz (automat)`, `Specyfikacja GUI panelu kotła – brief dla Gemini (model obrazów „banana”)`?**
  _High betweenness centrality (0.327) - this node is a cross-community bridge._
- **What connects `d`, `dlc`, `id` to the rest of the system?**
  _29 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `FW2213TK_ghidra.c` be split into smaller, more focused modules?**
  _Cohesion score 0.004341412719165912 - nodes in this community are weakly interconnected._
- **Why does `Karty funkcji (automat `tools/re_auto.py`)` connect `Karty funkcji (automat `tools/re_auto.py`)` to ``./``?**
  _High betweenness centrality (0.241) - this node is a cross-community bridge._
- **Should `FUN_08041134` be split into smaller, more focused modules?**
  _Cohesion score 0.026533628972653364 - nodes in this community are weakly interconnected._
- **Why does `boiler_main_tick()` connect `boiler_main_tick` to `FW2213TK_ghidra.c`, `ch_circuit_control`, `Runda 52–53 – ruch rusztu w modulacji (Grate move in modulation) [W kod + emulacja]`, `Regulatory (PID) i charakterystyki wentylatora – wykaz parametrów`, `Aktualizacja: naprawa limitu emulatora + zapisy do `obj+0x1C4` (runda 4, cel: logika zastępująca sterownik)`, `ulonglong`, `Pseudokod całego sterownika (FW2213TK) – opis spójny (runda 84, audyt runda 89: `AUDYT_SPOJNOSCI.md`)`, `Logika palnika / kotła – ustalenia z emulacji (stan: w toku)`, `alarm_test`, `alarm_clear`, `burner_state_action`?**
  _High betweenness centrality (0.209) - this node is a cross-community bridge._
- **Should `undefined4` be split into smaller, more focused modules?**
  _Cohesion score 0.010913151616669205 - nodes in this community are weakly interconnected._