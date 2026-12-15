# Specyfikacja sterowania kotła (do wymiany sterownika) – indeks i stan RE

Cel: zastąpić oryginalny sterownik. Ten plik to mapa: co jest rozebrane, gdzie to leży, czego brakuje. Pewność: [W] potwierdzone w kodzie/emulacji, [Ś] wnioskowane, [N] niepewne. Oceny % są szacunkowe (nie mierzone).

| Obszar | Gdzie opisane | Stan | Luki |
|---|---|---|---|
| Parametry (655) | `PARAMETRY.md`, `parametry.csv` | ~95 % [W] | znaczenie części tylko z nazwy |
| Protokół CAN / moduły | `PROTOKOL_CAN.md` | ~85 % [W] | |
| Alarmy: miejsca, progi | `ALARMY.md` | ~82 % [W/Ś] | zweryfikowane: 1–6, 36, 40–43, 50/51, 52, 53, 100–110 (moduły), 131, 140, 160/161, 203, 250; brak: 115/123, 150/151 |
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
2. Zweryfikować progi pozostałych alarmów (115, 123, 150/151).
3. Liczbowe progi histerez CWU/bufora/kaskady z kodu (nie z opisu).
