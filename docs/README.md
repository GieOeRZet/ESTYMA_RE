# ESTYMA_RE – indeks dokumentacji (CZYTAJ NAJPIERW)

Cel projektu: **pełny reverse engineering** firmware `FW2213TK` (panel/sterownik Estyma igneoTOUCH) tak, aby na jego podstawie dało się zbudować własny sterownik (z danych: sprzęt, protokół, logika, wzory, parametry). **Na razie NIE budujemy softu** – tylko analiza i dokumentacja. Nie dodawać niczego, o co użytkownik nie prosił.

## Szybki start dla nowej sesji
**Spis wszystkiego: `/TOC.md`** (pełny, z adnotacjami i sekcjami każdego dokumentu; generator `tools/gen_toc.py`). Graf wywołań kodu i dekompilacji: `graphify-out/` (TOC §3).
0. **Najpierw przeczytaj `SPECYFIKACJA_ZAMIENNIKA.md`** – skondensowana specyfikacja całej logiki (palnik, PID, dozowanie, pompy, CO, bufor, CWU, solar, paliwo, alarmy, wyjścia). Szczegóły i dowody: `LOGIKA_PALNIKA.md` (dziennik rund 1–89; tezy obalone: `AUDYT_SPOJNOSCI.md` §B), alarmy: `ALARMY.md` (tabela zbiorcza 72 kodów), CAN: `PROTOKOL_CAN.md`, parametry wg konfiguracji: `PARAMETRY_KONFIGURACJE.md`.
1. Plik: `docs/FW2213TK.bin` (sha256 `1d679d68…c5071`), surowy obraz Cortex-M4/Thumb-2, **baza 0x08010000** (offset pliku + 0x08010000). Bootloader (0x08000000–0xFFFF) poza plikiem.
2. Narzędzia: **`tools/README.md`** (indeks 146 skryptów). Rdzeń: `fwlib.py` (BASE, dis, func_start), `emu.py`/`boot.py`/`sched.py` (emulator Unicorn: `Sim().run_estyma(ticków)`, `inject`, `sdo_read/sdo_write`, ramki TX w `sm.frames`). **Nowe skrypty pisać na `tools/probe_base.py`** (klasa `Probe`: konfiguracja, temperatury w °C z właściwą krzywą NTC, heartbeat modułów, alarmy, wyjścia).
3. Emulacja: 1000 tików ≈ 1 s, logika 10 Hz, krok ≈ 0,14 s czasu rzeczywistego (runda 83). Przed `inject` zawsze `run_estyma(2000+)`. Haki pamięci Unicorn: **tylko wąskie zakresy** (szeroki zakres 0x20023F6A–0x200246CA i bloki IT psują emulację – runda 65); domyślnie hak kodu. Moduły CAN muszą nadawać heartbeat, inaczej logika nie czyta swoich parametrów.
4. Czujniki: wszystkie mają jedną krzywą NTC – `ntc2_cal.json` (`ntc_cal.json` poprawiony w r.96, ma te same wartości); filtr czujnika ok. 40 s do ustalenia.
5. Eksperymenty na maks. 3–4 procesach (`multiprocessing.Pool`), zawsze sprawdzać, czy proces naprawdę liczy.

## Opis obrazu i zasady od użytkownika (punkt odniesienia)
- Plik: surowy obraz, bez ELF/HEX, bez symboli; ARM Cortex-M, Thumb-2, little-endian; tablica wektorów od offsetu 0 (słowo 0 = SP, słowo 1 = Reset); adres w pamięci = offset + 0x08010000; wskaźniki w pliku są adresami w pamięci.
- Capstone: `Cs(CS_ARCH_ARM, CS_MODE_THUMB | CS_MODE_MCLASS)`, `skipdata=True`. Oryginał do odczytu: `analiza/FW2213TK_kopia.bin` (read-only; kopia w `docs/FW2213TK.bin`).
- Zasady: wyniki zapisywać z podaniem jak do nich doszedłem (adresy, instrukcje) i z poziomem pewności; własnych plików nie nazywać jak moduły standardowe; `python3 -I` nieobowiązkowe (użytkownik zezwolił na własny sposób pracy). Wspomniany `analiza/tools/bin_arm_dump.py` nie istnieje w repo (używamy `tools/cg.py`).

## Mapa dokumentów
| Plik | Zawartość | Pewność |
|---|---|---|
| `RAPORT_FW2213TK.md` | wstępny raport: baza, wektory, zegary, zadania RTOS, stringi, CRC | wysoka (stare części protokołu nieaktualne) |
| `PROTOKOL_CAN.md` | **protokół CAN**: 125 kbit/s, SDO węzeł 4 (0x604/0x584), RX/TX mapy, TPDO/RPDO, §7 mapa wyjść, §8–9 wejścia | patrz tagi [W]=zweryfikowane w emulatorze, [Ś]/[N]=hipotezy |
| `PARAMETRY.md`, `parametry.csv` | 655 parametrów z rejestru (id, nazwa, typ, min, max, domyślna, RW, adres RAM) | wysoka |
| `LOGIKA_PALNIKA.md` | obiekt palnika 0x20020C4C, maszyna stanów, BKPSRAM, otwarte kwestie | średnia, w toku |
| `tx_profile.md` | okresowy profil TX panelu | średnia |
| `napisy.tsv` | 962 stringi z adresami | wysoka |
| `PINY.md` | mapa pinów MCU z konfiguracji GPIO (AF, kierunki) | wysoka konfiguracja, średnia nazwy sygnałów |
| `KATALOG_FUNKCJI.tsv`, `PERYFERIA.md` | statyczny katalog 1353 funkcji (rozmiar, callees, stringi, peryferia) i mapa peryferiów | wysoka (statyczna) |
| `ANALIZA_FUNKCJI.md` | pseudokod odtworzony: krzywa grzewcza CO, biblioteka pomocnicza | wysoka/średnia |
| `FUNKCJE.md`, `func_param_xref.json` | katalog funkcji: które parametry czyta/zapisuje (z emulacji) | wysoka co do dostępu, niepełna |
| `SPECYFIKACJA_ZAMIENNIKA.md` | **specyfikacja zamiennika – punkt wejścia** |
| `AUDYT_SPOJNOSCI.md` | audyt sprzeczności między dokumentami (runda 89): rozstrzygnięcia, tezy obalone, otwarte |
| `PSEUDOKOD_STEROWNIKA.md` | pseudokod całego sterownika w kolejności pętli 10 Hz | [W]/[Ś] w tekście | [W]/[Ś]/[N] w tekście |
| `ALARMY.md` | tabela zbiorcza 72 alarmów (warunek, kasowanie, reakcja) | wysoka |
| `PARAMETRY_KONFIGURACJE.md`, `param_reads/` | które parametry są czytane w której konfiguracji | wysoka |
| `dmuchawa_triak_tabele.csv` | tabele triaka dmuchawy (typ 0x3712) | wysoka |
| `*_raw.json`, `sdo_scan.csv`, `rx_fuzz.json`, `ntc_cal.json`, `ntc2_cal.json` | surowe wyniki eksperymentów (patrz skrypty o tej samej nazwie w `tools/`) | dane |

## Wyniki w skrócie [wszystko z analizy statycznej + emulacji, NIE ze sprzętu]
- Obraz: STM32F4 (LTDC/DMA2D), TouchGFX + FreeRTOS, taski GUI/Estyma/CanRx/CanTx.
- Komunikacja wyłącznie CAN2, 125 kbit/s (potwierdzone przez użytkownika z dokumentacji producenta). Panel = serwer SDO węzła 4; moduły (CAN IO/MINI/BIG, lambda, gateway…) przez PDO.
- Panel zawiera **pełną logikę kotła** (palnik, podajniki, PID, obiegi CO/CWU, kaskada…) – 655 parametrów.
- Wejścia TPDO i wyjścia RPDO zmapowane (PROTOKOL_CAN §7–§9b); logika palnika, kotła, obiegów CO, bufora, CWU, solara, paliwa, kaskady i alarmów rozpracowana i potwierdzona w emulacji – stan i luki: `SPECYFIKACJA_ZAMIENNIKA.md` §10.

## Jak odtwarzać kluczowe wyniki
- parametry: `tools/params_live.py`; skan SDO: `tools/sdo_scan.py`; profil TX: `tools/tx_profile.py`; wejścia: `tools/chan_sweep.py`; wyjścia: `tools/io_map_par.py`, `tools/tpdo_inject.py`; palnik: `tools/burn_*.py`; kalibracja NTC: `tools/ntc_cal.py`; mapa funkcja→parametr: `tools/func_xref.py`.

## Zakres „do zrobienia” (pełny RE)
1. Katalog funkcji (nazwy z parametrów/stringów), 2. wzory i regulatory (PID, krzywe grzewcze, przeliczenia NTC/lambda), 3. maszyna stanów palnika i źródła żądania pracy, 4. pełna mapa wejść/wyjść modułów, 5. peryferia sprzętowe (GPIO/SPI/I2C/ADC/RTC/FMC), 6. harmonogramy/RTC, 7. alarmy/błędy.

## Poza zakresem (nie zlecone)
`esp32/estyma_gateway/` – szkic firmware ESP32 powstał z mojej inicjatywy; **nie rozwijać dopóki użytkownik o to nie poprosi**.


## Dekompilacja Ghidra
- `docs/dekompilacja/FW2213TK_ghidra.c` – dekompilacja 2555/2557 funkcji (Ghidra 11.4, autogenerowana, nazwy tylko z `docs/nazwy_funkcji.tsv`; pewność: surowy wynik dekompilatora, wymaga ręcznej weryfikacji).
- `docs/nazwy_funkcji.tsv` – nazwy funkcji (W=wysoka, S=średnia pewność).
- `tools/ghidra/` – skrypty i README odtwarzające proces.
