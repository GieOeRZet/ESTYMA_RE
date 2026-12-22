# Graf funkcjonalny FW2213TK (CAN RX → logika → TX)

Generowany: `python3 tools/flow_graph.py` (dane: deasemblacja, `static_access`, PROTOKOL_CAN §3, `tx_callers.json`). Krawedz „RAM” = podsystem A **zapisuje**, B **czyta** ten sam adres RAM (statyka, adresy bezwzgledne z puli literalow) [Ś]; „call” = bezposrednie `bl`; RX/TX = [W] (tabela §3 / hook CanSend). **Nie obejmuje** wywolan wirtualnych/przez wskazniki i dostepow przez wskaznik w obiekcie (zob. §3 „Ograniczenia”). Infrastruktura rejestru parametrow pominieta, zeby nie zaslaniala sterowania.

## 1. Podsystemy: przepływ danych (RAM) i wywołań

```mermaid
flowchart LR
  nDmuchawa_PID["Dmuchawa/PID"]
  nPalnik["Palnik"]
  nDmuchawa_PID -->|10| nPalnik
  nHAL_RTC["HAL/RTC"]
  nPrzed_palnikiem["Przed palnikiem"]
  nHAL_RTC -->|6| nPrzed_palnikiem
  nKanały_CAN_IO["Kanały CAN IO"]
  nKocioł["Kocioł"]
  nKanały_CAN_IO -->|5| nKocioł
  nReszta_0x0807x["Reszta 0x0807x"]
  nReszta_0x0807x -->|5| nPrzed_palnikiem
  nAutokonfig_wyj_wykonawcze["Autokonfig/wyj.wykonawcze"]
  nKanały_CAN_IO -->|4| nAutokonfig_wyj_wykonawcze
  nAutokonfig_wyj_wykonawcze -->|4| nHAL_RTC
  nCAN_RX_dekodery["CAN RX dekodery"]
  nKanały_CAN_IO -->|4| nCAN_RX_dekodery
  nPodajniki_paliwo["Podajniki/paliwo"]
  nPalnik -->|4| nPodajniki_paliwo
  nHAL_RTC -->|4| nCAN_RX_dekodery
  nHAL_RTC -->|4| nReszta_0x0807x
  nKanały_CAN_IO -->|3| nPalnik
  nCWU["CWU"]
  nAutokonfig_wyj_wykonawcze -->|3| nCWU
  nCAN_RX_dekodery -->|3| nAutokonfig_wyj_wykonawcze
  nRTC___czas___pomocnicze["RTC / czas / pomocnicze"]
  nAutokonfig_wyj_wykonawcze -->|3| nRTC___czas___pomocnicze
  nHAL_RTC -->|3| nAutokonfig_wyj_wykonawcze
  nHAL_RTC -->|3| nPodajniki_paliwo
  nReszta_0x0807x -->|3| nPodajniki_paliwo
  nAutokonfig_wyj_wykonawcze -->|2| nKanały_CAN_IO
  nAlarmy["Alarmy"]
  nAgregator_ciepła["Agregator ciepła"]
  nAlarmy -->|2| nAgregator_ciepła
  nWyjścia_dwustanowe["Wyjścia dwustanowe"]
  nWyjścia_dwustanowe -->|2| nPalnik
  nKocioł -->|2| nCWU
  nAutokonfig_wyj_wykonawcze -->|2| nPrzed_palnikiem
  nAutokonfig_wyj_wykonawcze -->|2| nReszta_0x0807x
  nPalnik -->|2| nWyjścia_dwustanowe
  nCWU -->|2| nReszta_0x0807x
  nCWU -->|2| nHAL_RTC
  nCWU -->|2| nPrzed_palnikiem
  nKanały_CAN_IO -->|1| nHAL_RTC
  nAlarmy -->|1| nKocioł
  nDmuchawa_PID -->|1| nKanały_CAN_IO
  nBufor["Bufor"]
  nWyjścia_dwustanowe -->|1| nBufor
  nWyjścia_dwustanowe -->|1| nCWU
  nBufor -->|1| nPodajniki_paliwo
  nPodajniki_paliwo -->|1| nPalnik
  nBufor -->|1| nPalnik
  nCWU -->|1| nKocioł
  nAutokonfig_wyj_wykonawcze -->|1| nKocioł
  nRTC___czas___pomocnicze -->|1| nAutokonfig_wyj_wykonawcze
  nCAN_RX_dekodery -->|1| nHAL_RTC
  nHAL_RTC -->|1| nCWU
  nReszta_0x0807x -->|1| nHAL_RTC
  nMagazyn_zewn__wymiennik["Magazyn zewn./wymiennik"]
  nCWU -->|1| nMagazyn_zewn__wymiennik
  nMagazyn_zewn__wymiennik -->|1| nCWU
  nCWU -->|1| nAutokonfig_wyj_wykonawcze
  nCAN_RX_dekodery -->|1| nReszta_0x0807x
  nReszta_0x0807x -->|1| nMagazyn_zewn__wymiennik
  nKocioł -->|1| nDmuchawa_PID
  nPalnik -->|1| nDmuchawa_PID
```

Pokazano 48 z 48 par (liczba = adresów RAM wspólnych: zapis→odczyt). Pełne dane: `docs/flow/flow_graph.json`.

## 2. Wejścia CAN → handler → zasięg

| klasa RX | handler | COB-ID | podsystemy osiągalne z handlera (≤3 wywołania) | PID zapisane (bezpośr. adres RAM) |
|---|---|---|---|---|
| CAN IO 0–7 | `0x0801e2d2` | 0x1C0..0x1C7 (TPDO1), 0x2C0.., 0x3C0.., 0x4C0.. | Alarmy (3), Kanały CAN IO (1) |  |
| Czujniki radiowe temp. | `0x0801f0d0` | 0x1C8..0x1CC | Kanały CAN IO (1) |  |
| Moduł lambda | `0x08073e10` | 0x1D0, 0x2D0 | CAN RX dekodery (1) |  |
| Airflowmeter 1/2 | `0x08073f30` | 0x1D4/0x2D4, 0x1D5/0x2D5 | CAN RX dekodery (1) |  |
| CAN IO BIG | `0x0801e2d2` | 0x1D6/0x2D6/0x3D6/0x4D6, 0x1D7/0x2D7 | Alarmy (3), Kanały CAN IO (1) |  |
| **Moduł Wi-Fi VIDE NET WIFI** | `0x08074008` | 0x1DB, 0x2DB | CAN RX dekodery (1) |  |
| Radio gateway (, | `0x08073fba` | 0x188, 0x288 | CAN RX dekodery (1) |  |
| VIDE ROOM 1–4 | `0x0801feb4` | 0x1E4..0x1E7 | Kanały CAN IO (1) |  |
| SLAVE 1–3 | `0x0807369e` | 0x1EF, 0x1F0, 0x1F1 | Alarmy (2), CWU (1) |  |
| Handler  (dawniej „CAN GATEWAY” | `0x0801dfc6` | 0x1F8, 0x1FA–0x1FF, 0x2F8, 0x2FA–0x2FF | Kanały CAN IO (1) |  |

## 3. Wyjścia TX → nadawca → podsystemy powyżej (≤4 poziomy wywołań wstecz)

| grupa TX | COB-ID | nadawcy (LR) | podsystemy „powyżej” |
|---|---|---|---|
| RPDO CAN IO 0x40-47 | 0x240..0x547 (32) | `0x0801e85a`, `0x0801e878` | Kanały CAN IO (3) |
| RPDO IO BIG 0x256 | 0x256 | `0x0801e85a` | Kanały CAN IO (3) |
| RPDO IO BIG 0x356 | 0x356 | `0x0801e85a`, `0x0801e878` | Kanały CAN IO (3) |
| RPDO IO BIG 0x456 | 0x456 | `0x0801e85a`, `0x0801e878` | Kanały CAN IO (3) |
| RPDO IO BIG 0x556 | 0x556 | `0x0801e85a`, `0x0801e878` | Kanały CAN IO (3) |
| RPDO Mini 0x78,7A-7F | 0x278..0x37f (14) | `0x0801df64` | Kanały CAN IO (2) |
| RPDO SLAVE 0x26F-271 | 0x26f..0x271 (3) | `0x080247c8` | CWU (1), Kanały CAN IO (1) |
| RPDO lambda/przepł. 0x250/254/255 | 0x250..0x255 (3) | `0x08073d38`, `0x08073ecc` | CAN RX dekodery (2) |
| SDO push 0x584 | 0x584 | `0x0802117c`, `0x080212a6` |  |
| dmuchawa węzeł1 0x201 | 0x201 | `0x0801f246`, `0x0801f224` | Kanały CAN IO (2) |
| heartbeat 0x704 | 0x704 | `0x080247c8` | CWU (1), Kanały CAN IO (1) |
| inne 0x6xx | 0x601..0x642 (66) | `0x0801f8ca`, `0x08073592` | Kanały CAN IO (2), CWU (1) |

## 4. Wyjścia fizyczne: parametr testowy → ramka TX → nadawca [W, emulacja]

Wymuszenie „… test” = 2 (ON) w emulatorze; kolumna „zmieniona ramka” to COB-ID, którego zawartość się zmieniła względem bazy (`tools/tx_chains_tests.py`). Zgodne z PSEUDOKOD §15. Brak zmian = wyjście nie reaguje w spoczynku/bez wymaganej konfiguracji.

| test (PID) | zmieniona ramka | nadawca |
|---|---|---|
| CH mixer test (0x214a) | 0x256 | 0x0801e85a |
| CH mixer test (0x214b) | 0x256 | 0x0801e85a |
| CH mixer test (0x214c) | 0x240 | 0x0801e85a |
| CH mixer test (0x214d) | 0x240 | 0x0801e85a |
| Boiler return mixer test (0x216d) | 0x27d, 0x245 | 0x0801df64, 0x0801e85a |
| Burner storage feeder test (0x2259) | — brak zmian |  |
| Burner grate test (0x2279) | 0x256 | 0x0801e85a |
| Blower test (0x2283) | 0x201, 0x356 | 0x0801e878, 0x0801f224 |
| Igniter test (0x2284) | 0x256 | 0x0801e85a |
| Exchanger cleaner test (0x2285) | 0x27e | 0x0801df64 |
| Boiler pump test (0x2286) | — brak zmian |  |
| Exhaust fan test (0x2293) | 0x456 | 0x0801e878 |
| Burner feeder test (0x2295) | — brak zmian |  |
| HW1 pump test (0x2296) | 0x256 | 0x0801e85a |
| CH pump test (0x229d) | — brak zmian |  |
| CH pump test (0x229e) | 0x256 | 0x0801e85a |
| CH pump test (0x229f) | 0x340 | 0x0801e878 |
| CH pump test (0x22a0) | 0x440 | 0x0801e878 |
| Solar pump test (0x311f) | 0x445 | 0x0801e878 |
| External fuel storage motor 1 test (0x351e) | 0x27f | 0x0801df64 |
| External fuel storage motor 2 test (0x351f) | 0x27f | 0x0801df64 |
| HW1 circular pump test (0x374a) | 0x27e | 0x0801df64 |

## 5. Podsystemy logiki → grupy TX (stos wywołań w CanSend, stan jałowy) [W]

```mermaid
flowchart LR
  nBufor["Bufor"] --> nRPDO_IO_BIG_0x256["RPDO IO BIG 0x256"]
  nAutokonfig_wyj_wykonawcze["Autokonfig/wyj.wykonawcze"] --> nRPDO_IO_BIG_0x256["RPDO IO BIG 0x256"]
  nKocioł["Kocioł"] --> nRPDO_IO_BIG_0x256["RPDO IO BIG 0x256"]
  nBufor["Bufor"] --> nRPDO_IO_BIG_0x356["RPDO IO BIG 0x356"]
  nDmuchawa_PID["Dmuchawa/PID"] --> nRPDO_IO_BIG_0x356["RPDO IO BIG 0x356"]
  nBufor["Bufor"] --> nRPDO_IO_BIG_0x456["RPDO IO BIG 0x456"]
  nDmuchawa_PID["Dmuchawa/PID"] --> nRPDO_IO_BIG_0x456["RPDO IO BIG 0x456"]
  nBufor["Bufor"] --> nRPDO_IO_BIG_0x556["RPDO IO BIG 0x556"]
  nDmuchawa_PID["Dmuchawa/PID"] --> nRPDO_IO_BIG_0x556["RPDO IO BIG 0x556"]
  nBufor["Bufor"] --> ndmuchawa_węzeł1_0x201["dmuchawa węzeł1 0x201"]
  nDmuchawa_PID["Dmuchawa/PID"] --> ndmuchawa_węzeł1_0x201["dmuchawa węzeł1 0x201"]
  nKanały_CAN_IO["Kanały CAN IO"] --> ninne_0x6xx["inne 0x6xx"]
```

## 5b. RX → zapis RAM → konsument (dynamicznie, emulacja) [W]

Handler zapisuje pola RAM (hook zapisu podczas obslugi ramki; wartosci rozne od poprzednich), a konsument to funkcja czytajaca te adresy w normalnej pracy (hook odczytu 6 s, `tools/rx_trace.py`, `tools/rx_readers.py`). Pominieto samego handlera i dyspozytor. Konsument = *odczyt* adresu — nie dowodzi wplywu na sterowanie, ale wskazuje, gdzie sygnal jest uzywany.

| klasa RX | COB-ID | handler (pisze) | zapisanych slow | podsystemy-konsumenci (adresow) | top konsumenci (fn: adresow) | logika wołająca konsumentów (≤2 wywołania wstecz) | parametry zapisane przez konsumentów → czytający podsystemy [Ś] |
|---|---|---|---|---|---|---|---|
| CAN IO 0 | 0x1c0..0x4c0 (4) | `0x0801e2d2`, `0x08025328` | 42 | Kanały CAN IO (7) | `0x0801e508`:6, `0x080215f6`:2, `0x0801e878`:1 | — |  → — |
| CAN IO 1 | 0x1c1..0x4c1 (4) | `0x0801e2d2`, `0x08025328` | 42 | Kanały CAN IO (1) | `0x080215f6`:2, `0x0801e878`:1 | — |  → — |
| CAN IO 2 | 0x1c2..0x4c2 (4) | `0x0801e2d2`, `0x08025328` | 42 | Kanały CAN IO (1) | `0x080215f6`:2, `0x0801e878`:1 | — |  → — |
| CAN IO 3 | 0x1c3..0x4c3 (4) | `0x0801e2d2`, `0x08025328` | 42 | Kanały CAN IO (1) | `0x080215f6`:2, `0x0801e878`:1 | — |  → — |
| CAN IO 4 | 0x1c4..0x4c4 (4) | `0x0801e2d2`, `0x08025328` | 42 | Kanały CAN IO (1) | `0x080215f6`:2, `0x0801e878`:1 | — |  → — |
| CAN IO 5 | 0x1c5..0x4c5 (4) | `0x0801e2d2`, `0x08025328` | 42 | Kanały CAN IO (11) | `0x0801e508`:10, `0x080215f6`:2, `0x0801e878`:1 | — |  → — |
| CAN IO 6 | 0x1c6..0x4c6 (4) | `0x0801e2d2`, `0x08025328` | 42 | Kanały CAN IO (14) | `0x0801e508`:13, `0x080215f6`:2, `0x0801e878`:1 | — |  → — |
| CAN IO 7 | 0x1c7..0x4c7 (4) | `0x0801e2d2`, `0x08025328` | 42 | Kanały CAN IO (1) | `0x080215f6`:2, `0x0801e878`:1 | — |  → — |
| CAN IO Mini 0x78,7A-7F | 0x1f8, 0x2f8 | `0x0801dfc6` | 8 | Kanały CAN IO (5) | `0x080215f6`:3, `0x0801e0d0`:3, `0x0801de44`:1 | — |  → — |
| IO BIG 0x56/57 | 0x1d6..0x4d6 (6) | `0x0801e2d2`, `0x08025328` | 58 | Kanały CAN IO (18) | `0x0801e508`:17, `0x080215f6`:2, `0x0801e878`:1 | — |  → — |
| SLAVE 0x6F-71 | 0x1ef..0x1f1 (3) | `0x0807369e` | 9 | CWU (6) | `0x08073592`:3, `0x080215f6`:3, `0x08073738`:3 | CWU (1) |  → — |
| VIDE ROOM 0x64-67 | 0x1e4..0x1e7 (3) | `0x0801feb4` | 12 | Kanały CAN IO (3) | `0x080215f6`:3, `0x0801fea4`:3 | — |  → — |
| czujniki radiowe 0x48-4C | 0x1c8 | `0x0801f0d0` | 4 | — | `0x080215f6`:3 | — |  → — |
| moduł lambda 0x50 | 0x1d0, 0x2d0 | `0x08073e10` | 10 | CAN RX dekodery (4) | `0x08073d38`:3, `0x080215f6`:3, `0x08073eaa`:1 | — |  → — |
| obecność panelu 0x24x | 0x240 | `0x08072a90` | 2 | CWU (1) | `0x080729fc`:1 | — |  → — |
| przepływomierze 0x54/55 | 0x1d4, 0x2d4 | `0x08073f30` | 7 | CAN RX dekodery (2) | `0x080215f6`:2, `0x08073ecc`:2 | — |  → — |
| radio gateway 0x5B | 0x1db, 0x2db | `0x08074008` | 7 | CAN RX dekodery (1) | `0x080215f6`:6, `0x08073fd0`:1 | — |  → — |

```mermaid
flowchart LR
  nRX_CAN_IO_0["RX CAN IO 0"] -->|7| nKanały_CAN_IO["Kanały CAN IO"]
  nRX_CAN_IO_1["RX CAN IO 1"] -->|1| nKanały_CAN_IO["Kanały CAN IO"]
  nRX_CAN_IO_2["RX CAN IO 2"] -->|1| nKanały_CAN_IO["Kanały CAN IO"]
  nRX_CAN_IO_3["RX CAN IO 3"] -->|1| nKanały_CAN_IO["Kanały CAN IO"]
  nRX_CAN_IO_4["RX CAN IO 4"] -->|1| nKanały_CAN_IO["Kanały CAN IO"]
  nRX_CAN_IO_5["RX CAN IO 5"] -->|11| nKanały_CAN_IO["Kanały CAN IO"]
  nRX_CAN_IO_6["RX CAN IO 6"] -->|14| nKanały_CAN_IO["Kanały CAN IO"]
  nRX_CAN_IO_7["RX CAN IO 7"] -->|1| nKanały_CAN_IO["Kanały CAN IO"]
  nRX_CAN_IO_Mini_0x78_7A_7F["RX CAN IO Mini 0x78,7A-7F"] -->|5| nKanały_CAN_IO["Kanały CAN IO"]
  nRX_IO_BIG_0x56_57["RX IO BIG 0x56/57"] -->|18| nKanały_CAN_IO["Kanały CAN IO"]
  nRX_SLAVE_0x6F_71["RX SLAVE 0x6F-71"] -->|6| nCWU["CWU"]
  nRX_VIDE_ROOM_0x64_67["RX VIDE ROOM 0x64-67"] -->|3| nKanały_CAN_IO["Kanały CAN IO"]
  nRX_moduł_lambda_0x50["RX moduł lambda 0x50"] -->|4| nCAN_RX_dekodery["CAN RX dekodery"]
  nRX_obecność_panelu_0x24x["RX obecność panelu 0x24x"] -->|1| nCWU["CWU"]
  nRX_przepływomierze_0x54_55["RX przepływomierze 0x54/55"] -->|2| nCAN_RX_dekodery["CAN RX dekodery"]
  nRX_radio_gateway_0x5B["RX radio gateway 0x5B"] -->|1| nCAN_RX_dekodery["CAN RX dekodery"]
```

## 5c. Słowo ramki RX → parametr → logika (skażenie różnicowe, emulacja) [W]

Zmiana jednego słowa TPDO (500 → 1500) w rozgrzanej symulacji i porównanie wartości **wszystkich 655 parametrów** po 1,2 s (`tools/rx_taint.py`; wynik `docs/flow/rx_taint_fine.json`). To domyka skok kanał → parametr, którego nie widzi statyka ani hook zapisu. Czytelnicy parametru = statyka v2 (`static_param_access.json`). Węzły bez zależności (0x7A–0x7F, brak odpowiedzi w tej konfiguracji) pominięte.

| węzeł/COB/słowo | zmienione parametry (PID nazwa) | czytają (podsystem: funkcje) |
|---|---|---|
| 0x40/0x1c0/w3 | `0x3630` CAN IO 0 sw. ver. before dot; `0x3638` CAN IO 0 sw. ver. after dot | — (brak odczytu statycznego) |
| 0x41/0x1c1/w3 | `0x3631` CAN IO 1 sw. ver. before dot; `0x3639` CAN IO 1 sw. ver. after dot | — (brak odczytu statycznego) |
| 0x42/0x1c2/w3 | `0x3632` CAN IO 2 sw. ver. before dot; `0x363a` CAN IO 2 sw. ver. after dot | — (brak odczytu statycznego) |
| 0x43/0x1c3/w3 | `0x3633` CAN IO 3 sw. ver. before dot; `0x363b` CAN IO 3 sw. ver. after dot | — (brak odczytu statycznego) |
| 0x44/0x1c4/w3 | `0x3634` CAN IO 4 sw. ver. before dot; `0x363c` CAN IO 4 sw. ver. after dot | — (brak odczytu statycznego) |
| 0x45/0x1c5/w3 | `0x3635` CAN IO 5 sw. ver. before dot; `0x363d` CAN IO 5 sw. ver. after dot | — (brak odczytu statycznego) |
| 0x45/0x2c5/w0 | `0x3171` Buffer T1 measured temperature | Bufor: 1 |
| 0x45/0x2c5/w1 | `0x2112` Buffer top measured temperature | Bufor: 2 |
| 0x45/0x2c5/w2 | `0x2113` Buffer bottom measured temperature | Bufor: 2 |
| 0x45/0x3c5/w0 | `0x3172` Buffer T2 measured temperature | Bufor: 1 |
| 0x45/0x3c5/w1 | `0x2109` Solar temperature 1 [C]; `0x3120` Solar status | Solar: 1 |
| 0x45/0x3c5/w2 | `0x2102` Solar temperature 2 [C] | Solar: 1 |
| 0x45/0x3c5/w3 | `0x2101` Solar power [W]; `0x2103` Solar temperature 3 [C] | Solar: 1 |
| 0x45/0x4c5/w0 | `0x2104` Solar temperature 4 [C] | — (brak odczytu statycznego) |
| 0x45/0x4c5/w1 | `0x3173` Buffer T3 measured temperature | Bufor: 1 |
| 0x46/0x1c6/w3 | `0x3636` CAN IO 6 sw. ver. before dot; `0x363e` CAN IO 6 sw. ver. after dot | — (brak odczytu statycznego) |
| 0x47/0x1c7/w3 | `0x3637` CAN IO 7 sw. ver. before dot; `0x363f` CAN IO 7 sw. ver. after dot | — (brak odczytu statycznego) |
| 0x48/0x1c8/w1 | `0x3724` Out temp. radio sensor batt. volt [mV] | — (brak odczytu statycznego) |
| 0x48/0x1c8/w2 | `0x3724` Out temp. radio sensor batt. volt [mV] | — (brak odczytu statycznego) |
| 0x48/0x1c8/w3 | `0x372b` Out temp. radio sensor sw. ver. before dot; `0x372c` Out temp. radio sensor sw. ver. after dot | — (brak odczytu statycznego) |
| 0x49/0x1c9/w1 | `0x2309` Room temp. radio sensor batt. volt [mV] | — (brak odczytu statycznego) |
| 0x49/0x1c9/w2 | `0x2309` Room temp. radio sensor batt. volt [mV] | — (brak odczytu statycznego) |
| 0x49/0x1c9/w3 | `0x2319` Room temp. radio sensor soft. ver. before dot; `0x231d` Room temp. radio sensor soft. ver. after dot | — (brak odczytu statycznego) |
| 0x4a/0x1ca/w1 | `0x230a` Room temp. radio sensor batt. volt [mV] | — (brak odczytu statycznego) |
| 0x4a/0x1ca/w2 | `0x230a` Room temp. radio sensor batt. volt [mV] | — (brak odczytu statycznego) |
| 0x4a/0x1ca/w3 | `0x231a` Room temp. radio sensor soft. ver. before dot; `0x231e` Room temp. radio sensor soft. ver. after dot | — (brak odczytu statycznego) |
| 0x4b/0x1cb/w1 | `0x230b` Room temp. radio sensor batt. volt [mV] | — (brak odczytu statycznego) |
| 0x4b/0x1cb/w2 | `0x230b` Room temp. radio sensor batt. volt [mV] | — (brak odczytu statycznego) |
| 0x4b/0x1cb/w3 | `0x231b` Room temp. radio sensor soft. ver. before dot; `0x231f` Room temp. radio sensor soft. ver. after dot | — (brak odczytu statycznego) |
| 0x4c/0x1cc/w1 | `0x230c` Room temp. radio sensor batt. volt [mV] | — (brak odczytu statycznego) |
| 0x4c/0x1cc/w2 | `0x230c` Room temp. radio sensor batt. volt [mV] | — (brak odczytu statycznego) |
| 0x4c/0x1cc/w3 | `0x231c` Room temp. radio sensor soft. ver. before dot; `0x2320` Room temp. radio sensor soft. ver. after dot | — (brak odczytu statycznego) |
| 0x50/0x1d0/w3 | `0x365a` Lambda module sw. ver. before dot; `0x365b` Lambda module sw. ver. after dot | — (brak odczytu statycznego) |
| 0x50/0x2d0/w3 | `0x2120` Lambda oxygen [%]; `0x371f` Lambda oxygen averaged [%] | — (brak odczytu statycznego) |
| 0x54/0x1d4/w0 | `0x3666` Airflowmeter 1 sw. ver. before dot; `0x3667` Airflowmeter 1 sw. ver. after dot | — (brak odczytu statycznego) |
| 0x54/0x1d4/w3 | `0x371a` Airflowmeter 1 flow | — (brak odczytu statycznego) |
| 0x55/0x1d5/w3 | `0x371e` Airflowmeter 2 flow | — (brak odczytu statycznego) |
| 0x56/0x1d6/w3 | `0x3658` CAN IO Big sw. ver. before dot; `0x3659` CAN IO Big sw. ver. after dot | — (brak odczytu statycznego) |
| 0x56/0x2d6/w0 | `0x2001` Boiler temp[dC]; `0x2122` Compatibility igneo solar pump state; `0x2252` Burner burner feeder; `0x2299` CH pump state… | Kocioł: 3, CWU: 1, Dmuchawa/PID: 1 |
| 0x56/0x2d6/w3 | `0x215f` Outside temperature; `0x3721` Outside temperature averaged | Temp. zewn.: 2 |
| 0x56/0x3d6/w0 | `0x2110` Hot water 1 measured temperature | CWU: 3 |
| 0x56/0x3d6/w2 | `0x226c` Burner feeder temperature [dC]; `0x4012` Alarm register; `0x4026` Alarm date timestamp; `0x403a` Alarm confirm timestamp… | — (brak odczytu statycznego) |
| 0x57/0x1d7/w3 | `0x3333` Boiler pressure[mbar] | Kocioł: 1 |
| 0x57/0x2d7/w0 | `0x299c` Burner blower RPM | — (brak odczytu statycznego) |
| 0x5b/0x1db/w0 | `0x373c` ; `0x3746`  | — (brak odczytu statycznego) |
| 0x5b/0x2db/w0 | `0x373f` ; `0x3742` ; `0x3743`  | — (brak odczytu statycznego) |
| 0x5b/0x2db/w1 | `0x373f`  | — (brak odczytu statycznego) |
| 0x5b/0x2db/w2 | `0x373f` ; `0x3740`  | — (brak odczytu statycznego) |
| 0x5b/0x2db/w3 | `0x3740`  | — (brak odczytu statycznego) |
| 0x64/0x1e4/w2 | `0x3660` Vide room 1 sw. ver. after dot | — (brak odczytu statycznego) |
| 0x65/0x1e5/w2 | `0x3661` Vide room 2 sw. ver. after dot | — (brak odczytu statycznego) |
| 0x66/0x1e6/w2 | `0x3662` Vide room 3 sw. ver. after dot | — (brak odczytu statycznego) |
| 0x67/0x1e7/w2 | `0x3663` Vide room 4 sw. ver. after dot | — (brak odczytu statycznego) |
| 0x6f/0x1ef/w0 | `0x200a` Remote boiler 1 temp[dC] | — (brak odczytu statycznego) |
| 0x70/0x1f0/w0 | `0x200b` Remote boiler 2 temp[dC] | — (brak odczytu statycznego) |
| 0x71/0x1f1/w0 | `0x200c` Remote boiler 3 temp[dC] | — (brak odczytu statycznego) |
| 0x78/0x1f8/w0 | `0x3640` Inside temp [C] CAN IO Mini 0 | — (brak odczytu statycznego) |
| 0x78/0x1f8/w3 | `0x3648` CAN IO Mini 0 sw. ver. before dot; `0x3650` CAN IO Mini 0 sw. ver. after dot | — (brak odczytu statycznego) |

## 7. Strona wyjść: zaburzenie wejścia → ramka TX/bajt → wyjście fizyczne (kocioł pellet pracujący, stan 5) [W, emulacja]

Scenariusz bazowy: pellet, stan 5 (modulacja), płomień, kocioł 65 °C, IO BIG 0x56 obecny (`tools/tx_taint2.py`; rozgrzewka jak `pellet_cycle.py`). `fork()` na dzieci, każde stosuje **jedno** zaburzenie (słowo TPDO 0x2D6/0x3D6/0x4D6 albo zapis SDO min/max parametru) i pracuje 6 s; porównuję ładunki wszystkich ramek TX z dzieckiem-bazą. Scenariusz „bufor” dodaje moduł 0x45 (bufor T1/góra/dół, solar) i `0x2107` = 1; wiersze tego scenariusza pokazuję **tylko gdy różnią się** od pellet-bazy. **Wynik: ramki bazowe obu scenariuszy są identyczne** (pompa bufora dzieli bit 0x256 B0 0x10 z pompą CWU; bufor działa na zapotrzebowanie `0x2211` = 85 i żądanie mocy, nie na osobne wyjście). Scenariusz „CO1–4”: `0x2105`=4, `0x3502`=1, programy CO 0x2064–0x2067 = 3, węzeł 0x40 z temperaturami 30 °C; **ramki bazowe się różnią**: pompa CO2 = 0x256 B1 0x04, pompa CO3 = 0x340 B2 0x01, pompa CO4 = 0x440 B0 0x01 (włączone). Mapa parametrów per obwód: program CO2/3/4 (`0x2065`/`0x2066`/`0x2067`) → 0x256 B1 / 0x340 B2 / 0x440 B0; „Min CH temp for pump” (`0x22ea`/`0x22eb`/`0x22ec`) → te same pompy; typ czujnika pokojowego (`0x22a2`/`0x22a3`) → CO2/CO3. Mieszacze CO3/4 (0x240 B0) w tej bazie stoją w kierunku A (zasilanie zimne); dynamika mieszaczy i solara: §7b.

| scenariusz | zaburzenie | zmienione ramki → bajty | wyjście (PSEUDOKOD §15) |
|---|---|---|---|
| bufor (+0x45, 0x2107=1) | TPDO `0x3c5` słowo 0x1 = 3328 | 0x445: B2 | pompa solarna |
| bufor (+0x45, 0x2107=1) | TPDO `0x3c5` słowo 0x1 = 896 | 0x445: B2 | pompa solarna |
| bufor (+0x45, 0x2107=1) | TPDO `0x3c5` słowo 0x1 = 4000 | 0x445: B2 | pompa solarna |
| bufor (+0x45, 0x2107=1) | TPDO `0x3c5` słowo 0x2 = 3328 | 0x445: B2 | pompa solarna |
| bufor (+0x45, 0x2107=1) | TPDO `0x3c5` słowo 0x2 = 896 | 0x445: B2 | pompa solarna |
| bufor (+0x45, 0x2107=1) | TPDO `0x3c5` słowo 0x2 = 4000 | 0x445: B2 | pompa solarna |
| CO1–4 (0x2105=4, 0x3502=1, programy 3, +węzeł 0x40) | TPDO `0x2d6` słowo 0x0 = 3328 | 0x440: B0; 0x340: B2; 0x256: B0,1 | mieszacz CO2, pompa CO2, ruszt, zapalarka (B1 0x02..0x20); pompa CO3; pompa CO4; pompy: CO1 / CWU(bufora) / kotła + mieszacz CO1 (B0 0x02,0x04,0x08,0x10,0x20,0x40) |
| CO1–4 (0x2105=4, 0x3502=1, programy 3, +węzeł 0x40) | TPDO `0x2d6` słowo 0x0 = 4000 | 0x440: B0; 0x340: B2; 0x256: B0,1 | mieszacz CO2, pompa CO2, ruszt, zapalarka (B1 0x02..0x20); pompa CO3; pompa CO4; pompy: CO1 / CWU(bufora) / kotła + mieszacz CO1 (B0 0x02,0x04,0x08,0x10,0x20,0x40) |
| CO1–4 (0x2105=4, 0x3502=1, programy 3, +węzeł 0x40) | SDO `0x2065` CH program = 0 | 0x256: B1 | mieszacz CO2, pompa CO2, ruszt, zapalarka (B1 0x02..0x20) |
| CO1–4 (0x2105=4, 0x3502=1, programy 3, +węzeł 0x40) | SDO `0x2066` CH program = 0 | 0x340: B2 | pompa CO3 |
| CO1–4 (0x2105=4, 0x3502=1, programy 3, +węzeł 0x40) | SDO `0x2067` CH program = 0 | 0x440: B0 | pompa CO4 |
| CO1–4 (0x2105=4, 0x3502=1, programy 3, +węzeł 0x40) | SDO `0x2105` Heating configuration = 65280 | 0x440: B0; 0x340: B2; 0x256: B0,1 | mieszacz CO2, pompa CO2, ruszt, zapalarka (B1 0x02..0x20); pompa CO3; pompa CO4; pompy: CO1 / CWU(bufora) / kotła + mieszacz CO1 (B0 0x02,0x04,0x08,0x10,0x20,0x40) |
| CO1–4 (0x2105=4, 0x3502=1, programy 3, +węzeł 0x40) | SDO `0x2207` Boiler minimal pump temperature = 70 | 0x440: B0; 0x340: B2; 0x256: B0,1 | mieszacz CO2, pompa CO2, ruszt, zapalarka (B1 0x02..0x20); pompa CO3; pompa CO4; pompy: CO1 / CWU(bufora) / kotła + mieszacz CO1 (B0 0x02,0x04,0x08,0x10,0x20,0x40) |
| CO1–4 (0x2105=4, 0x3502=1, programy 3, +węzeł 0x40) | SDO `0x22a2` Room temp sensor type = 5 | 0x256: B1 | mieszacz CO2, pompa CO2, ruszt, zapalarka (B1 0x02..0x20) |
| CO1–4 (0x2105=4, 0x3502=1, programy 3, +węzeł 0x40) | SDO `0x22a3` Room temp sensor type = 5 | 0x340: B2 | pompa CO3 |
| CO1–4 (0x2105=4, 0x3502=1, programy 3, +węzeł 0x40) | SDO `0x22ea` Min CH temp for pump [C] = 60 | 0x256: B1 | mieszacz CO2, pompa CO2, ruszt, zapalarka (B1 0x02..0x20) |
| CO1–4 (0x2105=4, 0x3502=1, programy 3, +węzeł 0x40) | SDO `0x22eb` Min CH temp for pump [C] = 60 | 0x340: B2 | pompa CO3 |
| CO1–4 (0x2105=4, 0x3502=1, programy 3, +węzeł 0x40) | SDO `0x22ec` Min CH temp for pump [C] = 60 | 0x440: B0 | pompa CO4 |
| CO1–4 (0x2105=4, 0x3502=1, programy 3, +węzeł 0x40) | SDO `0x300d` Hot water priority = 1 | 0x440: B0; 0x340: B2; 0x256: B0,1 | mieszacz CO2, pompa CO2, ruszt, zapalarka (B1 0x02..0x20); pompa CO3; pompa CO4; pompy: CO1 / CWU(bufora) / kotła + mieszacz CO1 (B0 0x02,0x04,0x08,0x10,0x20,0x40) |
| pellet stan 5 | SDO `0x2002` Boiler program = 0 | 0x556: B0,1; 0x356: B0,2; 0x456: B2; 0x201: B2,3 | PWM dmuchawy (hi); PWM dmuchawy (lo); dmuchawa %·36 (hi); dmuchawa %·36 (lo); podajnik palnika (B2 0x01); triak dmuchawy / podajnik palnika; wentylator spalin (triak) |
| pellet stan 5 | SDO `0x2005` Boiler on/off = 0 | 0x556: B0,1; 0x356: B0,2; 0x456: B2; 0x201: B2,3 | PWM dmuchawy (hi); PWM dmuchawy (lo); dmuchawa %·36 (hi); dmuchawa %·36 (lo); podajnik palnika (B2 0x01); triak dmuchawy / podajnik palnika; wentylator spalin (triak) |
| pellet stan 5 | SDO `0x2014` Hot water 1 program = 537001984 | 0x256: B0 | pompy: CO1 / CWU(bufora) / kotła + mieszacz CO1 (B0 0x02,0x04,0x08,0x10,0x20,0x40) |
| pellet stan 5 | SDO `0x2064` CH program = 537001984 | 0x256: B0 | pompy: CO1 / CWU(bufora) / kotła + mieszacz CO1 (B0 0x02,0x04,0x08,0x10,0x20,0x40) |
| pellet stan 5 | SDO `0x2105` Heating configuration = 65280 | 0x256: B0 | pompy: CO1 / CWU(bufora) / kotła + mieszacz CO1 (B0 0x02,0x04,0x08,0x10,0x20,0x40) |
| pellet stan 5 | SDO `0x2106` Hot water configuration = 65280 | 0x256: B0 | pompy: CO1 / CWU(bufora) / kotła + mieszacz CO1 (B0 0x02,0x04,0x08,0x10,0x20,0x40) |
| pellet stan 5 | SDO `0x214a` CH mixer test = 2 | 0x256: B0 | pompy: CO1 / CWU(bufora) / kotła + mieszacz CO1 (B0 0x02,0x04,0x08,0x10,0x20,0x40) |
| pellet stan 5 | SDO `0x214b` CH mixer test = 2 | 0x256: B0 | pompy: CO1 / CWU(bufora) / kotła + mieszacz CO1 (B0 0x02,0x04,0x08,0x10,0x20,0x40) |
| pellet stan 5 | SDO `0x214c` CH mixer test = 2 | 0x240: B0 | mieszacz CO3/CO4 |
| pellet stan 5 | SDO `0x214d` CH mixer test = 2 | 0x240: B0 | mieszacz CO3/CO4 |
| pellet stan 5 | SDO `0x216d` Boiler return mixer test = 2 | 0x245: B0; 0x27d: B0 | mieszacz powrotu; moduł Mini (powrót) |
| pellet stan 5 | SDO `0x2207` Boiler minimal pump temperature = 70 | 0x256: B0 | pompy: CO1 / CWU(bufora) / kotła + mieszacz CO1 (B0 0x02,0x04,0x08,0x10,0x20,0x40) |
| pellet stan 5 | SDO `0x2259` Burner storage feeder test = 2 | 0x456: B0,2 | podajnik zasobnika; wentylator spalin (triak) |
| pellet stan 5 | SDO `0x2261` blower char. 1 = 0 | 0x556: B0,1; 0x356: B0; 0x201: B2,3 | PWM dmuchawy (hi); PWM dmuchawy (lo); dmuchawa %·36 (hi); dmuchawa %·36 (lo); triak dmuchawy / podajnik palnika |
| pellet stan 5 | SDO `0x2261` blower char. 1 = 100 | 0x556: B0,1; 0x356: B0; 0x201: B2,3 | PWM dmuchawy (hi); PWM dmuchawy (lo); dmuchawa %·36 (hi); dmuchawa %·36 (lo); triak dmuchawy / podajnik palnika |
| pellet stan 5 | SDO `0x2262` blower char. 2 = 0 | 0x556: B0,1; 0x356: B0; 0x201: B2,3 | PWM dmuchawy (hi); PWM dmuchawy (lo); dmuchawa %·36 (hi); dmuchawa %·36 (lo); triak dmuchawy / podajnik palnika |
| pellet stan 5 | SDO `0x2262` blower char. 2 = 100 | 0x556: B0,1; 0x356: B0; 0x201: B2,3 | PWM dmuchawy (hi); PWM dmuchawy (lo); dmuchawa %·36 (hi); dmuchawa %·36 (lo); triak dmuchawy / podajnik palnika |
| pellet stan 5 | SDO `0x2266` Refueling need request = 1 | 0x456: B0,2 | podajnik zasobnika; wentylator spalin (triak) |
| pellet stan 5 | SDO `0x2268` exh. fan char. 1 = 0 | 0x456: B2,3 | wentylator spalin (triak) |
| pellet stan 5 | SDO `0x2268` exh. fan char. 1 = 100 | 0x456: B2 | wentylator spalin (triak) |
| pellet stan 5 | SDO `0x226e` exh. fan char. 2 = 0 | 0x456: B2,3 | wentylator spalin (triak) |
| pellet stan 5 | SDO `0x226e` exh. fan char. 2 = 100 | 0x456: B2 | wentylator spalin (triak) |
| pellet stan 5 | SDO `0x2273` Burner blower corretion = 65526 | 0x556: B0,1; 0x356: B0; 0x201: B2,3 | PWM dmuchawy (hi); PWM dmuchawy (lo); dmuchawa %·36 (hi); dmuchawa %·36 (lo); triak dmuchawy / podajnik palnika |
| pellet stan 5 | SDO `0x2273` Burner blower corretion = 40 | 0x556: B0,1; 0x356: B0; 0x201: B2,3 | PWM dmuchawy (hi); PWM dmuchawy (lo); dmuchawa %·36 (hi); dmuchawa %·36 (lo); triak dmuchawy / podajnik palnika |
| pellet stan 5 | SDO `0x2279` Burner grate test = 2 | 0x256: B1 | mieszacz CO2, pompa CO2, ruszt, zapalarka (B1 0x02..0x20) |
| pellet stan 5 | SDO `0x2283` Blower test = 2 | 0x556: B0,1; 0x356: B0,1; 0x201: B2,3 | PWM dmuchawy (hi); PWM dmuchawy (lo); dmuchawa %·36 (hi); dmuchawa %·36 (lo); triak dmuchawy (opóźnienie); triak dmuchawy / podajnik palnika |
| pellet stan 5 | SDO `0x2284` Igniter test = 2 | 0x256: B1 | mieszacz CO2, pompa CO2, ruszt, zapalarka (B1 0x02..0x20) |
| pellet stan 5 | SDO `0x2285` Exchanger cleaner test = 2 | 0x27e: B0 | czyszczenie wymiennika / cyrkulacja CWU |
| pellet stan 5 | SDO `0x2293` Exhaust fan test = 2 | 0x456: B2,3 | wentylator spalin (triak) |
| pellet stan 5 | SDO `0x2295` Burner feeder test = 2 | 0x356: B0,2 | podajnik palnika (B2 0x01); triak dmuchawy / podajnik palnika |
| pellet stan 5 | SDO `0x229e` CH pump test = 2 | 0x256: B1 | mieszacz CO2, pompa CO2, ruszt, zapalarka (B1 0x02..0x20) |
| pellet stan 5 | SDO `0x229f` CH pump test = 2 | 0x340: B2 | pompa CO3 |
| pellet stan 5 | SDO `0x22a0` CH pump test = 2 | 0x440: B0 | pompa CO4 |
| pellet stan 5 | SDO `0x22a1` Room temp sensor type = 5 | 0x256: B0 | pompy: CO1 / CWU(bufora) / kotła + mieszacz CO1 (B0 0x02,0x04,0x08,0x10,0x20,0x40) |
| pellet stan 5 | SDO `0x22e9` Min CH temp for pump [C] = 60 | 0x256: B0 | pompy: CO1 / CWU(bufora) / kotła + mieszacz CO1 (B0 0x02,0x04,0x08,0x10,0x20,0x40) |
| pellet stan 5 | SDO `0x299d` HALL Activated = 1 | 0x356: B0 | triak dmuchawy / podajnik palnika |
| pellet stan 5 | SDO `0x299e` Boiler pump work mode = 2 | 0x256: B0 | pompy: CO1 / CWU(bufora) / kotła + mieszacz CO1 (B0 0x02,0x04,0x08,0x10,0x20,0x40) |
| pellet stan 5 | SDO `0x299f` Burning type = 2 | 0x556: B0,1; 0x356: B0,2; 0x456: B2; 0x201: B2,3 | PWM dmuchawy (hi); PWM dmuchawy (lo); dmuchawa %·36 (hi); dmuchawa %·36 (lo); podajnik palnika (B2 0x01); triak dmuchawy / podajnik palnika; wentylator spalin (triak) |
| pellet stan 5 | SDO `0x300d` Hot water priority = 1 | 0x256: B0 | pompy: CO1 / CWU(bufora) / kotła + mieszacz CO1 (B0 0x02,0x04,0x08,0x10,0x20,0x40) |
| pellet stan 5 | SDO `0x311b` Solar temperature alarm min[C] = 0 | 0x445: B2 | pompa solarna |
| pellet stan 5 | SDO `0x311f` Solar pump test = 2 | 0x445: B2 | pompa solarna |
| pellet stan 5 | SDO `0x351e` External fuel storage motor 1 test = 2 | 0x27f: B0 | magazyn zewn., silnik 1 |
| pellet stan 5 | SDO `0x351f` External fuel storage motor 2 test = 2 | 0x27f: B0 | magazyn zewn., silnik 1 |
| pellet stan 5 | SDO `0x360a` State on closing actuator out in stop = 1 | 0x256: B1 | mieszacz CO2, pompa CO2, ruszt, zapalarka (B1 0x02..0x20) |
| pellet stan 5 | SDO `0x374a` HW1 circular pump test = 2 | 0x27e: B0 | czyszczenie wymiennika / cyrkulacja CWU |
| pellet stan 5 | TPDO `0x2d6` słowo 0x0 = 3328 | 0x256: B0 | pompy: CO1 / CWU(bufora) / kotła + mieszacz CO1 (B0 0x02,0x04,0x08,0x10,0x20,0x40) |
| pellet stan 5 | TPDO `0x2d6` słowo 0x0 = 0 | 0x201: B2,3; 0x456: B2; 0x556: B0,1; 0x356: B0,2 | PWM dmuchawy (hi); PWM dmuchawy (lo); dmuchawa %·36 (hi); dmuchawa %·36 (lo); podajnik palnika (B2 0x01); triak dmuchawy / podajnik palnika; wentylator spalin (triak) |
| pellet stan 5 | TPDO `0x2d6` słowo 0x0 = 4000 | 0x256: B0 | pompy: CO1 / CWU(bufora) / kotła + mieszacz CO1 (B0 0x02,0x04,0x08,0x10,0x20,0x40) |
| pellet stan 5 | TPDO `0x3d6` słowo 0x0 = 896 | 0x256: B0 | pompy: CO1 / CWU(bufora) / kotła + mieszacz CO1 (B0 0x02,0x04,0x08,0x10,0x20,0x40) |
| pellet stan 5 | TPDO `0x3d6` słowo 0x0 = 0 | 0x256: B0 | pompy: CO1 / CWU(bufora) / kotła + mieszacz CO1 (B0 0x02,0x04,0x08,0x10,0x20,0x40) |
| pellet stan 5 | TPDO `0x3d6` słowo 0x3 = 3328 | 0x256: B1 | mieszacz CO2, pompa CO2, ruszt, zapalarka (B1 0x02..0x20) |
| pellet stan 5 | TPDO `0x3d6` słowo 0x3 = 896 | 0x256: B1 | mieszacz CO2, pompa CO2, ruszt, zapalarka (B1 0x02..0x20) |
| pellet stan 5 | TPDO `0x3d6` słowo 0x3 = 4000 | 0x256: B1 | mieszacz CO2, pompa CO2, ruszt, zapalarka (B1 0x02..0x20) |

## 7b. Mieszacze CO1–4 i solar: temperatura wejściowa → impulsy/bity wyjść [W, emulacja]

Scenariusz: pellet stan 5 + CO1–4 (`0x2105`=4, `0x3502`=1, programy 3) + bufor/solar (`0x2107`=`0x2108`=1) + czujniki zasilania mieszaczy `0x22A5..A8`=1; węzły 0x40, 0x45, 0x56 z heartbeatem (`tools/mix_solar.py`, `docs/flow/mix_solar.json`; próbka co 1 s, widoczne tylko zmiany).

**Mieszacze** – wejście: temperatura zasilania obiegu (parametr `0x4001..4004`; słowa: CO1 `0x2D6` w1, CO2 `0x3D6` w3, CO3/CO4 węzeł 0x40 `0x2C0..0x4C0`). Wyjście: dwa bity kierunku na mieszacz.

| obieg | kierunek A (zasilanie za zimne → „otwieraj”) | kierunek B (za gorące → „zamykaj”) |
|---|---|---|
| CO1 | 0x256 B0 0x04 | 0x256 B0 0x08 |
| CO2 | 0x256 B0 0x40 | 0x256 B1 0x02 |
| CO3 | 0x240 B0 0x08 | 0x240 B0 0x10 |
| CO4 | 0x240 B0 0x20 | 0x240 B0 0x40 |

Zasilanie 11,7 °C (zimne, poniżej celu 60 °C): wszystkie kierunki A włączone **ciągle** (0x240 B0 = 0x28, 0x256 B0 = 0x76), brak impulsów B. Zasilanie 59,4 °C (blisko/ponad celem): A wyłączone, **impulsy kierunku B** co **31 s** (starty w s 19, 50, 80), czas impulsu zależny od odchyłki (8 s → 16 s) – zgodnie z §7 PSEUDOKOD (impuls = |dT|·czas_otwarcia/1000, okres 31 s); w czasie impulsu 0x240 B0 = 0x50, 0x256 B0 = 0x3A, B1 = 0x06.

**Solar** – wejście: węzeł 0x45 TPDO3 `0x3C5`: w1 = T1 kolektor (`0x2109`), w2 = T2 zasobnik (`0x2102`), w3 = T3 (`0x2103`). Wyjście: 0x445 B2 0x01 = pompa solarna (B6 0x01 stałe w tym scenariuszu [N]).

| test | T1 / T2 [°C] | 0x445 | status `0x3120` | moc `0x2101` |
|---|---|---|---|---|
| baza | T1 73,3 / T2 28,2 | s0:B2=1 | 1 | 9383 |
| solar_T1>T2 | T1 73,3 / T2 28,2 (kolektor gorętszy) | s0:B2=1 | 1 | 9383 |
| solar_T1<T2 | T1 17,1 / T2 37,3 | s0:B2=1 → s7:B2=0 | 0 | 0 |
| solar_zasobnik>80_T1<T2 | T1 55,5 / T2 65,8 | s0:B2=1 → s12:B2=0 | 0 | 0 |
| solar_mroz | T1 −30,3 / T2 28,2 | s0:B2=1 → s5:B2=0 → s43:B2=1 | 3 | 0 |

Wnioski: (1) T1 > T2 + 10·`0x3116` → pompa ON, status 1, moc `0x2101` ≈ 9383 [W]; (2) T1 < T2 → pompa OFF po ~7–12 s (filtr/opóźnienie), status 0, moc 0 [W]; (3) mróz (T1 ≈ −30 °C, próg `0x311B`+5) → status 3, pompa ON po ~43 s [W]; (4) statusy 5/7 (T2 > `0x3119` ≥ 70 °C) i 4 (T1 > `0x311A`−10) **nieosiągalne w emulacji**: tablica NTC wejścia obcina odczyt (maks. ≈ 76 °C kolektor, ≈ 66 °C zasobnik) – tylko z kodu (PSEUDOKOD §10) [Ś].


## 7c. Kaskada (master): energia bufora → stopień `0x3519` → komendy SDO do slave [W, emulacja]

Scenariusz: bufor (`0x2107`=1, węzeł 0x45), `0x350C`=1 (master), `0x351A`=3 (3 slave), `0x3517`=`0x3518`=1 min (domyślnie 30), pellet stan 5 (`tools/cascade.py`, `docs/flow/cascade.json`, do 420 s na wariant).

**Wyjście kaskady = zapis SDO do slave:** COB `0x600+n` (n = 5, 6, 7 = SLAVE 1–3), ramka `20 04 30 01 <u32>` = **zapis `0x3004:01`** (komenda/zadana slave). Wartość **`0x55` (85 = `0x2211` Buffer needed temp)** = „pracuj z zadaną”, **`0x07` = stop** (zgodnie z `FUN_080204A4`). Dodatkowo cyklicznie odczyt `40 01 20 01` = **`0x2001:01` (temperatura kotła slave)**. Master (własny kocioł) dostaje komendę wewnętrznie. Pełny skan węzłów `0x601..0x67F` (`40 18 10 02` = odczyt `0x1018:02`) idzie zawsze, także bez kaskady (przy starcie).

| wariant | energia bufora `0x3174` | stopień `0x3519` na końcu | slave 1 (0x605) | slave 2 (0x606) | slave 3 (0x607) |
|---|---|---|---|---|---|
| bez kaskady (`0x350C`=0) | 0 | 0 | brak zapisów | brak | brak |
| bufor zimny | 0 % | **4** | 0x55 od s 1 | 0x07, **0x55 od s 63** | 0x07, **0x55 od s 125** |
| bufor gorący | 70 % (między min 50 a max 80) | **2** (stoi) | 0x55 od s 1 | 0x07 | 0x07 |

Wnioski: (1) stopień rośnie co 62 s przy `0x3517`=1 min, do limitu `0x351A`+1 [W]; (2) przy energii 70 % i górze bufora 63,6 °C (> `0x2280` = 45) licznik `0x351B` zatrzymał się na 10 i stał do końca próby, stopień 2 bez zmian [W]; warunkiem jest i energia, i temperatura góry; (3) **w dół** (`0x3516` obniżone do 55 %): 4→3→2→1 co 62 s, slave dostają `0x07` w kolejności 3, 2, 1 (s 216, 278, 340) [W]; (4) pierwszy krok zaraz po włączeniu kaskady, bo `0x351B` miał wartość początkową 5678; bez ładowania bufora liczniki są zerowane, więc efekt dotyczy tylko włączenia kaskady w trakcie ładowania [W emulacja, N na sprzęcie]; (5) **ścieżka zwrotna** (`0x0807369E`): odpowiedź SDO `0x584+n` na `0x2001:01` → `0x200A+n−1` (zadane 612 → odczyt 612); bez odpowiedzi SDO działa TPDO1 `0x1EE+n` (słowo 0 = surowe NTC); po 10 odpytaniach bez odpowiedzi i bez TPDO wartość 19990 = brak czujnika [W]; (6) panel nie wysyła dla kaskady żadnych PDO.


## 6. Ograniczenia i luki grafu

- Przepływ RAM statyczny: rozwiązano 2117 z 10084 dostępów `argN+off` (obiekt znany tylko dla wywołań z `r0=stała` / wejść obiektów; `mov r0,r8` itp. gubi bazę) [Ś].
- §5b (dynamika zapisów/odczytów) kończy się na polach kanału; skok kanał → parametr domyka §5c (skażenie różnicowe). Hook zapisu RAM na 0x20020000–0x20025000 destabilizuje emulator (Unicorn, derailment ~t=3000 ms), więc **funkcji pośredniczącej** (kto kopiuje pole kanału do parametru) nie znamy z adresu — [N]; znamy tylko zależność wartości [W].
- §7 (wyjścia) = zależność wartości, nie ścieżka wywołań; bufor, CO2–4, mieszacze i solar pokryte w §7/§7b; kaskada w §7c; niepokryte: statusy solara 4/5/7 (nieosiągalne w emulacji, tylko z kodu).
- Wywołania wirtualne (`blx rN`, vtable obiektów wyjść `0x08028D68`→`[vtbl+8]`) i kolejka zadań nie są w grafie wywołań; łącznik logika → wyjście idzie przez pole obiektu wyjścia (+6/+8). W zamian §4 daje mapę dynamiczną parametr/wyjście → ramka.
- Wnioski robocze: (a) wartości z modułów trafiają do pól kanału (`0x2002132x`, `0x20023f7x`…), są czytane przez `0x0801E508` (getter kanału) i publikowane przez `param_push 0x080215F6`; (b) lambda: `0x08073E10` zapisuje `0x371F`, czyta go regulator lambda `0x08073D38`/palnik (PSEUDOKOD „Regulacja lambda”).
- Następny krok: zapis kanał → parametr przez śledzenie *instrukcji* (hook CODE tylko w oknie jednego ticku) albo statyczne rozwiązanie wskaźnika kanału w `0x0801E508`.
