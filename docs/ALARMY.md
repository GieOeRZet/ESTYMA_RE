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
