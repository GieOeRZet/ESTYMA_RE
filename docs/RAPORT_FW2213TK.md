# Analiza firmware FW2213TK (Estyma igneoTOUCH, HMI sterownika kotła)
> **Uwaga:** ten raport jest wstępny. Aktualna specyfikacja protokołu: `PROTOKOL_CAN.md` (CANopen SDO węzeł 4, 125 kbit/s potwierdzone przez użytkownika), logika: `LOGIKA_PALNIKA.md`.
>
> Znaki [N] poniżej to stan z początku projektu; zadania, kolejki CAN, piny CAN2 (PB12/PB13) i rejestr parametrów rozstrzygnęły późniejsze rundy (`OPIS_FUNKCJI.md`, `SPRZET_PANELU.md`, `PROTOKOL_CAN.md`).

Plik: `analiza/FW2213TK_kopia.bin` (kopia, tylko do odczytu, `chmod a-w`)
SHA-256: `1d679d6810cfb44a4c1d862d67552b7220f3edeb3a2807f3067d46185d0c5071` (zgodne z podanym)
Rozmiar: 2 031 616 B (0x1F0000). Narzędzia: Python 3 + capstone 5.0.7 (`tools/`).

Skala pewności: **[W]** wysoka (twardy dowód), **[Ś]** średnia (spójne poszlaki), **[N]** niska (hipoteza).

## 1. Najważniejsze wnioski

| Fakt | Dowód | Pewność |
|---|---|---|
| Rdzeń Cortex-M4F, Thumb-2, LE | wektory + CPACR\|=0xF00000 (włączenie FPU) w SystemInit @0x08074518 | W |
| **Baza obrazu = 0x08010000** (plik off 0 ↔ 0x08010000), koniec 0x08200000 | (a) PendSV: `mrs r0,psp` w pliku @0x58118 ↔ wektor PendSV 0x08068119; (b) SystemInit zapisuje SCB->VTOR = 0x08010000 (literal @0x08074620, zapis do 0xE000ED08); (c) po korekcie bazy wskaźniki do napisów zaczynają się zgadzać | W |
| Bootloader (0x08000000–0x0800FFFF) **nie** jest w pliku | baza 0x08010000 | W |
| MCU: rodzina STM32F4 z LTDC + DMA2D + 2 MB flash (F429/F439/F469) | wektory IRQ 88/90 (LTDC, DMA2D) obsługiwane własnymi handlerami; CAN2; FMC; koniec flash 0x08200000 | Ś (dokładny typ nieustalony) |
| Taktowanie 180 MHz (przy HSE = 8 MHz) | PLLCFGR = 0x07405A08 (literal @0x08074614): M=8, N=360, P=/2, Q=7, źródło HSE; FLASH_ACR = 0x705 (5 WS + cache + prefetch); APB1 /4, APB2 /2 (CFGR\|=0x1400, 0x8000) | Ś (częstotliwość kwarcu to założenie) |
| Narzędzia: IAR, Cortex-M4F, **TouchGFX** | ścieżki `…\touchgfx\build_conf\core\cortex_m4f\IAR\…`, asserty TouchGFX | W |
| Projekt: `C:\Estyma\igneoTOUCH\app\nasze\igneoTFT\…` (target `Estyma\HMITFT`) | ciągi ścieżek @0x08079130…0x0807e24c | W |
| RTOS typu FreeRTOS | SVC/PendSV/SysTick (0x08068175/0x08068119/0x08067ff3), `xQueueGenericCreate`-podobna funkcja @0x080671a4 (len=100, size=20), napis ` IDLE` @0x08077d53 | Ś |
| Integralność: trailer = CRC32 | STM32 HW CRC (poly 0x04C11DB7, init 0xFFFFFFFF, słowa LE, bez odbicia) po bajtach 0..0x1EFFFB = **0x2D4F9637** = słowo @0x081FFFFC (plik 0x1EFFFC). `tools/verify_crc.py` → OK | W |
| Ostatni zajęty bajt przed trailerem | 0x1DE773 (adres 0x081EE773); 0x1DE774–0x1EFFFB = 0xFF | W |

## 2. Mapa pamięci (adresy z bazą 0x08010000)

Entropia blokami 64 KB (`analiza` – własny skrypt, wyniki jakościowe):
- 0x08010000–0x080BFFFF (plik 0x00000–0xAFFFF): kod + stałe, entropia 5.7–6.9 → głównie kod [Ś].
- ok. 0x08079000–0x0807FFFF: napisy asercji TouchGFX/ścieżki, tablice presenterów/ekranów [W].
- 0x08080000–0x0809FFFF: dużo 0x00/0xFF, niska entropia → tablice/bitmapy [N].
- 0x08034C00 i okolice: pula napisów nazw parametrów (patrz §4); tuż przed nią (0x08034A00–0x08034BFF) dane czcionki/bitmap (anty-aliasing 4 bpp) [Ś].
- 0x081FFFFC: CRC32 obrazu [W].

## 3. Tablica wektorów (plik 0x00, adres 0x08010000)

Odczytano z `tools` (słowa LE). Wartość SP: **0x20013F28** (RAM od 0x20000000, szczyt stosu początkowego) [W].
Reset = **0x080A3209** (kod @0x080A3208: `ldr r0,[pc,#4]; blx r0; ldr r0,[pc,#4]; bx r0` → wywołanie **SystemInit 0x08074519**, potem **__main 0x080A4645** — wzorzec IAR) [W].
Domyślne handlery: stuby 4-bajtowe 0x080A5985, 0x080A5989 … 0x080A5AED (kroki +4; NMI, HardFault, … i większość IRQ). Własne handlery:

| Wektor | Handler | Uwaga |
|---|---|---|
| SVC | 0x08068175 | FreeRTOS-like [Ś] |
| PendSV | 0x08068119 | `mrs r0,psp` w 0x08068118 [W] |
| SysTick | 0x08067FF3 | [Ś] |
| IRQ59 DMA2_Stream3 | 0x08070961 | [Ś] (numeracja wg STM32F429) |
| IRQ64 CAN2_RX0 | 0x0807F9F9 | [Ś] |
| IRQ88 LTDC | 0x0807499B | [Ś] |
| IRQ90 DMA2D | 0x080749EB | [Ś] |

Tablica kończy się po IRQ90 (107 słów); dalej zaczyna się kod. HardFault itp. = pętle `b .` (stuby) [Ś].
CAN1 nie ma własnych handlerów IRQ — komunikacja CAN idzie przez **CAN2** [Ś].

## 4. Parametry sterownika (baza wiedzy o protokole/UI)

Duża funkcja inicjalizująca (okolice 0x08011B00–0x0801D700) wywołuje **448 razy** `0x0802143C` (rejestracja parametru: r1 = ID, r2 = wskaźnik pola, stos = zakres/typ, nazwa jako literał) — wzorzec: `movw r1,#ID … bl 0x0802143c`.
Funkcja 0x0802143C: liniowe wyszukiwanie ID w tablicy o kroku 0x2C bajtów (porównania `ldrh [r0],[r0,#0x2c],…`) [Ś].
Wynik ekstrakcji (`tools/regparams.py`): `docs/parametry_rejestracja.csv` — 448 wywołań, 397 z ID, 418 z nazwą (reszta: nazwa przekazywana inaczej / ID <256 w innym kodowaniu — [N], nie domknięte).
Przykłady (pewność wysoka dla pary ID↔nazwa, bo literał w tym samym bloku, ale zdarzają się przesunięcia o 1 wywołanie, [Ś]): 0x2001 „Boiler temp[dC]”, 0x2002 „Boiler program”, 0x2005 „Boiler on/off”, 0x2207 „Boiler minimal pump temperature”, 0x215F „Outside temperature”.
Pula nazw: 0x08034C00… (np. „Language” @0x08034C00 – jedyne odwołanie literałem @0x08012C4C).
Pełny katalog napisów: `docs/napisy.tsv` (962 pozycje, adres + offset w pliku).

### Moduły i modele (ciągi)
- Moduły magistrali: SLAVE 1–3, RADIO GATEWAY, CAN IO BIG, CAN IO 0–7, CAN IO MINI 0–7, CAN GATEWAY 0–7, MODUL LAMBDA, IO BOARD PRO, FLOWMETER 1–2, VIDE GSM / NET / NET WIFI / ROOM 1–4 (tablica @0x0801FB4C–0x0801FD70) [W].
- Modele kotłów (@0x0802453E–0x080246EC): Bio Compact 10/18 kW; Draco Bio Compact FBII 12/18, FII 23; Draco Bio 12–75 kW; Draco Bio D 15–50; Tytan Bio 20/25/30; Draco Duo Eco 16/30; Draco Bio Lux 15/22/30 [W].
- Alarmy: „Alarm register/date timestamp/confirm timestamp/next index”, „Request reset alarm memory” (@0x0801D82C…).

## 5. Zadania RTOS i CAN

- Nazwy zadań @0x08072EBC: `GUITask`, `EstymaTask`, `CanRxTask`, `CanTxTask`. Tablica adresów @0x08072EB0: 0x08072C95, 0x0807E94D, 0x080754A9 (wejścia zadań, przypisanie do nazw: [N]).
- Funkcje 0x0807E94C i 0x080754A8 tworzą kolejkę 100×20 B (`bl 0x080671A4(100,20,0)`) – zapewne kolejki CAN RX/TX [N].
- Inicjalizacja CAN2 @~0x08070BD0–0x08070C98: baza 0x40006800, filtry nr 14 i 15–27, prescaler 0x24 = 36, BS1 = 5 tq (kod 4), BS2 = 4 tq (kod 3), 10 tq/bit; przy APB1 = 45 MHz → **125 kbit/s** (porównanie `cmp r5,#0x7d` = 125 potwierdza argument prędkości) [Ś]. Layout pól jak `CAN_InitTypeDef` z StdPeriph [Ś].
- Piny: GPIOB (0x40020400) skonfigurowane w tej samej funkcji (CAN2 na PB5/PB6 lub PB12/PB13 – nie rozstrzygnięto) [N].

## 6. Taktowanie (SystemInit 0x08074518)
HSEON → czekanie na HSERDY (pętla do 0x500) → PWR (VOS) → PLL (wyżej) → FLASH_ACR=0x705 → SW=PLL (czekanie na SWS=2) → VTOR=0x08010000. Reset-wartość PLLCFGR 0x24003010 zapisywana na początku (nie mylić z końcową) [W].

## 7. Czego nie zrobiono / otwarte
- Dokładny wariant MCU (F429 vs F469) – brak jednoznacznego dowodu.
- Mapowanie PIN/peryferiów (UART do Wi-Fi/GSM, SDRAM/FMC) – liczniki literałów 0x40000000 i 0xA0000000 są podejrzane (fałszywe trafienia), nieużyte.
- Format ramek CAN, znaczenie pól struktury parametru (typ/zakres) – wymaga dekodowania stosu argumentów `0x0802143C`.
- Układ ekranów TouchGFX (tablice presenterów @0x08075DF6–0x08078F4C).

## 8. Odtwarzalność
```
python3 tools/verify_crc.py                      # CRC trailera
python3 tools/gen_strings.py                     # docs/napisy.tsv
python3 -c "import sys;sys.path.insert(0,'tools');import regparams as R;R.to_csv(0x0802143c,'docs/parametry_rejestracja.csv')"
```
Biblioteka `tools/fwlib.py` (BASE=0x08010000, `u32`, `cstr`, `refs_to`, `dis`).
