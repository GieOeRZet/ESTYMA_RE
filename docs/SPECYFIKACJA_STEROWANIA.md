# Specyfikacja sterowania kotła (do wymiany sterownika) – indeks i stan RE

Cel: zastąpić oryginalny sterownik. Ten plik to mapa: co jest rozebrane, gdzie to leży, czego brakuje. Pewność: [W] potwierdzone w kodzie/emulacji, [Ś] wnioskowane, [N] niepewne. Oceny % są szacunkowe (nie mierzone).

| Obszar | Gdzie opisane | Stan | Luki |
|---|---|---|---|
| Parametry (655) | `PARAMETRY.md`, `parametry.csv` | ~95 % [W] | znaczenie części tylko z nazwy |
| Protokół CAN / moduły | `PROTOKOL_CAN.md` | ~85 % [W] | |
| Alarmy: miejsca, progi | `ALARMY.md` | ~82 % [W/Ś] | zweryfikowane: 1–6, 36, 40–43, 50/51, 52, 53, 100–110 (moduły), 131, 140, 160/161, 203, 250; 150/151, 115/123 opisane |
| Palnik: stany, rozpalanie, gaszenie | `LOGIKA_PALNIKA.md` | ~65 % [W/Ś] | brak zmierzonej modulacji (moc %, podajniki, dmuchawa) naturalnym cyklem; stany 3/4/6/7/9 nie ustawiane w kodzie |
| Wybór trybu palnika przez kocioł | `LOGIKA_PALNIKA.md` (runda 6), `boiler_main_tick 0x08068A68` | ~60 % [W] | rola `zadana==7`, źródło zadanej kotła |
| Moc % palnika | `LOGIKA_PALNIKA.md` (runda 7) | ~50 % [Ś] | powiązanie z cyklem podajnika |
| Obiegi CO (krzywa pogodowa) | `ANALIZA_FUNKCJI.md` (ch_circuit_control) | ~80 % [W] | kierunek korekty pokojowej [N] |
| CWU, bufor, zapotrzebowanie (0x080267C6) | `ANALIZA_FUNKCJI.md` | ~55 % [Ś] | histerezy i progi liczbowe |
| Kaskada | `ANALIZA_FUNKCJI.md` | ~60 % [Ś] | kolejność/rotacja |
| Solar, magazyn paliwa | `ANALIZA_FUNKCJI.md` | ~40 % [Ś] | |
| Harmonogramy | `ANALIZA_FUNKCJI.md` | ~85 % [Ś] | |
| Sprzęt/wyjścia | `PINY.md`, `PERYFERIA.md` | ~75 % | |

**Szacunkowo całość pod wymianę sterownika: ~50 %** (po tej rundzie; wcześniej ~40 %).

## Uzgodnienia między źródłami
- Warunek „grzej”: temp. kotła < zadana − histereza dolna (u nas 1,0 °C) – zgodne z kodem `0x08068F54..F6A` [W].
- Alarm 3 = czujnik powrotu, 160/161 = czyszczenie (masa paliwa), 2 = przegrzanie kotła >90/<88 °C [W].
- Nazwy stanów wg producenta (5 Modulacja, 6 Wygaszanie) vs kod: gaszenie w emulacji idzie 5 → 8 → 0, stan 6 nie jest ustawiany [W]; otwarte, czy producentowy „Wygaszanie” = nasz 8.

## Najbliższe kroki
1. Zmierzyć pełny naturalny cykl 0→1→2→5→(8)→0 z realną zadaną kotła i ustaloną skalą NTC (moc %, dmuchawa %, podajniki).
2. Alarmy: zasadniczo domknięte (wszystkie grupy opisane).
3. Liczbowe progi histerez CWU/bufora/kaskady z kodu (nie z opisu).

## Aktualizacja (rundy 21–24)

| Obszar | Poprzednio | Teraz | Uzasadnienie |
|---|---|---|---|
| Alarmy | ~70 % | ~85 % | wszystkie grupy opisane, dynamiczne testy 110/czujniki |
| Pompy (kocioł/CWU/CO) | ~30 % | ~75 % | progi i histerezy z kodu (Tmin−10/−12, Tz+Δ, dobieg 10 tików, ćwiczenie co 5 dni) |
| CWU | ~55 % | ~70 % | warunek ładowania, limit górny, wymuszone ładowanie 30 min/5 h |
| CO | ~80 % | ~83 % | histereza 1 °C, tryby wymuszeń |
| Całość pod wymianę sterownika | ~50 % | ~56 % | |

Otwarte [N]: dokładne źródło minimalnej temperatury pompy CWU 45 °C, funkcja `0x08069158` (pompa kotła, program 1), histerezy bufora i kaskady, stan 6 palnika.

## Aktualizacja (rundy 25–38)

| Obszar | Teraz | Uzasadnienie |
|---|---|---|
| Regulator mocy PID | ~90 % | struktura, wzór przyrostowy, nastawy, rampa zadanej, weryfikacja liczbowa (REGULATORY_PID.md) |
| Dozowanie paliwa / dmuchawa | ~75 % | wzory ON/OFF z parametrów 0x2257/0x370B/0x3700, tablica dmuchawy 20/40/60/80/100 % |
| Maszyna stanów palnika | ~85 % | stany 6 i 7 odnalezione, sekwencja nieudanego rozpalania, tablica selektora |
| Mapa pól obiektów → PID | nowa | MAPA_POL_OBIEKTOW.md (179 pól) |
| Całość pod wymianę sterownika | ~65 % | |
Otwarte [N]: normalny wyzwalacz stanu 6 (poza nieudanym rozpalaniem), źródło żądania 10655, odpowiedź PID przy uchybie ujemnym, histerezy bufora/kaskady.
