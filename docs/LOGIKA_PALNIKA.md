# Logika palnika / kotła – ustalenia z emulacji (stan: w toku)
Wszystko z analizy statycznej + emulacji Unicorn (bez sprzętu). Pewność: Ś = średnia, N = niska.

## Obiekty i adresy [W = zweryfikowane w emulatorze]
- **Obiekt kotła** (klasa z `0x08068A68`, ~1 s tick: licznik `[obj+0x210+0x1c]` modulo 10): duży obiekt, wskaźnik palnika w `[obj+0x8c]`; stan palnika kopiowany do `obj+0xc` = parametr 0x2007 (RAM 0x20020F6C) [W].
- **Obiekt palnika** @ `0x20020C4C` [W]: bajt stanu `+0x11C` (RAM 0x20020D68), tryb pracy `+0xF2`, bajt „żądanie pracy” `+0x1C4` (RAM 0x20020E10), flaga „aktywny” `+0x1C5`, licznik ticków `+0x234`. Funkcja głównego tyknięcia: **0x08062B0C**; maszyna stanów (tbb, stany 0..10): **0x08062F20**; ścieżka stanu „bezczynny/wyłączony”: 0x08063240; reset: 0x08063690.
- Tick palnika wywoływany z planisty zadań `0x080247C8` (lista obiektów z licznikami) z EstymaTask [W].
- **Stan trwały w BKPSRAM (0x40024154)**: przy starcie (0x08063FC2) stan = `[node]`, flaga = `[node+0x20]`; gdy flaga = 0 → stan 6 [W]. Zapis zwrotny przy każdym ticku (0x08062BC4/BC8). Wniosek: stan palnika przeżywa reset zasilania [Ś].
- Stan 6 po zimnym starcie (pusty BKPSRAM) = „zatrzymany/gotowy po resecie”; wyjście z 6 wymaga ustawienia stanu 0 i żądania pracy (`+0x1C4` = 1/2) [W: wymuszenie zapisu stanu 0 → palnik przechodzi do 0, dmuchawa 100→0, podajnik 1→0].
- Wyjścia palnika (parametry): 0x2251 podajnik zasobnika, 0x2252 podajnik palnika, 0x2253 zapalarka, 0x2254 dmuchawa [%] (zapis dmuchawy: funkcja 0x080258D8, rampa ze skokiem do 100 %, potem wartość docelowa; w stanie 6 po inicjalizacji 100→50).

## Wnioski z przebiegów (`tools/burn_run.py`, `burn_trace.py`, `burn_force.py`; surowe `docs/burn_*_raw.json`)
1. Temperatury z TPDO (kocioł/podajnik/CWU/zewn.) przy braku żądania pracy **nie uruchamiają** palnika – stan pozostaje 6 niezależnie od 150..850 dC kotła i programu 0x2002 = 1/2/3 [W].
2. Samo wymuszenie `+0x1C4` nie wystarcza (stan 6 blokuje, bo flaga `+0x1C5` nigdy się nie ustawia); po ręcznym wyzerowaniu stanu palnik wchodzi w stan 0 i wyłącza wyjścia [W].
3. Brakuje jeszcze: źródła „żądania pracy” (zapisy do `obj+0x1C4` nie pojawiły się w 12 000 ticków – ustawiane prawdopodobnie przez logikę zapotrzebowania kotła w 0x08068A68 po spełnieniu warunków: harmonogram czasu RTC, `0x2208` histereza, `0x2003` temperatura zadana) – **kolejny krok**.
## Skalowanie NTC (`tools/ntc_cal.py`, `docs/ntc_cal.json`)
Surowe u16 w TPDO2 w0 CAN IO BIG → 0x2001 [dC]: raw<768 → 0 (zwarcie/brak), 768→1013, 1536→665, 2048→514, 3008→282, 3968→17, ≥4032 → przekroczenie (~65500 = ujemne). Zależność odwrotna, nieliniowa [W]. Wartości po filtrze mogą różnić się o kilkanaście % od odczytu chwilowego.

## Otwarte (kolejne przebiegi)
- Źródło „żądania pracy” `obj+0x1C4`: nie znaleziono zapisów (tylko odczyty w 0x8062E36/0x8062E76 i ustawianie przez wskaźnik r5 w 0x08062B0C). Hipoteza: ustawiane pośrednio przez metodę wirtualną obiektu z `[obj+0x180]` (wynik 0/1/2 + odczyt temperatury `obj+0x112`, progi 0x2BC=70,0 °C i 0x2A8=68,0 °C przesuwane o 10·`obj+0x284`).
- Osiem wariantów klas palnika (`mov r0,#0x1C6` w 0x0805FF64…0x080612E0) – inne typy paliw/palników; aktywny wariant zależy od parametrów (0x370A „Boiler image selector” = 3, tryb `obj+0xF2`).
- Plan: wstrzyknąć stan obiektu (flaga 0x1C5=1, stan 0) oraz sprawdzić zapisy do RPDO podczas pracy; potem zmapować bity wyjść na zapalarkę/dmuchawę/podajniki.

## Maszyna stanów palnika – wyniki eksperymentów z wymuszaniem flag (`tools/flag_sweep.py`, `flag_sweep2.py`, `state_graph.py`; surowe: `flag_sweep*_raw.json`, `state_graph_raw.json`) [W: zachowanie w emulatorze; Ś: nazwy]
Obiekt palnika `BO=0x20020C4C`. Blok flag zdarzeń (bajty) od `BO+0x1C6`; wymuszenie flagi = 1 przy zimnym kotle (150 dC), tryb `BO+0xF2`=3, żądanie `BO+0x1C4`=1, `BO+0x1C5`=1:
| Flaga | Efekt [W] | Interpretacja [Ś] |
|---|---|---|
| `+0x1CB` (domyślnie 1 po starcie) | =0 → stan 0 (wyłączony), dmuchawa 0 | „blokada/zezwolenie” – 1 wpuszcza w tryb oczekiwania (6→1) |
| `+0x1C7` | w stanie 1 dmuchawa 20 → 1 % | tryb minimalnej dmuchawy / pauza |
| **`+0x1DA`** | **stan 1 → stan 2**, dmuchawa 100→30 %, później „Burner power” 0x4005 → 30 % | warunek startu/pracy (np. rozpalenie zakończone); w stanie 2 działa funkcja `0x08063C04` (cykl podajnika wg `obj+0xFA`, moc dmuchawy z `obj+0x179`) |
| **`+0x1EE`** | stan 2 → **stan 5**, dmuchawa 70 % (= „Modulation blower power on wood” 0x3000) | warunek zakończenia/wypalania [N] |
| `+0x1C8` | w stanie 2 dmuchawa 30 → 1 % | |
Sekwencja startowa (zimny kocioł): stan 0 → 6 (po inicjalizacji z BKPSRAM: flaga zapisu = 0) → 1 (dmuchawa 100 % kopniak, potem **20 %** = „Fireup blower power on wood” 0x3005) → [flaga 0x1DA] → 2 (dmuchawa **30 %** = „Blower power during fire up” 0x2289 / „Incandescing blower power on wood” 0x3006) → [flaga 0x1EE] → 5 (dmuchawa **70 %** = „Modulation blower power on wood” 0x3000).
Nie znaleziono dotąd funkcji ustawiających flagi `+0x1DA`/`+0x1EE` (nie wykonują się w scenariuszach z modułami CAN IO bez żywych czujników spalin/jasności) – to kolejny cel (**źródło flag = logika wykrywania rozpalenia: temperatura spalin 0x2xxx, jasność płomienia 0x2250, czas minimalny rozpalania 0x370C=1 min, preheat zapalarki 0x370D=30 s**).
Wymuszenie samego stanu `BO+0x11C` jest nadpisywane w pierwszym ticku (poke stanu nie ma efektu) – graf przejść z dowolnego stanu wymaga poke'owania flag zamiast stanu.
Mapowanie parametrów dmuchawy na wartości zaobserwowane: 0x3005=20, 0x2289=30, 0x3006=30, 0x3000=70, 0x300C=50 (burning off), 0x3007/0x3705/0x3717=20 (pauza/hold).

## Detektor płomienia i rozpalanie [W = emulacja/kod; Ś = interpretacja]
- **Jasność płomienia** `Burner brightness` (0x2250) pochodzi z **CAN IO BIG (węzeł 0x56) TPDO4 (COB 0x4D6), słowo w3** [W: skan `tools/bright_sweep.py`, `docs/bright_sweep_raw.json`]. Charakterystyka (emulacja): `jasność ≈ clamp((4420 − raw)/10, 0, 100)`; raw ≤ ~3400 → 100 %, raw ≥ ~4420 → 0 %; raw = 0 → 0 (brak czujnika). Wartość jest filtrowana (narasta ~12→100 w ~8000 ticków). Pomiar: fototranzystor, im jaśniej tym niższe napięcie ADC [Ś].
- **Detektor płomienia** – funkcja `0x08020924` (obiekt wskazywany przez `BO+0x1AC`, vtable 0x080A1C3C, slot 1 = `0x08020967` zwraca flagę `+0x18`): jasność > `Brightness threshold` (0x226A, domyślnie 20) przez **51 kolejnych próbek** → płomień = 1; ≤ progu przez 51 próbek → 0 [W – z kodu]. Odczyt jasności przez wirtualne `obj+0x10` (kopiuje `[mod+6]` gdy moduł aktywny `[mod+8]≠0`, `0x0801EDD0`).
- **Procedura rozpalania** `0x080634FE` (ustawia stan 1; licznik wywołań `BO+0x1D8..`=`[r5+0x2C]`, licznik prób `BO+0x268`): kroki w czasie: t=0 nastaw dozowania podajnika (czas z `BO+0xF4`, prób 1/2/3 → 100 % / 50 % / 33 %), t=5 wywołanie `0x08020640`, t=0x14 impuls dmuchawy, po `BO+0x10F`·600 (`Min fire up time` 0x370C minut) odpytuje detektor płomienia (`slot1`); wynik 1 → ustawia flagę `BO+0x1DA`=1 (sukces) i planuje czas; po 0x1771 wywołań bez płomienia ustawia `BO+0x1DB`=1 (timeout). Próba nr ≥ 3 + `1DB` → alarm 0x8B (nieudane rozpalanie) [Ś].
- W emulacji przy symulowanym płomieniu (`tools/ignite_run.py`, `ignite_run_raw.json`) palnik pozostaje w stanie 1, a `Burner power` rośnie do 30 po ~18000 ticków niezależnie od jasności – **do dokończenia**: temperatura kotła z TPDO była ujemna (−1 °C → możliwa blokada czujnika/alarm), nie zweryfikowano alarmów (`Number of alarms`, `Alarm register`).
- Zapalarka (`Burner igniter` 0x2253 = `BO+0x118`) jest zerowana w `0x08063CCA`; **kod ustawiający** pole jest w funkcji kotła `0x08068A68` (adres `mov.w r0,#0x118` @0x8068C76 → `0x08069264/0x08069258` – wywołania zapisu/zerowania zapalarki w zależności od stanu==5) – do rozpracowania.

## Pass Ghidra #1 – flagi i rozpalanie (źródło: docs/dekompilacja/FW2213TK_ghidra.c; pewność: S – z dekompilatora, nieweryfikowane na sprzęcie)
Czasy w tickach 100 ms (BO tick ≈ 10 Hz; 6000 ticków = 10 min).
- `0x080631c6` (stan 1, tryb paliwa `BO+0xF2`<2 = drewno/…): wejście → stan 1, `burner_outputs_reset`, `BO+0x1DA=0`, `[obj BO+0x1B0 vtbl+8]()` (reset), licznik `BO+0x1D8=0`. Co tick `BO+0x1D8++`; po >6000 ticków (10 min) **timeout: `BO+0x1DA=1`** → przejście 1→2 (`0x08063026`). Dmuchawa = `BO+0x1C7` (clamp 100) do `BO+0x4E` (lub `*(BO+0x1C0)+6` gdy `BO+0x17C==1`).
- `burner_fireup 0x080634FE` (rozpalanie z detekcją): licznik prób `BO+0x268++` przy wejściu; przy `BO+0x1D8==0` ustawia 3 regulatory (czasów) zależnie od próby (×10, /2, ×DAT); przy `BO+0x1D8==5` **zapłon: `BO+0x118=1` + `FUN_08020640(obj BO+0x198)`** (obiekt zapłonnika – kandydat na zapis RPDO); `BO+0x1D8>=BO+0x11A*10` (próba 1) / >9 (kolejne) → dmuchawa `BO+0x10A`; przy `==0x14` drugi regulator; gdy `BO+0x1D8 > BO+0x10F*600` (minuty→ticki) i **detektor płomienia (`BO+0x1AC` vtbl+4) zwraca 1 → `BO+0x1DA=1`**, zapis do loga (`0x0802070A`), `BO+0x268=0`; po 6000 ticków `BO+0x1DB=1` (nieudane rozpalanie).
- `0x08063026` (stan 2, stabilizacja płomienia): `BO+0x1EC` licznik; dmuchawa `BO+0x1C8`; po >0x708 (1800 ticków=3 min) i detektorze `==1` → **`BO+0x1EE=1`** (→ stan 5 wygaszanie `0x080630D4`); po 18000 ticków: detektor 0 → `BO+0x15A=1`, `alarm_clear(0x8C)`; inaczej `BO+0x1EE=1`.
- Stan 5 (`0x080630D4`) → wygaszanie: dmuchawa `BO+0x1C9`, po 0x1C20 (7200) ticków i detektorze 0 → `BO+0x15A=1`. Stan 8 (`0x08063174`): dmuchawa `BO+0x1CA`.
- Wniosek: w stanie 1 brak przejścia w emulacji = detektor płomienia (`0x08020924`, wymaga 51 próbek jasności>progu) nie zwraca 1 przez >`BO+0x10F` min, albo trwa do 10 min timeoutu. Do sprawdzenia: wymusić 6001 ticków (tryb szybki) i symulowaną jasność ≥ próg.

## Potwierdzenie polami parametrów (pewność: W – dopasowanie adresu RAM 1:1)
Zestawienie adresów RAM BO (offsety) z rejestrem parametrów potwierdza wcześniejsze ustalenia:
- `BO+0xFA` = param **"Feeding max [s]"** (8791) – próg w `burner_state_action`/ringbuforze wydajności.
- `BO+0x10F` = param **"Min fire up time [min]"** (14092) – dokładnie próg użyty w `burner_fireup` (`BO+0x1D8 > BO+0x10F*600`) do uznania rozpalania za zakończone przy wykryciu płomienia.
- `BO+0x11A` = param **"Igniter preheat time [s]"** (14093) – próg porównywany z `BO+0x1D8/10` w `burner_fireup` (czas podgrzewu zapłonnika przed uruchomieniem dmuchawy na pełną moc).
