# Dane z prawdziwego kotła: zrzut z HA i projekt TeklaPelletCANv2

Wszystko tylko do odczytu. Nic nie zapisano do kotła.

## 1. Źródła
| Źródło | Co zawiera | Jak użyte |
|---|---|---|
| `params_2026-12-16.json` | 449 parametrów węzła 4 przeczytanych dziś z HA `pelletcan.probe` (moduł TeklaPellet fw 0.5.51, węzeł CAN 95) | porównanie z presetem 180 (`POROWNANIE.md`, `tools/real_compare.py`) |
| GieOeRZet/TeklaPelletCANv2 (publiczne repo, ten sam właściciel) | firmware modułu ESP, integracja HA, `data/device_model.json` (skale wyświetlania 655 PID), dokumenty RE innego agenta | skale → `skale_wyswietlania.csv`; poniższe ustalenia |
| tamże `archiwum_v1/PelletCAN_esphome/rejestry/` | pełny skan SDO węzła 4 (0x0000–0xFFFF) i węzła 86 (CAN IO BIG) z października i listopada 2026, wartości przykładowe | konfiguracja PDO modułu BIG (§3) |

Dokumenty TeklaPelletCANv2 o logice sterowania (`docs/STEROWNIK_ZASTEPCZY_PLAN_RE.md`) mają maszynę stanów, regulację i hydraulikę jako OPEN. W tych obszarach nasze RE jest dalej. Przejąłem tylko dane zmierzone na kotle oraz skale.

## 2. Ustalenia [W = pomiar na prawdziwym kotle]
1. **Firmware panelu kotła = 2213** (`0x3664` = 2213) [W]. Wszystkie wnioski z emulacji FW2213TK dotyczą tego kotła.
2. **Jednostki modułu.** Moduł v2 zwraca nastawy w jednostkach wyświetlanych (skala z UI panelu). Wartość raw = wartość / skala (`skale_wyswietlania.csv`, 98 PID ze skalą 0,1). Parametry live bez formatu są raw (np. `0x2001` = 505 = 50,5 °C).
   - `0x2257` Max Feeding = 5,3 → raw 53 (jednostka 0,1 s; preset 180 = 45). Jest to zgodne z naszymi wzorami w tikach 0,1 s (REGULATORY_PID, SPEC §5).
   - `0x3003` ruch rusztu w modulacji = 20 → raw 200 (= 20,0 s, maksimum zakresu; preset 50) [Ś: liczba całkowita z modułu jest niejednoznaczna].
   - `0x2272` = 15,7 → 157 dkg/h, `0x2292` = 4,6 → 46, `0x3129`/`0x312A` = 0,5/1,5 bar → 5/15.
3. **Brak wartości w odpowiedzi ≠ brak parametru.** Moduł czyta w tle: przy zapytaniu robi najwyżej 2 odczyty blokujące, a resztę oddaje przy kolejnym zapytaniu (kod `esp/main/web.cpp`, `read_cached`). Stąd dziś 2–4 PID na wywołanie. Parametry, które dokumenty v2 uznawały za nieobecne na „starszym firmware” (`0x372A`, `0x372F`, `0x3747`, `0x374B`/`0x374C`), dziś odpowiedziały: `0x372A` = 18, `0x372F` = 0, `0x3747` = 0, `0x374B` = 2, `0x374C` = 10. Ich wcześniejszy brak to utrata odpowiedzi, nie brak obiektu [W].
4. **Konfiguracja IO.** `0x3500` (główny moduł IO) = 0 = CAN IO BIG, `0x3501` autokonfiguracja = 0, `0x350A` czujnik powrotu = 1 (pomiar v2 z 2026-12-10, potwierdzony dziś dla `0x350A`) [W].
5. **Rejestr alarmów.** `0x4012`/`0x4013` = 140 (Brak ognia/opału), czas początku `0x402B`/`0x402C` (paźdz. 2026), potwierdzenie `0x4044`/`0x4045`. Historia z modułu: 3 × kod 50 (rezerwa paliwa) w grudniu [W].
6. **Statystyki.** `0x3608` = 54 rozpaleń, `0x3609` = 486 s średniego czasu rozpalenia, `0x3610` = 59 % średniej mocy, `0x3617` = 96 czyszczeń rusztu, `0x3618` = 10 czyszczeń wymiennika, `0x2124` = 172960 hg paliwa łącznie [W].

## 3. CAN IO BIG (węzeł 86 = 0x56): konfiguracja PDO z prawdziwego modułu [W]
Źródło: skan SDO węzła 86 w v1 (`katalog-rejestrow.csv`, wiersze `86,...`). Odczytano tylko pierwszy wpis mapowania (sub 1).

| Obiekt | Wartość | Znaczenie |
|---|---|---|
| `0x1018:2` Product Code | 65538 = `0x00010002` | identyfikator modułu |
| `0x1400` RPDO1 COB-ID | `0x256` | panel → BIG |
| `0x1600:1` | `0x62000108` | `0x6200:01`, 8 bit: wyjścia cyfrowe (bajt 0 ramki `0x256`) |
| `0x1401` RPDO2 COB-ID | `0x356` | panel → BIG |
| `0x1601:1` | `0x64110110` | `0x6411:01`, 16 bit: wyjście analogowe 1 (słowo 0 ramki `0x356`) |
| `0x1402`/`0x1403` | `0x456`/`0x556` | RPDO3/4 (mapowanie nieodczytane) |
| `0x1800` TPDO1 COB-ID | `0x1D6` | BIG → panel |
| `0x1A00:1` | `0x60000108` | `0x6000:01`, 8 bit: wejścia cyfrowe |
| `0x1801` TPDO2 COB-ID | `0x2D6` | BIG → panel |
| `0x1A01:1` | `0x64010110` | `0x6401:01`, 16 bit: wejście analogowe 1 |
| `0x1802`/`0x1803` | `0x3D6`/`0x4D6` | TPDO3/4 |
| `0x6000:01` | 0 | wejścia cyfrowe (przykład) |
| `0x6401:01` | 1348 | wejście analogowe 1 (przykład) |

Zgodność z naszą emulacją (PROTOKOL_CAN §7–§9):
- `0x256` = bity wyjść przekaźnikowych (`0x6200`) [W].
- `0x356` niesie u16 LE (w emulacji 719/729) = `0x6411:01` wyjście analogowe [W].
- `0x2D6` w0 = temperatura kotła = `0x6401:01` [W].
- Wartość 1348 po naszej kalibracji NTC (`docs/ntc_cal.json`: 1344 → 72,9 °C) daje ok. 72,8 °C, czyli wiarygodną temperaturę pracującego kotła [Ś].

Wniosek dla zamiennika: moduł BIG to standardowe urządzenie CiA 401 z COB-ID 0x200/0x300/0x400/0x500 + 0x56 (RPDO) i 0x180/0x280/0x380/0x480 + 0x56 (TPDO). Te same ramki może wysyłać nowy sterownik.

## 4. Rozbieżność do wyjaśnienia na magistrali [N]
Skan v1 odczytywał parametry typu u8 jako `256 + wartość` (np. `0x3708` = 269 dla 13 min; `0x226A` = 286 dla 30; także min/max z sub 3/4). Parametry u16 odczytywał bez dodatku (`0x216C` = 45, `0x3603` = 17). Kod serwera SDO FW2213 (`0x080200D0`, gałąź typu 1 → `0x0802019C`) zapisuje tylko bajt 4 i zeruje bajty 5–7. Emulator zwraca `42 6A 22 01 14 00 00 00`. Moduł v2 przy weryfikacji zapisu maskuje u8 do młodszego bajtu (`web.cpp`, `TT_U8 ? back & 0xFF`), co pośrednio potwierdza, że na prawdziwej magistrali bajt 5 bywa ≠ 0.

Hipotezy:
- inny węzeł też odpowiada na `0x604`;
- różnica w ścieżce nadawania;
- artefakt starego klienta v1.

Zamiennik i klienci mają czytać u8 jako `data[4]`. Rozstrzygnąć podsłuchem ramek `0x584` (bez zapisu).
