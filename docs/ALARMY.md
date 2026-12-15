# ALARMY – mapa miejsc zgłaszania/kasowania (FW2213TK)

Źródło: `docs/alarm_raise_clear_sites.csv` (dostarczone przez użytkownika, adresy runtime). Weryfikacja: w oknie ±~24 B od adresu szukano `movs r1,#kod` z oczekiwanym kodem alarmu (r=zgłoś `0x8025198`, c=skasuj `0x8025104`). Kolumna „zgodne” = ile miejsc potwierdzonych w obrazie [Ś; heurystyka okna, brak potwierdzenia ≠ błąd].

| kod | tekst | miejsca | zgodne |
|---|---|---|---|
| 0 |  | r:0x806e8ee | 1/1 |
| 1 | Uszkodzenie czujnika kotla | c:0x8069010, r:0x806902c | 2/2 |
| 2 | Przegrzanie kotła | c:0x8068e6a, r:0x8068e58 | 2/2 |
| 3 | Uszkodzenie czujnika powrotu do kotla | c:0x8069048, c:0x806906e, r:0x8069064 | 3/3 |
| 4 | Uszkodzenie czujnika palnika/podajnika | c:0x8062ea6, c:0x8062f0c, r:0x8062ebe | 3/3 |
| 5 | STB | c:0x80690a4, r:0x806909c | 2/2 |
| 6 | Przegrzanie palnika/podajnika | c:0x8062f04, r:0x8062edc | 2/2 |
| 7 | Przerwanie obwodu bezpieczeństwa palnika | c:0x8062f18 | 1/1 |
| 30 | Uszkodzenie czujnika ciepłej wody | c:0x8071dfc, c:0x8071e28, r:0x8071e1c | 3/3 |
| 31 | Uszkodzenie czujnika buffora góra | c:0x8026760, c:0x80267b4, r:0x802677e | 3/3 |
| 32 | Uszkodzenie czujnika buffora dół | c:0x802678a, c:0x80267c0, r:0x80267ac | 3/3 |
| 36 | Uszkodzenie czujnika temp. zewnętrznej | c:0x80286d2, r:0x8028714, r:0x8028734 | 3/3 |
| 40 | Uszkodzenie czujnika kolektora solarnego | c:0x80738f6, c:0x8073974, r:0x8073912 | 3/3 |
| 41 | Uszkodzenie czujnika zbiornika solarnego | c:0x807391c, c:0x807397c, r:0x8073938 | 3/3 |
| 42 | Uszkodzenie czujnika powrotu solarów | c:0x8073946, c:0x8073984, r:0x807396c | 3/3 |
| 43 | Uszkodzenie czujnika solar T4 | c:0x8073990 | 1/1 |
| 50 | Rezerwa paliwa | c:0x806418e, r:0x8064186 | 2/2 |
| 51 | Brak paliwa | c:0x80641a8, r:0x806419e | 2/2 |
| 52 | Zalecany coroczny przegląd kotła | c:0x80287c0, r:0x80287b6 | 2/2 |
| 53 | Ciśnienie kotła | c:0x8068ece, c:0x8068ed8 | 2/2 |
| 110 | Komunikacja z modułem BIG | c:0x801ea42, r:0x801e9d0 | 2/2 |
| 115 | Komunikacja z modułem Lambda | c:0x8073d4e, c:0x8073d70 | 2/2 |
| 123 | Komunikacja z modułem Mini 7 | c:0x801df5e, r:0x801def4 | 2/2 |
| 131 | Błąd wygaszania | r:0x80637fc | 1/1 |
| 139 | Nieudane rozpalanie | r:0x80632e4 | 1/1 |
| 140 | Brak ognia/opału | r:0x801f77e, r:0x80630c8, r:0x8063ace | 3/3 |
| 150 | Magazyn paliwa brak paliwa/czujnik max | r:0x80742ce | 1/1 |
| 151 | Rezerwa paliwa | c:0x807434c, c:0x807436c, r:0x8074344 | 3/3 |
| 160 | Wyczyść wymiennik | r:0x8068b66 | 1/1 |
| 161 | Wyczyść palnik | r:0x8068b38 | 1/1 |
| 201 | Uszkodzenie dmuchawy palnika | c:0x8062b5e, r:0x8062b56 | 2/2 |
| 203 | Poziom tlenu bardzo niski | c:0x8062e2c, r:0x8062e1e | 2/2 |
| 250 | Słaba bateria w czujniku zewnętrznym | c:0x8028742 | 1/1 |

Alarmy zatrzymujące palnik (pętla `0x08062B0C`): 4, 6, 51, 200, 201 → `0x08063840` (stan 10) [W – potwierdzone w kodzie]. 140 → `0x08063804` [W]. 131 `0x080637FC` (próg 36001) [W].
Tekst + logika progów: patrz notatki użytkownika w `LOGIKA_PALNIKA.md` (runda 8); progi do weryfikacji alarm po alarmie [N].

## Weryfikacja progów w kodzie (runda 9) – [W] = zgodne z kodem

| alarm | warunek w kodzie | uwagi |
|---|---|---|
| 1 czujnik kotła | status odczytu 1 lub 2 → zgłoś (`0x806902C`); 0 → skasuj (`0x8069010`) [W] | |
| 3 czujnik powrotu | jw., aktywny tylko gdy `[[obj+8]+0x15]≠0` (czujnik powrotu włączony), inaczej kasowany (`0x806906E`) [W] | zgodne z notatką |
| 2 przegrzanie kotła | temp (0,1 °C, `[sl+0x16]`) > **900** (90,0 °C) zgłoś; < **880** (88,0 °C) skasuj (`0x8068E4A..E6A`) [W] | |
| 4 czujnik palnika | status 1/2 → zgłoś (`0x8062EBE`), inaczej skasuj (`0x8062EA6`) [W] | |
| 6 przegrzanie palnika | `BO+0x112` (0,1 °C) > `limit·10 + 0x2BC` (**+70,0 °C**) zgłoś; < `limit·10 + 0x2A8` (**+68,0 °C**) skasuj; `limit = BO+0x284` (bajt) [W] | |
| 4/6/7 wyłączone | gdy `BO+0x17D==1` i żądanie `BO+0x1C4≠0` → skasowane 6, 4, 7 (`0x8062EFA`) [W] | wariant bez czujnika palnika? [N] |
| 5 STB | wejście `[x+6]≠0` i brak obejścia (`[x+7]==0`) → zgłoś; `[x+6]==0` → skasuj; obejście → bez zmian (`0x8069090..A4`) [W] | |
| 52 przegląd | termin `[r5]≠0` i `termin < teraz` i `ostatnie_potw + 0x127500 s (14 dni) < teraz` → zgłoś (`0x80287B6`); termin 0 → skasuj [W] | notatka: „po terminie o >14 dni” – dokładnie: po 14 dniach od ostatniego potwierdzenia |
| 160 wymiennik / 161 palnik | suma spalonego paliwa `[[obj+0xAC+0x1C]+0x14]` ≥ ostatnie_czyszczenie + okres (`u16 [x+4]` / `[x+2]`) i flaga włączenia `[x+1]` / `[x+0]` → zgłoś `0xA0` (160, `0x8068B66`) / `0xA1` (161, `0x8068B38`); po zgłoszeniu ostatnie_czyszczenie = suma; gdy suma < ostatnie → wyrównanie w dół [W] | to jest „czyszczenie”: alarm serwisowy, nie stan 7 |
| 131 | licznik `[BO+0x1F6]` ≥ 0x8CA1 (36001) w gałęzi wygaszania → `0x80637FC` [W] | |
| 140 | `0x80630C8` (stan 2: 18000 tików bez płomienia), `0x8063ACE` (modulacja: licznik `BO+0x150+0xC` ≥ 0xBB9=3001), `0x801F77E` [W] | |
| 203 tlen | ostatnio zweryfikowane `0x08062E0A..`: tlen < 0x32 (5,0 %) i w stanie 5, licznik ≥ 0x2329 (9001) → zgłoś `0xCB` (203) [W] | |
| 53 ciśnienie | licznik 300 przebiegów (`0x12C`), zgłoś `0x35` (53) przy wyjściu poza min·100..max·100; kasowanie z zapasem `2·100` [W] | źródło min/max (0x3129/0x312A) [N] |

---

## Weryfikacja dynamiczna alarmów (`tools/alarm_dyn.py`, runda 21)

Skrypt zaczepia się na funkcjach zgłaszania (`0x08025198`) i kasowania (`0x08025104`) alarmu i loguje każdą zmianę z czasem (s emulacji) oraz adresem powrotu (LR). Trzy fazy: A – CAN i czujniki w normie (150 s), B – brak jakiejkolwiek ramki CAN (700 s), C – CAN wraca, ale czujniki dają 0 (150 s).

**Start (t≈3 s):** przy rozruchu kasowane są po kolei wszystkie alarmy (3, 5, 2, 53, 4, 6, 201, 203, 40–43, 30, 20–27, 80–83, 31, 32, 50, 51) – to inicjalizacja, a nie zdarzenia. [W]

**Faza A (norma):** żaden alarm nie jest zgłaszany. [W]

**Faza B (brak CAN):**
- **Alarm 110 zgłoszony po ≈32 s** od zaniku ramek (LR `0x0801E9D4`). [W]
- Sprawdzanie modułów CAN (funkcja okolic `0x0801E8C0..0x0801EA50`): licznik nieodpowiedzi na moduł, próg > 50 (`cmp r0,#0x33`), reakcja co 10 kroków licznika (`licznik mod 10 == 0`), flagi `[r6+4]==1` i `[r6]==1`. Typ modułu `[r6+2]` mapuje się na alarm: **0x40→100, 0x41→101, 0x42→102, 0x43→103, 0x44→104, 0x45→105, 0x46→106, 0x47→107, 0x56→110**. [W]
- Kasowanie tym samym mechanizmem, gdy moduł znów odpowiada (`[r6+4]==0` i `[r6]==0`, ten sam rytm co 10 kroków) – w teście alarm 110 zniknął po powrocie ramek (t=852 s, ok. 10 s po wznowieniu). [W]
- W trakcie braku CAN nie pojawiły się alarmy temperaturowe (wartości czujników są po prostu zamrożone). [W]

**Faza C (CAN wraca, czujniki = 0, czyli zwarcie/brak czujnika):**
kolejność zgłoszeń: 6 (t=860) → 2 (864) → 1 (882, skasowanie 2) → 4 (882, skasowanie 6) → 30 (882, czujnik CWU). Czyli odczyt 0 najpierw daje błędne „przegrzanie/limit” (6, 2), a po ok. 20 s uznanie czujnika za uszkodzony (1 – czujnik kotła, 4 – czujnik palnika, 30 – czujnik CWU). Kasowanie 30 jest w `0x08071D40`. [W]

**Wniosek dla sterownika zastępczego:** (1) wykrywanie modułu = licznik nieodpowiedzi >50 z decyzją co 10; (2) odczyt czujnika 0 NIE może być interpretowany jako temperatura 0 °C – musi dać alarm czujnika (1/4/30) po ≈20 s, a pośrednie alarmy 2/6 są zjawiskiem przejściowym. [Ś]

### Alarmy czujników: 36 (temp. zewnętrzna), 250, 40–43 (solary) – analiza statyczna (runda 21)

**Wspólny wzorzec statusu czujnika** (spójny z alarmami 1, 3, 30–32): sterownik czujnika zwraca status: `0` = brak czujnika/nieaktywny, `1` = zwarcie, `2` = przerwa, inna wartość = poprawny odczyt. Alarm zgłaszany jest tylko dla statusu 1 lub 2 (`cmp r,#2; cmpne r,#1`), kasowany dla 0 i wartości poprawnych. [W]

**Solary 40–43 (`0x080738A0..0x08073994`):** czterema czujnikami (kolektor 40, zbiornik 41, powrót 42, T4 43) zajmuje się jedna funkcja, wykonywana tylko gdy włączony jest moduł solarny (`[obiekt+0x14]→[+0x12] ≠ 0`). Odczyty trafiają do `+0x3C/+0x3E/+0x40/+0x42` obiektu solarnego. Status 1/2 → `raise` (`0x8073912`, `0x8073938`, `0x807396C`); status 0 → `clear` i ustawiony bajt „czujnik nieobecny” (`+0x44..+0x46` = 1); inny → kasowanie bez flagi. Liczniki `+0x34/+0x36/+0x38` zerowane przy każdym odczycie. [W]

**Alarm 36 (temp. zewnętrzna, `0x080286AE..0x0802874C`):** tryb czujnika `[obiekt+0xD]`: 1 = czujnik przewodowy, 2 = czujnik radiowy/CAN. 
- Tryb 1: status 1 lub 2 → licznik prób (bajt, start 10, `0x080286D8` ustawia 10 przy poprawnym odczycie); gdy licznik spadnie do 0 → `raise 36` (`0x08028714`), każda nieudana próba dekrementuje o 1. [W]
- Tryb 2: status ≠ 4 → ten sam licznik 10 prób → `raise 36` (`0x08028734`). [W]
- Poprawny odczyt: `clear 36` (`0x080286D2`) i odnowienie licznika na 10. [W]
- **Alarm 250** (`0xFA`) – tryb 2 przy statusie 0: gdy odczyt `[+0x1C]` < 2500 (`0x9C4`) i drugi licznik `[r6+2]` (początkowo 10800 = `0x2A30` tików) dobiegnie zera → `raise 250`; skasowanie po odczycie ≥ 2500 z przeładowaniem licznika na 10800. Interpretacja: brak ważnej temperatury zewnętrznej przez 10800 tików (≈3 h przy tiku 1 s). [Ś]

Wniosek dla sterownika zastępczego: wszystkie alarmy czujników mają ten sam schemat „status → raise/clear”; temperatura zewnętrzna tolerowana jest 10 nieudanych odczytów, a alarm 250 po ≈3 h. 

### Alarmy 50 „Rezerwa paliwa” i 51 „Brak paliwa” (`0x08064162`, `0x08064146`) – runda 21

- `0x08064146(obj, ilość)` – księgowanie zużycia: `[+0x12] = max(0, [+0x12] − ilość)` (pole malejące, zapas), `[+0x14] += ilość` (suma zużycia, 32 bit), `[+0x1C] += ilość` (licznik krótkookresowy). [W]
- `0x08064162` wylicza dwie flagi na podstawie porównań u16 z polem `[obj+0xC+6]` (próg) wobec pól `+0x12` i `+0x14` (obj+0xC): `flaga16 = próg < [+0x12]`, `flaga17 = próg < [+0x14]`; flaga16 → `raise/clear 50` (`0x08064186/0x0806418E`), flaga17 → `raise/clear 51` (`0x0806419E/0x080641A8`). [W co do struktury, N co do znaczenia pól: kierunek nierówności (unsigned `cmp; sbcs`) wskazuje, że alarm powstaje, gdy porównywany licznik przekracza próg – zatem pola `+0x12/+0x14` prawdopodobnie przechowują „zużycie od ostatniego uzupełnienia” (rezerwa) i „zużycie całkowite do pustego” (brak), a nie pozostałą ilość.]
- Wywoływane co 10 kroków licznika (`0x08064120`: `cmp r0,#0xa`), po czym przeładowywany jest okres `[+0x10] = 10·[+0xC]`. [W]
- Skutek: alarm 51 (`Brak paliwa`) jest w zestawie alarmów zatrzymujących palnik (4, 6, 51, 200, 201) – patrz pętla `0x08062B0C`. [W]

Dla sterownika zastępczego wystarczy: licznik zużycia paliwa narastająco z podajnika (masa/czas pracy × wydajność), progi rezerwy i braku jako parametry, alarm 51 = twarde wyłączenie palnika.

### Alarmy 150, 151 (magazyn paliwa) i 115, 123 (moduły) – runda 22

**Magazyn paliwa (`0x0807427E..0x08074370`):** automatyka zasobnika zewnętrznego z czujnikami wejściowymi (odczyt przez `0x0801ED7E(wejście, flaga)`).
- **Alarm 150** (0x96, „brak paliwa / czujnik max”): licznik nieudanych napełnień `[stan+2]` rośnie o 1 za każdy cykl, w którym wyjście napełniania (`[+4]→[+6]==1`) było aktywne, a czujnik „pełno” nie zareagował. Gdy licznik ≥ parametr `[konfig+0x13]` (maksymalna liczba prób) → wyłącza napełnianie (vtable +8), zeruje liczniki i zgłasza 150 (`0x080742CE`). Kasowanie: gdy bieżące napełnienie zakończy się powodzeniem (`0x802516C` sprawdza aktywność, `0x8025134` → `0x8025104` kasuje 150). [W]
- **Alarm 151** (0x97, „rezerwa paliwa”): przy włączonym module (`[konfig]==1`) czujnik rezerwy (`[konfig+0xC]`, bit wejścia `+0x4A`) ze stanem 1: jeżeli `[konfig+0x12]==0` → `raise 151` (`0x08074344`), w przeciwnym razie `clear` (`0x0807434C`) – parametr `+0x12` to polaryzacja czujnika (NO/NC). [W]
- Odróżnienie od alarmów 50/51: 50/51 to rachunek zużycia paliwa w sterowniku, 150/151 – fizyczne czujniki magazynu. [Ś]

**Alarmy 115 (Lambda, kasowanie `0x08073D4E/0x08073D70`) i 123 (Mini 7, `0x0801DEF4` raise / `0x0801DF5E` clear):** to ten sam mechanizm wykrywania modułu co 100–110 (licznik nieodpowiedzi, decyzja co 10 kroków; patrz sekcja „Weryfikacja dynamiczna”), tylko z innym oknem czasowym i dedykowanym obiektem modułu. Opis wystarczający dla sterownika zastępczego – dedykowana logika niepotrzebna, jeśli moduły Lambda/Mini 7 nie są stosowane. [Ś]
