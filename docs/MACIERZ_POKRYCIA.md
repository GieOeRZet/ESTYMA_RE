# Macierz pokrycia RE (runda 89; liczona: `python3 tools/coverage_matrix.py`)

**Co to jest.** Zestawienie, gdzie wiedza jest, a gdzie jej brak, policzone z danych (adresy funkcji i identyfikatory parametrów wymienione w dokumentach vs. katalog funkcji i statyczna mapa odczytów). To nie jest ocena „procent gotowości” – brak szacunków.

**Poziomy dowodu** używane w całej dokumentacji: **[W kod]** = przeczytane w deasemblacji; **[W emul.]** = zmierzone w emulatorze Unicorn; **[W kocioł]** = odczytane z realnego kotła użytkownika (odczyt parametrów 2026-12-16, tylko wartości, brak ramek PDO poza skanem SDO); **[Ś]** wnioskowane; **[N]** niepewne. **Sprzęt: żadna część nie została zweryfikowana na sprzęcie w ruchu** (brak podsłuchu CAN).

## 1. Funkcje logiki aplikacji vs dokumentacja

Zakres: funkcje sklasyfikowane jako logika aplikacji (`klasyfikacja_funkcji_v4.tsv`, klasy APP_LOGIKA, APP_LOGIKA?, INNE?) w obszarach logiki (0x08010000–0x0802A000 i 0x08061000–0x08080000; obszar 0x0802A–0x08061 to GUI/TouchGFX, poza zakresem). **Razem 569 funkcji, 120352 B; opisanych 172 funkcji (30 %), 90602 B (75 % bajtów).** Klasyfikator ma szum (klasa „?”), a podział na podsystemy to przedziały adresów od kotwic z PSEUDOKOD §0a – wiersz = obszar, nie dowód przynależności [Ś].

| obszar (od adresu) | podsystem | funkcji | opisanych | bajtów | opisanych B | pokrycie | PID czytane statycznie | największe nieopisane (rozmiar@adres) | opis behawioralny (poza adresami) |
|---|---|---|---|---|---|---|---|---|---|
| `0x080101ac` | Start systemu, konstruktory, tabela rejestracji parametrów | 9 | 3 | 54918 | 54270 | 98 % | 0 | 284@0x08011ae4, 192@0x08011c28 |  |
| `0x0801d92c` | Kanały I/O modułów CAN, nadzór węzłów, timery programowe | 121 | 27 | 8842 | 3240 | 36 % | 7 | 506@0x0801e2d2, 328@0x0801f424, 240@0x0801f648 |  |
| `0x080200d0` | SDO serwer (0x604/0x584) | 6 | 0 | 966 | 0 | 0 % | 0 | 774@0x080200d0 | serwer SDO opisany **behawioralnie** (bez adresów funkcji): PROTOKOL_CAN §2 [W], `sdo_scan.csv`, emulacja – do zamiennika wystarcza |
| `0x080204a4` | Kaskada | 3 | 2 | 400 | 340 | 85 % | 13 |  |  |
| `0x08020640` | Zapalarka, detektor płomienia, filtr temperatury kotła/spalin | 33 | 10 | 1594 | 584 | 36 % | 2 | 182@0x080207e6, 122@0x08020690 |  |
| `0x08020cd2` | Agregator odbiorników ciepła | 15 | 5 | 764 | 308 | 40 % | 1 | 134@0x08020eaa, 120@0x08020f4a |  |
| `0x08020fce` | Rozsyłanie zmienionych parametrów (param_push) | 10 | 3 | 1700 | 492 | 28 % | 0 | 302@0x0802100c, 286@0x0802143c, 204@0x08021368 |  |
| `0x08021748` | Tabela parametrów: odczyt/zapis/EEPROM | 32 | 4 | 12746 | 10732 | 84 % | 1 | 610@0x0802417c, 330@0x08024a70, 176@0x08024cc0 |  |
| `0x08024e6c` | Menedżer alarmów | 22 | 11 | 2346 | 1054 | 44 % | 3 | 784@0x080253f4, 128@0x08025374, 124@0x08025704 |  |
| `0x080258d8` | Dmuchawa/wentylator spalin, biblioteka PID | 9 | 6 | 870 | 772 | 88 % | 11 |  |  |
| `0x08026384` | Wyjścia dwustanowe, tryby testowe | 33 | 9 | 4786 | 1234 | 25 % | 16 | 1302@0x0802789a, 904@0x08026cb8, 694@0x080275e0 |  |
| `0x080280fc` | Autokonfiguracja modułów, wyjścia wykonawcze | 27 | 11 | 2226 | 1546 | 69 % | 13 | 318@0x08028840, 152@0x08028148 |  |
| `0x0802906e` | RTC / czas / pomocnicze | 19 | 0 | 894 | 0 | 0 % | 0 | 194@0x080292ec | RTC: akcesory czasu/daty `0x08028F18`/`0x08028FF8` opisane w ANALIZA_FUNKCJI (leżą w obszarze 0x080280FC); reszta obszaru bez opisu [Ś] |
| `0x08061518` | Obszar przed palnikiem (nierozpoznany) | 20 | 1 | 2334 | 522 | 22 % | 0 | 512@0x080621d4, 364@0x0806291a, 134@0x08062a86 |  |
| `0x08062b0c` | Palnik: tik, selektor stanów, handlery stanów | 32 | 29 | 5542 | 5372 | 96 % | 46 | 120@0x08063e5c |  |
| `0x080640de` | Podajniki, paliwo (księgowanie, alarmy 50/51) | 12 | 10 | 880 | 870 | 98 % | 9 |  |  |
| `0x080666ee` | Warstwa dostępu do parametrów dla GUI (BOOT+GUI) | 45 | 0 | 3348 | 0 | 0 % | 0 | 408@0x08067630, 276@0x080673b4, 262@0x08067224 | warstwa GUI (BOOT+GUI): zachowanie w DRZEWO_USTAWIEN / EKRANY_ZASOBY; nie wpływa na sterowanie – niski priorytet |
| `0x08068a68` | Kocioł: mode, pompa kotła, regulator mocy, mieszacz powrotu | 21 | 17 | 3156 | 3118 | 98 % | 60 |  |  |
| `0x0806e3c4` | Obiegi CO 1–4 | 3 | 2 | 1690 | 1628 | 96 % | 108 |  |  |
| `0x0806ea62` | Temperatura zewnętrzna, lato/zima | 3 | 2 | 174 | 134 | 77 % | 5 |  |  |
| `0x0806fb68` | HAL / RTC / pomocnicze (0x0806F–0x08071) | 40 | 1 | 3214 | 412 | 12 % | 0 | 222@0x08071584, 212@0x08070518, 198@0x0806fd78 |  |
| `0x08071d38` | CWU, pompa CWU, cyrkulacja, antylegionella | 33 | 11 | 4448 | 2344 | 52 % | 11 | 342@0x08072b22, 324@0x08072f18, 268@0x080731aa |  |
| `0x08073798` | Solar | 3 | 2 | 516 | 514 | 99 % | 11 |  |  |
| `0x08073b80` | CAN RX: dekodery PDO/SDO, moduły lambda/przepływomierze | 18 | 6 | 1998 | 1116 | 55 % | 9 | 232@0x08074518, 146@0x08073ca6, 122@0x08074008 |  |

## 2. Handlery palnika: parametry czytane vs opis w SPEC §3 / PSEUDOKOD §3

Kolumna „nieopisane” to parametry, które funkcja **czyta** (statyka v2), a których PID nie pada w SPEC §3 ani PSEUDOKOD §3 – kandydaci na luki w specyfikacji (część może być opisana w innej sekcji, np. PID w §4/§6).

| funkcja | rola | czyta PID | w SPEC/PSEUDO §3 | nieopisane w §3 (PID – nazwa; opisane gdzie indziej: *) |
|---|---|---|---|---|
| `0x08063240` | selektor stanów (pellet) | 0 | 0 |  |
| `0x080633C6` | stan 7 Czyszczenie | 4 | 4 |  |
| `0x080634FE` | stan 1 Rozpalanie | 4 | 4 |  |
| `0x08063C04` | stan 2 Rozżarzanie | 5 | 5 |  |
| `0x0806391C` | stan 5 Modulacja (dozowanie, limiter) | 5 | 3 | 0x3605 Lambda oxygen control*; 0x4005 Burner power [%]* |
| `0x08063B42` | stan 8 Podtrzymanie (pellet) | 5 | 5 |  |
| `0x080636D2` | stan 6 Wygaszanie | 4 | 4 |  |
| `0x08063F24` | dmuchawa w modulacji | 2 | 0 | 0x2273 Burner blower corretion*; 0x4005 Burner power [%]* |
| `0x08063E5C` | krzywa dmuchawy | 5 | 0 | 0x2261 blower char. 1*; 0x2262 blower char. 2*; 0x2263 blower char. 3*; 0x2264 blower char. 4*; 0x2265 blower char. 5* |
| `0x08062B0C` | tik palnika (limit pracy, alarmy) | 10 | 3 | 0x2153 Burner inertia [min]*; 0x2260 Burner storage feeder work time during refuling [s]*; 0x2266 Refueling need request*; 0x2272 Feeder rate [dkg/h]*; 0x2295 Burner feeder test*; 0x3700 Storage feeder period [s]*; 0x4008 Burning type active* |
| `0x08063FC2` | zimny start (BKPSRAM) | 1 | 0 | 0x4008 Burning type active* |
| `0x08062E76` | alarmy/przełączanie typu paliwa | 3 | 1 | 0x226c Burner feeder temperature [dC]*; 0x374d Burner plug disc. possible* |
| `0x080631C6` | drewno: stan 1 | 1 | 1 |  |
| `0x08063026` | drewno: stan 2 | 1 | 1 |  |
| `0x080630D4` | drewno: stan 5 | 1 | 1 |  |
| `0x08063174` | drewno: stan 8 | 1 | 1 |  |
| `0x08063D44` | moc %: próbkowanie dozowania | 1 | 1 |  |
| `0x08063DD8` | moc %: średnia ważona | 0 | 0 |  |
| `0x08063AB8` | watchdog płomienia | 0 | 0 |  |
| `0x08063804` | przejście do alarmu 140 | 0 | 0 |  |
| `0x08063840` | stan 10 (alarm) – wejście | 0 | 0 |  |
| `0x08063690` | reset do stanu 0 | 0 | 0 |  |

## 3. Parametry (655)

| | wymieniony w SPEC/PSEUDO/ALARMY/PROTOKOL (to nie dowód poprawności, zob. `auto/AUDYT_W.md`) | niewymieniony tam |
|---|---|---|
| **czytany przez logikę** (statyka v2) | 352 (w tym 67 instancji o tej samej nazwie, np. CO2–CO4) | **0** (luka specyfikacji) |
| **nieczytany** w statyce | 81 (RO/wyjścia/CAN lub tablice poza trackerem) | 222 (głównie GUI, harmonogramy, Wi-Fi, liczniki – `PARAMETRY_MARTWE.md`) |

Dowolny dokument (także LOGIKA/MAPA/KONFIGURACJE) wymienia 506 z 655 parametrów.

### 3a. Czytane przez logikę, nieopisane kanonicznie – lista luk

Najpierw te czytane w funkcjach palnika/kotła (priorytet dla zamiennika), potem reszta. Format: PID nazwa – funkcje czytające.


## 4. Alarmy (tabela zbiorcza `ALARMY.md`)

Wiersze: 32; wg kolumny „pewność”: W kod: 30, Ś: 1, inne: 1. Alarmy z oznaczeniem Ś/N/„inne” (warunek wnioskowany lub niepełny):

- 1 Uszkodzenie czujnika kotła — pewność: W zgłoszenie / Ś reakcja
- 3 Uszkodzenie czujnika powrotu — pewność: W emulacja r.98
- 5 STB — pewność: W emulacja r.98
- 36 Uszkodzenie czujnika temp. zewnętrznej — pewność: W emulacja (radiowy r.98, licznik)
- 50 Rezerwa paliwa — pewność: W (runda 79)
- 52 Zalecany coroczny przegląd — pewność: W emulacja r.98
- 53 Ciśnienie kotła — pewność: W (runda 74)
- 110 Komunikacja z modułem BIG (0x56) — pewność: W (runda 78)
- 115 Komunikacja z modułem Lambda — pewność: W emulacja r.98
- 123 Komunikacja z modułem Mini 7 (magazyn) — pewność: W emulacja r.98
- 150 Magazyn paliwa: brak paliwa / czujnik ma — pewność: W (runda 86: 5 cykli → 260 s)
- 151 Rezerwa paliwa (magazyn) — pewność: W emulacja r.98
- 160 Wyczyść wymiennik — pewność: W emulacja r.98 (licznik)
- 161 Wyczyść palnik — pewność: W emulacja r.98 (licznik)
- 201 Uszkodzenie dmuchawy palnika — pewność: W (runda 87, pellet: HALL=1, 0 obr./min w stanie 7
- 203 Poziom tlenu bardzo niski — pewność: W emulacja r.96

## 5. Co zostaje (stan na rundę 92)

**Z kodu (bez kotła):** zob. §1 (największe nieopisane funkcje), §2 (parametry czytane w handlerach, nieopisane w §3), §3a (parametry czytane, nieopisane w ogóle). Otwarte konkretne pytania: `AUDYT_SPOJNOSCI.md` §C (C6, C7).

**Wymaga podsłuchu / sprzętu** (kod tego nie rozstrzyga; procedury: `PLAN_TESTOW_SPRZET.md`): które z trzech sterowań dmuchawy jest fizycznie użyte (0x201 / 0x556 / 0x356); rozbieżność odczytu u8 przez SDO (256+v vs 0..255); znaczenie nieudokumentowanych słów PDO modułu IO BIG; heartbeat i okresowy ruch modułów; zachowanie przy utracie modułu na żywym obiegu; przebiegi czasowe na realnym kotle (czas stanów 1/2/7, moc %, dmuchawa) do porównania z modelem.

