# Macierz pokrycia RE (runda 89; liczona: `python3 tools/coverage_matrix.py`)

**Co to jest.** Zestawienie, gdzie wiedza jest, a gdzie jej brak, policzone z danych (adresy funkcji i identyfikatory parametrów wymienione w dokumentach vs. katalog funkcji i statyczna mapa odczytów). To nie jest ocena „procent gotowości” – brak szacunków.

**Poziomy dowodu** używane w całej dokumentacji: **[W kod]** = przeczytane w deasemblacji; **[W emul.]** = zmierzone w emulatorze Unicorn; **[W kocioł]** = odczytane z realnego kotła użytkownika (odczyt parametrów 2026-12-16, tylko wartości, brak ramek PDO poza skanem SDO); **[Ś]** wnioskowane; **[N]** niepewne. **Sprzęt: żadna część nie została zweryfikowana na sprzęcie w ruchu** (brak podsłuchu CAN).

## 1. Funkcje logiki aplikacji vs dokumentacja

Zakres: funkcje sklasyfikowane jako logika aplikacji (`klasyfikacja_funkcji_v4.tsv`, klasy APP_LOGIKA, APP_LOGIKA?, INNE?) w obszarach logiki (0x08010000–0x0802A000 i 0x08061000–0x08080000; obszar 0x0802A–0x08061 to GUI/TouchGFX, poza zakresem). **Razem 569 funkcji, 120352 B; opisanych 562 funkcji (98 %), 119852 B (99 % bajtów).** Klasyfikator ma szum (klasa „?”), a podział na podsystemy to przedziały adresów od kotwic z PSEUDOKOD §0a – wiersz = obszar, nie dowód przynależności [Ś].

| obszar (od adresu) | podsystem | funkcji | opisanych | bajtów | opisanych B | pokrycie | PID czytane statycznie | największe nieopisane (rozmiar@adres) | opis behawioralny (poza adresami) |
|---|---|---|---|---|---|---|---|---|---|
| `0x080101ac` | Start systemu, konstruktory, tabela rejestracji parametrów | 9 | 9 | 54918 | 54918 | 100 % | 0 |  |  |
| `0x0801d92c` | Kanały I/O modułów CAN, nadzór węzłów, timery programowe | 121 | 119 | 8842 | 8692 | 98 % | 7 |  |  |
| `0x080200d0` | SDO serwer (0x604/0x584) | 6 | 5 | 966 | 944 | 97 % | 0 |  | serwer SDO opisany **behawioralnie** (bez adresów funkcji): PROTOKOL_CAN §2 [W], `sdo_scan.csv`, emulacja – do zamiennika wystarcza |
| `0x080204a4` | Kaskada | 3 | 3 | 400 | 400 | 100 % | 13 |  |  |
| `0x08020640` | Zapalarka, detektor płomienia, filtr temperatury kotła/spalin | 33 | 32 | 1594 | 1412 | 88 % | 2 | 182@0x080207e6 |  |
| `0x08020cd2` | Agregator odbiorników ciepła | 15 | 15 | 764 | 764 | 100 % | 1 |  |  |
| `0x08020fce` | Rozsyłanie zmienionych parametrów (param_push) | 10 | 10 | 1700 | 1700 | 100 % | 0 |  |  |
| `0x08021748` | Tabela parametrów: odczyt/zapis/EEPROM | 32 | 32 | 12746 | 12746 | 100 % | 1 |  |  |
| `0x08024e6c` | Menedżer alarmów | 22 | 22 | 2346 | 2346 | 100 % | 3 |  |  |
| `0x080258d8` | Dmuchawa/wentylator spalin, biblioteka PID | 9 | 9 | 870 | 870 | 100 % | 11 |  |  |
| `0x08026384` | Wyjścia dwustanowe, tryby testowe | 33 | 33 | 4786 | 4786 | 100 % | 16 |  |  |
| `0x080280fc` | Autokonfiguracja modułów, wyjścia wykonawcze | 27 | 27 | 2226 | 2226 | 100 % | 13 |  |  |
| `0x0802906e` | RTC / czas / pomocnicze | 19 | 19 | 894 | 894 | 100 % | 0 |  | RTC: akcesory czasu/daty `0x08028F18`/`0x08028FF8` opisane w ANALIZA_FUNKCJI (leżą w obszarze 0x080280FC); reszta obszaru bez opisu [Ś] |
| `0x08061518` | Obszar przed palnikiem (nierozpoznany) | 20 | 20 | 2334 | 2334 | 100 % | 0 |  |  |
| `0x08062b0c` | Palnik: tik, selektor stanów, handlery stanów | 32 | 32 | 5542 | 5542 | 100 % | 46 |  |  |
| `0x080640de` | Podajniki, paliwo (księgowanie, alarmy 50/51) | 12 | 12 | 880 | 880 | 100 % | 9 |  |  |
| `0x080666ee` | Warstwa dostępu do parametrów dla GUI (BOOT+GUI) | 45 | 45 | 3348 | 3348 | 100 % | 0 |  | warstwa GUI (BOOT+GUI): zachowanie w DRZEWO_USTAWIEN / EKRANY_ZASOBY; nie wpływa na sterowanie – niski priorytet |
| `0x08068a68` | Kocioł: mode, pompa kotła, regulator mocy, mieszacz powrotu | 21 | 21 | 3156 | 3156 | 100 % | 60 |  |  |
| `0x0806e3c4` | Obiegi CO 1–4 | 3 | 3 | 1690 | 1690 | 100 % | 108 |  |  |
| `0x0806ea62` | Temperatura zewnętrzna, lato/zima | 3 | 3 | 174 | 174 | 100 % | 5 |  |  |
| `0x0806fb68` | HAL / RTC / pomocnicze (0x0806F–0x08071) | 40 | 40 | 3214 | 3214 | 100 % | 0 |  |  |
| `0x08071d38` | CWU, pompa CWU, cyrkulacja, antylegionella | 33 | 30 | 4448 | 4302 | 96 % | 11 |  |  |
| `0x08073798` | Solar | 3 | 3 | 516 | 516 | 100 % | 11 |  |  |
| `0x08073b80` | CAN RX: dekodery PDO/SDO, moduły lambda/przepływomierze | 18 | 18 | 1998 | 1998 | 100 % | 9 |  |  |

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
| **czytany przez logikę** (statyka v2) | 351 (w tym 67 instancji o tej samej nazwie, np. CO2–CO4) | **1** (luka specyfikacji) |
| **nieczytany** w statyce | 82 (RO/wyjścia/CAN lub tablice poza trackerem) | 221 (głównie GUI, harmonogramy, Wi-Fi, liczniki – `PARAMETRY_MARTWE.md`) |

Dowolny dokument (także LOGIKA/MAPA/KONFIGURACJE) wymienia 507 z 655 parametrów.

### 3a. Czytane przez logikę, nieopisane kanonicznie – lista luk

Najpierw te czytane w funkcjach palnika/kotła (priorytet dla zamiennika), potem reszta. Format: PID nazwa – funkcje czytające.

- `0x2250` Burner brightness – 0x08020924

## 4. Alarmy (tabela zbiorcza `ALARMY.md`)

Wiersze: 33; wg kolumny „pewność”: W kod: 32, inne: 1. Alarmy z oznaczeniem Ś/N/„inne” (warunek wnioskowany lub niepełny):

- 1 Uszkodzenie czujnika kotła — pewność: W emulacja r.99
- 3 Uszkodzenie czujnika powrotu — pewność: W emulacja r.98
- 5 STB — pewność: W emulacja r.98
- 36 Uszkodzenie czujnika temp. zewnętrznej — pewność: W emulacja r.99 (przewodowy), r.98 (radiowy, liczn
- 50 Rezerwa paliwa — pewność: W (runda 79)
- 52 Zalecany coroczny przegląd — pewność: W emulacja r.98
- 53 Ciśnienie kotła — pewność: W (runda 74)
- 110 Komunikacja z modułem BIG (0x56) — pewność: W (runda 78)
- 115 Komunikacja z modułem Lambda — pewność: W emulacja r.98
- 116 Komunikacja z modułem Mini 0 — pewność: W emulacja r.99
- 123 Komunikacja z modułem Mini 7 (magazyn) — pewność: W emulacja r.98
- 150 Magazyn paliwa: brak paliwa / czujnik ma — pewność: W emulacja r.99 (5 cykli → 260 s)
- 151 Rezerwa paliwa (magazyn) — pewność: W emulacja r.98
- 160 Wyczyść wymiennik — pewność: W emulacja r.98 (licznik)
- 161 Wyczyść palnik — pewność: W emulacja r.98 (licznik)
- 201 Uszkodzenie dmuchawy palnika — pewność: W (runda 87, pellet: HALL=1, 0 obr./min w stanie 7
- 203 Poziom tlenu bardzo niski — pewność: W emulacja r.96
- 250 Słaba bateria w czujniku zewnętrznym — pewność: W emulacja r.99 (licznik)

## 5. Co zostaje (stan na rundę 99)

**Z kodu (bez kotła):** brak otwartych pytań o sterowanie. Zostają drobne pytania o GUI (`KATALOG_EKRANOW.md`), funkcje GUI i biblioteki z §1 oraz parametry z §3a, bez wpływu na logikę.

**Tylko na sprzęcie** (procedury: `PLAN_TESTOW_SPRZET.md`): faktyczny ruch i okresy na magistrali; które z trzech sterowań dmuchawy jest podłączone (0x201 / 0x556 / 0x356); polaryzacja styku STB; reakcja modułów na zanik ramek; bity 0x256 B2 0x20 i 0x445 B6; adresy kaskady; znaczenie pól Wi-Fi; czasy i moc na realnym kotle.

