# Sprzęt panelu igneoTOUCH (z RE FW2213TK) — wyświetlacz, dotyk, pamięć, zegary

Pewność: **[W]** odczytane z kodu/rejestrów zapisanych przez firmware, **[Ś]** poszlaki, **[N]** hipoteza. Brak pomiaru na sprzęcie. Metody: dezasemblacja (adresy podane), zrzut rejestrów peryferiów po starcie w emulatorze (`/tmp` skrypty: LTDC/I2C/FMC/TIM odczytywane z mapowanej pamięci; **uwaga: zapisy RCC w emulatorze są częściowo gubione, więc taktowanie wzięte ze statycznej analizy kodu, nie z rejestrów**).

## 1. MCU i zegary [W]
- **STM32F429/F439** (2 MB flash, LTDC, FMC/SDRAM, DMA2D, CAN, I2C, SPI; piny LTDC_R6 na PA8 itp. pasują wyłącznie do F429/F439).
- `SystemInit`-like `0x08074608…`: **HSE 8 MHz**, PLL M=8, N=360, P=2 → **SYSCLK 180 MHz** (overdrive: `PWR_CR |= 0xC000`), PLLQ=7, **APB1 = /4 = 45 MHz**, **APB2 = /2 = 90 MHz**, Flash 5 WS + prefetch/cache (`FLASH_ACR=0x705`), VTOR=0x08010000 (obraz FW zaczyna się od 0x08010000, czyli za bootloaderem 64 KB).
- **Niezależne potwierdzenie CAN 125 kbit/s**: APB1 = 45 MHz zgadza się z prescalerem 36 i 10 tq/bit z `PROTOKOL_CAN.md` §1 (HSE=8 MHz jest teraz [W], nie założeniem).
- Zegar pikseli LTDC: `RCC_PLLSAIConfig(N=192, Q=4, R=4)` (`0x0806FE34`→`0x08028998`), `DCKCFGR.PLLSAIDIVR` = 1 (/4) (`0x0806FE3E`→`0x08028A5C`, rejestr 0x4002388C), PLLSAI włączony i czekanie na `PLLSAIRDY`. Wejście VCO = 8 MHz/8 = 1 MHz → 192 MHz /4 /4 = **12 MHz** [W].

## 2. Wyświetlacz [W]
Parametry z rejestrów LTDC zapisanych przez `0x0806FD78` (struktura inicjalizacji: HSW=0x28, VSH=9, AHBP=0x2B, AVBP=0x0B, AAW=0x20B, AAH=0x11B, TOTALW=0x21C, TOTALH=0x120):

| Parametr | Wartość |
|---|---|
| Rozdzielczość | **480 × 272** |
| Format warstwy 1 | **RGB565** (`L1PFCR=2`), stały alfa 0xFF, bez CLUT, pitch 960 B |
| Interfejs panelu | równoległy **RGB 18-bit (R2–R7, G2–G7, B2–B7)**, dithering LTDC włączony (`GCR.DEN`) |
| HSYNC / VSYNC / DE / PCLK | wszystkie **aktywny niski / zbocze nie odwrócone** (`GCR=0x10001`) |
| Poziomo | HSYNC 41, back porch 3, aktywne 480, front porch 17 (razem 541 pikseli) |
| Pionowo | VSYNC 10, back porch 2, aktywne 272, front porch 5 (razem 289 linii) |
| Zegar pikseli | 12 MHz → odświeżanie ≈ 12 000 000 / (541 × 289) ≈ **77 Hz** |
| Bufor ramki | **0xC0000000** (SDRAM), dwa bufory po 480×272×2 = 261 120 B (0xC0000000 / 0xC003FC00), `CFBAR` przełączany przez TouchGFX |
Mapa pinów LTDC (AF14, z `PINY.md`): PC6 HSYNC, PA4 VSYNC, PF10 DE, PG7 CLK; R2 PC10, R3 PB0 (AF9), R4 PA11, R5 PA12, R6 PA8, R7 PG6; G2 PA6, G3 PG10 (AF9), G4 PB10, G5 PB11, G6 PC7, G7 PD3; B2 PD6, B3 PG11, B4 PG12 (AF9), B5 PA3, B6 PB8, B7 PB9. Brak sterownika SPI/I2C panelu LCD w kodzie startowym (panel bez inicjalizacji komendami, [Ś]).

**Podświetlenie:** `TIM12_CH2` na **PB15** (AF9), PSC=45, ARR=1000 → ≈ 1,96 kHz, `CCR2` 0–300, czyli najwyżej 30 % wypełnienia; płynne rozjaśnianie, dotyk przywraca 300 (`0x08027EEA`, `0x08073096`) [W emulacja r.99; że to podświetlenie: Ś z zachowania]. Wcześniejszy opis „TIM1_CH2 na PA9” był błędny: to dioda LED (§5). Parametr jasności **nie występuje w rejestrze 655 parametrów** — jest lokalnym ustawieniem GUI (tekst „jasność=" ID 336, `TEKSTY_UI.tsv`) [Ś].

## 3. Pamięć zewnętrzna [W]
**SDRAM na FMC, bank 1 (SDNE0/SDCKE0)**: 16-bit (PD0,1,8,9,10,14,15; PE7–15), 12-bit adres wierszowy, 8-bit kolumnowy, 4 banki → **8 MB**, od 0xC0000000. `SDCR1=0x29D4` (CAS 3, SDCLK=HCLK/2 = 90 MHz, RPIPE 1), `SDTR1=0x01116361`, `SDRTR=0xAD4` (≈ 15,6 µs/wiersz), `LOAD MODE`: CAS 3, burst 1. Piny jak w układzie referencyjnym ST (PC0 SDNWE, PC2 SDNE0, PC3 SDCKE0, PG8 SDCLK, PG15 SDNCAS, PF11 SDNRAS, PG4/5 BA0/1, PE0/1 NBL0/1, A0–A11: PF0–5, PF12–15, PG0–1).
Pamięć trwała: **flash wewnętrzny** (parametry; funkcje `0x0801DB08`, `0x08024824…`) i **BKPSRAM** (obszar zachowywany po restarcie). RTC wewnętrzny (`0x08028D94…`), watchdog **IWDG** (`0x0804BAE0`).

## 4. Dotyk [W]
- Kontroler: **I2C1** (PB6 = SCL, PB7 = SDA, open-drain AF4), **100 kHz**, adres 7-bitowy **0x38** (bajt zapisu 0x70) → rodzina **FocalTech FT5x06/FT5336** (zgodna znaczeniem bitów zdarzeń) [W, kod `0x08072114`/`0x08072280`].
- Linie dodatkowe: **PC4** = wyjście (ustawiane na 1 po inicjalizacji — najpewniej RESET kontrolera [Ś]), **PC5** = wejście (INT — firmware go **nie używa**, kontroler jest **odpytywany** w pętli [W]). PB5: niski, pauza, wysoki zaraz po konfiguracji LTDC (`0x0806FEE2`) = najpewniej reset wyświetlacza [Ś]. PF6: wybór układu (CS) pamięci na SPI5, zwalniany po transferze DMA (`0x080709A6`) [W kod].
- Odczyt: transakcja *write 0x70, rejestr 0x03* → restart → *read 0x71, 4 bajty*. Bajty: `[0]` bity 7:6 = zdarzenie (**==2 „contact" = dotyk**; 0xC0 = brak), bity 5:0 = X(wysokie); `[1]` X(niskie); `[2]` bity 5:0 = Y(wysokie); `[3]` Y(niskie) [W, `0x08072240`]. Tylko pierwszy punkt dotyku (brak multi-touch).
- **Skalowanie na ekran** (`0x080759DC`): `x_ekr = (3750·x_raw + 5000)/10000` (≈ ×0,375), `y_ekr = (354·y_raw + 500)/1000` (≈ ×0,354). Czyli surowe współrzędne muszą obejmować **≈ 0…1280 (X) × 0…768 (Y)**; brak zamiany osi, brak kalibracji, brak odbicia [W]. Zdarzenie „brak dotyku" zlicza się do limitu 0x4E21 (≈ 20000 odczytów) → zdarzenie zwolnienia/bezczynność.

## 5. Inne piny/peryferia (znane / nieznane)
| Peryferium | Piny | Rola |
|---|---|---|
| CAN2 | PB12 RX, PB13 TX (AF9) | magistrala modułów (CAN1 nieużywany) |
| TIM2 CH1 | PA0 (AF1) | PWM dmuchawy (PSC 4, ARR 30000, zegar timera 90 MHz → ≈ 600 Hz) |
| TIM3, TIM1 | PC9 (TIM3_CH4), PA9 (TIM1_CH2), PA7 (TIM3_CH2) | PWM trzech diod LED stanu, ARR 100, jasność 0–100 zmieniana płynnie (`0x08070A60`, `0x08027F94`, `0x08028042`) [W emulacja r.99: piny i rejestry; Ś: że to diody LED, z zachowania: płynne ściemnianie i osobna tablica trzech wyjść]; kolory: tylko na płytce |
| TIM12 | PB15 (CH2) | podświetlenie, §2 |
| SPI5 | PF7/8/9 (AF5) | zewnętrzna pamięć czytana przez DMA porcjami do SDRAM (`0x08070960`), CS = PF6 [W kod] |
| GPIO PD11, PG2 (+PG3, PB14) | wyjścia pull-up | **piny diagnostyczne TouchGFX** (API `GPIO::set/clear/toggle(id)` @ `0x08066BFA/0x08066C12/0x08066C2A`, tablica {port,pin} @ RAM 0x2000108C) — nie funkcjonalne [Ś] |
| ADC (`0x0806FD78…`), DMA2/DMA2D | — | detektor płomienia, rysowanie |

## 6. Wnioski: wymiana panelu / dotyku
1. **Wymiana tylko dotyku (zalecane)**: moduł zgodny z FT5x06 pod adresem **0x38**, 100 kHz, rejestr 0x03 → zwraca X/Y w skali ≈ 1280×768 (inaczej ekran trzeba przeskalować **w module** — firmware nie ma kalibracji). Alternatywnie ESP32 jako **emulator slave I2C FT5x06** (adres 0x38, odpowiedź 4 B na odczyt od 0x03) — daje „dotyk" z sieci/aplikacji bez ruszania MCU.
2. **Wymiana wyświetlacza**: panel TFT 480×272 z **równoległym RGB 18-bit**, ujemne polaryzacje sygnałów sync/DE, taktowanie ≈ 12 MHz, porches jak w §2 (typowy panel 4,3" 480×272; tolerancja porches zwykle szeroka, **zweryfikować w nocie katalogowej**), podświetlenie sterowane PWM ≈ 2 kHz z PB15 (zasilanie LED zależne od panelu — sprzęt poza firmware, nieznany).
3. **Wymiana całego urządzenia** (ESP32 + CAN): sprzęt panelu nieistotny; potrzebny wyłącznie §3–§4 z `STEROWANIE_ZDALNE.md` (protokół CAN) i odtworzenie logiki.
4. Czego **nie wiemy**: zasilanie/dławik LED podświetlenia, kolory diod LED, dokładny typ i odwołania do wyprowadzeń złącza panelu/dotyku (wymaga oględzin płytki lub schematu).
