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
  nWyjścia_dwustanowe["Wyjścia dwustanowe"]
  nWyjścia_dwustanowe -->|3| nPalnik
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
  nWyjścia_dwustanowe -->|1| nCWU
  nPodajniki_paliwo -->|1| nPalnik
  nWyjścia_dwustanowe -->|1| nPodajniki_paliwo
  nCWU -->|1| nKocioł
  nAutokonfig_wyj_wykonawcze -->|1| nKocioł
  nRTC___czas___pomocnicze -->|1| nAutokonfig_wyj_wykonawcze
  nCAN_RX_dekodery -->|1| nHAL_RTC
  nHAL_RTC -->|1| nCWU
  nReszta_0x0807x -->|1| nHAL_RTC
  nMagazyn_zewn__wymiennik["Magazyn zewn./wymiennik"]
  nMagazyn_zewn__wymiennik -->|1| nCWU
  nCWU -->|1| nMagazyn_zewn__wymiennik
  nCWU -->|1| nAutokonfig_wyj_wykonawcze
  nCAN_RX_dekodery -->|1| nReszta_0x0807x
  nReszta_0x0807x -->|1| nMagazyn_zewn__wymiennik
  nKocioł -->|1| nDmuchawa_PID
  nPalnik -->|1| nDmuchawa_PID
```

Pokazano 46 z 46 par (liczba = adresów RAM wspólnych: zapis→odczyt). Pełne dane: `docs/flow/flow_graph.json`.

## 2. Wejścia CAN → handler → zasięg

| klasa RX | handler | COB-ID | podsystemy osiągalne z handlera (≤3 wywołania) | PID zapisane (bezpośr. adres RAM) |
|---|---|---|---|---|
| CAN IO 0–7 | `0x0801e2d2` | 0x1C0..0x1C7 (TPDO1), 0x2C0.., 0x3C0.., 0x4C0.. | Alarmy (3), Kanały CAN IO (1) |  |
| Czujniki radiowe temp. | `0x0801f0d0` | 0x1C8..0x1CC | Kanały CAN IO (1) |  |
| Moduł lambda | `0x08073e10` | 0x1D0, 0x2D0 | CAN RX dekodery (1) |  |
| Airflowmeter 1/2 | `0x08073f30` | 0x1D4/0x2D4, 0x1D5/0x2D5 | CAN RX dekodery (1) |  |
| CAN IO BIG | `0x0801e2d2` | 0x1D6/0x2D6/0x3D6/0x4D6, 0x1D7/0x2D7 | Alarmy (3), Kanały CAN IO (1) |  |
| Radio gateway | `0x08074008` | 0x1DB, 0x2DB | CAN RX dekodery (1) |  |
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
  nWyjścia_dwustanowe["Wyjścia dwustanowe"] --> nRPDO_IO_BIG_0x256["RPDO IO BIG 0x256"]
  nAutokonfig_wyj_wykonawcze["Autokonfig/wyj.wykonawcze"] --> nRPDO_IO_BIG_0x256["RPDO IO BIG 0x256"]
  nKocioł["Kocioł"] --> nRPDO_IO_BIG_0x256["RPDO IO BIG 0x256"]
  nWyjścia_dwustanowe["Wyjścia dwustanowe"] --> nRPDO_IO_BIG_0x356["RPDO IO BIG 0x356"]
  nDmuchawa_PID["Dmuchawa/PID"] --> nRPDO_IO_BIG_0x356["RPDO IO BIG 0x356"]
  nWyjścia_dwustanowe["Wyjścia dwustanowe"] --> nRPDO_IO_BIG_0x456["RPDO IO BIG 0x456"]
  nDmuchawa_PID["Dmuchawa/PID"] --> nRPDO_IO_BIG_0x456["RPDO IO BIG 0x456"]
  nWyjścia_dwustanowe["Wyjścia dwustanowe"] --> nRPDO_IO_BIG_0x556["RPDO IO BIG 0x556"]
  nDmuchawa_PID["Dmuchawa/PID"] --> nRPDO_IO_BIG_0x556["RPDO IO BIG 0x556"]
  nWyjścia_dwustanowe["Wyjścia dwustanowe"] --> ndmuchawa_węzeł1_0x201["dmuchawa węzeł1 0x201"]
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

## 6. Ograniczenia i luki grafu

- Przepływ RAM statyczny: rozwiązano 2117 z 10084 dostępów `argN+off` (obiekt znany tylko dla wywołań z `r0=stała` / wejść obiektów; `mov r0,r8` itp. gubi bazę) [Ś].
- §5b (dynamika) łączy ramkę RX z polami kanału modułu i ich czytelnikami, ale **nie dochodzi do logiki sterującej**: kolejny skok (getter kanału `0x0801E508` → zapis parametru typu `0x2001` Boiler temp → odczyt przez kocioł `0x08068A68`) idzie zapisem przez wskaźnik; statyka go nie widzi (`0x2001` ma tylko odczyty), a hook zapisu RAM na obszarze parametrów **destabilizuje emulator** (Unicorn: derailment ~t=3000 ms przy jakimkolwiek hooku MEM_WRITE w 0x20020000–0x20025000, także pustym). Łącznik kanał → parametr jest więc luką [N].
- Wywołania wirtualne (`blx rN`, vtable obiektów wyjść `0x08028D68`→`[vtbl+8]`) i kolejka zadań nie są w grafie wywołań; łącznik logika → wyjście idzie przez pole obiektu wyjścia (+6/+8). W zamian §4 daje mapę dynamiczną parametr/wyjście → ramka.
- Wnioski robocze: (a) wartości z modułów trafiają do pól kanału (`0x2002132x`, `0x20023f7x`…), są czytane przez `0x0801E508` (getter kanału) i publikowane przez `param_push 0x080215F6`; (b) lambda: `0x08073E10` zapisuje `0x371F`, czyta go regulator lambda `0x08073D38`/palnik (PSEUDOKOD „Regulacja lambda”).
- Następny krok: zapis kanał → parametr przez śledzenie *instrukcji* (hook CODE tylko w oknie jednego ticku) albo statyczne rozwiązanie wskaźnika kanału w `0x0801E508`.
