# Katalog ekranów FW2213TK (HMI igneoTOUCH)

Metoda: inwentarz statyczny `makeTransition<>` (37 instancji → 18 widoków, **W**); render przez wstrzyknięcie oczekującego przejścia (`tools/ekrany_skok.py`, pikselowo zweryfikowane, **W**); warunki z sweepów parametrów w emulatorze (**Ś**); powiązania parametrów z odczytów RAM podczas renderu (`docs/ekrany_wiazania.json`, **Ś**).

## 1. Widoki (18)

| Widok (ctor) | Instancje | goto | Tytuł | Parametry czytane przy renderze |
|---|---|---|---|---|
| 0x803bdf0 | 1 | 0x8047f3a | Ekran główny (kafle: Ogrzewanie 1/2, CWU, Kocioł; pasek dolny) | 55 (zob. ekrany_wiazania.json) |
| 0x804bf7c | 2,3,4 | 0x8047fa2,0x8047fc4,0x8047fe6 | MENU (lista; pozycje warunkowe) | 7 (zob. ekrany_wiazania.json) |
| 0x804c33e | 5,6,7 | 0x8048036,0x8048058,0x804807a | KOCIOŁ (ciśnienie, energia, T. powrotu) | 14 (zob. ekrany_wiazania.json) |
| 0x804cce0 | 8,9,10 | 0x80480ca,0x80480ec,0x804810e | PALNIK (jasność, obroty, T. palnika) | 27 (zob. ekrany_wiazania.json) |
| 0x804d19c | 11,12,13 | 0x804817e,0x80481a0,0x80481c2 | Ogrzewanie/CWU – tryb (A) | 22 (zob. ekrany_wiazania.json) |
| 0x804d5d0 | 14,15,16 | 0x8048212,0x8048234,0x8048256 | Ogrzewanie/CWU – tryb (B) | 8 (zob. ekrany_wiazania.json) |
| 0x804d8a0 | 17,18 | 0x8048312,0x8048334 | INTERNET (zmiany zdalne, WiFi) | 22 (zob. ekrany_wiazania.json) |
| 0x804de50 | 19,20,21 | 0x8048356,0x8048374,0x8048392 | BUFOR | 11 (zob. ekrany_wiazania.json) |
| 0x804e020 | 22,23 | 0x80483d4,0x80483f2 | SOLARY | 7 (zob. ekrany_wiazania.json) |
| 0x804e1bc | 24,25 | 0x8048410,0x804842e | MAGAZYN PALIWA | 6 (zob. ekrany_wiazania.json) |
| 0x804e34c | 26,27 | 0x804844c,0x804846a | KASKADA | 20 (zob. ekrany_wiazania.json) |
| 0x804e5ac | 28 | 0x8048492 | NASTAWY (histereza) | 4 (zob. ekrany_wiazania.json) |
| 0x804fbe6 | 29,30 | 0x80484d0,0x80484ee | HISTORIA ALARMÓW | 63 (zob. ekrany_wiazania.json) |
| 0x8050b30 | 31,32 | 0x804852c,0x804854a | INFO | 4 (zob. ekrany_wiazania.json) |
| 0x8050bc0 | 33 | 0x80485a0 | TEST WYJŚĆ | 25 (zob. ekrany_wiazania.json) |
| 0x8051100 | 34 | 0x80485c8 | PROGRAM (harmonogram Pn/Wt…) | 8 (zob. ekrany_wiazania.json) |
| 0x80515dc | 35 | 0x804861a | PALNIK (<) | 5 (zob. ekrany_wiazania.json) |
| 0x80516c4 | 36,37 | 0x8048658,0x8048676 | SIEĆ | 1 (zob. ekrany_wiazania.json) |

## 2. Warunki widoczności (sweepy; reszta konfiguracji bez wpływu na te widoki)

| Parametr | Wartość | Efekt | Dowód |
|---|---|---|---|
| 8454 Hot water configuration | 1 | kafel CWU (kran) na ekranie głównym | `zasoby/ekrany/osie/main_hw1_domyslna_vs_8454-1.png` |
| 8455 Buffer configuration | 1 | pozycja „Bufor” w MENU | `zasoby/ekrany/osie/cmp_inst2_26.png` |
| 8456 Solar configuration | 1 | pozycja „Solary” w MENU | j.w. |
| 13605 Additional fuel storage | 1 | pozycja „Dodatkowy magazyn paliwa” w MENU | j.w. |
| 13580/13594 kaskada (master, liczba slave) | 1 / 3 | pozycja Kaskada; ekran KASKADA rysuje MASTER + SLAVE 1..3 (przy domyślnych pusty) | j.w. (render #26) |
| 8453 Heating configuration | 1/2 | liczba obwodów CO / Solary (zob. drzewo niżej) | menu_tree_ch2*.json |
| 13568 Main module type, 13570 CH expansion module type | 1 | **brak** zmiany struktury widoków (tylko drobne różnice pikseli, niezbadane) | sweepy skok_mainmod1/chexp1 |

Uwaga: zestaw ekranów 8,9,10,16,19,21,22,28,33,35 różni się pikselowo we WSZYSTKICH konfiguracjach względem `skok_def` (artefakt bazy: poke parametrów vs brak) – nie traktować jako zależności od konfiguracji **[N]**.

## Drzewo menu (z crawla emulatora)

Baza: konfiguracja domyslna (menu_tree_broad_deeper.json). Pewnosc: S (osiagalnosc z crawla; warunek = para parametrow, ktorych zmiana go wywoluje).

### Konfiguracja domyslna

- **main «Turned off | Monday»** [main] id=[6, 213]
  - tap [[200, 225], [185, 250]] -> 200,225 «Turned off | MAIN | BURNER | brightness=» [main>200,225]
  - tap [[120, 75], [120, 125], [120, 175], [120, 225], [105, 250]] -> 120,75 «Fuel | Monday | E» [main>120,75]
  - tap [[35, 250]] -> 35,250 «MENU» [main>35,250]
  - tap [[245, 250]] -> 200,175 «HEATING 1» [main>35,250>200,175]
  - tap [[445, 250]] EDYCJA 0x2005
- **200,225 «Turned off | MAIN | BURNER | brightness=»** [main>200,225] id=[6, 38, 41, 336, 338, 343, 344, 345]
  - tap [[330, 225], [245, 250], [310, 250], [375, 250], [445, 250]] -> 330,225 «Air correction [%] | Min power [%] | Max power [%] | Test fuel mass [kg/h]» [main>200,225>330,225]
  - tap [[410, 20]] -> main «Turned off | Monday» [main]
- **330,225 «Air correction [%] | Min power [%] | Max power [%] | Test fuel mass [kg/h]»** [main>200,225>330,225] id=[143, 147, 148, 149, 150]
  - tap [[410, 20]] -> main «Turned off | Monday» [main]
- **120,75 «Fuel | Monday | E»** [main>120,75] id=[37, 213, 477]
  - tap [[245, 250]] EDYCJA 0x2266
  - tap [[445, 250]] -> main «Turned off | Monday» [main]
- **35,250 «MENU»** [main>35,250] id=[39]
  - tap [[200, 75], [120, 75]] -> 200,75 «BOILER» [main>35,250>200,75]
  - tap [[200, 125], [120, 125], [330, 125]] -> 200,125 «Turned off | MENU | BURNER | brightness=» [main>35,250>200,125]
  - tap [[200, 175], [120, 175], [330, 175]] -> 200,175 «HEATING 1» [main>35,250>200,175]
  - tap [[200, 225], [120, 225], [330, 225]] -> 200,225 «MENU | ALARM HISTORY» [main>35,250>200,225]
  - tap [[330, 75]] EDYCJA 0x3628
  - tap [[35, 250], [105, 250], [185, 250], [245, 250], [310, 250], [375, 250]] -> 35,250 «INFO» [main>35,250>35,250]
  - tap [[410, 20]] -> main «Turned off | Monday» [main]
- **200,75 «BOILER»** [main>35,250>200,75] id=[40]
  - tap [[200, 225], [120, 75], [120, 125], [330, 75], [330, 125], [330, 175]] EDYCJA 0x3628
  - tap [[245, 250], [310, 250]] -> 245,250 «Set temperature [°C] | Histeresis on [°C] | Histeresis off [°C]» [main>35,250>200,75>245,250]
- **245,250 «Set temperature [°C] | Histeresis on [°C] | Histeresis off [°C]»** [main>35,250>200,75>245,250] id=[35, 98, 99]
  - tap [[410, 20]] -> main «Turned off | Monday» [main]
- **200,125 «Turned off | MENU | BURNER | brightness=»** [main>35,250>200,125] id=[6, 39, 41, 336, 338, 343, 344, 345, 436]
  - tap [[330, 225], [245, 250], [310, 250], [375, 250], [445, 250]] -> 330,225 «Air correction [%] | Min power [%] | Max power [%] | Test fuel mass [kg/h]» [main>200,225>330,225]
  - tap [[410, 20]] -> main «Turned off | Monday» [main]
- **200,175 «HEATING 1»** [main>35,250>200,175] id=[42]
  - tap [[330, 225], [245, 250], [310, 250], [375, 250], [445, 250]] -> 330,225 «Comfort temperature [°C] | Economical temperature [°C] | Histeresis [°C] | Work mode» [main>35,250>200,175>330,225]
  - tap [[410, 20]] -> main «Turned off | Monday» [main]
- **330,225 «Comfort temperature [°C] | Economical temperature [°C] | Histeresis [°C] | Work mode»** [main>35,250>200,175>330,225] id=[93, 94, 97, 107, 109, 172]
  - tap [[35, 250], [105, 250], [185, 250], [245, 250], [310, 250], [375, 250]] -> 35,250 «Comfort temperature [°C] | Economical temperature [°C] | Histeresis [°C] | Work mode» [main>35,250>200,175>330,225>35,250]
  - tap [[410, 20]] -> main «Turned off | Monday» [main]
- **35,250 «Comfort temperature [°C] | Economical temperature [°C] | Histeresis [°C] | Work mode»** [main>35,250>200,175>330,225>35,250] id=[93, 94, 97, 107, 109, 172, 173]
- **200,225 «MENU | ALARM HISTORY»** [main>35,250>200,225] id=[39, 51]
  - tap [[410, 20]] -> main «Turned off | Monday» [main]
- **35,250 «INFO»** [main>35,250>35,250] id=[52]
  - tap [[410, 20]] -> main «Turned off | Monday» [main]

### Konfiguracja `buffer`: 8455 (Buffer configuration)=1

- nowe ekrany: ['main>35,250>200,225>330,225']
- znikajace ekrany: ['main>35,250>200,175>330,225>35,250']
  - + main>35,250>200,225 tap [245, 250] -> main>35,250>200,225>330,225
  - + main>35,250>200,225 tap [310, 250] -> main>35,250>200,225>330,225
  - + main>35,250>200,225 tap [330, 225] -> main>35,250>200,225>330,225
  - + main>35,250>200,225 tap [375, 250] -> main>35,250>200,225>330,225
  - + main>35,250>200,225 tap [445, 250] -> main>35,250>200,225>330,225
  - + main>35,250>200,225>330,225 tap [120, 125] -> None
  - + main>35,250>200,225>330,225 tap [120, 75] -> None
  - + main>35,250>200,225>330,225 tap [200, 125] -> None
  - + main>35,250>200,225>330,225 tap [200, 75] -> None
  - + main>35,250>200,225>330,225 tap [330, 125] -> None
  - + main>35,250>200,225>330,225 tap [330, 75] -> None
  - + main>35,250>200,225>330,225 tap [410, 20] -> None

### Konfiguracja `cascade`: 8453 (Heating configuration)=1, 13580 (Is this device cascade master)=1, 13594 (Cascade slaves number)=3

- nowe ekrany: ['main>35,250>200,225>330,225', 'main>35,250>200,75>330,225']
- znikajace ekrany: ['main>35,250>200,175>330,225>35,250', 'main>35,250>200,75>245,250']
  - + main>35,250>200,225 tap [245, 250] -> main>35,250>200,225>330,225
  - + main>35,250>200,225 tap [310, 250] -> main>35,250>200,225>330,225
  - + main>35,250>200,225 tap [330, 225] -> main>35,250>200,225>330,225
  - + main>35,250>200,225 tap [375, 250] -> main>35,250>200,225>330,225
  - + main>35,250>200,225 tap [445, 250] -> main>35,250>200,225>330,225
  - + main>35,250>200,225>330,225 tap [105, 250] -> None
  - + main>35,250>200,225>330,225 tap [120, 125] -> None
  - + main>35,250>200,225>330,225 tap [120, 175] -> None
  - + main>35,250>200,225>330,225 tap [120, 225] -> None
  - + main>35,250>200,225>330,225 tap [120, 75] -> None
  - + main>35,250>200,225>330,225 tap [185, 250] -> None
  - + main>35,250>200,225>330,225 tap [200, 125] -> None
  - + main>35,250>200,225>330,225 tap [200, 175] -> None
  - + main>35,250>200,225>330,225 tap [200, 225] -> None
  - + main>35,250>200,225>330,225 tap [200, 75] -> None
  - + main>35,250>200,225>330,225 tap [245, 250] -> None
  - + main>35,250>200,225>330,225 tap [310, 250] -> None
  - + main>35,250>200,225>330,225 tap [330, 125] -> None
  - + main>35,250>200,225>330,225 tap [330, 175] -> None
  - + main>35,250>200,225>330,225 tap [330, 225] -> None
  - + main>35,250>200,225>330,225 tap [330, 75] -> None
  - + main>35,250>200,225>330,225 tap [35, 250] -> None
  - + main>35,250>200,225>330,225 tap [375, 250] -> None
  - + main>35,250>200,225>330,225 tap [410, 20] -> None
  - + main>35,250>200,225>330,225 tap [445, 250] -> None
  - + main>35,250>200,75 tap [105, 250] -> EDYCJA 0x3628
  - + main>35,250>200,75 tap [120, 225] -> EDYCJA 0x3628
  - + main>35,250>200,75 tap [200, 175] -> EDYCJA 0x3628
  - + main>35,250>200,75>330,225 tap [120, 125] -> None
  - + main>35,250>200,75>330,225 tap [120, 175] -> None
  - + main>35,250>200,75>330,225 tap [120, 75] -> None
  - + main>35,250>200,75>330,225 tap [200, 125] -> None
  - + main>35,250>200,75>330,225 tap [200, 175] -> None
  - + main>35,250>200,75>330,225 tap [200, 75] -> None
  - + main>35,250>200,75>330,225 tap [330, 125] -> None
  - + main>35,250>200,75>330,225 tap [330, 175] -> None
  - + main>35,250>200,75>330,225 tap [330, 75] -> None
  - + main>35,250>200,75>330,225 tap [410, 20] -> None
  - - main>35,250>200,75 tap [120, 125] -> EDYCJA 0x3628
  - - main>35,250>200,75 tap [120, 75] -> EDYCJA 0x3628
  - - main>35,250>200,75 tap [330, 125] -> EDYCJA 0x3628
  - - main>35,250>200,75 tap [330, 175] -> EDYCJA 0x3628
  - - main>35,250>200,75 tap [35, 250] -> EDYCJA 0x3628

### Konfiguracja `bufcasc`: 8455 (Buffer configuration)=1, 13580 (Is this device cascade master)=1, 13594 (Cascade slaves number)=2

- nowe ekrany: ['main>35,250>200,225>330,225', 'main>35,250>200,75>330,225', 'main>35,250>35,250>330,225']
- znikajace ekrany: ['main>35,250>200,175>330,225>35,250', 'main>35,250>200,75>245,250']
  - + main>35,250>200,225 tap [245, 250] -> main>35,250>200,225>330,225
  - + main>35,250>200,225 tap [310, 250] -> main>35,250>200,225>330,225
  - + main>35,250>200,225 tap [330, 225] -> main>35,250>200,225>330,225
  - + main>35,250>200,225 tap [375, 250] -> main>35,250>200,225>330,225
  - + main>35,250>200,225 tap [445, 250] -> main>35,250>200,225>330,225
  - + main>35,250>200,225>330,225 tap [120, 125] -> None
  - + main>35,250>200,225>330,225 tap [120, 75] -> None
  - + main>35,250>200,225>330,225 tap [200, 125] -> None
  - + main>35,250>200,225>330,225 tap [200, 75] -> None
  - + main>35,250>200,225>330,225 tap [330, 125] -> None
  - + main>35,250>200,225>330,225 tap [330, 75] -> None
  - + main>35,250>200,225>330,225 tap [410, 20] -> None
  - + main>35,250>200,75 tap [105, 250] -> EDYCJA 0x3628
  - + main>35,250>200,75 tap [120, 175] -> EDYCJA 0x3628
  - + main>35,250>200,75 tap [200, 175] -> EDYCJA 0x3628
  - + main>35,250>200,75>330,225 tap [120, 125] -> None
  - + main>35,250>200,75>330,225 tap [120, 175] -> None
  - + main>35,250>200,75>330,225 tap [120, 75] -> None
  - + main>35,250>200,75>330,225 tap [200, 125] -> None
  - + main>35,250>200,75>330,225 tap [200, 175] -> None
  - + main>35,250>200,75>330,225 tap [200, 75] -> None
  - + main>35,250>200,75>330,225 tap [330, 125] -> None
  - + main>35,250>200,75>330,225 tap [330, 175] -> None
  - + main>35,250>200,75>330,225 tap [330, 75] -> None
  - + main>35,250>200,75>330,225 tap [410, 20] -> None
  - + main>35,250>35,250 tap [245, 250] -> main>35,250>35,250>330,225
  - + main>35,250>35,250 tap [310, 250] -> main>35,250>35,250>330,225
  - + main>35,250>35,250 tap [330, 225] -> main>35,250>35,250>330,225
  - + main>35,250>35,250 tap [375, 250] -> main>35,250>35,250>330,225
  - + main>35,250>35,250 tap [445, 250] -> main>35,250>35,250>330,225
  - + main>35,250>35,250>330,225 tap [105, 250] -> None
  - + main>35,250>35,250>330,225 tap [120, 125] -> None
  - + main>35,250>35,250>330,225 tap [120, 175] -> None
  - + main>35,250>35,250>330,225 tap [120, 225] -> None
  - + main>35,250>35,250>330,225 tap [120, 75] -> None
  - + main>35,250>35,250>330,225 tap [185, 250] -> None
  - + main>35,250>35,250>330,225 tap [200, 125] -> None
  - + main>35,250>35,250>330,225 tap [200, 175] -> None
  - + main>35,250>35,250>330,225 tap [200, 225] -> None
  - + main>35,250>35,250>330,225 tap [200, 75] -> None
  - + main>35,250>35,250>330,225 tap [245, 250] -> None
  - + main>35,250>35,250>330,225 tap [310, 250] -> None
  - + main>35,250>35,250>330,225 tap [330, 125] -> None
  - + main>35,250>35,250>330,225 tap [330, 175] -> None
  - + main>35,250>35,250>330,225 tap [330, 225] -> None
  - + main>35,250>35,250>330,225 tap [330, 75] -> None
  - + main>35,250>35,250>330,225 tap [35, 250] -> None
  - + main>35,250>35,250>330,225 tap [375, 250] -> None
  - + main>35,250>35,250>330,225 tap [410, 20] -> None
  - + main>35,250>35,250>330,225 tap [445, 250] -> None
  - - main>35,250>200,75 tap [120, 75] -> EDYCJA 0x3628
  - - main>35,250>200,75 tap [200, 225] -> EDYCJA 0x3628
  - - main>35,250>200,75 tap [330, 175] -> EDYCJA 0x3628
  - - main>35,250>200,75 tap [35, 250] -> EDYCJA 0x3628

### Konfiguracja `ch2`: 8453 (Heating configuration)=1, 8293 (CH program)=2

- nowe ekrany: brak
- znikajace ekrany: ['main>35,250>200,175>330,225>35,250']
  - + main>35,250>200,75 tap [120, 225] -> EDYCJA 0x3628
  - + main>35,250>200,75 tap [185, 250] -> EDYCJA 0x3628
  - + main>35,250>200,75 tap [200, 125] -> EDYCJA 0x3628
  - + main>35,250>200,75 tap [200, 175] -> EDYCJA 0x3628
  - - main>35,250>200,75 tap [200, 225] -> EDYCJA 0x3628
  - - main>35,250>200,75 tap [330, 125] -> EDYCJA 0x3628

### Konfiguracja `ch2b`: 8453 (Heating configuration)=2

- nowe ekrany: ['main>330,225', 'main>330,225>330,225', 'main>330,225>330,225>35,250']
- znikajace ekrany: ['main>35,250>200,175>330,225', 'main>35,250>200,175>330,225>35,250', 'main>35,250>200,225']
  - + main tap [310, 250] -> main>330,225
  - + main tap [330, 225] -> main>330,225
  - + main>330,225 tap [245, 250] -> main>330,225>330,225
  - + main>330,225 tap [310, 250] -> main>330,225>330,225
  - + main>330,225 tap [330, 225] -> main>330,225>330,225
  - + main>330,225 tap [375, 250] -> main>330,225>330,225
  - + main>330,225 tap [410, 20] -> main
  - + main>330,225 tap [445, 250] -> main>330,225>330,225
  - + main>330,225>330,225 tap [105, 250] -> main>330,225>330,225>35,250
  - + main>330,225>330,225 tap [120, 125] -> main>330,225>330,225
  - + main>330,225>330,225 tap [120, 175] -> main>330,225>330,225
  - + main>330,225>330,225 tap [120, 225] -> main>330,225>330,225
  - + main>330,225>330,225 tap [120, 75] -> main>330,225>330,225
  - + main>330,225>330,225 tap [185, 250] -> main>330,225>330,225>35,250
  - + main>330,225>330,225 tap [200, 125] -> main>330,225>330,225
  - + main>330,225>330,225 tap [200, 175] -> main>330,225>330,225
  - + main>330,225>330,225 tap [200, 225] -> main>330,225>330,225
  - + main>330,225>330,225 tap [200, 75] -> main>330,225>330,225
  - + main>330,225>330,225 tap [245, 250] -> main>330,225>330,225>35,250
  - + main>330,225>330,225 tap [310, 250] -> main>330,225>330,225>35,250
  - + main>330,225>330,225 tap [330, 125] -> main>330,225>330,225
  - + main>330,225>330,225 tap [330, 175] -> main>330,225>330,225
  - + main>330,225>330,225 tap [330, 225] -> main>330,225>330,225
  - + main>330,225>330,225 tap [330, 75] -> main>330,225>330,225
  - + main>330,225>330,225 tap [35, 250] -> main>330,225>330,225>35,250
  - + main>330,225>330,225 tap [375, 250] -> main>330,225>330,225>35,250
  - + main>330,225>330,225 tap [410, 20] -> main
  - + main>330,225>330,225 tap [445, 250] -> main>330,225>330,225>35,250
  - + main>330,225>330,225>35,250 tap [445, 250] -> None

### Konfiguracja `solar`: 8453 (Heating configuration)=1

- nowe ekrany: ['main>35,250>200,225>330,225']
- znikajace ekrany: ['main>35,250>200,175>330,225>35,250']
  - + main>35,250>200,225 tap [245, 250] -> main>35,250>200,225>330,225
  - + main>35,250>200,225 tap [310, 250] -> main>35,250>200,225>330,225
  - + main>35,250>200,225 tap [330, 225] -> main>35,250>200,225>330,225
  - + main>35,250>200,225 tap [375, 250] -> main>35,250>200,225>330,225
  - + main>35,250>200,225 tap [445, 250] -> main>35,250>200,225>330,225
  - + main>35,250>200,225>330,225 tap [120, 125] -> None
  - + main>35,250>200,225>330,225 tap [120, 175] -> None
  - + main>35,250>200,225>330,225 tap [120, 75] -> None
  - + main>35,250>200,225>330,225 tap [200, 125] -> None
  - + main>35,250>200,225>330,225 tap [200, 175] -> None
  - + main>35,250>200,225>330,225 tap [200, 75] -> None
  - + main>35,250>200,225>330,225 tap [330, 125] -> None
  - + main>35,250>200,225>330,225 tap [330, 175] -> None
  - + main>35,250>200,225>330,225 tap [330, 75] -> None
  - + main>35,250>200,225>330,225 tap [410, 20] -> None

### Konfiguracja `in17`: 13830 (Input IN17 config)=1

- nowe ekrany: brak
- znikajace ekrany: brak
  - + main>35,250>200,75 tap [120, 225] -> EDYCJA 0x3628
  - + main>35,250>200,75 tap [185, 250] -> EDYCJA 0x3628
  - + main>35,250>200,75 tap [200, 125] -> EDYCJA 0x3628
  - + main>35,250>200,75 tap [200, 175] -> EDYCJA 0x3628
  - - main>35,250>200,75 tap [200, 225] -> EDYCJA 0x3628
  - - main>35,250>200,75 tap [330, 125] -> EDYCJA 0x3628

### Konfiguracja `outtemp1`: 13573 (Outside temperature sensor configuration)=1

- nowe ekrany: brak
- znikajace ekrany: brak

### Konfiguracja `outtemp2`: 13573 (Outside temperature sensor configuration)=2

- nowe ekrany: ['main>35,250>200,75>330,225']
- znikajace ekrany: ['main>35,250>200,75>245,250']
  - + main>35,250>200,75 tap [105, 250] -> EDYCJA 0x3628
  - + main>35,250>200,75 tap [120, 225] -> EDYCJA 0x3628
  - + main>35,250>200,75 tap [200, 175] -> EDYCJA 0x3628
  - + main>35,250>200,75>330,225 tap [120, 125] -> main>35,250>200,75>330,225
  - + main>35,250>200,75>330,225 tap [120, 175] -> main>35,250>200,75>330,225
  - + main>35,250>200,75>330,225 tap [120, 75] -> main>35,250>200,75>330,225
  - + main>35,250>200,75>330,225 tap [200, 125] -> main>35,250>200,75>330,225
  - + main>35,250>200,75>330,225 tap [200, 175] -> main>35,250>200,75>330,225
  - + main>35,250>200,75>330,225 tap [200, 75] -> main>35,250>200,75>330,225
  - + main>35,250>200,75>330,225 tap [330, 125] -> main>35,250>200,75>330,225
  - + main>35,250>200,75>330,225 tap [330, 175] -> main>35,250>200,75>330,225
  - + main>35,250>200,75>330,225 tap [330, 75] -> main>35,250>200,75>330,225
  - + main>35,250>200,75>330,225 tap [410, 20] -> main
  - - main>35,250>200,75 tap [120, 125] -> EDYCJA 0x3628
  - - main>35,250>200,75 tap [120, 75] -> EDYCJA 0x3628
  - - main>35,250>200,75 tap [330, 125] -> EDYCJA 0x3628
  - - main>35,250>200,75 tap [330, 175] -> EDYCJA 0x3628
  - - main>35,250>200,75 tap [35, 250] -> EDYCJA 0x3628


## 3b. Wyniki sondowania emulatorem (przebiegi 1–10, `tools/ekrany_skok.py`, `ekrany_stany.py`, `ekrany_popupy.py`, `ekrany_edycje.py`, `ekrany_scroll.py`, `ekrany_menu_koniec.py`)
Pewnosc: S (zachowanie emulatora; hash obrazu zalezny od momentu zrzutu, porownywane zestawy tekstow/bitmap).

### P1 (KOCIOŁ/PALNIK)
- 14090 Boiler image selector: 0 i 3 = ten sam obrazek (wysoki czerwony), 1 = szafka z podajnikiem, 2 = duży z lejem -> OSIA MODELU KOTŁA (bitmapy 11/12/13). Dotyczy main + KOCIOŁ.
- 13578 return temp sensor=1 -> w KOCIOŁ pojawia się "T. powrotu=0.0"; 13581 pressure sensor=1 -> "Ciśnienie=0.0"; 13865 energy meter 1/2 -> format głównej liczby bez dziesiętnych.
- 8483 lambda=1 -> PALNIK: pasek dolny z ikoną wentylatora + wartość '100' (moduł lambda) .
- widok 0x804d19c czyta CH (8865,8869,8292..) = CO ; 0x804d5d0 czyta Hot water 1 = CWU.
### P1 korekta (uwaga użytkownika): wniosek "8483 lambda dodaje wentylator i 100" był NIEPEWNY: render bazowy PALNIK złapany w trakcie rysowania (settle za krótki); ikona wentylatora i ikona wykresu obecne też w bazie; zestawy text/bitmap identyczne. -> powtórka P3 z EXTRA=3 settle.
### P2 (CO / CWU)
- CO (0x804d19c): 8865 room temp sensor type i 8869 CH sensor use zmieniają obecność dużej liczby temp. pokojowej (0.0) i formatu; 8292 CH program=1 zmienia globalnie bitmapy paska (28,32,51,52..) i ikonę trybu (off/eco/comf/zegar).
- CWU (0x804d5d0): 8212 program 1/2/3 -> ikona trybu (księżyc eco / zegar / słońce comf), bitmapy 126,124; 14153 circ pump=1 -> bitmapy 139-143 (ikona pompy cyrkulacyjnej).
- UWAGA metodologiczna: nagłówek 'KOCIOŁ' widoczny na ekranie CO/CWU = nieodświeżony tytuł (artefakt jump-render), nie realny tytuł. fb zależy od czasu settle -> porównywać zestawy text/bitmap, nie fb.
### P3 KOREKTA PALNIK (zweryfikowane z EXTRA=3 settle, uwaga użytkownika słuszna)
- Wentylator + liczba (100) w dolnym lewym rogu PALNIK są w BAZIE (8483=0) i zależą od dmuchawy: 8788 Burner blower=50 -> pokazuje "50"; 8844=50 też zmienia. NIE od modułu lambda.
- 8483 lambda=1 dodaje WYŁĄCZNIE wiersz "tlen[%]=0.0" (w bazie pusta luka między jasność a T. palnika). 8835 blower test: bez wpływu na ten ekran.
### P4 (BUFOR/SOLARY/MAGAZYN/KASKADA – wartości dynamiczne)
- BUFOR: dwie główne temp. (górna/dolna z 8466/8467, zadane 8832/8469 w "65°C"); lewa kolumna 3 czujników T1..T3 (12657-12659) widoczna tylko gdy czujniki obecne (> -300); render przy 8466=600 pokazuje "60.0".
- SOLARY: status tekst "Stop"/"Praca" z 12576, moc "P=...W" z 8449, T kolektora z 8457; pompa 12572 -> ikona w dolnym pasku (trójkąt w kółku).
- MAGAZYN PALIWA: kropka czujnika poziomu (13604/13610) zmienia kolor (szara->zielona); silniki 13602/13603 -> ikona w dolnym pasku (ślimak).
- KASKADA: liczba kart kotłów = 1 + 13594 (slave count) (przy 13594=0 brak kart); każda karta: temp., numer poziomu mocy (13585-13588) w prawym dolnym rogu; "Stopień mocy" + licznik czasu zawsze; 8202-8204 temp. slave.
### P5 (statusy; jeden boot ekrany_stany.py)
- 8199 Burner state -> tekst statusu na main: 0 Wyłączony, 1 Rozpalanie, 2 Rozżarzanie, 3 Moc 1, 4 Moc 2, 5 Modulacja, 6 Wygaszanie, 7 Czyszczenie, 8 Podtrzymanie, 9 Postój, 10 Alarm, >=11 brak tekstu (tekst id: 6,8,9,10,11,12,13,7,14,15,16).
- 8957 CH status (ekran CO) -> 0 Wyłączony(6), 1 Grzanie(27), 2 Wybieg(28), 3 Oczekiwanie(29), 4 Stop(32), 5 Ochrona kotła(30), 6 Alarm(31), 7 Lato(33), 8 Źródło blokuje(34), >=9 Wyłączony.
- 8197 Boiler on/off nie zmienia tekstów main (zmienia tylko ikonę zasilania).
- Język 5 = polski w tabeli tekstów (S[5]).
### P6 (TEST WYJŚĆ / HISTORIA ALARMÓW)
- TEST WYJŚĆ (widok 0x8050bc0): zestaw tekstów/bitmap identyczny dla 8454,8456,13605,8453=1/2,8455,13580/13594,8483 => lista testów statyczna (nie zależy od tych osi); filtrowanie wierszy ewentualnie od obecności modułów [N].
- HISTORIA ALARMÓW: wpis alarmu (16461 liczba, 16400+ rejestr, 16420+ timestamp) -> tekst alarmu (np. 5 -> "STB" id 360). Do enumeracji kodów alarmów.
### P7 kody alarmów (rejestr 16400+ -> tekst): 1 czujnik kotła(275), 2 przegrzanie kotła(276), 3 czujnik powrotu(362), 4 czujnik palnika/podajnika(311), 5 STB(360), 6 przegrzanie palnika/podajnika(312), 7 przerwanie obwodu bezpieczeństwa(361), 8 czujnik temp.(402); 9..32 brak tekstu (w zakresie 0-32).
### P8 popupy edycji (ekrany_edycje.py)
- 4 typy okien: (1) SUWAK numeryczny (tytuł+wartość+min/max+suwak, −/+ w (150,205)/(300,205), OK (415,230)) – NASTAWY: 8195 Boiler set manual temp (60-80), 8712 on hysteresis, 8849 off hysteresis (+ "Moc dmuchawy modulacja" wiersz 4 niezbadany); (2) KLAWIATURA (zakładki ABC/abc/123.0/?!&) – INTERNET: 3 pola (SSID/KEY/…), (3) EDYTOR HARMONOGRAMU dnia (PROGRAM: wiersze Poniedziałek..; przyciski Pn..Nd, Kopiuj), (4) TEST WYJŚĆ: wiersze z 3-stanowym przełącznikiem A/OFF/ON (parametr testu, np. 0x311f).
- Przyciski dolnego paska PALNIK i CO otwierają NASTAWY (nie popup).
- Pozostałe widoki (KOCIOŁ/BUFOR/SOLARY/MAGAZYN/KASKADA): dolny pasek -> NASTAWY, brak popupów w polu listy.
### P9 listy przewijane
- MENU (wszystkie opcje wł.): Kocioł, Palnik, Ogrzewanie obwód 1, Ciepła woda użytkowa, Bufor, Dodatkowy magazyn paliwa, Kaskada, Solary, Historia alarmów, Informacje o programie, Poziom menu (PIN), Konfiguracja – 3 przewinięcia (4 okna po ~4 wiersze).
- TEST WYJŚĆ: 5 okien przewijania; wiersze: Magazyn paliwa transport/podajnik, Podajnik palnika, Podajnik, Pompa kotłowa, Ruszt, Wymiennik, Zapalarka, Dm., Pompa solarna, WentWyc, Pompa CWU, Pompa cyrkulacyjna CWU, Pompa CO¹, Mieszacz CO¹ (CLOSE/OPEN), Mieszacz powrotu; tryb A/OFF/ON.
- PROGRAM: 2 przewinięcia (dni Pn..Nd). KOCIOŁ: 1 (zmiana ekranu). NASTAWY/PALNIK/KASKADA/INTERNET/ALARMY: brak nowych tekstów przy swipe (hash zmienny = animacja).
### P10 koniec MENU
- "Historia alarmów" -> HISTORIA ALARMÓW (NR, KOD, Powstanie, Potwierdz., NIEAKTYWNY, POTWIERDŹ; alarm "Komunikacja z modułem Lambda"); "Informacje o programie" -> INFO (igneoTouch v.., Controller by Estyma); "Konfiguracja" -> ekran KONFIGURACJA: Moc dmuchawy modulacja [%], Rezerwa zbiornika paliwa, Uśrednianie temp. zewnętrznej, Temperatura przełączenia ..., Auto synchronizacja zegara, Kalibracja czujnika zew. (edycja: suwak / klawiatura numeryczna 123.0); "Poziom menu (PIN)" -> okno "Wpisz PIN" (klawiatura).

Poprawka: wczesniejsza teza "8483 lambda dodaje wentylator i 100 w PALNIK" byla bledna (patrz P3).

### Kody alarmow (rejestr 16400+ -> tekst, widok HISTORIA ALARMOW)
1 czujnik kotla; 2 przegrzanie kotla; 3 czujnik powrotu; 4 czujnik palnika/podajnika; 5 STB; 6 przegrzanie palnika/podajnika; 7 przerwanie obwodu bezpieczenstwa palnika; 8 czujnik temp. spalin; 20-23 czujniki pokojowe 1-4; 24-27 czujniki CO1-CO4; 30 czujnik CWU; 31 bufor gora; 32 bufor dol (9-19, 28-29 bez tekstu w zakresie 0-32). Dodatkowo alarm komunikacji z modulem Lambda.

## 3c. Pokrycie bitmap (przebieg GUI-1: `tools/ekrany_bitmapy.py`)
Dla każdego widoku podmieniano po kolei parametry czytane przy renderze (`ekrany_wiazania.json`) na kilka wartości i zapisywano nowe odczyty tablicy BitmapData. Wynik: `docs/bm_<widok>.json` (baza + {parametr:{wartość:[bitmapy]}}), `docs/bitmapy_wyzwalacze.json` (bitmapa → [widok, parametr, wartość]), `docs/bitmapy_pokrycie.json`.
- **150 z 188 bitmap** zaobserwowano w jakimkolwiek renderze (wcześniej 76 w jednej konfiguracji); 140 w stanie bazowym, 10 wyzwalanych parametrem: bitmapy 11/12 (inny kocioł) ← 14090=1/2; 53 ← 13826 (rezerwa paliwa); 106 ← 8559 (stan mieszacza CO); 125 ← 8292=3 (program CO); 139–143 ← 8823 (pompa kotła; ikony animowane).
- **38 niewidzianych** (`zasoby/ekrany/niewidziane_bitmapy.png`), rozpoznane wzrokiem **[N]**: popup edycji (102 „−”, 110 „OK”, 117 „+”, 164/166 suwak pionowy), ikony pozycji menu/ustawień (90 komunikaty, 92/93 klucz 2/3 = poziomy serwisowe, 95 sieć, 97 dźwięk alarmu, 98 statystyki, 100 przełącznik, 101 WiFi, 1, 16, 18), ikony kafli (145/147 obwód CO 1/2, 176 CWU, 44/45 płomień, 183 kocioł-stop, 173 kominiarz, 33 dom, 55 wykres), znaczniki stanów (120/121 płatek śniegu, 129 MAN, 136 zegar M, 151/152 kontrolka, 57/60/61, 26, 27, 64). Pojawiają się w oknach popup i na ekranach/stanach niewyrenderowanych jump-renderem (popup, ekrany serwisowe).

## 4. Niewiadome (jawnie)

- Popupy: 4 typy opisane w P8 (suwak, klawiatura, edytor harmonogramu, tri-state testu); pelna lista parametrow za wierszami KONFIGURACJA/NASTAWY czesciowa (suwak 8195/8712/8849 potwierdzone) **[Ś]**.
- Oś modelu kotła, obecność modułów (heartbeat/TPDO) i wartości dynamiczne (alarmy) nieprzebadane **[N]**.
- Dwie triady asercji bez referencji w kodzie (0x8075df6.., 0x8075f40..) – widoki wylinkowane **[Ś]**.
- Widoki 0x804d19c/0x804d5d0: dokładna rola (CO/CWU, A/B) do potwierdzenia **[N]**.

### Aktualizacja pokrycia bitmap (dalsze sondy, `tools/ekrany_sciezki.py`)
Dalsze celowane ścieżki (KONFIGURACJA, SIEĆ, ekran CO=2 obwody, histereza PALNIK, historia alarmów z wpisem, powiadomienie serwisowe) dały **3 kolejne** bitmapy: 102/110/117 to przyciski popupu suwaka liczbowego ("−", "OK", "+") — ten sam popup występuje pod wieloma ekranami (NASTAWY, KONFIGURACJA, INTERNET, MENU), więc wcześniej liczyły się jako "niewidziane" tylko dlatego, że żaden z pierwszych 18 jump-renderów nie otwierał popupu.
**Pokrycie: 153/188 (81%).** Pozostałe 35 (`zasoby/ekrany/niewidziane_bitmapy.png`) nie zostały wywołane mimo sond w: KONFIGURACJA (pełna lista + popupy), SIEĆ, ekran CO z 2 obwodami, histereza PALNIK (drag), HISTORIA ALARMÓW z aktywnym wpisem, powiadomienie o przeglądzie serwisowym. Prawdopodobnie wymagają: stanu z żywej magistrali CAN (obecność/brak modułu, błąd komunikacji), rzadkich kombinacji parametrów, lub są przygotowane na warianty sprzętu nieużywane w tej instalacji (np. inny model kotła/palnika). Dalsze poszukiwanie ma malejący zwrot — zawieszone na rzecz drzewa widgetów.
