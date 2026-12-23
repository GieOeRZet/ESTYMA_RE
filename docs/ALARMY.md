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
Tekst + logika progów: patrz notatki użytkownika w `LOGIKA_PALNIKA.md` (runda 8); progi sprawdzone alarm po alarmie, wynik w tabeli zbiorczej na końcu [W].

## Weryfikacja progów w kodzie (runda 9) – [W] = zgodne z kodem

| alarm | warunek w kodzie | uwagi |
|---|---|---|
| 1 czujnik kotła | status odczytu 1 lub 2 → zgłoś (`0x806902C`); 0 → skasuj (`0x8069010`) [W] | |
| 3 czujnik powrotu | jw., aktywny tylko gdy `[[obj+8]+0x15]≠0` (czujnik powrotu włączony), inaczej kasowany (`0x806906E`) [W] | zgodne z notatką |
| 2 przegrzanie kotła | temp (0,1 °C, `[sl+0x16]`) > **900** (90,0 °C) zgłoś; < **880** (88,0 °C) skasuj (`0x8068E4A..E6A`) [W] | |
| 4 czujnik palnika | status 1/2 → zgłoś (`0x8062EBE`), inaczej skasuj (`0x8062EA6`) [W] | |
| 6 przegrzanie palnika | `BO+0x112` (0,1 °C) > `limit·10 + 0x2BC` (**+70,0 °C**) zgłoś; < `limit·10 + 0x2A8` (**+68,0 °C**) skasuj; `limit = BO+0x284` (bajt) [W] | |
| 4/6/7 wyłączone | gdy `BO+0x17D==1` i żądanie `BO+0x1C4≠0` → skasowane 6, 4, 7 (`0x8062EFA`) [W] | `BO+0x17D` = `0x374D` = 1, `BO+0x1C4` = `0x299F` (typ paliwa) ≠ 0, czyli drewno [W kod r.99] |
| 5 STB | wejście `[x+6]≠0` i brak obejścia (`[x+7]==0`) → zgłoś; `[x+6]==0` → skasuj; obejście → bez zmian (`0x8069090..A4`) [W] | |
| 52 przegląd | termin `[r5]≠0` i `termin < teraz` i `ostatnie_potw + 0x127500 s (14 dni) < teraz` → zgłoś (`0x80287B6`); termin 0 → skasuj [W] | notatka: „po terminie o >14 dni” – dokładnie: po 14 dniach od ostatniego potwierdzenia |
| 160 wymiennik / 161 palnik | suma spalonego paliwa `[[obj+0xAC+0x1C]+0x14]` ≥ ostatnie_czyszczenie + okres (`u16 [x+4]` / `[x+2]`) i flaga włączenia `[x+1]` / `[x+0]` → zgłoś `0xA0` (160, `0x8068B66`) / `0xA1` (161, `0x8068B38`); po zgłoszeniu ostatnie_czyszczenie = suma; gdy suma < ostatnie → wyrównanie w dół [W] | to jest „czyszczenie”: alarm serwisowy, nie stan 7 |
| 131 | licznik `[BO+0x1F6]` ≥ 0x8CA1 (36001) w gałęzi wygaszania → `0x80637FC` [W] | |
| 140 | `0x80630C8` (stan 2: 18000 tików bez płomienia), `0x8063ACE` (modulacja: licznik `BO+0x150+0xC` ≥ 0xBB9=3001), `0x801F77E` [W] | |
| 203 tlen | ostatnio zweryfikowane `0x08062E0A..`: tlen < 0x32 (5,0 %) i w stanie 5, licznik ≥ 0x2329 (9001) → zgłoś `0xCB` (203) [W] | |
| 53 ciśnienie | licznik 300 przebiegów (`0x12C`), zgłoś `0x35` (53) przy wyjściu poza min·100..max·100; kasowanie z zapasem `2·100` [W] | min/max = `0x3129`/`0x312A` [W] |

---

## Weryfikacja dynamiczna alarmów (`tools/alarm_dyn.py`, runda 21)

Skrypt zaczepia się na funkcjach zgłaszania (`0x08025198`) i kasowania (`0x08025104`) alarmu i loguje każdą zmianę z czasem (s emulacji) oraz adresem powrotu (LR). Trzy fazy: A – CAN i czujniki w normie (150 s), B – brak jakiejkolwiek ramki CAN (700 s), C – CAN wraca, ale czujniki dają 0 (150 s).

**Start (t≈3 s):** przy rozruchu kasowane są po kolei wszystkie alarmy (3, 5, 2, 53, 4, 6, 201, 203, 40–43, 30, 20–27, 80–83, 31, 32, 50, 51) – to inicjalizacja, a nie zdarzenia. [W]

**Faza A (norma):** żaden alarm nie jest zgłaszany. [W]

**Faza B (brak CAN):**
- **Alarm 110 zgłoszony po ≈32 s** od zaniku ramek (LR `0x0801E9D4`). [W]
- Sprawdzanie modułów CAN (funkcja okolic `0x0801E8C0..0x0801EA50`): licznik nieodpowiedzi na moduł, próg > 50 (`cmp r0,#0x33`), reakcja co 10 kroków licznika (`licznik mod 10 == 0`), flagi `[r6+4]==1` i `[r6]==1`. Typ modułu `[r6+2]` mapuje się na alarm: **0x40→100, 0x41→101, 0x42→102, 0x43→103, 0x44→104, 0x45→105, 0x46→106, 0x47→107, 0x56→110**. [W]
- Kasowanie tym samym mechanizmem, gdy moduł znów odpowiada (`[r6+4]==0` i `[r6]==0`, ten sam rytm co 10 kroków) – w teście alarm 110 zniknął po powrocie ramek. Dokładny pomiar (r.96): do 1 s po powrocie. [W]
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
- **Alarm 250** (`0xFA`) – tryb 2 przy statusie 0: gdy odczyt `[+0x1C]` < 2500 (`0x9C4`) i drugi licznik `[r6+2]` (początkowo 10800 = `0x2A30` tików) dobiegnie zera → `raise 250`; skasowanie po odczycie ≥ 2500 z przeładowaniem licznika na 10800. `[+0x1C]` to napięcie baterii czujnika radiowego w mV: 2499 → odliczanie i alarm, 2500 → kasowanie. [W emulacja r.99]

Wniosek dla sterownika zastępczego: wszystkie alarmy czujników mają ten sam schemat „status → raise/clear”; temperatura zewnętrzna tolerowana jest 10 nieudanych odczytów, a alarm 250 po ≈3 h. 

### Alarmy 50 „Rezerwa paliwa” i 51 „Brak paliwa” (`0x08064162`, `0x08064146`) – runda 21

- `0x08064146(obj, ilość)` – księgowanie zużycia: `[+0x12] = max(0, [+0x12] − ilość)` (pole malejące, zapas), `[+0x14] += ilość` (suma zużycia, 32 bit), `[+0x1C] += ilość` (licznik krótkookresowy). [W]
- **Korekta (runda 79):** kierunek rozstrzygnięty dynamicznie – pole +0x12 to **zapas [kg]** (0x3601), alarm 50 gdy zapas < 0x3603, alarm 51 gdy zapas < 0x3604 (patrz LOGIKA_PALNIKA.md runda 79). Poniższy opis struktury zostaje dla porządku.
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


---

## Tabela zbiorcza wszystkich alarmów (runda 82)

**Źródło listy:** tabela w firmware **0x0805098C–0x08050A9B** = pary u16 (kod alarmu, id tekstu UI), 72 pozycje; teksty z `TEKSTY_UI.tsv` [W]. **Miejsca zgłoszenia:** przeszukane wszystkie wywołania `alarm_raise` 0x08025198 / `alarm_deactivate` 0x08025104 / `alarm_test` 0x0802516C w całym obrazie (`bl` i `b.w`, kod w r1 jako stała albo indeks + stała) [W kod].
Tik logiki = 10 Hz (0,1 s); „co 10” = co 1 s. Reakcje: **blokada** = palnik → stan 10 (pętla `0x08062B0C`, kasowanie i restart przez użytkownika); **stop** = mode 0 (53 wraca samo po ustąpieniu; **2 i 5 dopiero po potwierdzeniu**, r.96); **info** = tylko wpis/ikona (kategoria przypomnień w `0x0802503C`: 50, 52, 160, 161, 250–254).

| kod | tekst (UI) | warunek zgłoszenia | kasowanie | reakcja | pewność |
|---|---|---|---|---|---|
| 1 | Uszkodzenie czujnika kotła | status czujnika kotła 1/2 (zwarcie/przerwa); raw 0 → po ok. 27 s | status OK | ze stanu 5: po ok. 25 s mode 0 i **od razu stan 0 bez wygaszania** (dmuchawa i podajniki 0), pompy CO1, CWU i kotła ON (0x256 B0 = 0x32); po powrocie czujnika alarm znika **sam, bez potwierdzenia**, a palnik idzie przez stan 6 do nowego startu | W emulacja r.99 |
| 2 | Przegrzanie kotła | T kotła > 90,0 °C | < 88,0 °C | stop, pompy ON (odbiór ciepła) | W |
| 3 | Uszkodzenie czujnika powrotu | status 1/2, tylko gdy czujnik powrotu włączony (0x350A = 1) | status OK / czujnik wyłączony | kocioł grzeje dalej (mode 3); `0x08069158` wymaga braku alarmu 3 | W emulacja r.98 |
| 4 | Uszkodzenie czujnika palnika/podajnika | status 1/2 (raw 0 → po ok. 30 s) | status OK | **blokada** | W |
| 5 | STB | wejście STB: 0x1D6 B0 bit 0 = 1 (zgłoszenie po ok. 5 s) i brak obejścia | bit = 0 | mode 0; po ustąpieniu stoi do potwierdzenia | W emulacja r.98 |
| 6 | Przegrzanie palnika/podajnika | T podajnika > limit + 70 °C (limit = BO+0x284) | < limit + 68 °C | **blokada** | W |
| 7 | Przerwanie obwodu bezpieczeństwa palnika | **brak zgłoszenia w FW2213TK** (tylko kasowanie `0x08062F18`) | – | – | W kod |
| 8 | Uszkodzenie czujnika temperatury spalin | brak zgłoszenia w FW2213TK (tylko w tabeli tekstów) | – | – | W kod |
| 20–23 | Uszkodzenie czujnika pokojowego 1–4 | czujnik pokojowy obiegu n: status 1/2, albo typ 5 ze statusem 3, albo typ 3 (radiowy) bez komunikacji (`0x0806E928`, kod 20+n) | odczyt OK | obieg n: pompa OFF, mieszacz domykany | W emulacja r.97 |
| 24–27 | Uszkodzenie czujnika temperatury CO1–4 | 0x22A5+n „CH sensor use” = 1 i status czujnika zasilania 1/2 (`0x0806E8EE`, kod 24+n) | status OK | obieg n: pompa pracuje dalej, mieszacz stoi | W emulacja r.97 |
| 30 | Uszkodzenie czujnika CWU | status 1/2 (raw 0 → po ok. 20 s) | status OK | CWU bez ładowania | W |
| 31 / 32 | Uszkodzenie czujnika bufora góra / dół | status 1/2 | status OK | bufor bez ładowania, zapotrzebowanie 7, moc 0 | W emulacja r.97 |
| 36 | Uszkodzenie czujnika temp. zewnętrznej | przewodowy: 10 kolejnych błędnych odczytów (status 1/2); radiowy: cisza 3 h (108000 tików) | poprawny odczyt, sam | **krzywa liczy dalej z błędnego odczytu**: przerwa = −34 °C → zadana CO rośnie (45 → 62 °C); zwarcie = 150 °C → tryb lato, ogrzewanie wyłączone (zadana 7) | W emulacja r.99 (przewodowy), r.98 (radiowy, licznik) |
| 40–42 | Uszkodzenie czujnika kolektora / zbiornika / powrotu solarów | status 1/2 (moduł 0x45 obecny) | status OK; bez modułu kasowane 40–43 | brak (logika solara liczy dalej) | W (runda 81) |
| 43 | Uszkodzenie czujnika solar T4 | brak zgłoszenia (tylko kasowanie) | – | – | W kod |
| 50 | Rezerwa paliwa | zapas 0x3601 < 0x3603 (co 1 s) | zapas ≥ próg | info | W (runda 79) |
| 51 | Brak paliwa | zapas < 0x3604 (0 = wyłączony) | zapas ≥ próg | **blokada** natychmiast; kategoria krytyczna | W |
| 52 | Zalecany coroczny przegląd | termin 0x3718 minął i > 14 dni od potwierdzenia 0x3719 | termin = 0; potwierdzenie kasuje i zapisuje 0x3719 = teraz | info | W emulacja r.98 |
| 53 | Ciśnienie kotła | ciśnienie poza 0x3129..0x312A (0,1–2,0 bar) przez 300 tików = 30 s | w paśmie [min + 0,2; maks − 0,2] | stop | W (runda 74) |
| 80–83 | Przekroczenie temp. maksymalnej CO1–4 | czujnik obiegu używany i sprawny, T zasilania > (maks. obiegu + 10 °C) **przez 1200 s (20 min)** – licznik w bloku wykonywanym co 10 wywołań (`0x0806E96E`, `0x0806E9F4`) [W: T zasilania 95 °C → alarm 80 po 1201 s, runda 85] | T ≤ próg (licznik = 0) | obieg n: pompa OFF, mieszacz zamykany [W emulacja r.97] | W (czas) ; Ś: maks. = 0x22D5+n |
| 100–107 | Komunikacja z modułem 0–7 (CAN IO 0x40–0x47) | tylko moduł potrzebny w konfiguracji; zanik ramek przez 30 s (nieobecny od początku: po ok. 2 s od włączenia funkcji) | do 2 s po powrocie | info, kocioł pracuje; funkcje modułu nieaktywne | W emulacja r.98 (100, 105), r.99 (106: moduł 0x46 przy `0x3500` = 1 zamiast BIG) |
| 110 | Komunikacja z modułem BIG (0x56) | jw.; zmierzone 29–32 s | ok. 10 s po powrocie | palnik **stan 0** od razu (bez wygaszania), pompy ON; po powrocie stan 6 | W (runda 78) |
| 115 | Komunikacja z modułem Lambda | 0x2123 = 1 i brak ramek 0x1D0/0x2D0 przez 10 s | do 2 s po powrocie (sam heartbeat nie wystarcza) | info; bez pomiaru korekta tlenu wg PSEUDOKOD §6 | W emulacja r.98 |
| 118, 119, 120 | Komunikacja z modułem Mini 2 (0x7A) / Mini 3 (0x7B) / Mini 4 (0x7C) | `0x3502` = 1 ustawione przed startem panelu i brak ramek: 119 przy CO ≥ 3, 120 przy CO1–4, 118 przy CO ≥ 2, gdy `0x350B` = 1 albo `0x3500` = 1; pełna tabela: `WARIANTY_MODULOW.md`; w układzie fabrycznym (`0x3502` = 0) nie wystąpią | po powrocie ramek | obieg CO na tym module nieaktywny | W emulacja r.99 |
| 116 | Komunikacja z modułem Mini 0 | nie wystąpi: żaden z 9 zbadanych wariantów nie włącza Mini 0 | – | – | W emulacja r.99 |
| 123 | Komunikacja z modułem Mini 7 (magazyn) | 0x3525 = 1 i brak ramek 0x7F przez 10 s | do 2 s po powrocie | info | W emulacja r.98 |
| 124 | Komunikacja z przepływomierzem 1 | brak zgłoszenia | – | – | W kod |
| 130 | Błąd czyszczenia | brak zgłoszenia (tylko test `0x080638A0`) | – | – | W kod |
| 131 | Błąd wygaszania | licznik wygaszania ≥ 36001 tików (1 h) | – | blokada | W |
| 139 | Nieudane rozpalanie | wyczerpane próby rozpalania | potwierdzenie | blokada | W |
| 140 | Brak ognia/opału | drewno, stan 2: 18000 tików (30 min) i detektor przyrostu temperatury = 0 (nie czujnik jasności); modulacja: brak płomienia ≥ 3001 tików (5 min); trzecie miejsce w kodzie `0x0801F77E` należy do nieczynnego drugiego automatu palnika | potwierdzenie | blokada; kategoria krytyczna; drewno→pellet przełącza typ na pellet | W |
| 150 | Magazyn paliwa: brak paliwa / czujnik maks. | 0x352B (15) cykli transportu (po 55 s) bez sygnału pełnego (0x2FF w1 < 2000) | potwierdzenie (`0x08025134`); silnik rusza zaraz po nim | magazyn stop i blokada startów | W emulacja r.99 (5 cykli → 260 s) |
| 151 | Rezerwa paliwa (magazyn) | 0x3529 = 1 i 0x2FF w2 ≥ 2000 (0x352A = 0); także po zaniku modułu 0x7F, razem z alarmem 123 | w2 < 2000 albo 0x3529 = 0 | info | W emulacja r.98 |
| 160 | Wyczyść wymiennik | 0x3123 = 1 i suma spalonego paliwa ≥ podstawa 0x3125 + 0x3128 (1500 kg); podstawa = suma z chwili zgłoszenia | potwierdzenie | info | W emulacja r.98 (licznik) |
| 161 | Wyczyść palnik | 0x3124 = 1 i suma ≥ podstawa 0x3126 + 0x3127 (300 kg) | potwierdzenie | info | W emulacja r.98 (licznik) |
| 200 | Błąd czyszczenia rusztu | **brak zgłoszenia w FW2213TK**; jest tylko w zbiorze blokujących (test `0x08062C22`) | – | (blokada, gdyby wystąpił) | W kod |
| 201 | Uszkodzenie dmuchawy palnika | tylko przy 0x299D „HALL Activated” = 1: przez 600 tików (60 s) dmuchawa ON i obroty 0x299C ≤ 0x300E·100 albo dmuchawa OFF i obroty > 0x300E·100 → flaga BO+0x60 (`0x08025A0A`) → zgłoszenie (`0x08062B56`) | flaga = 0; po potwierdzeniu flaga i licznik zerowane (`0x08025A46`) | pellet: **blokada** (stan 10, flaga trzymania BO+0x1FC = 1); **drewno: brak blokady** – co 1 s cykl stanów 1 → 10 → 0 → 1, dmuchawa pulsuje 20 %/0 aż do potwierdzenia po powrocie obrotów [W emulacja r.99]; to samo robią na drewnie alarmy 4, 6 i 51; zachowanie wygląda na przeoczenie producenta, w zamienniku nie powielać | W (runda 87, pellet: HALL=1, 0 obr./min w stanie 7 → alarm po 63 s, stan 10 trwale; na drewnie palnik wraca 10 → 0 → 1 co 1 s [N]) |
| 202 | Otwarte drzwi kotła | brak zgłoszenia | – | – | W kod |
| 203 | Poziom tlenu bardzo niski | moduł lambda aktywny, stan 5, tlen < 5,0 % przez ≥ 9001 tików (15 min) (`0x08062DB2`; licznik u16 BO+0x27C). Osobno ta sama funkcja ustawia flagę BO+0x280 = „tlen < cel 0x371D − 2,0 %” (podtrzymanie 10 przebiegów, BO+0x27E); **nie** jest ona warunkiem alarmu [W kod] | tlen ≥ 5 % | info (brak w zbiorze blokujących) | W emulacja r.96 |
| 204–206 | Przepływ powietrza za niski / przepływomierz nieskalibrowany / uszkodzony | brak zgłoszenia | – | – | W kod |
| 250 | Słaba bateria w czujniku zewnętrznym | 0x3505 = 2, bateria (0x1C8 B3–4) < 2500 mV przez 10800 s (3 h) | odczyt ≥ 2500, sam | info | W emulacja r.99 (licznik) |
| 251–254 | Słaba bateria w czujniku pokojowym 1–4 | czujnik obiegu typu 5: bateria (0x1C9+n B3–4) < 2000 mV przez 10800 s | bateria ≥ 2000 albo status 3 | info | W emulacja r.98 (251, licznik) |

**Wnioski dla zamiennika:**
1. Alarmy obiegów i modułów mają kod = baza + indeks (20+n, 24+n, 80+n, 251+n, 100+n).
2. **Dotyczy pelletu; na drewnie 4, 6, 51 i 201 nie blokują (cykl 10 → 0 → 1 co 1 s), trzyma tylko 140 [W emulacja r.99].** Blokada (stan 10): 4, 6, 51, 131, 139, 140, 201 (oraz 200, którego ten firmware nie zgłasza); potwierdzenia wymagają wszystkie poza 51, który puszcza sam po uzupełnieniu paliwa [W emulacja, r.96]. Stop (mode 0): 2 i 5 (też czekają na potwierdzenie), 53 (wraca sam) (test w `boiler_main_tick` 0x08068EEA/0x08068EFA/0x08068F38) [W], 1 [W emulacja r.99, wraca sam], 110 (natychmiastowy stan 0).
3. Dwanaście kodów (7, 8, 43, 116–120, 124, 130, 200, 202, 204–206) ma tekst, ale **ten firmware ich nie zgłasza** – są dla innych wersji osprzętu (przepływomierz, drzwi, spaliny). Zamiennik może je pominąć albo zaimplementować według własnego osprzętu.
4. Czujnik w zwarciu (raw 0) najpierw daje alarm „przegrzania” (2/6), po 20–30 s alarm czujnika (1/4/30) – patrz runda 78.
