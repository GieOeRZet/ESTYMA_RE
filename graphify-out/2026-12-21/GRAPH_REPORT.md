# Graph Report - estyma_re  (2026-12-21)

## Corpus Check
- 330 files · ~812,246 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 23 file(s) not represented in the graph (top: .csv 12, .tsv 7, (none) 2)

## Summary
- 4039 nodes · 11921 edges · 169 communities (141 shown, 28 thin omitted)
- Extraction: 98% EXTRACTED · 2% INFERRED · 0% AMBIGUOUS · INFERRED: 198 edges (avg confidence: 0.91)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `142ac9c5`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- FUN_08041134
- undefined4
- uint
- burner_full_cycle.py
- undefined8
- struct
- FUN_08068160
- FUN_080414ba
- FUN_08024824
- bisect
- FUN_08025260
- csv
- FUN_080407bc
- FUN_0806fd78
- os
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
- FUN_080529a8
- FUN_08046ff2
- 1. Dokumenty – spis sekcji
- 3b. Wyniki sondowania emulatorem (przebiegi 1–10, `tools/ekrany_skok.py`, `ekrany_stany.py`, `ekrany_popupy.py`, `ekrany_edycje.py`, `ekrany_scroll.py`, `ekrany_menu_koniec.py`)
- Protokół CAN panelu igneoTOUCH (FW2213TK) — wyniki RE
- ch_circuit_control
- Runda 52–53 – ruch rusztu w modulacji (Grate move in modulation) [W kod + emulacja]
- Probe
- FUN_0803e716
- Mapa systemu sterowania (stan po rundach RE – aktualizowana na bieżąco)
- Parametry a konfiguracje – które czyta logika (hook odczytu RAM, `tools/param_reads.py`)
- collections
- FUN_0803ddca
- FUN_080413a4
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
- probe_base.py
- FUN_08040708
- Drzewo ustawień i powiązanie ekranów z parametrami (PID)
- sdo_proto.h
- ushort
- FUN_080470c0
- FUN_08049090
- sdo_client.cpp
- FUN_0807024c
- FUN_08041ccc
- Specyfikacja sterowania kotła (do wymiany sterownika) – indeks i stan RE
- Drzewo parametrów wg funkcji (wszystkie PID-y)
- Regulatory (PID) i charakterystyki wentylatora – wykaz parametrów
- FUN_08045786
- FUN_08070afc
- main.cpp
- can_bus.h
- FUN_0802880e
- FUN_080414ba
- can_bus.cpp
- FUN_080248f2
- FUN_0806ffd8
- ulonglong
- FUN_0804193a
- RE: warunki wyzwalania alarmów (z kodu binarki FW2213TK)
- fwlib.py
- RE: edytory tekstu, progi i reguly (uzupelnienie 2026-12-08)
- FUN_080455a0
- undefined1
- FUN_0804d37c
- Result
- alarm_test
- FUN_0802617c
- Sterowanie zdalne / zastąpienie panelu — specyfikacja dla ESP32 (z RE FW2213TK)
- RE: Kaskada, Magazyn, Info (linie 2-3), Bufor T1-T3 (uzupelnienie 2026-12-08)
- 2. Wszystkie pliki (katalog → plik → adnotacja)
- FUN_08046ff2
- pokrycie.py
- FUN_0804ec18
- Sprzęt panelu igneoTOUCH (z RE FW2213TK) — wyświetlacz, dotyk, pamięć, zegary
- Panel
- FUN_0801dd22
- FUN_0802534c
- param_setter
- FUN_08026384
- FUN_080280ac
- FUN_080423be
- FUN_08066818
- FUN_080661f4
- FUN_08070790
- Kociol uzytkownika: realne nastawy vs domyslne vs preset 180
- FUN_0807f6b4
- Drzewo menu (szkielet, PASS 65)
- LogEntry
- static_access.py
- `./`
- FUN_08010e34
- ekrany_doc.py
- Dane z prawdziwego kotła: zrzut z HA i projekt TeklaPelletCANv2
- FUN_0803ea1e
- FUN_08046dae
- Macierz pokrycia RE (runda 89; liczona: `python3 tools/coverage_matrix.py`)
- FUN_0804dda2
- FUN_08072b22
- FUN_08021748
- FUN_0805c392
- FUN_08067a74
- Typ kotła i presety modeli (23 zestawy) – dane od użytkownika (źródło: jego analiza tabeli 23)
- Aktualizacja: naprawa limitu emulatora + zapisy do `obj+0x1C4` (runda 4, cel: logika zastępująca sterownik)
- FUN_0804885c
- FUN_0803fe78
- FUN_08020530
- run
- FUN_08024e6c
- FUN_08065ddc
- Parametry czytane / nieczytane przez logikę (hook odczytu RAM)
- FUN_0801f868
- FUN_080209be
- FUN_08020b9c
- FUN_0803d2f4
- FUN_0801d9ee
- FUN_080667c6
- FUN_0807572c
- FUN_080798c4
- FUN_080208a4
- FUN_08020fc2
- FUN_08070fd4
- FUN_08063d44
- FUN_080460f0
- FUN_08052e56
- FUN_0805f132
- FUN_080731aa
- FUN_080a4614
- FUN_0806ea62
- FUN_08071894
- FUN_08073ecc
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
- FUN_0801f288
- FUN_08048e94
- FUN_08024534
- FUN_08049010
- FUN_08049030

## God Nodes (most connected - your core abstractions)
1. `FUN_08042316()` - 223 edges
2. `FUN_080414ba()` - 189 edges
3. `FUN_08041134()` - 166 edges
4. `FUN_08040380()` - 111 edges
5. `FUN_080407bc()` - 106 edges
6. `FUN_080413a4()` - 93 edges
7. `FUN_0804475c()` - 88 edges
8. `FUN_08044780()` - 88 edges
9. `FUN_08040268()` - 86 edges
10. `FUN_08041426()` - 76 edges

## Surprising Connections (you probably didn't know these)
- `POTWIERDZENIE EKSPERYMENTALNE [W] – `sm.sdo_write(10655, 1)` RZECZYWIŚCIE ustawia `BO+0x1C4`` --references--> `Sim`  [INFERRED]
  docs/LOGIKA_PALNIKA.md → tools/sched.py
- `Pass Ghidra #2 – rozszerzony test peryferiów (+GPIO): nadal tylko TIM2_CCR1 (pewność: S)` --references--> `build()`  [INFERRED]
  docs/ANALIZA_FUNKCJI.md → tools/func_xref2_shared.py
- ``docs/ANALIZA_FUNKCJI.md`` --references--> `alarm_test()`  [INFERRED]
  TOC.md → docs/dekompilacja/FW2213TK_ghidra.c
- ``docs/ANALIZA_FUNKCJI.md`` --references--> `FUN_0802837c()`  [INFERRED]
  TOC.md → docs/dekompilacja/FW2213TK_ghidra.c
- ``docs/ANALIZA_FUNKCJI.md`` --references--> `FUN_08073d38()`  [INFERRED]
  TOC.md → docs/dekompilacja/FW2213TK_ghidra.c

## Import Cycles
- None detected.

## Communities (169 total, 28 thin omitted)

### Community 1 - "FUN_08041134"
Cohesion: 0.05
Nodes (91): FUN_0803e358(), FUN_0803ec58(), FUN_0803f3a0(), FUN_0803fb86(), FUN_0803fbd4(), FUN_08041134(), FUN_08042316(), FUN_0804482c() (+83 more)

### Community 2 - "undefined4"
Cohesion: 0.01
Nodes (163): FUN_0801d93a(), FUN_0801e7d0(), FUN_0801ec6e(), FUN_0801ed86(), FUN_0801ee12(), FUN_0801f13e(), FUN_0801f1ca(), FUN_08020ad6() (+155 more)

### Community 3 - "uint"
Cohesion: 0.02
Nodes (106): FUN_0801e042(), FUN_0801e07a(), FUN_0801e0d0(), FUN_0801e11a(), FUN_0801e4cc(), FUN_0801e508(), FUN_0801e58a(), FUN_0801e5c2() (+98 more)

### Community 4 - "burner_full_cycle.py"
Cohesion: 0.03
Nodes (5): full_cycle(), tick(), run(), run(), run()

### Community 5 - "undefined8"
Cohesion: 0.08
Nodes (97): FUN_0801ecb8(), FUN_0801ed10(), FUN_0801ee60(), FUN_0801eec8(), FUN_08020b10(), FUN_08040640(), FUN_08041c9c(), FUN_08043f84() (+89 more)

### Community 6 - "struct"
Cohesion: 0.04
Nodes (29): job(), run(), run(), run(), job(), job(), job(), raw_for() (+21 more)

### Community 7 - "FUN_08068160"
Cohesion: 0.05
Nodes (84): CAN_FilterInit(), CAN_Receive(), CAN_Transmit(), CanRxTask(), CanTxTask(), FUN_080287d4(), FUN_080661d4(), FUN_08066a04() (+76 more)

### Community 8 - "FUN_080414ba"
Cohesion: 0.11
Nodes (37): FUN_08040380(), FUN_08047e52(), FUN_080505b6(), FUN_08050c4e(), FUN_08052160(), FUN_080527c0(), FUN_08052e02(), FUN_080580c0() (+29 more)

### Community 9 - "FUN_08024824"
Cohesion: 0.13
Nodes (28): FUN_080101ac(), FUN_0801d9ac(), FUN_0801dc44(), FUN_0801dc9c(), FUN_0801dd4c(), FUN_0801dd6c(), FUN_0801dd98(), FUN_0801ddc0() (+20 more)

### Community 10 - "bisect"
Cohesion: 0.06
Nodes (15): doc_cov(), pids(), sub_of(), kind(), refs_str(), table_funcs(), u32(), fn() (+7 more)

### Community 11 - "FUN_08025260"
Cohesion: 0.05
Nodes (64): FUN_0801df64(), FUN_0801e152(), FUN_08025260(), FUN_0804041a(), FUN_08040422(), FUN_080404e6(), FUN_08040516(), FUN_080408ac() (+56 more)

### Community 12 - "csv"
Cohesion: 0.06
Nodes (10): attach(), inject(), restore(), snapshot(), job(), rows(), sg(), EmuTransport (+2 more)

### Community 13 - "FUN_080407bc"
Cohesion: 0.12
Nodes (52): FUN_08040354(), FUN_0804242c(), FUN_0804279c(), FUN_080434ce(), FUN_0804368e(), FUN_080447dc(), FUN_08047dec(), FUN_08048998() (+44 more)

### Community 14 - "FUN_0806fd78"
Cohesion: 0.05
Nodes (57): CAN_Init(), FUN_08028998(), FUN_080289a8(), FUN_080289b4(), FUN_08028a5c(), FUN_08028a66(), FUN_08028a78(), FUN_08028a9c() (+49 more)

### Community 15 - "os"
Cohesion: 0.05
Nodes (8): run(), h(), isret(), child(), collect(), feed(), pool(), spawn()

### Community 16 - "sys"
Cohesion: 0.04
Nodes (3): load(), render(), title()

### Community 17 - "EstymaTask"
Cohesion: 0.10
Nodes (22): EstymaTask(), FUN_08046d7e(), FUN_0804921c(), FUN_0804bb36(), FUN_0805ed12(), FUN_0805ed72(), FUN_0806fd2a(), FUN_08070518() (+14 more)

### Community 18 - "FUN_080413a4"
Cohesion: 0.19
Nodes (44): FUN_0803c294(), FUN_0803e484(), FUN_0803e99e(), FUN_0803ffec(), FUN_0804008c(), FUN_08040358(), FUN_0804079a(), FUN_080407ae() (+36 more)

### Community 19 - "FUN_0801dcfc"
Cohesion: 0.10
Nodes (21): FUN_0801dcfc(), FUN_08079cb4(), FUN_08084508(), FUN_0808454c(), FUN_080865f4(), FUN_08086634(), FUN_0808fa40(), FUN_08092068() (+13 more)

### Community 20 - "longlong"
Cohesion: 0.08
Nodes (33): FUN_0801db30(), FUN_0801db78(), FUN_08024dd0(), FUN_08026848(), FUN_080408ec(), FUN_08040912(), FUN_08040980(), FUN_080409c4() (+25 more)

### Community 21 - "FUN_0803df08"
Cohesion: 0.06
Nodes (94): FUN_0801dcd4(), FUN_0803bdf0(), FUN_0803dbf4(), FUN_0803dd76(), FUN_0803df08(), FUN_0803e470(), FUN_0803f1ac(), FUN_0803fc10() (+86 more)

### Community 22 - "Logika palnika / kotła – ustalenia z emulacji (stan: w toku)"
Cohesion: 0.05
Nodes (40): Cykl 0→1→2→5→8→0 – stan wiedzy po porównaniu z opisem zewnętrznym (runda 10), Czyszczenie rusztu siedzi W stanie 1 (Rozpalanie), nie jako osobny stan 7 (runda 14) [Ś], Detektor płomienia i rozpalanie [W = emulacja/kod; Ś = interpretacja], KOREKTA NAZW STANÓW + mechanizm alarmu „max continuous work time” (runda 5), KOREKTA (runda 8): alarm po długim biegu to 140, nie „max continuous work time”; źródło zewnętrzne [Ś], Logika palnika / kotła – ustalenia z emulacji (stan: w toku), Maszyna stanów palnika – wyniki eksperymentów z wymuszaniem flag (`tools/flag_sweep.py`, `flag_sweep2.py`, `state_graph.py`; surowe: `flag_sweep*_raw.json`, `state_graph_raw.json`) [W: zachowanie w emulatorze; Ś: nazwy], Mechanizm alarmu (stan 10) – ZNALEZIONY [W] (+32 more)

### Community 23 - "byte"
Cohesion: 0.09
Nodes (34): FUN_0801e178(), FUN_0801e5fc(), FUN_0801e6d4(), FUN_0801e85a(), FUN_08025310(), FUN_08028e16(), FUN_08028e4c(), FUN_08028e94() (+26 more)

### Community 24 - "FUN_08028840"
Cohesion: 0.13
Nodes (27): FUN_080208c4(), FUN_0802478c(), FUN_08027dce(), FUN_08027dd8(), FUN_08027de8(), FUN_08027df6(), FUN_08028840(), FUN_080290c4() (+19 more)

### Community 25 - "FUN_080414ba"
Cohesion: 0.05
Nodes (69): FUN_080244b4(), FUN_08028634(), FUN_0803d696(), FUN_080420f4(), FUN_08042102(), FUN_08042110(), FUN_0804211e(), FUN_0804212c() (+61 more)

### Community 26 - "Analiza funkcji (pseudokod odtworzony z dezasemblacji)"
Cohesion: 0.06
Nodes (34): Analiza funkcji (pseudokod odtworzony z dezasemblacji), Biblioteka pomocnicza, Funkcja pokojowa – `0x0806E834` (odczyt czujników temperatury pokojowej), Obieg CO (grzewczy) – `0x0806E3C4` (obiekt per obieg; wywoływany co tick zadania), Pass Ghidra #2 – `13569`/`8194`/`8212`: negatyw (bez nowych ekranów), Pass Ghidra #2 – `13573` (czujnik temp. zewn.) i `13830` (IN17 config): negatyw, brak nowych ekranów, Pass Ghidra #2 – `boiler_main_tick 0x08068A68` (struktura kotła, ~100 ms) (pewność: S), Pass Ghidra #2 – centralny agregator zapotrzebowania na ciepło `FUN_080267C6` (pewność: S) (+26 more)

### Community 27 - "FUN_08047212"
Cohesion: 0.06
Nodes (39): FUN_0803d3f2(), FUN_0803d850(), FUN_0803d914(), FUN_0803fa72(), FUN_080408d8(), FUN_080420c2(), FUN_080420c4(), FUN_08042276() (+31 more)

### Community 28 - "alarm_clear"
Cohesion: 0.09
Nodes (34): Korekta: mechanizm alarmów (pewność: S), alarm_clear(), alarm_set(), burner_tick(), FUN_08011a64(), FUN_0801de44(), FUN_0801e878(), FUN_0801ed7e() (+26 more)

### Community 29 - "burner_state_action"
Cohesion: 0.13
Nodes (27): burner_fireup(), burner_outputs_reset(), burner_state_action(), burner_state_save_load(), burner_state_transition(), burner_work_cycle(), FUN_08020640(), FUN_0802089c() (+19 more)

### Community 30 - "FUN_080529a8"
Cohesion: 0.14
Nodes (28): FUN_0803de0c(), FUN_08040828(), FUN_08041b24(), FUN_08042334(), FUN_08042d7c(), FUN_08042f20(), FUN_0804439c(), FUN_080443ea() (+20 more)

### Community 31 - "FUN_08046ff2"
Cohesion: 0.12
Nodes (32): FUN_0803d4dc(), FUN_0803d4de(), FUN_0803d674(), FUN_0803d828(), FUN_0803e9a4(), FUN_0803eade(), FUN_0803f2f4(), FUN_0803fa76() (+24 more)

### Community 32 - "1. Dokumenty – spis sekcji"
Cohesion: 0.05
Nodes (44): 1. Dokumenty – spis sekcji, `docs/ALARMY.md`, `docs/AUDYT_SPOJNOSCI.md`, `docs/DRZEWO_PARAMETROW.md`, `docs/DRZEWO_USTAWIEN.md`, `docs/EKRANY_ZASOBY.md`, `docs/EMULACJA_GUI.md`, `docs/FLOW_GRAF.md` (+36 more)

### Community 33 - "3b. Wyniki sondowania emulatorem (przebiegi 1–10, `tools/ekrany_skok.py`, `ekrany_stany.py`, `ekrany_popupy.py`, `ekrany_edycje.py`, `ekrany_scroll.py`, `ekrany_menu_koniec.py`)"
Cohesion: 0.06
Nodes (30): 1. Widoki (18), 2. Warunki widoczności (sweepy; reszta konfiguracji bez wpływu na te widoki), 3b. Wyniki sondowania emulatorem (przebiegi 1–10, `tools/ekrany_skok.py`, `ekrany_stany.py`, `ekrany_popupy.py`, `ekrany_edycje.py`, `ekrany_scroll.py`, `ekrany_menu_koniec.py`), 3c. Pokrycie bitmap (przebieg GUI-1: `tools/ekrany_bitmapy.py`), 4. Niewiadome (jawnie), Aktualizacja pokrycia bitmap (dalsze sondy, `tools/ekrany_sciezki.py`), Drzewo menu (z crawla emulatora), Katalog ekranów FW2213TK (HMI igneoTOUCH) (+22 more)

### Community 34 - "Protokół CAN panelu igneoTOUCH (FW2213TK) — wyniki RE"
Cohesion: 0.07
Nodes (30): 10. CAN IO BIG (0x56) z prawdziwego kotła: konfiguracja PDO (skan SDO v1, TeklaPelletCANv2) [W], 1. Warstwa fizyczna / łącza, 2. Panel jako serwer SDO (węzeł 4) — **kluczowe dla ESP32** [W], 3. Ramki odbierane przez panel (fuzz 0x000–0x7FF, `docs/rx_fuzz.json`) [W: reakcja; Ś: znaczenie], 3a. Dodatek – potwierdzone numery węzłów SLAVE 1-3 (kaskada) [W], 3b. Dodatek – VideRoom: mapowanie bajtów TPDO1 (0x1E4-0x1E7) nieudane, wymaga parowania PIN, 3d. Potwierdzenie: węzły 0x54/0x55 to Airflowmeter 1/2 (przepływomierz powietrza spalania) [W], 3e. Węzeł 0x57 (drugi TPDO CAN IO BIG?) – efekty złożone, niejednoznaczne [N] (+22 more)

### Community 35 - "ch_circuit_control"
Cohesion: 0.10
Nodes (26): ch_circuit_control(), FUN_080281e8(), FUN_08028f18(), FUN_08028ff8(), FUN_08047372(), FUN_08049250(), FUN_0804925e(), FUN_080492d4() (+18 more)

### Community 36 - "Runda 52–53 – ruch rusztu w modulacji (Grate move in modulation) [W kod + emulacja]"
Cohesion: 0.06
Nodes (32): Runda 52–53 – ruch rusztu w modulacji (Grate move in modulation) [W kod + emulacja], Runda 54 – obiekt rusztu: funkcja żądania ruchu `0x0806424C` [W kod], Runda 55 – co włącza ruszt: `[obj+0xA]` = parametr 0x218A [W], Runda 56 – parametry a konfiguracje; testy wyjść serwisowych [W/N], Runda 57 – krzywa pogodowa CO: korekta [W], Runda 58 – korekty: testy wyjść i krzywa CO [W/N], Runda 61 – bufor: energia i wyjścia przy rampie temperatur [W pomiar / N interpretacja], Runda 62 – bufor: progi ładowania i zadana kotła [W emulacja] (+24 more)

### Community 37 - "Probe"
Cohesion: 0.09
Nodes (13): Runda 83 – przegląd i przyspieszenie narzędzi; druga krzywa NTC [W], Dekompilacja Ghidra, ESTYMA_RE – indeks dokumentacji (CZYTAJ NAJPIERW), Jak odtwarzać kluczowe wyniki, Mapa dokumentów, Opis obrazu i zasady od użytkownika (punkt odniesienia), Poza zakresem (nie zlecone), Szybki start dla nowej sesji (+5 more)

### Community 38 - "FUN_0803e716"
Cohesion: 0.07
Nodes (40): FUN_0803dd4c(), FUN_0803e716(), FUN_08043434(), FUN_080439de(), FUN_08044866(), FUN_08044868(), FUN_0804490a(), FUN_080449f4() (+32 more)

### Community 39 - "Mapa systemu sterowania (stan po rundach RE – aktualizowana na bieżąco)"
Cohesion: 0.08
Nodes (25): 10. Protokół CAN / SDO / parametry, 11. GUI / interfejs, 12. Otwarte wątki (do kolejnych rund), 13. Dodatek – regulacja O2 (lambda), runda 4 dynamicznego mapowania, 14. Dodatek – 3 kolejne drzewa menu z crawlera (solar/CH2/broad głębszy), 15. Dodatek – runda 2 crawlerów: pełne potwierdzenie menu zależnego od konfiguracji, 16. Dodatek – runda 3: mapa menu pogłębiona (BUFFER/CASCADE/HEATING-2/SOLAR bez scrolla domknięte), seria negatywów parametrycznych, 17. Dodatek – wyjścia fizyczne ROZWIĄZANE (22/22) + ramka 0x201 (+17 more)

### Community 40 - "Parametry a konfiguracje – które czyta logika (hook odczytu RAM, `tools/param_reads.py`)"
Cohesion: 0.08
Nodes (25): Czytane tylko w B180 (0), Czytane tylko w C180 (0), Czytane tylko w D180 (18), Czytane tylko w E180 (0), Czytane tylko w F180 (2), Czytane tylko w G1_180 (17), Czytane tylko w G2_180 (4), Czytane tylko w G3_180 (10) (+17 more)

### Community 41 - "collections"
Cohesion: 0.14
Nodes (13): job(), h(), build(), job(), h(), job(), h(), build() (+5 more)

### Community 42 - "FUN_0803ddca"
Cohesion: 0.20
Nodes (19): FUN_08025280(), FUN_08040484(), FUN_0804128c(), FUN_08042374(), FUN_08043c72(), FUN_0804403a(), FUN_080464ac(), FUN_080464d0() (+11 more)

### Community 43 - "FUN_080413a4"
Cohesion: 0.11
Nodes (48): FUN_0803d81e(), FUN_0803da54(), FUN_0803dd74(), FUN_0803ddca(), FUN_0803df80(), FUN_0803e620(), FUN_0803e652(), FUN_0803ed08() (+40 more)

### Community 44 - "Graf funkcjonalny FW2213TK (CAN RX → logika → TX)"
Cohesion: 0.18
Nodes (10): 1. Podsystemy: przepływ danych (RAM) i wywołań, 2. Wejścia CAN → handler → zasięg, 3. Wyjścia TX → nadawca → podsystemy powyżej (≤4 poziomy wywołań wstecz), 4. Wyjścia fizyczne: parametr testowy → ramka TX → nadawca [W, emulacja], 5. Podsystemy logiki → grupy TX (stos wywołań w CanSend, stan jałowy) [W], 5b. RX → zapis RAM → konsument (dynamicznie, emulacja) [W], 5c. Słowo ramki RX → parametr → logika (skażenie różnicowe, emulacja) [W], 6. Ograniczenia i luki grafu (+2 more)

### Community 45 - "sched"
Cohesion: 0.05
Nodes (7): probe(), start(), dis(), run(), hk(), child(), run()

### Community 46 - "Pseudokod całego sterownika (FW2213TK) – opis spójny (runda 84, audyt runda 89: `AUDYT_SPOJNOSCI.md`)"
Cohesion: 0.08
Nodes (23): 0. Architektura czasowa [W], 0a. Kolejność jednego przebiegu [W, emulacja: hak na 0x080247EC, konfiguracja CO2+CWU+bufor+solar], 10. Solar [W] (`0x08073798`, wymaga 0x2108 i modułu 0x45), 11. Bufor [W] (`0x080264F4`, obj 0x20022090, wymaga modułu 0x45), 12. Kaskada, czyszczenie, ciśnienie [W], 13.1 Dodatkowy magazyn paliwa (0x3525 = 1) [W, runda 86], 13. Paliwo [W] (`0x08064104`, obj 0x20022300), 14. Alarmy [W] (`0x08025198` zgłoś, `0x08025104` kasuj, `0x0802516C` test) (+15 more)

### Community 47 - "Specyfikacja algorytmów do zamiennika sterownika (FW2213TK, igneoTOUCH) – wersja zbiorcza"
Cohesion: 0.09
Nodes (22): 10. Otwarte [N], 11. Wartości zestawu 180 dla funkcji dodatkowych, 1. Architektura, 2. Decyzja kotła: `mode` [W], 3. Maszyna stanów palnika [W], 3a. Pellet (typ 0), 3b. Drewno (typ 1), 3c. Drewno→pellet (typ 2) (+14 more)

### Community 48 - "Gui"
Cohesion: 0.06
Nodes (11): Pass Ghidra #2 – Próba dynamicznego namierzenia instancji obiektu "historii" (vtable 0x80a43dc): negatyw, Co to daje, Emulacja interfejsu (TouchGFX) w Unicorn, Narzędzia, Ograniczenia, Zasada działania, Gui, Crawl (+3 more)

### Community 49 - "boiler_main_tick"
Cohesion: 0.09
Nodes (37): Doprecyzowanie semantyki tablicy `obiekt+0x8` ("multi-source/door"), Pass Ghidra #2 – agregator źródeł/kaskady `boiler+0x8` (pewność: S), Pass Ghidra #2 – klasyfikacja alarmów `FUN_0802503C` (pewność: S), Pass Ghidra #2 – regulacja obwodu bufora (zasobnika ciepła) `FUN_080264f4`/`FUN_080266b8` (pewność: S), boiler_main_tick(), FUN_080208ac(), FUN_08020cd2(), FUN_08020d50() (+29 more)

### Community 50 - "FUN_08024728"
Cohesion: 0.30
Nodes (16): FUN_08011c00(), FUN_08020fce(), FUN_0802100c(), FUN_08021368(), FUN_08024728(), FUN_08024734(), FUN_08047094(), FUN_080472c8() (+8 more)

### Community 51 - "undefined2"
Cohesion: 0.09
Nodes (21): FUN_0801eba0(), FUN_0801ebb2(), FUN_0801edd0(), FUN_0801ef3e(), FUN_0801f042(), FUN_0801f04e(), FUN_0801f056(), FUN_08027e22() (+13 more)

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

### Community 56 - "probe_base.py"
Cohesion: 0.43
Nodes (3): _inv(), raw2(), raw_b()

### Community 57 - "FUN_08040708"
Cohesion: 0.10
Nodes (25): FUN_08040708(), FUN_08040762(), FUN_080472f6(), FUN_0804c8d2(), FUN_0804c8e4(), FUN_0804c924(), FUN_0804c980(), FUN_0804c9ce() (+17 more)

### Community 58 - "Drzewo ustawień i powiązanie ekranów z parametrami (PID)"
Cohesion: 0.10
Nodes (20): Drzewo ustawień i powiązanie ekranów z parametrami (PID), Tryb ręczny vs pogodowy obiegu CO – gdzie to wchodzi w logikę, Widok 11 – Ogrzewanie/CWU – tryb (A) (`0x804d19c`), Widok 14 – Ogrzewanie/CWU – tryb (B) (`0x804d5d0`), Widok 17 – INTERNET (zmiany zdalne, WiFi) (`0x804d8a0`), Widok 19 – BUFOR (`0x804de50`), Widok 1 – Ekran główny (kafle: Ogrzewanie 1/2, CWU, Kocioł; pasek dolny) (`0x803bdf0`), Widok 22 – SOLARY (`0x804e020`) (+12 more)

### Community 59 - "sdo_proto.h"
Cohesion: 0.18
Nodes (13): checkWrite(), find(), Frame, d, dlc, id, indexOf(), inRange() (+5 more)

### Community 60 - "ushort"
Cohesion: 0.17
Nodes (15): can_rx_dispatch(), CanSend(), FUN_0801dfc6(), FUN_0801e2d2(), FUN_0801f0d0(), FUN_0801f894(), FUN_0801feb4(), FUN_08025328() (+7 more)

### Community 61 - "FUN_080470c0"
Cohesion: 0.39
Nodes (9): FUN_08042220(), FUN_080470c0(), FUN_0804716e(), FUN_0804cabc(), FUN_0804cc0e(), FUN_0804d516(), FUN_0804d7e6(), FUN_08054570() (+1 more)

### Community 62 - "FUN_08049090"
Cohesion: 0.25
Nodes (18): FUN_08046540(), FUN_080465d8(), FUN_08046784(), FUN_08046a26(), FUN_08049090(), FUN_080490a4(), FUN_080490ba(), FUN_080490fc() (+10 more)

### Community 63 - "sdo_client.cpp"
Cohesion: 0.16
Nodes (12): cached(), cachedAt(), onFrame(), pollTask(), read(), Req, idx, op (+4 more)

### Community 64 - "FUN_0807024c"
Cohesion: 0.13
Nodes (16): FUN_08046d60(), FUN_080473e6(), FUN_08047ca4(), FUN_080491d6(), FUN_08049394(), FUN_080493b0(), FUN_0804bb0a(), FUN_0804bb12() (+8 more)

### Community 65 - "FUN_08041ccc"
Cohesion: 0.06
Nodes (31): FUN_0803d18c(), FUN_0803d238(), FUN_0803d29c(), FUN_0803d2c0(), FUN_0803d2e4(), FUN_0803d344(), FUN_0803d3bc(), FUN_0803d3ce() (+23 more)

### Community 66 - "Specyfikacja sterowania kotła (do wymiany sterownika) – indeks i stan RE"
Cohesion: 0.29
Nodes (6): Aktualizacja (rundy 21–24), Aktualizacja (rundy 25–38), Aktualizacja (rundy 39–44): model spalania pellet vs drewno [W emulacja], Najbliższe kroki, Specyfikacja sterowania kotła (do wymiany sterownika) – indeks i stan RE, Uzgodnienia między źródłami

### Community 67 - "Drzewo parametrów wg funkcji (wszystkie PID-y)"
Cohesion: 0.12
Nodes (16): Alarmy (24 PID, w tym RW: 22), Bufor (14 PID, w tym RW: 6), CO/obiegi (205 PID, w tym RW: 143), CWU (28 PID, w tym RW: 23), Drzewo parametrów wg funkcji (wszystkie PID-y), Ekran/system (6 PID, w tym RW: 5), Harmonogramy (52 PID, w tym RW: 8), Inne (121 PID, w tym RW: 66) (+8 more)

### Community 68 - "Regulatory (PID) i charakterystyki wentylatora – wykaz parametrów"
Cohesion: 0.12
Nodes (16): Charakterystyki dmuchawy i wentylatora spalin (moc % → obroty %), Dmuchawa w fazach palnika (runda 30, `tools/blower_probe.py`) [W – drewno], Dokładny wzór regulatora (runda 29: biblioteka PID `0x080262B6` / `0x08026310`, stała `0x08069420 = 10000.0f`) [W], Dozowanie paliwa, Jak wyjście PID trafia do palnika (`boiler_main_tick`, `0x08068BD8..0x08068C3A`) [W co do przepływu, Ś co do nazw], Odpowiedź PID przy uchybie ujemnym (runda 50) [W emulacja], Odpowiedź regulatora PID na uchyb (`tools/pid_step.py`, zadana 65 °C, stan 5, domyślne nastawy), Regulator mocy palnika („Pwr reg.”) (+8 more)

### Community 69 - "FUN_08045786"
Cohesion: 0.09
Nodes (25): FUN_0803d398(), FUN_0803ef32(), FUN_0803ef9c(), FUN_0803efea(), FUN_0803fb04(), FUN_08042eb8(), FUN_080433b8(), FUN_08045248() (+17 more)

### Community 70 - "FUN_08070afc"
Cohesion: 0.22
Nodes (9): FUN_0801dc10(), FUN_08024d88(), FUN_08024d8e(), FUN_08028980(), FUN_08028a30(), FUN_08028a56(), FUN_08028ae4(), FUN_08028db4() (+1 more)

### Community 71 - "main.cpp"
Cohesion: 0.28
Nodes (10): authed(), cli(), fmtVal(), jsonParam(), line(), loop(), resolve(), setup() (+2 more)

### Community 72 - "can_bus.h"
Cohesion: 0.14
Nodes (11): Seen, count, d, dlc, ms, WriteLog, id, ms (+3 more)

### Community 73 - "FUN_0802880e"
Cohesion: 0.14
Nodes (21): FUN_08024e06(), FUN_080268c4(), FUN_080268e0(), FUN_08026912(), FUN_08026946(), FUN_08026cb8(), FUN_0802704c(), FUN_080273cc() (+13 more)

### Community 74 - "FUN_080414ba"
Cohesion: 0.10
Nodes (33): FUN_0803ec84(), FUN_0803fdb2(), FUN_08040156(), FUN_080414ba(), FUN_080418b4(), FUN_08046d52(), FUN_08047ef8(), FUN_0804ba90() (+25 more)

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
Cohesion: 0.07
Nodes (34): FUN_0801ede0(), FUN_0801ef4e(), FUN_0801f06a(), FUN_0801f3dc(), FUN_0801f424(), FUN_0801f556(), FUN_0801f5e2(), FUN_0801f648() (+26 more)

### Community 79 - "FUN_0804193a"
Cohesion: 0.18
Nodes (12): FUN_0804193a(), FUN_0804371c(), FUN_080437cc(), FUN_08043862(), FUN_080448cc(), FUN_08079794(), FUN_0807982c(), FUN_08079a54() (+4 more)

### Community 80 - "RE: warunki wyzwalania alarmów (z kodu binarki FW2213TK)"
Cohesion: 0.17
Nodes (11): Alarm 36 „Uszkodzenie czujnika temp. zewnętrznej” i 250 „Słaba bateria w czujniku zewnętrznym” — `FUN_080186ae` (HARD, szczegóły INFERENCE), Alarm 52 „Zalecany coroczny przegląd” — `FUN_08018768` (HARD, znaczenie pól INFERENCE), Alarmy czujników palnika/podajnika — `FUN_08052e76` (HARD, pola struktury INFERENCE), Alarmy magazynu paliwa 150/151 — `FUN_0806423c` (HARD), Alarmy paliwa (wcześniej OPEN: „progi alarmów paliwa 0x32/0x33”) — HARD, Alarmy rozpalania i wygaszania (maszyna stanów palnika, `0x8053240`..`0x8054160`) — HARD z kodu, jednostki i PID INFERENCE/OPEN, Dezasemblacja (bez Ghidry): kolejne alarmy — HARD z kodu, nazwy pól i PID INFERENCE, Klucz do adresów (ważne, bo to myli) (+3 more)

### Community 81 - "fwlib.py"
Cohesion: 0.04
Nodes (29): 8. Odtwarzalność, scan(), run(), cstr(), lit_users(), refs_to(), u16(), u32() (+21 more)

### Community 82 - "RE: edytory tekstu, progi i reguly (uzupelnienie 2026-12-08)"
Cohesion: 0.18
Nodes (10): 1.1 Wspolny widget klawiatury rolkowej (STRONG + MEASURED), 1.2 Okno "Nazwa" obwodu CO (MEASURED + STRONG), 1.3 Ekran INTERNET: SSID i haslo (MEASURED + STRONG), 1. Edytory tekstu, 2. Progi i reguly, 3. Propozycja zmian (opis, bez edycji plikow), 4. Krok weryfikacji, 5. Czego nie udalo sie ustalic (konkretnie) (+2 more)

### Community 83 - "FUN_080455a0"
Cohesion: 0.20
Nodes (12): FUN_08042748(), FUN_08042b94(), FUN_08043432(), FUN_080434cc(), FUN_080455a0(), FUN_0804882a(), FUN_08075730(), FUN_080757ec() (+4 more)

### Community 84 - "undefined1"
Cohesion: 0.07
Nodes (27): FUN_0801dde4(), FUN_0801eb68(), FUN_0801ec90(), FUN_0801ee7e(), FUN_0801f150(), FUN_0801fe68(), FUN_08020418(), FUN_08020966() (+19 more)

### Community 85 - "FUN_0804d37c"
Cohesion: 0.17
Nodes (12): FUN_0804d37c(), FUN_080544d2(), FUN_0805454e(), FUN_080545de(), FUN_0805462a(), FUN_08054690(), FUN_080546f8(), FUN_0805474e() (+4 more)

### Community 86 - "Result"
Cohesion: 0.20
Nodes (10): Result, ABORT, BAD_PARAM, DANGER_BLOCKED, LISTEN_ONLY, NO_BUS, OK, RANGE (+2 more)

### Community 87 - "alarm_test"
Cohesion: 0.13
Nodes (12): Alarmy 150, 151 (magazyn paliwa) i 115, 123 (moduły) – runda 22, Alarmy 50 „Rezerwa paliwa” i 51 „Brak paliwa” (`0x08064162`, `0x08064146`) – runda 21, Alarmy czujników: 36 (temp. zewnętrzna), 250, 40–43 (solary) – analiza statyczna (runda 21), ALARMY – mapa miejsc zgłaszania/kasowania (FW2213TK), Tabela zbiorcza wszystkich alarmów (runda 82), Weryfikacja dynamiczna alarmów (`tools/alarm_dyn.py`, runda 21), Weryfikacja progów w kodzie (runda 9) – [W] = zgodne z kodem, Dynamiczne ID (nie-literałowe) — `FUN_0806e834` (+4 more)

### Community 88 - "FUN_0802617c"
Cohesion: 0.20
Nodes (12): FUN_0801dd2c(), FUN_0801f310(), FUN_0801f36c(), FUN_08024e4c(), FUN_080257d8(), FUN_08025820(), FUN_08025874(), FUN_0802617c() (+4 more)

### Community 89 - "Sterowanie zdalne / zastąpienie panelu — specyfikacja dla ESP32 (z RE FW2213TK)"
Cohesion: 0.22
Nodes (8): 0. Dwa tryby użycia, 1. Warstwa fizyczna [W/Ś], 2. Tryb A — SDO do panelu (węzeł 4) [W] (§2), 3.1 Mapa wyjść (RPDO → fizyczne) [W, §7c], 3.2 Wejścia (TPDO → panel) [W/Ś] (§3, §9), 3. Tryb B — co panel nadaje do modułów [W/Ś], 4. Czego brakuje / ryzyka, Sterowanie zdalne / zastąpienie panelu — specyfikacja dla ESP32 (z RE FW2213TK)

### Community 90 - "RE: Kaskada, Magazyn, Info (linie 2-3), Bufor T1-T3 (uzupelnienie 2026-12-08)"
Cohesion: 0.22
Nodes (8): 1. INFO (Informacje o programie) - widok vptr 0x0808F638, konstruktor RUNTIME 0x0806F458, 2. BUFOR (wiersz 8, widok 0x0808EDB0, ctor 0x08055A8C, update 0x0804DF78), 3. KASKADA (wiersz 9, widok 0x0808EE18), 4. MAGAZYN (wiersz 10, widok 0x0808EB74), 5. Propozycja zmian (opis, bez edycji plikow produktowych), 6. Weryfikacja na emulatorze / zrzucie oryginalu, 7. Co dalej OPEN (z powodem), RE: Kaskada, Magazyn, Info (linie 2-3), Bufor T1-T3 (uzupelnienie 2026-12-08)

### Community 91 - "2. Wszystkie pliki (katalog → plik → adnotacja)"
Cohesion: 0.07
Nodes (28): 0. Od czego zacząć, 2. Wszystkie pliki (katalog → plik → adnotacja), 3. Graphify (graf kodu), `analiza/`, `docs/`, `docs/dekompilacja/`, `docs/flow/`, `docs/kociol_real/` (+20 more)

### Community 92 - "FUN_08046ff2"
Cohesion: 0.06
Nodes (32): FUN_0803d044(), FUN_0803d336(), FUN_08041c28(), FUN_0804216c(), FUN_080421cc(), FUN_08046ff2(), FUN_0804c25c(), FUN_0804da48() (+24 more)

### Community 93 - "pokrycie.py"
Cohesion: 0.13
Nodes (8): E2, hk_af(), hk_init(), cb(), cb(), _i(), _init(), logic_run()

### Community 94 - "FUN_0804ec18"
Cohesion: 0.13
Nodes (18): FUN_0804ec18(), FUN_08057a8a(), FUN_08057ba6(), FUN_08057c1a(), FUN_08057d64(), FUN_08057d80(), FUN_080584b0(), FUN_080584f0() (+10 more)

### Community 95 - "Sprzęt panelu igneoTOUCH (z RE FW2213TK) — wyświetlacz, dotyk, pamięć, zegary"
Cohesion: 0.25
Nodes (7): 1. MCU i zegary [W], 2. Wyświetlacz [W], 3. Pamięć zewnętrzna [W], 4. Dotyk [W], 5. Inne piny/peryferia (znane / nieznane), 6. Wnioski: wymiana panelu / dotyku, Sprzęt panelu igneoTOUCH (z RE FW2213TK) — wyświetlacz, dotyk, pamięć, zegary

### Community 97 - "FUN_0801dd22"
Cohesion: 0.19
Nodes (17): FUN_0801d92c(), FUN_0801dd22(), FUN_08024764(), FUN_080247c8(), FUN_08027dc4(), FUN_0804bae0(), FUN_080517bc(), FUN_080517f6() (+9 more)

### Community 98 - "FUN_0802534c"
Cohesion: 0.38
Nodes (7): FUN_0801ebc4(), FUN_0802534c(), FUN_08025358(), FUN_0802536a(), FUN_08025374(), FUN_08025704(), FUN_0807369e()

### Community 99 - "param_setter"
Cohesion: 0.25
Nodes (9): FUN_0802113a(), FUN_0802155a(), FUN_080215bc(), FUN_0802443e(), FUN_08024494(), FUN_08047416(), FUN_080508ac(), FUN_08050ad0() (+1 more)

### Community 100 - "FUN_08026384"
Cohesion: 0.38
Nodes (7): FUN_08026384(), FUN_08028130(), FUN_08028138(), FUN_0802813c(), FUN_08028140(), FUN_080281e0(), FUN_0806426c()

### Community 101 - "FUN_080280ac"
Cohesion: 0.15
Nodes (13): blower_output_ramp(), FUN_08025a0a(), FUN_080262b6(), FUN_08026310(), FUN_08026376(), FUN_080280ac(), FUN_080280fc(), FUN_08028148() (+5 more)

### Community 102 - "FUN_080423be"
Cohesion: 0.31
Nodes (9): FUN_080423be(), FUN_0805752c(), FUN_08059fd0(), FUN_0805ebc2(), FUN_08075a90(), FUN_08075b40(), FUN_08075bf0(), FUN_08075ca0() (+1 more)

### Community 103 - "FUN_08066818"
Cohesion: 0.29
Nodes (7): FUN_0806250a(), FUN_08066818(), FUN_08066876(), FUN_08066c7e(), FUN_08066d04(), FUN_080670a4(), FUN_08067102()

### Community 104 - "FUN_080661f4"
Cohesion: 0.38
Nodes (7): FUN_080661f4(), FUN_08066896(), FUN_08066ab4(), FUN_08066bfa(), FUN_08066c12(), FUN_08066c64(), FUN_0807499a()

### Community 105 - "FUN_08070790"
Cohesion: 0.29
Nodes (7): FUN_08070790(), FUN_0807126c(), FUN_080712e0(), FUN_080713c0(), FUN_08071424(), FUN_08071438(), FUN_08071460()

### Community 106 - "Kociol uzytkownika: realne nastawy vs domyslne vs preset 180"
Cohesion: 0.33
Nodes (5): Kociol uzytkownika: realne nastawy vs domyslne vs preset 180, Niepodane przez panel (206), Rozklad (flags, writable): podane vs niepodane, Rozne od domyslnej, preset nie nadpisuje (159), Rozne od presetu 180 (25)

### Community 107 - "FUN_0807f6b4"
Cohesion: 0.22
Nodes (9): FUN_0807f654(), FUN_0807f6b4(), FUN_0807f6e0(), FUN_08097658(), FUN_08097680(), FUN_0809769c(), FUN_080976c4(), FUN_080976ec() (+1 more)

### Community 109 - "Drzewo menu (szkielet, PASS 65)"
Cohesion: 0.29
Nodes (6): Drzewo menu (szkielet, PASS 65), HOME, Krawedzie zmierzone (poziom 0), Listy NASTAWY: liczba pozycji wg poziomu 0/1/2/3, MENU (21 wierszy), OPEN

### Community 110 - "LogEntry"
Cohesion: 0.29
Nodes (7): logCopy(), LogEntry, d, dlc, id, ms, tx

### Community 112 - "static_access.py"
Cohesion: 0.10
Nodes (17): add(), mid(), S(), sub(), analyse(), taken_state(), cond_branch(), imm() (+9 more)

### Community 113 - "`./`"
Cohesion: 0.11
Nodes (10): A. Sprzeczności rozstrzygnięte i poprawione w SPEC/PSEUDO, Audyt spójności dokumentacji (runda 89, 2026-12-16), B. Tezy obalone w LOGIKA (dziennik), nie korzystać, C. Otwarte kwestie z pierwszego audytu – domknięte kodem (runda 89b), D. Sprawdzone, bez sprzeczności, Mapa pól obiektów: palnik (BO) i kocioł → parametry (PID), Obiekt kotła (baza 0x20020ED4), Obiekt palnika BO (baza 0x20020C4C) (+2 more)

### Community 114 - "FUN_08010e34"
Cohesion: 0.26
Nodes (13): FUN_08010e34(), FUN_08010e38(), FUN_08011ae4(), FUN_0801f1dc(), FUN_0802066c(), FUN_08020690(), FUN_080208e8(), FUN_08020974() (+5 more)

### Community 116 - "Dane z prawdziwego kotła: zrzut z HA i projekt TeklaPelletCANv2"
Cohesion: 0.33
Nodes (5): 1. Źródła, 2. Ustalenia [W = pomiar na prawdziwym kotle], 3. CAN IO BIG (węzeł 86 = 0x56): konfiguracja PDO z prawdziwego modułu [W], 4. Rozbieżność do wyjaśnienia na magistrali [N], Dane z prawdziwego kotła: zrzut z HA i projekt TeklaPelletCANv2

### Community 117 - "FUN_0803ea1e"
Cohesion: 0.40
Nodes (5): FUN_0803e9ea(), FUN_0803ea1e(), FUN_0803ec32(), FUN_080448f8(), FUN_080513e8()

### Community 118 - "FUN_08046dae"
Cohesion: 0.29
Nodes (8): FUN_0801f958(), FUN_0801f9b2(), FUN_08046d84(), FUN_08046dae(), FUN_08046fdc(), FUN_08049238(), FUN_0805173c(), FUN_0805b746()

### Community 119 - "Macierz pokrycia RE (runda 89; liczona: `python3 tools/coverage_matrix.py`)"
Cohesion: 0.25
Nodes (7): 1. Funkcje logiki aplikacji vs dokumentacja, 2. Handlery palnika: parametry czytane vs opis w SPEC §3 / PSEUDOKOD §3, 3. Parametry (655), 3a. Czytane przez logikę, nieopisane kanonicznie – lista luk, 4. Alarmy (tabela zbiorcza `ALARMY.md`), 5. Co zostaje (stan na koniec rundy 89), Macierz pokrycia RE (runda 89; liczona: `python3 tools/coverage_matrix.py`)

### Community 120 - "FUN_0804dda2"
Cohesion: 0.40
Nodes (5): FUN_0804dda2(), FUN_080a03b0(), FUN_080a03c8(), FUN_080a03e0(), FUN_080a03f8()

### Community 121 - "FUN_08072b22"
Cohesion: 0.29
Nodes (7): FUN_08021a20(), FUN_08024700(), FUN_08024708(), FUN_08024710(), FUN_08024718(), FUN_08024720(), FUN_08072b22()

### Community 122 - "FUN_08021748"
Cohesion: 0.40
Nodes (5): FUN_08021748(), FUN_080217b4(), FUN_080243de(), FUN_08024416(), FUN_0802446c()

### Community 123 - "FUN_0805c392"
Cohesion: 0.40
Nodes (5): FUN_0805c2c8(), FUN_0805c392(), FUN_080843ac(), FUN_080843f2(), FUN_08084438()

### Community 124 - "FUN_08067a74"
Cohesion: 0.40
Nodes (5): FUN_08066acc(), FUN_08067a5e(), FUN_08067a74(), FUN_08068118(), FUN_080681b4()

### Community 125 - "Typ kotła i presety modeli (23 zestawy) – dane od użytkownika (źródło: jego analiza tabeli 23)"
Cohesion: 0.33
Nodes (5): Modele (numer zestawu; nazwa; moc nominalna kW), Presety – pełna tabela, Typ kotła, Typ kotła i presety modeli (23 zestawy) – dane od użytkownika (źródło: jego analiza tabeli 23), Wnioski dla RE i zamiennika [Ś]

### Community 126 - "Aktualizacja: naprawa limitu emulatora + zapisy do `obj+0x1C4` (runda 4, cel: logika zastępująca sterownik)"
Cohesion: 0.29
Nodes (6): Aktualizacja: naprawa limitu emulatora + zapisy do `obj+0x1C4` (runda 4, cel: logika zastępująca sterownik), DOMKNIĘCIE: pełny cykl 0→1→2→5 potwierdzony, sterowany WYŁĄCZNIE zewnętrznym żądaniem [W], Korekta ważna: `0x40024154`/`0x40024174` to tylko LUSTRO (persystencja), nie źródło [W], POTWIERDZENIE EKSPERYMENTALNE [W] – `sm.sdo_write(10655, 1)` RZECZYWIŚCIE ustawia `BO+0x1C4`, Powtórzenie `tools/ignite_run.py` z naprawionym `maxins` (60000 ticków zamiast ucinanych na 22500) [W], SUKCES: naturalny start palnika z symulacją modułu CAN (`tools/burner_natural_start.py`) [W]

### Community 127 - "FUN_0804885c"
Cohesion: 0.67
Nodes (3): FUN_080439c8(), FUN_0804885c(), FUN_08048cf4()

### Community 128 - "FUN_0803fe78"
Cohesion: 0.67
Nodes (3): FUN_0803fd2e(), FUN_0803fd62(), FUN_0803fe78()

### Community 129 - "FUN_08020530"
Cohesion: 0.50
Nodes (4): FUN_080204a4(), FUN_08020530(), FUN_08020604(), FUN_08026836()

### Community 131 - "FUN_08024e6c"
Cohesion: 0.50
Nodes (4): FUN_08024e6c(), FUN_08024f98(), FUN_08024fbe(), FUN_0802503c()

### Community 132 - "FUN_08065ddc"
Cohesion: 0.50
Nodes (4): FUN_0804699c(), FUN_080469d6(), FUN_080624e8(), FUN_08065ddc()

### Community 133 - "Parametry czytane / nieczytane przez logikę (hook odczytu RAM)"
Cohesion: 0.29
Nodes (6): Bez odczytu (dynamicznie i statycznie), Czytane przez logikę, Czytane statycznie (funkcja @ instrukcja), Parametry czytane / nieczytane przez logikę (hook odczytu RAM), Runda 88 – klasyfikacja listy „zapisywalne nieczytane” po analizie statycznej v2 (`tools/static_access.py` CFG, `tools/static_this.py`), Zapisywalne, nieczytane w testowanych scenariuszach

### Community 134 - "FUN_0801f868"
Cohesion: 0.67
Nodes (3): FUN_0801f868(), FUN_0801f8ca(), FUN_0801f91a()

### Community 135 - "FUN_080209be"
Cohesion: 0.67
Nodes (3): FUN_080209be(), FUN_08020a48(), FUN_08020a9a()

### Community 136 - "FUN_08020b9c"
Cohesion: 0.67
Nodes (3): FUN_08020b9c(), FUN_08020bfc(), FUN_08027db8()

### Community 137 - "FUN_0803d2f4"
Cohesion: 0.67
Nodes (3): FUN_0803d2f4(), FUN_08042bba(), FUN_08042bca()

### Community 139 - "FUN_080667c6"
Cohesion: 0.67
Nodes (3): FUN_080667c6(), FUN_08066c2a(), FUN_080a1dd8()

### Community 140 - "FUN_0807572c"
Cohesion: 0.67
Nodes (3): FUN_08075630(), FUN_080756d4(), FUN_0807572c()

### Community 141 - "FUN_080798c4"
Cohesion: 0.67
Nodes (3): FUN_080615c6(), FUN_080798c4(), FUN_0807995c()

### Community 143 - "FUN_08020fc2"
Cohesion: 0.47
Nodes (6): FUN_0801ff70(), FUN_080200d0(), FUN_08020fc2(), FUN_0802167a(), FUN_080216e6(), sdo_server_handler()

### Community 144 - "FUN_08070fd4"
Cohesion: 0.40
Nodes (5): FUN_08070fd4(), FUN_08071874(), FUN_080718a0(), FUN_08071930(), FUN_08071942()

### Community 145 - "FUN_08063d44"
Cohesion: 0.50
Nodes (4): FUN_08020648(), FUN_08063d0e(), FUN_08063d44(), FUN_08063dd8()

### Community 149 - "FUN_080731aa"
Cohesion: 0.67
Nodes (4): FUN_08025018(), FUN_080250c8(), FUN_080472b0(), FUN_080731aa()

### Community 164 - "FUN_0801f288"
Cohesion: 0.27
Nodes (10): FUN_0801f288(), FUN_0801fd78(), FUN_0801fd98(), FUN_0801fdc8(), FUN_0801fde8(), FUN_0802578a(), FUN_080257a0(), FUN_080257b8() (+2 more)

### Community 165 - "FUN_08048e94"
Cohesion: 0.67
Nodes (3): FUN_08043946(), FUN_08048b54(), FUN_08048e94()

## Knowledge Gaps
- **29 isolated node(s):** `d`, `dlc`, `id`, `ms`, `tx` (+24 more)
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 1338 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **28 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `boiler_main_tick()` connect `boiler_main_tick` to `FW2213TK_ghidra.c`, `ch_circuit_control`, `Runda 52–53 – ruch rusztu w modulacji (Grate move in modulation) [W kod + emulacja]`, `Regulatory (PID) i charakterystyki wentylatora – wykaz parametrów`, `ulonglong`, `Pseudokod całego sterownika (FW2213TK) – opis spójny (runda 84, audyt runda 89: `AUDYT_SPOJNOSCI.md`)`, `Logika palnika / kotła – ustalenia z emulacji (stan: w toku)`, `alarm_test`, `alarm_clear`, `burner_state_action`, `Aktualizacja: naprawa limitu emulatora + zapisy do `obj+0x1C4` (runda 4, cel: logika zastępująca sterownik)`?**
  _High betweenness centrality (0.232) - this node is a cross-community bridge._
- **What connects `d`, `dlc`, `id` to the rest of the system?**
  _29 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `FW2213TK_ghidra.c` be split into smaller, more focused modules?**
  _Cohesion score 0.004651162790697674 - nodes in this community are weakly interconnected._
- **Why does `Sim` connect `struct` to `run`, `burner_full_cycle.py`, `collections`, `bisect`, `csv`, `sched`, `os`, `Gui`, `fwlib.py`, `alarm_test`, `Emu`, `pokrycie.py`, `Aktualizacja: naprawa limitu emulatora + zapisy do `obj+0x1C4` (runda 4, cel: logika zastępująca sterownik)`?**
  _High betweenness centrality (0.169) - this node is a cross-community bridge._
- **Should `FUN_08041134` be split into smaller, more focused modules?**
  _Cohesion score 0.04981684981684982 - nodes in this community are weakly interconnected._
- **Why does `SUKCES: naturalny start palnika z symulacją modułu CAN (`tools/burner_natural_start.py`) [W]` connect `Aktualizacja: naprawa limitu emulatora + zapisy do `obj+0x1C4` (runda 4, cel: logika zastępująca sterownik)` to `boiler_main_tick`, `struct`?**
  _High betweenness centrality (0.167) - this node is a cross-community bridge._
- **Should `undefined4` be split into smaller, more focused modules?**
  _Cohesion score 0.013541822534789765 - nodes in this community are weakly interconnected._