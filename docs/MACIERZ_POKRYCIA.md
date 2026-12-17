# Macierz pokrycia RE (runda 89; liczona: `python3 tools/coverage_matrix.py`)

**Co to jest.** Zestawienie, gdzie wiedza jest, a gdzie jej brak, policzone z danych (adresy funkcji i identyfikatory parametrów wymienione w dokumentach vs. katalog funkcji i statyczna mapa odczytów). To nie jest ocena „procent gotowości” – brak szacunków.

**Poziomy dowodu** używane w całej dokumentacji: **[W kod]** = przeczytane w deasemblacji; **[W emul.]** = zmierzone w emulatorze Unicorn; **[W kocioł]** = odczytane z realnego kotła użytkownika (odczyt parametrów 2026-12-16, tylko wartości, brak ramek PDO poza skanem SDO); **[Ś]** wnioskowane; **[N]** niepewne. **Sprzęt: żadna część nie została zweryfikowana na sprzęcie w ruchu** (brak podsłuchu CAN).

## 1. Funkcje logiki aplikacji vs dokumentacja

Zakres: funkcje sklasyfikowane jako logika aplikacji (`klasyfikacja_funkcji_v4.tsv`, klasy APP_LOGIKA, APP_LOGIKA?, INNE?) w obszarach logiki (0x08010000–0x0802A000 i 0x08061000–0x08080000; obszar 0x0802A–0x08061 to GUI/TouchGFX, poza zakresem). **Razem 569 funkcji, 120352 B; opisanych 155 funkcji (27 %), 88378 B (73 % bajtów).** Klasyfikator ma szum (klasa „?”), a podział na podsystemy to przedziały adresów od kotwic z PSEUDOKOD §0a – wiersz = obszar, nie dowód przynależności [Ś].

| obszar (od adresu) | podsystem | funkcji | opisanych | bajtów | opisanych B | pokrycie | PID czytane statycznie | największe nieopisane (rozmiar@adres) | opis behawioralny (poza adresami) |
|---|---|---|---|---|---|---|---|---|---|
| `0x080101ac` | Start systemu, konstruktory, tabela rejestracji parametrów | 9 | 3 | 54918 | 54270 | 98 % | 0 | 284@0x08011ae4, 192@0x08011c28 |  |
| `0x0801d92c` | Kanały I/O modułów CAN, nadzór węzłów, timery programowe | 121 | 27 | 8842 | 3110 | 35 % | 7 | 506@0x0801e2d2, 408@0x0801f9b2, 328@0x0801f424 |  |
| `0x080200d0` | SDO serwer (0x604/0x584) | 6 | 0 | 966 | 0 | 0 % | 0 | 774@0x080200d0 | serwer SDO opisany **behawioralnie** (bez adresów funkcji): PROTOKOL_CAN §2 [W], `sdo_scan.csv`, emulacja – do zamiennika wystarcza |
| `0x080204a4` | Kaskada | 3 | 1 | 400 | 128 | 32 % | 13 | 212@0x08020530 |  |
| `0x08020640` | Zapalarka, detektor płomienia, filtr temperatury kotła/spalin | 33 | 8 | 1594 | 546 | 34 % | 2 | 182@0x080207e6, 122@0x08020690 |  |
| `0x08020cd2` | Agregator odbiorników ciepła | 15 | 5 | 764 | 308 | 40 % | 1 | 134@0x08020eaa, 120@0x08020f4a |  |
| `0x08020fce` | Rozsyłanie zmienionych parametrów (param_push) | 10 | 3 | 1700 | 492 | 28 % | 0 | 302@0x0802100c, 286@0x0802143c, 204@0x08021368 |  |
| `0x08021748` | Tabela parametrów: odczyt/zapis/EEPROM | 32 | 4 | 12746 | 10732 | 84 % | 1 | 610@0x0802417c, 330@0x08024a70, 176@0x08024cc0 |  |
| `0x08024e6c` | Menedżer alarmów | 22 | 9 | 2346 | 936 | 39 % | 3 | 784@0x080253f4, 128@0x08025374, 124@0x08025704 |  |
| `0x080258d8` | Dmuchawa/wentylator spalin, biblioteka PID | 9 | 5 | 870 | 566 | 65 % | 11 | 206@0x0802617c |  |
| `0x08026384` | Wyjścia dwustanowe, tryby testowe | 33 | 7 | 4786 | 1132 | 23 % | 16 | 1302@0x0802789a, 904@0x08026cb8, 694@0x080275e0 |  |
| `0x080280fc` | Autokonfiguracja modułów, wyjścia wykonawcze | 27 | 7 | 2226 | 876 | 39 % | 13 | 318@0x08028840, 304@0x0802847c, 216@0x080282a4 |  |
| `0x0802906e` | RTC / czas / pomocnicze | 19 | 0 | 894 | 0 | 0 % | 0 | 194@0x080292ec | RTC: akcesory czasu/daty `0x08028F18`/`0x08028FF8` opisane w ANALIZA_FUNKCJI (leżą w obszarze 0x080280FC); reszta obszaru bez opisu [Ś] |
| `0x08061518` | Obszar przed palnikiem (nierozpoznany) | 20 | 1 | 2334 | 522 | 22 % | 0 | 512@0x080621d4, 364@0x0806291a, 134@0x08062a86 |  |
| `0x08062b0c` | Palnik: tik, selektor stanów, handlery stanów | 32 | 28 | 5542 | 5292 | 95 % | 46 | 120@0x08063e5c |  |
| `0x080640de` | Podajniki, paliwo (księgowanie, alarmy 50/51) | 12 | 8 | 880 | 726 | 82 % | 9 |  |  |
| `0x080666ee` | Warstwa dostępu do parametrów dla GUI (BOOT+GUI) | 45 | 0 | 3348 | 0 | 0 % | 0 | 408@0x08067630, 276@0x080673b4, 262@0x08067224 | warstwa GUI (BOOT+GUI): zachowanie w DRZEWO_USTAWIEN / EKRANY_ZASOBY; nie wpływa na sterowanie – niski priorytet |
| `0x08068a68` | Kocioł: mode, pompa kotła, regulator mocy, mieszacz powrotu | 21 | 14 | 3156 | 2498 | 79 % | 60 | 286@0x0806955e, 214@0x08068fe4, 120@0x080691de |  |
| `0x0806e3c4` | Obiegi CO 1–4 | 3 | 2 | 1690 | 1628 | 96 % | 108 |  |  |
| `0x0806ea62` | Temperatura zewnętrzna, lato/zima | 3 | 2 | 174 | 134 | 77 % | 5 |  |  |
| `0x0806fb68` | HAL / RTC / pomocnicze (0x0806F–0x08071) | 40 | 1 | 3214 | 412 | 12 % | 0 | 222@0x08071584, 212@0x08070518, 198@0x0806fd78 |  |
| `0x08071d38` | CWU, pompa CWU, cyrkulacja, antylegionella | 33 | 12 | 4448 | 2440 | 54 % | 11 | 342@0x08072b22, 324@0x08072f18, 268@0x080731aa |  |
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
| `0x0806391C` | stan 5 Modulacja (dozowanie, limiter) | 5 | 3 | 0x3605 Lambda oxygen control; 0x4005 Burner power [%]* |
| `0x08063B42` | stan 8 Podtrzymanie (pellet) | 5 | 5 |  |
| `0x080636D2` | stan 6 Wygaszanie | 4 | 4 |  |
| `0x08063F24` | dmuchawa w modulacji | 2 | 0 | 0x2273 Burner blower corretion*; 0x4005 Burner power [%]* |
| `0x08063E5C` | krzywa dmuchawy | 5 | 0 | 0x2261 blower char. 1*; 0x2262 blower char. 2*; 0x2263 blower char. 3*; 0x2264 blower char. 4*; 0x2265 blower char. 5* |
| `0x08062B0C` | tik palnika (limit pracy, alarmy) | 10 | 3 | 0x2153 Burner inertia [min]; 0x2260 Burner storage feeder work time during refuling [s]*; 0x2266 Refueling need request*; 0x2272 Feeder rate [dkg/h]; 0x2295 Burner feeder test*; 0x3700 Storage feeder period [s]*; 0x4008 Burning type active |
| `0x08063FC2` | zimny start (BKPSRAM) | 1 | 0 | 0x4008 Burning type active |
| `0x08062E76` | alarmy/przełączanie typu paliwa | 3 | 1 | 0x226c Burner feeder temperature [dC]*; 0x374d Burner plug disc. possible |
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

| | opisany w SPEC/PSEUDO/ALARMY/PROTOKOL | nieopisany tam |
|---|---|---|
| **czytany przez logikę** (statyka v2) | 259 (w tym 67 instancji o tej samej nazwie, np. CO2–CO4) | **93** (luka specyfikacji) |
| **nieczytany** w statyce | 67 (RO/wyjścia/CAN lub tablice poza trackerem) | 236 (głównie GUI, harmonogramy, Wi-Fi, liczniki – `PARAMETRY_MARTWE.md`) |

Dowolny dokument (także LOGIKA/MAPA/KONFIGURACJE) wymienia 461 z 655 parametrów.

### 3a. Czytane przez logikę, nieopisane kanonicznie – lista luk

Najpierw te czytane w funkcjach palnika/kotła (priorytet dla zamiennika), potem reszta. Format: PID nazwa – funkcje czytające.

- `0x2006` Burner external permission – 0x08068a68
- `0x2153` Burner inertia [min] – 0x08062b0c
- `0x216f` CH mixer state – 0x0806955e
- `0x2253` Burner igniter – 0x08062e36
- `0x2268` exh. fan char. 1 – 0x080691de
- `0x226d` Burner storage feeding time [dS] – 0x080640de
- `0x226e` exh. fan char. 2 – 0x080691de
- `0x226f` exh. fan char. 3 – 0x08068a68, 0x080691de
- `0x2272` Feeder rate [dkg/h] – 0x08062b0c, 0x08063ed4
- `0x2275` exh. fan char. 4 – 0x080691de
- `0x2278` Hot water pump state – 0x0806967c
- `0x227a` exh. fan char. 5 – 0x080691de
- `0x2292` Fuel calorific [kWh/kg] – 0x08063ed4
- `0x22b9` CH mixer state – 0x0806955e
- `0x22ba` CH mixer state – 0x0806955e
- `0x22bb` CH mixer state – 0x0806955e
- `0x22bc` CH mixer state – 0x0806955e
- `0x299e` Boiler pump work mode – 0x08068a68
- `0x311c` Solar pump state – 0x0806967c
- `0x3123`  – 0x08068a68
- `0x3124`  – 0x08068a68
- `0x3125`  – 0x08068a68
- `0x3126`  – 0x08068a68
- `0x3602` Is fuel reserve – 0x08064162
- `0x3605` Lambda oxygen control – 0x0806391c
- `0x3606` Input IN17 config – 0x08064104
- `0x3749` Hot water circular pump state – 0x0806967c
- `0x374d` Burner plug disc. possible – 0x08062e36, 0x08062e76
- `0x4000` Boiler return temp [dC] – 0x08069158
- `0x4006` Power regulator [%] – 0x08068a68
- `0x4008` Burning type active – 0x08062b0c, 0x08063fc2
- `0x0005` Default settings request – 0x08028684, 0x08041c28, 0x0805a114, 0x0805a7b4 …
- `0x2016` Room measured temp – 0x0806e3c4
- `0x2017` Room measured temp – 0x0806e3c4
- `0x2018` Room measured temp – 0x0806e3c4
- `0x2019` Room measured temp – 0x0806e3c4
- `0x214e` Oxygen for 30% of power [%] – 0x0802647a
- `0x2152` Oxygen for 100% of power [%] – 0x0802647a
- `0x2164` Weather validity left time [min] – 0x0806ea62
- `0x2166` CH res [dC] – 0x0806e3c4
- `0x2167` CH res [dC] – 0x0806e3c4
- `0x2168` CH res [dC] – 0x0806e3c4
- `0x2169` CH res [dC] – 0x0806e3c4
- `0x216a` Exchanger cleaning request – 0x08075dd6
- `0x2214` Hot water 1 source – 0x08010de8, 0x08071eec
- `0x2254` Burner blower – 0x080258d8, 0x08025a0a
- `0x2288` Blower test power – 0x080258d8
- `0x228c` Exhaust fan power – 0x080258d8
- `0x2298` Exhaust fan test power – 0x080258d8
- `0x22a1` Room temp sensor type – 0x0806e3c4, 0x0806e834
- `0x22a2` Room temp sensor type – 0x0806e3c4, 0x0806e834
- `0x22a3` Room temp sensor type – 0x0806e3c4, 0x0806e834
- `0x22a4` Room temp sensor type – 0x0806e3c4, 0x0806e834
- `0x22c1` Room sensor cal [C] – 0x0806e834
- `0x22c2` Room sensor cal [C] – 0x0806e834
- `0x22c3` Room sensor cal [C] – 0x0806e834
- `0x22c4` Room sensor cal [C] – 0x0806e834
- `0x22d1` CH source – 0x08010de8
- `0x22d2` CH source – 0x08010de8
- `0x22d3` CH source – 0x08010de8
- `0x22d4` CH source – 0x08010de8
- `0x2301` CH thermostat state – 0x0806e3c4
- `0x2302` CH thermostat state – 0x0806e3c4
- `0x2303` CH thermostat state – 0x0806e3c4
- `0x2304` CH thermostat state – 0x0806e3c4
- `0x3001` Start burning wood – 0x080282a4
- `0x300d` Hot water priority – 0x08071d38
- `0x3120` Solar status – 0x08073798
- `0x3500` Main module type – 0x08010de8, 0x0802847c
- `0x3502` CH expansion module type – 0x0802847c
- `0x350b` Profile number – 0x08010de8, 0x0802847c
- `0x3519` Cascade current power lvel – 0x080204a4, 0x08020530
- `0x351b` Cascade timer to inc power lvel [s] – 0x08020530
- `0x351c` Cascade timer to dec power lvel [s] – 0x08020530
- `0x3522` External fuel storage motor 1 state – 0x080756ee
- `0x3529` Ext. fuel storage reserve sensor – 0x0807423c
- `0x352a` Ext. fuel stor. reserve sens. state – 0x0807423c
- `0x3629` Energy meter type – 0x08010de8
- `0x3718` Next service date timestamp – 0x08028768
- `0x3719` Confirm. service date timestamp – 0x08028768
- `0x3720` Outside temp. averaging period [h] – 0x080282a4
- `0x3747` Outside calibration [dC] – 0x0806ea96
- `0x4001` CH temp measured – 0x0806e834
- `0x4002` CH temp measured – 0x0806e834
- `0x4003` CH temp measured – 0x0806e834
- `0x4004` CH temp measured – 0x0806e834
- `0x400c` CH temp for -10C [C] – 0x0806e3c4
- `0x400d` CH temp for -10C [C] – 0x0806e3c4
- `0x400e` CH temp for -10C [C] – 0x0806e3c4
- `0x400f` CH temp for -10C [C] – 0x0806e3c4
- `0x404c` Alarm next index – 0x08024fbe
- `0x404d` Number of alarms – 0x08024fbe
- `0x404e` Request reset alarm memory – 0x08024e6c

## 4. Alarmy (tabela zbiorcza `ALARMY.md`)

Wiersze: 32; wg kolumny „pewność”: W kod: 28, Ś: 3, inne: 1. Alarmy z oznaczeniem Ś/N/„inne” (warunek wnioskowany lub niepełny):

- 1 Uszkodzenie czujnika kotła — pewność: W zgłoszenie / Ś reakcja
- 50 Rezerwa paliwa — pewność: W (runda 79)
- 53 Ciśnienie kotła — pewność: W (runda 74)
- 110 Komunikacja z modułem BIG (0x56) — pewność: W (runda 78)
- 115 Komunikacja z modułem Lambda — pewność: Ś
- 150 Magazyn paliwa: brak paliwa / czujnik ma — pewność: W (runda 86: 5 cykli → 260 s)
- 201 Uszkodzenie dmuchawy palnika — pewność: W (runda 87, pellet: HALL=1, 0 obr./min w stanie 7

## 5. Co zostaje (stan na koniec rundy 89)

**Z kodu (bez kotła):** zob. §1 (największe nieopisane funkcje), §2 (parametry czytane w handlerach, nieopisane w §3), §3a (parametry czytane, nieopisane w ogóle). Otwarte konkretne pytania: `AUDYT_SPOJNOSCI.md` §C (C6, C7).

**Wymaga podsłuchu / sprzętu** (kod tego nie rozstrzyga): które z trzech sterowań dmuchawy jest fizycznie użyte (0x201 / 0x556 / 0x356); rozbieżność odczytu u8 przez SDO (256+v vs 0..255); znaczenie nieudokumentowanych słów PDO modułu IO BIG; heartbeat i okresowy ruch modułów; zachowanie przy utracie modułu na żywym obiegu; przebiegi czasowe na realnym kotle (czas stanów 1/2/7, moc %, dmuchawa) do porównania z modelem.

