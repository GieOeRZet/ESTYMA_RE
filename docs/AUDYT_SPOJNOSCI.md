# Audyt spójności dokumentacji (runda 89, 2026-12-16)

Zakres: `SPECYFIKACJA_ZAMIENNIKA.md` (SPEC), `PSEUDOKOD_STEROWNIKA.md` (PSEUDO), `LOGIKA_PALNIKA.md` (LOGIKA, dziennik rund 1–88), `SPECYFIKACJA_STEROWANIA.md`, `REGULATORY_PID.md`, `ALARMY.md`.
Metoda: porównanie twierdzeń między dokumentami. Każdą sprzeczność rozstrzygam kodem (adres instrukcji), a gdy kod nie wystarcza, oznaczam ją jako otwartą.

**Zasada od tej rundy:** źródłem prawdy są **SPEC + PSEUDO**. LOGIKA to dziennik dochodzenia (dowody, historia) i może zawierać tezy już obalone, oznaczone niżej. `SPECYFIKACJA_STEROWANIA.md` jest nieaktualna (rundy ≤ 30).

## A. Sprzeczności rozstrzygnięte i poprawione w SPEC/PSEUDO

| # | Twierdzenie | Sprzeczne z | Rozstrzygnięcie (dowód) |
|---|---|---|---|
| A1 | SPEC/PSEUDO: stan 2 pellet „60 s → 5” (stała) | LOGIKA r.36 (0x2290 bez wpływu na **drewno**); real kocioł 0x2290 = 2 min | Handler pellet `0x08063C04`: koniec, gdy licznik ≥ **0x2290 · 600** tików (`0x08063C4C ldrb [BO+0x10E]`, `smulbb 0x258`). 60 s to tylko domyślne 0x2290 = 1. U użytkownika 120 s. [W kod] |
| A2 | SPEC/PSEUDO: w stanie 2 „moc 30 %”, bez dozowania | kod `0x08063C04` | W stanie 2 **jest dozowanie**: zasobnik ON1 = 0x2257 · **0x299A** (Incandescing fuel, 20 %) / 100, palnik ON2 = ON1 · 0x370B / 100, w cyklu BO+0x270; dmuchawa 0x3704. Moc 30 % to tylko wskaźnik 0x4005 (bufor 20 próbek zablokowany na 30). [W kod] |
| A3 | SPEC/PSEUDO: stan 1 „płomień potwierdzony → 2” | kod `0x080634FE` | Detektor jest pytany dopiero po **0x370C · 600** tików (Min fire up time, domyślnie 1 min, `0x0806360C`). Wcześniejszy płomień nie skraca stanu 1. [W kod] |
| A4 | SPEC/PSEUDO: stan 1 „dawka wstępna 0x2256 (15 s)” | kod `0x08063546..0x080635A4` | Dawka zależy od numeru próby: 1 → 0x2256 · 10 tików, 2 → ½, 3 → ⅓ (podajnik zasobnika, wyjście BO+0x10). Podajnik palnika (BO+0x30) od tiku 20 przez 0x2256 · 10 + 200 tików. Zapalarka ON w tiku 5. Dmuchawa 0x2289: w 1. próbie po 0x370D · 10 tików (podgrzew), w kolejnych od tiku 10. [W kod] |
| A5 | LOGIKA r.38: nieudane rozpalanie „1 → 7 → 6 → 0 → nowa próba” | LOGIKA r.39 (emulacja naturalna: 7 → 1 → 7 (40 s) → 1) | Prawdziwa jest r.39. W stanie 7 przejście do 6 wymaga płomienia **przy liczniku prób = 0** (`0x08063456..0x08063462`), a przy ponownej próbie licznik > 0. Sekwencja z r.38 to artefakt wymuszania flagi `BO+0x1DB` pokiem. Ponowna próba: czyszczenie bez ruchów rusztu, dmuchawa 0x2289, ~40 s. [W kod + emulacja] |
| A6 | PSEUDO §3: blokada „alarm in {4, 6, 51, 200, 201}”; PSEUDO §14 / SPEC §9: „4, 6, 51, 131, 139, 140, 201” | ALARMY (200 nigdy niezgłaszany) | Oba mechanizmy istnieją. (a) Pętla `0x08062C00..C2A` testuje 4, 6, 51, 200, 201; kod 200 jest w zbiorze, ale FW2213 go nie zgłasza. (b) Palnik sam przechodzi do 10 przy 131, 139, 140. W SPEC/PSEUDO teraz jedna, połączona lista. [W kod] |
| A7 | SPEC: brak zachowania po zaniku zasilania | LOGIKA (zimny start → 6), `0x08063FC2` | Przy starcie stan odtwarzany z BKPSRAM (`[BO+0x1A8]`). Flaga zapisu = 0 daje stan **6** (zachowawcze wygaszanie po zaniku zasilania). Dopisane do SPEC §3a i PSEUDO. [W kod] |
| A8 | SPEC §3b drewno: „2 (180 s) → 5” | Ghidra/r.46 (`0x08063026`) | 2 → 5 po 1800 tikach **i** płomieniu. Bez płomienia stan 2 trwa do 18000 tików (30 min), potem alarm 140. [W kod + emulacja r.46] |
| A9 | SPEC nagłówek: „Zebrane z LOGIKA (rundy 1–57)” | stan faktyczny (rundy 1–89) | Poprawione. |
| A10 | SPEC §5/§9a: „ON2 = 4×ON1” | real kocioł 0x370B = 150 % | 4× to tylko preset 180 (0x370B = 400). Wzór ogólny ON2 = ON1 · 0x370B / 100. Poprawione w §9a. |

## B. Tezy obalone w LOGIKA (dziennik), nie korzystać

| Sekcja LOGIKA | Teza | Zastąpiona przez |
|---|---|---|
| „KOREKTA NAZW STANÓW” r.5 | 1 → 2 po stałym timeoucie 10 min; stan 2 trwa do zdjęcia żądania | r.39 (pellet: 1 → 2 po płomieniu, 600 s to limit próby) i A1. Pomiary r.4–13 były na **drewnie** (harness pisał 0x299F = 1, r.87). |
| „Stan 7 … martwe etykiety” r.5/8, „Czyszczenie siedzi w stanie 1” r.14 | stany 6 i 7 nie są ustawiane; czyszczenie to podfaza stanu 1 | r.37 (zapisy 6 i 7 istnieją) i r.88 (stan 7 `0x080633C6`). Kod z r.14 (`0x0806340A..0x080634FA`) to handler stanu 7, nie ogon rozpalania. |
| „Wyjście z modulacji” r.6, tabela „Cykl 0→1→2→5→8→0” r.10, r.12–13 | gaszenie 5 → 8 → 0; normalna praca 5 ⇄ 8 | Dotyczy **drewna**. Pellet: mode 2 → 8 → (po 0x3715) 6 → 0; mode 1 → 6 (r.40, r.87). |
| r.10 wiersz 1→2 | „zawsze timeout 6001 tików, niezależnie od płomienia” | drewno: tak; pellet: A3 |
| r.36 opis stanu 8 | „podajnik palnika ON = MaxFeeding · PausePower / 100, magazynu ON · 0x370B / 100” | r.87: zasobnik ON = 2 · 0x2257 · 0x3716 / 100, palnik ON · 0x370B / 100 (nazwy wyjść były zamienione) |
| r.37 opis stanu 6 | „po 600 tikach dmuchawa 100 %” | r.87: 600 tików **bez płomienia**, liczone po oknie 120 s |
| r.38 | sekwencja 1 → 7 → 6 → 0 | A5 |
| „Detektor płomienia i rozpalanie” | „po 0x1771 wywołań → 0x1DB, próba ≥ 3 → alarm 0x8B” | zgodne z kodem, dokładne czasy w A3/A4 |
| r.8 | 0x2999 „Burner max continuous work time” odrzucony | parametr **jest czytany** w `0x08062C9A` (porównanie licznika z 60 · 0x2999), skutek nieustalony (C2) |

`SPECYFIKACJA_STEROWANIA.md` (indeks z procentami, rundy ≤ 30): nieaktualny w całości, np. „stany 3/4/6/7/9 nie ustawiane w kodzie”. Dopisany baner.

## C. Otwarte kwestie z pierwszego audytu – domknięte kodem (runda 89b)

| # | Kwestia | Rozstrzygnięcie [W kod] |
|---|---|---|
| C1 | Drewno, wyjście ze stanu 8 | Handler drewna `0x08062F20` (tabela skoków stanów odczytana z binarki). Stan 5: mode 0 → 0, mode 1/2 → 8, mode 3 → zostaje (przy fladze błędu 0x15A = 1 → 0). Stan 8 (`0x08063174`): mode 2 → zostaje (dmuchawa BO+0x1CA, **bez timera** – 0x3715/0x3716 działają tylko w pellecie `0x08063B42`), mode 3 → 5, mode 0/1 → reset do 0 (`0x08063690`). Zgodne z r.6, r.13 i r.43; wcześniejsza sprzeczność wynikała z różnych wartości `mode` w tych testach. SPEC §3b poprawiona (dotąd przypisywała drewnu pauzę 0x3715/0x3716). |
| C2 | 0x2999 „Burner max continuous work time [h]” | **Limit pracy ciągłej, tylko pellet** (`0x08062C5A..CBA`). Licznik minut BO+0x13E rośnie co 600 tików w stanie 5, zeruje się w stanach 0 i 9, w pozostałych trzyma wartość. Flaga BO+0x140 = (60·0x2999 < licznik). Przy fladze i mode ≠ 1 stany 5 i 8 przechodzą do **6 (wygaszanie)**, potem 0 → 7 → 1: wymuszony restart z czyszczeniem co 0x2999 h modulacji (u użytkownika 3 h; preset 4 h tam, gdzie jest). BO+0x144 = 60·0x2999 − licznik = parametr **0x3711 „Time to grate cleaning [min]”** (tylko odczyt). Dawniej uznany za nieużywany (r.8, r.87) – błąd. |
| C3 | Pola BO+0x269 i BO+0x285 | **BO+0x285 = (0x3003 ≠ 0)** (`0x08062C56`). W stanie 7: gdy ≠ 0 – bez ruchów rusztu, koniec po 101 tikach (~10 s); gdy = 0 – ruchy czyszczące (patrz A1/A11). **BO+0x269** jest tylko zerowane (`0x08063674`, `0x0806385C`, `0x0806394A`, `0x08063AD4`, `0x08063C24`) – martwe, dmuchawa 100 % w stanie 7 zależy faktycznie tylko od BO+0x268 (próby) = 0. |
| C4 | 0x2273 „Burner blower correction” | Dodawana do wyniku krzywej dmuchawy: `clamp(krzywa(moc) + 0x2273 + BO+0x156, 1, 100)` (`0x08063F24`). s16, −10…+40, domyślnie 0 (stąd zgodność pomiarów presetu 180). **U użytkownika +18 pkt**: krzywa 35/43/50/57/65 daje faktycznie 53/61/68/75/83 %. BO+0x156 to korekta chwilowa zerowana przy wejściu w stany (źródło: `0x08026430`) [N]. |
| C5 | Efekt 0x2151 w stanie 7 | Warunek (okno ciszy ∧ 0x2151 ≠ 0) blokuje tylko ruchy z pętli (od tiku 101). Ruch na **wejściu** do stanu 7 (`0x0806441E`) nie podlega 0x2151 i trwa ~232 s (120 s w każdą stronę) – to są ruchy widoczne w emulacji r.87 (0/112/232 s). Pełny efekt: 0x2151 usuwa ruchy dodatkowe (0x2258 − 1), nie pierwszy. [Ś] |

Nowe sprzeczności wykryte przy domykaniu (poprawione w SPEC/PSEUDO):

| # | Twierdzenie | Rozstrzygnięcie |
|---|---|---|
| A11 | „Stan 7 trwa ~380 s” (SPEC, PSEUDO, r.39–41) | Dotyczy tylko `0x3003` = 0 (domyślne; pomiary r.39–41 na domyślnych). **Przy `0x3003` ≠ 0 (preset 180: 50; użytkownik: 200) stan 7 trwa ~10 s.** |
| A12 | SPEC §3b: drewno „pauza 0x3715/0x3716” w stanie 8 | Tylko pellet (patrz C1). |
| A13 | SPEC §6: dmuchawa = sama krzywa | Plus korekta 0x2273 (patrz C4). |

Nadal otwarte (kod nie rozstrzyga bez dalszej pracy):

| # | Kwestia | Jak domknąć |
|---|---|---|
| C6 (**ZAMKNIĘTE r.90**: `0x08026430` = regulator lambda, zob. PSEUDOKOD, sekcja „Regulacja lambda”; warunek `[BO+0x1A4+0x22]` = `0x362B`, r.99) | Źródło korekty chwilowej BO+0x156 (`0x08026430`, wołane w `0x080639E4`) i warunek `[BO+0x1A4+0x22] ∈ {0,1}` w `0x08063F24` | przeczytać `0x08026430` i konstruktor obiektu BO+0x1A4 |
| C7 (**ZAMKNIĘTE r.93**) | Czy `0x0806441E` sam sprawdza okno ciszy | **Nie.** Funkcja sprawdza tylko pole trybu [+0xA] = 1 i żądanie [+6] ([W kod]). Wywołujący na wejściu stanu 7 sprawdza BO+0x285 = 0, BO+0xBE = 1 i BO+0xBA ≠ 0, też bez okna ciszy i `0x2151`. Przy `0x3003` ≠ 0 (kocioł użytkownika: 200) tego ruchu nie ma. |

## D. Sprawdzone, bez sprzeczności

- Pompa kotła ON ≥ 0x2207 − 10, OFF < 0x2207 − 12 (wygląda dziwnie, ale tak jest w kodzie: `0x08068CAC sub #0xa`, `0x08068CB8 subs #0xc`).
- PID (SPEC §4 = PSEUDO §4 = REGULATORY_PID r.28–31), dozowanie (§5 = r.49), dmuchawa (§6 = r.48), mode (§2 = r.45), stan 6 (r.87), stan 8 pellet (r.87), alarm 203 (ALARMY = PSEUDO: tlen < 5,0 %, 9001 tików ≈ 15 min).
- Wartości parametrów w SPEC/PSEUDO kontra `parametry.csv` i presety: `tools/doc_consistency.py` (r.87), bez rozbieżności.

- r.91: luki palnika/kotła (`0x2153`, `0x2272`/`0x2292`, `0x2253`, `0x374D`, `0x3123`–`0x3126`, `0x3602`, `0x3606`, `0x4008`, `0x2006`, `0x4006`, `0x226D`, `0x216A`, `0x299E`, krzywa spalin) opisane w PSEUDOKOD „Uzupełnienia palnika/kotła”; tryby `0x299E` i `[fp+1]` w `0x2006` [Ś].

## Runda 92 – luki parametrów
65 parametrów czytanych a nieopisanych dopisano w `PSEUDOKOD_STEROWNIKA.md` §17 (instancje obiegów CO, stany pomp/mieszaczy, kaskada, sterownik dmuchawy, przegląd/alarm 52, pamięć alarmów). Macierz: luk 0. **Pewność:** część wpisów to [Ś]/[N] (znaczenie pól kaskady, jednostka liczników, `0x3001`, `0x3120`, `0x3629`, `0x22D1`) – to „opisane”, nie „zweryfikowane”; do potwierdzenia ze sprzętem.

## Runda 93 – korekta rundy 92
Runda 92 oznaczyła część wpisów §17 jako [W] bez przeczytania kodu. Po sprawdzeniu poprawione: `0x216F` (mieszacz powrotu, nie CO1), `0x2164` (ważność prognozy, nie czujnik radiowy), `0x0005` (wygaszanie żądania, nie reset), `0x22D1`/`0x2214` (źródło 0 = kocioł, 1 = bufor, po restarcie), `0x3500`/`0x350B`/`0x3629` (wybór obiektów w konstruktorze), kaskada (warunek temperatury góry bufora, zachowanie liczników). Potwierdzone bez zmian: `0x300D`. „Luk 0” w macierzy oznacza tylko, że parametr jest **wymieniony**; dowody sprawdza `tools/re_auto.py` (`docs/auto/AUDYT_W.md`).

## Runda 94 – automat RE
`tools/dyn_cov.py` + `tools/re_auto.py`. Wykryte i poprawione: 507 funkcji ukrytych w bloku oznaczonym jako dane (magazyn paliwa, czyszczenie wymiennika), funkcje pocięte na tablicach skoków, brakujące adresy przy wpisach [W]. Wynik: 438/438 par [W]–parametr ma dostęp w kodzie (3 potwierdzone ręcznie), każde wyjście ma logikę. Audyt potwierdza **dostęp do parametru**, nie treść zdania. Kolejka żywych funkcji opisana w `OPIS_FUNKCJI.md`. Otwarte bez sprzętu: funkcje bez dowodu użycia (`auto/KOLEJKA.md`), znaczenie `0x373C..0x3746`.

## Runda 95 – domknięcie spisu funkcji
Opisane pozostałe 240 funkcji (start, sterowniki, GUI, stałe). Poprawione stare opisy planisty: `0x0801D9EE` = brzęczyk, `0x0801DC6C` = heartbeat panelu 0x704, `0x0801DABA` ×61 = wyjścia dwustanowe z trybem testu (nie timery). Nowe: watchdog ok. 8 s.

## Runda 96 – sprawdzenie treści opisów w emulatorze
Narzędzie `tools/verify_dyn.py`, wyniki `docs/WERYFIKACJA_EMULACJA.md`. Poprawione błędy:

| Było | Jest |
|---|---|
| kocioł i podajnik mają osobną krzywą NTC (`ntc_cal.json`) | jedna krzywa dla wszystkich czujników (`ntc2_cal.json`); stara zawyżała nawet o 18 °C, bo mierzono przed ustaleniem filtra |
| alarmy 2 i 5: kocioł wraca sam po ostygnięciu | czeka na potwierdzenie użytkownika (alarm 2 zmierzony, 5 z kodu) |
| alarm 51 wymaga potwierdzenia | palnik rusza sam po uzupełnieniu paliwa |
| pompa kotła zawsze ON od 35 °C | 35/33 °C tylko przy pracującym palniku; przy stojącym 45/44 °C i tylko gdy odbiornik pobiera |
| pompa CWU: tylko różnica 5 °C | dodatkowo kocioł ≥ `0x2207` (45 °C), OFF < 44 °C |
| ćwiczenie pomp co 5 dni przez 51 s | po 12 h postoju przez 5,1 s |
| kocioł liczy co 10 przebiegów, alarm 53 z nieokreślonym czasem | kocioł liczy co 100 ms, alarm 53 po 30 s |
| korekta lambda co 3 s | co 30 s; dopisane trzy warunki ważności pomiaru |
| lambda bez ważnego pomiaru: zachowanie nieznane | korekta rośnie do +15 (błąd oryginału, nie powielać) |
| krzywa dmuchawy z mocy zadanej | z mocy zmierzonej `0x4005` |
| alarm 110 kasowany po ok. 10 s | do 1 s |
| po powrocie modułu IO BIG stan 6 | przy żądaniu 7; do 6 tylko gdy jest płomień |

Starsze skrypty używały `ntc_cal.json` do zadawania temperatury kotła. Progi odczytywane z `0x2001` pozostają ważne; temperatury podane jako „zadane” w tych próbach były w rzeczywistości niższe.

## Runda 97 – mieszacze, bufor, solar, kaskada, drewno
Narzędzie `tools/verify_dyn2.py`, wyniki w tym samym `docs/WERYFIKACJA_EMULACJA.md`. Poprawione błędy:

| Było | Jest |
|---|---|
| drewno rusza samo po zgłoszeniu żądania | tylko po ręcznym `0x3001`, które jest przełącznikiem start/stop |
| drewno: „płomień” jak w pellecie (jasność) | osobny detektor `0x080209BE`: przyrost temperatury kotła > 0,5 °C/min, trzy stany; stygnięcie też liczy jako przyrost (błąd oryginału) |
| stan 5 drewna kończy tylko zmiana mode | także po 2 h bez spalania: stan 0 bez alarmu, bez ponowienia (LOGIKA podawała 7200 tików zamiast sekund) |
| podtrzymanie drewna: `0x3007`/`0x3717`, pauza `0x3715`/`0x3716` | tylko `0x3007` |
| typ 2 przechodzi na pellet po alarmie 140 | także po cichym wypaleniu w stanie 5 |
| pompa bufora = 0x256 B0 0x10 | bufor nie ma wyjścia, ładuje go pompa kotła (przy `0x299E` = 0 jako zwykły odbiornik, przy 2 wprost według żądania bufora); bit 0x10 to pompa CWU, w rundzie 64 wzięta omyłkowo za pompę bufora |
| żądanie pompy bufora: tylko dół + 5 °C | dodatkowo kocioł ≥ 45 °C (OFF < 44) |
| ładowanie bufora kończy się, gdy dół ≥ 65 °C | tylko gdy góra nie jest poniżej progu startu |
| moc żądana przez bufor zawsze 100 % | bez ładowania 0 % |
| nadwyżka impulsu mieszacza > 31 s przechodzi na następny cykl | przepada, co 31 s liczy się od nowa |
| alarm 24 (czujnik zasilania CO): pompa OFF, mieszacz domykany | pompa pracuje, mieszacz stoi; tak jak w starym opisie działają alarmy 20 i 80 |
| kaskada: maks. stopień = liczba kotłów, licznik „w górę” liczony nieprzerwanie | maks. = najwyższy ustawiony poziom, licznik „w górę” zatrzymuje się i nie kasuje |

Solar: bez błędów, statusy 4, 5 i 7 (dotąd tylko z kodu) zmierzone. Pułapka emulatora: szeroki podgląd zapisów pamięci na polach palnika psuje warunek w bloku IT i drewno fałszywie wpada w stan 6; starsze narzędzia podglądały pojedyncze bajty, więc nie są dotknięte.

## Runda 98 – ramki CAN, rzadkie alarmy, harmonogramy, czyszczenie, magazyn, kocioł podrzędny
Narzędzie `tools/verify_dyn3.py`, wyniki w tym samym `docs/WERYFIKACJA_EMULACJA.md`. Poprawione błędy:

| Było | Jest |
|---|---|
| antylegionella we wtorek 01:00 | w środę: panel zapisuje w RTC 0 = poniedziałek (`0x08049324`), a warunek to dzień 2 |
| czujnik pełnego magazynu = 0x1FF w0 ≠ 0 (runda 86) | 0x2FF w1 < 2000; rezerwa = 0x2FF w2 |
| czujnik radiowy: w1/w2 = bateria, w3 = wersja | pola nie leżą na granicach słów: B1–2 temperatura, B3–4 bateria, B6 wersja |
| podrzędne odpytywane co 0,8 s | co 1,0 s |
| czyszczenie wymiennika: flaga i godziny ciszy | dodatkowo kocioł musi mieć grzać (mode 3) |
| 0x1EF w0 = temperatura podrzędnego | surowy odczyt NTC, tylko zapasowo; głównie odpowiedź SDO 0x585 |
| alarmy 100–107: licznik > 50 | brak ramek przez 30 s; 115 i 123 przez 10 s |

Uzupełnione braki: pełna tabela nadawania (PROTOKOL_CAN §4), bramka nadawania (panel ustępuje innemu), wejście STB, rozkaz 0x3004 po stronie podrzędnego, warunki włączenia alarmów 160/161 (domyślnie wyłączone). Harmonogramy CO, CWU i kotła, czasy czyszczenia wymiennika oraz cykl magazynu zgodne z opisem.

Zastrzeżenia: zegar RTC podstawiany; czujniki radiowe przepięte w RAM (wybór następuje przy starcie panelu); czasy 3 h i sumy kilogramów metodą „licznik”; bramka nadawania odczytana z flag, nie z faktycznego braku ramek; alarm 250 i reakcja na alarm 1 tylko z kodu; oczekiwane w testach ramek i histerezy 0x26F pochodzą z kodu lub pierwszego pomiaru, więc te wiersze są kontrolą powtarzalności, nie niezależnym potwierdzeniem.

## Runda 99 – domknięcie spraw możliwych bez sprzętu
Narzędzia `tools/verify_dyn4.py` i `tools/variant_map.py`. Poprawione błędy:

| Było | Jest |
|---|---|
| alarmy 118–120 nie wystąpią | występują przy `0x3502` = 1 ustawionym przy starcie (118 zależnie od profilu); nie wystąpi 116 |
| mapa wyjść i czujników jedna dla wszystkich | zależy od `0x3500`/`0x3502`/`0x350B` czytanych przy starcie: `WARIANTY_MODULOW.md` (12 układów) |
| podświetlenie = TIM1_CH2, PA9 | TIM12_CH2, PB15; PA9, PC9 i PA7 to trzy osobne wyjścia PWM, najpewniej diody LED [Ś] |
| korekta pokojowa: chłodniej → odejmuje | chłodniej → dodaje; po osiągnięciu zadanej dochodzi obniżenie `0x22E5`, które znika dopiero przy zadanej − `0x22BD` |
| `0x2151` bez praktycznego efektu | w ciszy jeden ruch rusztu zamiast czterech |
| alarmy 4, 6, 51, 201 blokują palnik | na pellecie tak; **na drewnie żaden z nich**: co 1 s cykl stanów 10 → 0 → 1 i pulsująca dmuchawa; trzyma tylko 140 |
| alarm 36: obiegi „bez czujnika” | krzywa liczy z błędnego odczytu: przerwa grzeje mocniej, zwarcie wyłącza ogrzewanie |
| moc palnika nie zależy od odbiorników (REGULATORY r.31) | w programie 0 i 2 pułap = max(suma mocy odbiorników, `0x2270`); w ręcznym `0x2271` |
| alarm 1: reakcja z kodu | zmierzona w trakcie pracy, wraca sam bez potwierdzenia |
| 0x57: efekty złożone | zwykłe pola: rezerwa, ciśnienie, obroty, blokada zewnętrzna |
| krzywa dmuchawy zależna od nieznanego warunku | warunek = `0x362B`, w dozwolonym zakresie 0..1 zawsze spełniony |

Zdjęte zastrzeżenia z rundy 98: bramka nadawania (wykonany prawdziwy kod), czujnik radiowy pokojowy i zewnętrzny wybrane od startu, alarm 250, reakcja na alarm 1.

Zostaje bez sprzętu, bez wpływu na sterowanie: kilka pytań o GUI w `KATALOG_EKRANOW.md` (rola widoków 0x804d19c i 0x804d5d0, zależność części ekranów od konfiguracji).

Zostaje tylko na sprzęt: faktyczny ruch na magistrali, polaryzacja styku STB, które z trzech sterowań dmuchawy jest podłączone, reakcja modułów na zanik ramek, bity 0x256 B2 0x20 i 0x445 B6, adresy kaskady, znaczenie pól Wi-Fi, kolory LED, reset wyświetlacza (PB5). Warianty modułów inne niż 0/0/2 nie mają żadnego odniesienia do prawdziwego kotła.
