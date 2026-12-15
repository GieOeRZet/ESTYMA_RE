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


## 4. Niewiadome (jawnie)

- Okna edycji (popupy) i listy przewijane: częściowo w drzewie (wiersze `EDYCJA`), pełny katalog popupów nie zrobiony **[N]**.
- Oś modelu kotła, obecność modułów (heartbeat/TPDO) i wartości dynamiczne (alarmy) nieprzebadane **[N]**.
- Dwie triady asercji bez referencji w kodzie (0x8075df6.., 0x8075f40..) – widoki wylinkowane **[Ś]**.
- Widoki 0x804d19c/0x804d5d0: dokładna rola (CO/CWU, A/B) do potwierdzenia **[N]**.
