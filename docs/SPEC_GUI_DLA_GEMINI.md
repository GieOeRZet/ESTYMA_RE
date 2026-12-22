# Specyfikacja GUI panelu kotła – brief dla Gemini (model obrazów „banana”)

Cel: zaprojektować nowy, nowoczesny interfejs dotykowy panelu kotła pelletowego (zamiennik igneoTOUCH). Niniejszy plik opisuje **co** ma być na każdym ekranie; **jak ma wyglądać** – wolność projektowa w granicach §2. Źródła: `KATALOG_EKRANOW.md`, `DRZEWO_USTAWIEN.md`, `EKRANY_ZASOBY.md`, zrzuty oryginału `zasoby/ekrany/ekran_NN.png`. Pominięto dane wrażliwe (Wi-Fi, PIN, kody dostępu).

## 1. Parametry sprzętowe
- Ekran 480×272 px (16:9 ≈ 1,76:1), pojemnościowy dotyk, brak klawiatury; kciuk/palec – cele dotykowe ≥ 44×44 px.
- Odległość odczytu 0,5–1,5 m, kotłownia (słabe światło, kurz) → duży kontrast, duże liczby.
- Eksport: PNG 480×272 na ekran (oraz wersja ×2 960×544), bez alfa dla tła.

## 2. Wytyczne wizualne
- Ciemny motyw (tło ~#1B1B1F, panele #26262B), tekst biały/jasnoszary, akcent marki czerwony (#E3231B – kolor kotła Tekla), akcent aktywności turkus/cyjan (#2EC4F1 – nawigacja „< MENU”, ikona domu), zieleń = praca OK, pomarańcz = ostrzeżenie, czerwony pulsujący = alarm.
- Czcionka bezszeryfowa, wąska (styl DIN/Roboto Condensed), liczby tabelaryczne; wielkość: wartości główne 48–64 px, etykiety 14–16 px.
- Układ stały: **górny pasek 36 px** (lewo: „< MENU”/„EKRAN GŁ.”, środek: tytuł, prawo: ikona użytkownika/serwis + dom), **dolny pasek 40 px** (skróty: wentylator, podajnik, ikony stanu, przycisk ustawień z zębatką), środek 196 px na treść.
- Ikony liniowe, jedna rodzina; ilustracja kotła (czerwony kocioł pelletowy z palnikiem po lewej i zasobnikiem) jako element główny ekranu startowego i KOCIOŁ; grzejnik żeberkowy na OGRZEWANIE.
- Stany: normalny / wciśnięty / nieaktywny (szary) / błąd. Bez gradientów 3D; subtelne cienie dopuszczalne.
- Polskie etykiety (UTF‑8: ąćęłńóśźż). Jednostki: °C, %, kW, kg/h, kg, bar, s, min.

## 3. Nawigacja (graf)
Ekran główny ⇄ MENU. MENU → Kocioł, Palnik, Ogrzewanie obwód 1 (2…4 gdy skonfigurowane), CWU, Bufor, Solary, Dodatkowy magazyn paliwa, Kaskada, Historia alarmów, Informacje o programie, Internet/Sieć. Z każdego ekranu: „dom” → ekran główny, „<” → poziom wyżej. Ekran główny: dotknięcie ilustracji kotła → PALNIK; kafel paliwa/zasobnika → Paliwo (uzupełnianie); kafel obwodu → OGRZEWANIE n; przycisk on/off kotła w dolnym pasku; ikona zębatki → ustawienia bieżącego ekranu. Pełne drzewo: `KATALOG_EKRANOW.md` (crawl).

## 4. Ekrany – opis widgetów i warunków
Warunki widoczności pochodzą z emulacji oryginału. Lista widgetów łączy oryginał z propozycjami projektowymi; tylko wiersze 12 i 13 porównano ze zrzutami, więc obecność danego widgetu w oryginale sprawdzaj w `zasoby/ekrany/`.
| # | Ekran | Widgety | Warunek widoczności |
|---|---|---|---|
| 1 | Główny | duża wartość temp. kotła (°C, z `Boiler temp`), napis stanu („Wyłączony”/„Praca”/„Alarm”) , ilustracja kotła, dzień tygodnia, harmonogram dobowy 0–24 h (czerwone pasy = grzanie), zegar, temp. zewn., zapas paliwa (kg), kafle obwodów, przycisk MENU, on/off | kafel CWU gdy `Hot water configuration`=1; kafle obwodów wg `Heating configuration` (1–4); temp. zewn. gdy czujnik skonfigurowany |
| 2 | MENU | lista pozycji z ikoną i strzałką „>” | Bufor gdy `Buffer configuration`=1; Solary gdy `Solar configuration`=1; Dodatkowy magazyn gdy `Additional fuel storage`=1; Kaskada gdy kaskada włączona; obwody wg `Heating configuration` |
| 3 | KOCIOŁ | ilustracja kotła, temp. zadana/aktualna, ciśnienie (bar), temp. powrotu, energia, przycisk programu AUTO/ręczny, mini‑harmonogram, histereza załącz./wyłącz. | ciśnienie gdy czujnik obecny |
| 4 | PALNIK | jasność płomienia, obroty dmuchawy, temp. palnika, moc [kW]/[%], spalanie [kg/h], stan; podekran: korekta powietrza, moc min/max, test ilości paliwa, wartość opałowa | podekran serwisowy za ikoną użytkownika |
| 5 | Paliwo | zasobnik (graficzny poziom), kg, przycisk „Uzupełniono”, czas pracy podajnika | zawsze |
| 6 | OGRZEWANIE n | grzejnik, temp. zadana (komfort/eko), tryb ręczny/pogodowy, histereza, kalibracja czujnika pokojowego, harmonogram Pn–Nd (24 pasy godzinowe), przycisk on/off | obwód 2–4 tylko gdy skonfigurowany; krzywa pogodowa tylko w trybie pogodowym |
| 7 | CWU | temp. zadana, temp. zasobnika, program, on/off | `Hot water configuration`=1 |
| 8 | BUFOR | schemat zbiornika, temp. góra/dół, progi min/max | `Buffer configuration`=1; czujniki tylko gdy odczyt > −30 °C |
| 9 | SOLARY | temp. kolektora, pompa solarna, status | `Solar configuration`=1 |
| 10 | MAGAZYN PALIWA | poziom dodatkowego magazynu, tryb | `Additional fuel storage`=1 |
| 11 | KASKADA | MASTER + SLAVE 1…3: stopień mocy, status | kaskada aktywna; liczba slave wg ustawienia |
| 12 | HISTORIA ALARMÓW | oryginał: lista + dwa przyciski przewijania (góra/dół). *Propozycja:* kod, opis, data/godz., znacznik aktywny/skasowany | zawsze |
| 13 | INFO | oryginał: wersja programu, model kotła, producent sterownika, kod modułu pokojowego (**nie pokazywać w mockupach**) | zawsze |
| 14 | INTERNET/SIEĆ | status połączenia, zdalne zmiany (on/off), stan chmury | dane logowania Wi‑Fi: nie wyświetlać w specyfikacji |
| 15 | TEST WYJŚĆ (serwis) | siatka przełączników wyjść: dmuchawa, podajnik, pompy, zawory, zapalarka | tylko tryb serwisowy |
| 16 | PROGRAM | siatka 7 dni × 24 h, tap = zmiana pasa, kopiuj dzień | z ekranów ogrzewania/kotła |
| 17 | Nastawy / histereza | stepper −/+ z dużą wartością, Zapisz/Anuluj | edycja parametru RW |

Wzorzec edycji parametru: dotknięcie wartości → modal ze stepperem (−/+, przytrzymanie = autorepeat), pokazuje zakres min…max i jednostkę, przyciski „Anuluj”/„Zapisz”.


## 5. Tabela: ekran → widget → warunek → parametry

Kolumny parametrów: PID, nazwa (z firmware, ang.), typ, zakres (tylko gdy wiarygodny), **RW** = edytowalny przez użytkownika, **RO** = tylko wyświetlany. Widgety = elementy do narysowania; „warunek” = kiedy element jest widoczny.


### Widok 1 – Ekran główny (kafle: Ogrzewanie 1/2, CWU, Kocioł; pasek dolny)

| PID | Nazwa | Typ | Zakres | RW |
|---|---|---|---|---|
| 0x0005 | Default settings request | u8 |  | RW |
| 0x2001 | Boiler temp[dC] | s16 | 0…1500 | RO |
| 0x2002 | Boiler program | u16 | 0…3 | RW |
| 0x2004 | Boiler set result temp[C] | u16 | 60…150 | RO |
| 0x2005 | Boiler on/off | u8 | 0…1 | RW |
| 0x2006 | Burner external permission | u8 | 0…1 | RO |
| 0x2007 | Burner state | u8 | 0…100 | RO |
| 0x2014 | Hot water 1 program | u8 |  | RW |
| 0x2064 | CH program | u8 |  | RW |
| 0x2065 | CH program | u8 |  | RW |
| 0x2105 | Heating configuration | u8 | 65280…4 | RW |
| 0x2106 | Hot water configuration | u8 | 65280…1 | RW |
| 0x2107 | Buffer configuration | u8 | 65280…1 | RW |
| 0x215f | Outside temperature | s16 | -500…1000 | RO |
| 0x2209 | Boiler schedule monday | u32 |  | RW |
| 0x2266 | Refueling need request | u8 | 0…1 | RW |
| 0x2267 | Burner storage feeder left time during refuling [s] | u16 | 0…3600 | RO |
| 0x3505 | Outside temperature sensor configuration | u8 | 65280…2 | RW |
| 0x3600 | Tank capacity [kg] | u16 | 10…1500 | RW |
| 0x3601 | How much fuel left in tank [kg] | u16 | 0…65535 | RW |
| 0x3602 | Is fuel reserve | u8 | 0…1 | RO |
| 0x3607 | Reserve sensor state | u8 | 0…1 | RO |
| 0x370a | Boiler image selector | u8 | 65281…3 | RW |
| 0x3721 | Outside temperature averaged | s16 | -500…1000 | RO |
| 0x3722 | Start settings recovery | u8 | 0…1 | RW |
| 0x3723 | Settings recovered count | u16 | 0…65535 | RW |
| 0x3724 | Out temp. radio sensor batt. volt [mV] | u16 | 0…65535 | RO |
| 0x3725 | Out temp. radio sensor signal [%] | u8 | 0…255 | RO |
| 0x3726 | Out temp. radio sensor time since lasr rec. | u16 | 0…65535 | RO |
| 0x3728 | Is reset required | u8 |  | RO |
| 0x3729 | Is summer time | u8 | 0…1 | RO |
| 0x372b | Out temp. radio sensor sw. ver. before dot | u8 | 0…255 | RO |
| 0x372c | Out temp. radio sensor sw. ver. after dot | u8 | 0…255 | RO |
| 0x373c |  | u8 |  | RO |
| 0x373d |  | u8 |  | RO |

### Widok 2 – MENU (lista; pozycje warunkowe)

| PID | Nazwa | Typ | Zakres | RW |
|---|---|---|---|---|
| 0x0005 | Default settings request | u8 |  | RW |
| 0x2105 | Heating configuration | u8 | 65280…4 | RW |
| 0x2106 | Hot water configuration | u8 | 65280…1 | RW |
| 0x2107 | Buffer configuration | u8 | 65280…1 | RW |
| 0x2108 | Solar configuration | u8 | 65280…1 | RW |
| 0x350c | Is this device cascade master | u8 | 65280…1 | RW |
| 0x3525 | Additional fuel storage | u8 | 65280…1 | RW |

### Widok 5 – KOCIOŁ (ciśnienie, energia, T. powrotu)

| PID | Nazwa | Typ | Zakres | RW |
|---|---|---|---|---|
| 0x0005 | Default settings request | u8 |  | RW |
| 0x2001 | Boiler temp[dC] | s16 | 0…1500 | RO |
| 0x2002 | Boiler program | u16 | 0…3 | RW |
| 0x2004 | Boiler set result temp[C] | u16 | 60…150 | RO |
| 0x2005 | Boiler on/off | u8 | 0…1 | RW |
| 0x216a | Exchanger cleaning request | u8 | 0…1 | RO |
| 0x216f | CH mixer state | u8 | 0…2 | RO |
| 0x2277 | Boiler pump state | u8 | 0…1 | RO |
| 0x3333 | Boiler pressure[mbar] | u16 | 0…65535 | RO |
| 0x350a | Return to boiler temperature sensor | u8 | 65280…1 | RW |
| 0x350d | Pressure sensor | u8 | 65280…1 | RW |
| 0x3629 | Energy meter type | u8 | 65280…2 | RW |
| 0x370a | Boiler image selector | u8 | 65281…3 | RW |
| 0x4000 | Boiler return temp [dC] | s16 | 0…1500 | RO |

### Widok 8 – PALNIK (jasność, obroty, T. palnika)

| PID | Nazwa | Typ | Zakres | RW |
|---|---|---|---|---|
| 0x0005 | Default settings request | u8 |  | RW |
| 0x2007 | Burner state | u8 | 0…100 | RO |
| 0x2120 | Lambda oxygen [%] | u16 | 65536…65535 | RO |
| 0x2123 | Lambda module presence | u8 | 65280…1 | RW |
| 0x2250 | Burner brightness | u16 | 0…100 | RO |
| 0x2251 | Burner storage feeder | u8 | 0…100 | RO |
| 0x2252 | Burner burner feeder | u8 | 0…100 | RO |
| 0x2253 | Burner igniter | u16 | 0…100 | RO |
| 0x2254 | Burner blower | u8 | 0…100 | RO |
| 0x226c | Burner feeder temperature [dC] | s16 | 0…1500 | RO |
| 0x226d | Burner storage feeding time [dS] | u16 | 0…1000 | RO |
| 0x2276 | Grate move indicator | u8 | 0…2 | RO |
| 0x2283 | Blower test | u8 | 0…2 | RW |
| 0x228c | Exhaust fan power | u8 | 0…100 | RO |
| 0x299c | Burner blower RPM | u16 | 0…65535 | RO |
| 0x299d | HALL Activated | u8 | 0…1 | RW |
| 0x300a | Sec. air mixer position [%] | u8 | 65536…100 | RO |
| 0x300b | Stop burning wood | u8 | 0…1 | RW |
| 0x3606 | Input IN17 config | u8 | 0…2 | RW |
| 0x362b | Airflow meter | u8 | 65280…1 | RW |
| 0x3706 | Current burner power [dkW] | u16 | 0…65535 | RO |
| 0x3710 | Fuel consumption [Dkg/h] | u16 | 0…65535 | RO |
| 0x3711 | Time to grate cleaning [min] | u16 | 0…65535 | RO |
| 0x371a | Airflowmeter 1 flow | u16 |  | RO |
| 0x4005 | Burner power [%] | u16 | 0…100 | RO |
| 0x4008 | Burning type active | u8 | 0…2 | RO |
| 0x4009 | Exhaust gas temperature (2) [C] | s16 | -50…350 | RO |

### Widok 11 – Ogrzewanie/CWU – tryb (A)

| PID | Nazwa | Typ | Zakres | RW |
|---|---|---|---|---|
| 0x0005 | Default settings request | u8 |  | RW |
| 0x2016 | Room measured temp | s16 |  | RO |
| 0x2064 | CH program | u8 |  | RW |
| 0x2126 | CH schedule monday | u32 |  | RW |
| 0x2166 | CH res [dC] | s16 |  | RW |
| 0x2299 | CH pump state | u8 |  | RO |
| 0x22a1 | Room temp sensor type | u8 |  | RW |
| 0x22a5 | CH sensor use | u8 |  | RW |
| 0x22ad | CH temp calc | s16 |  | RO |
| 0x22b9 | CH mixer state | u8 | 0…2 | RO |
| 0x22f5 | CH needed temp. [C] | u16 | 0…150 | RO |
| 0x22fd | CH status | u8 | 0…255 | RO |
| 0x2301 | CH thermostat state | u8 | 0…1 | RO |
| 0x2309 | Room temp. radio sensor batt. volt [mV] | u16 | 0…65535 | RO |
| 0x230d | Room temp. radio sensor signal [%] | u8 | 0…255 | RO |
| 0x2311 | Room temp. radio sensor time since lasr rec. | u16 | 0…65535 | RO |
| 0x2319 | Room temp. radio sensor soft. ver. before dot | u8 | 0…255 | RO |
| 0x231d | Room temp. radio sensor soft. ver. after dot | u8 | 0…255 | RO |
| 0x2321 | CH circuit name part1 | u32 |  | RW |
| 0x2325 | CH circuit name part2 | u32 |  | RW |
| 0x2329 | CH circuit name part3 | u32 |  | RW |
| 0x4001 | CH temp measured | s16 |  | RO |

### Widok 14 – Ogrzewanie/CWU – tryb (B)

| PID | Nazwa | Typ | Zakres | RW |
|---|---|---|---|---|
| 0x0005 | Default settings request | u8 |  | RW |
| 0x2014 | Hot water 1 program | u8 |  | RW |
| 0x201a | Hot water 1 result temperature | u16 |  | RO |
| 0x2110 | Hot water 1 measured temperature | s16 |  | RO |
| 0x2111 | Hot water 1 needed temp. [C] | u16 | 0…150 | RO |
| 0x2154 | Hot water 1 schedule monday | u32 |  | RW |
| 0x2278 | Hot water pump state | u8 |  | RO |
| 0x3749 | Hot water circular pump state | u8 |  | RO |

### Widok 17 – INTERNET (zmiany zdalne, WiFi)

| PID | Nazwa | Typ | Zakres | RW |
|---|---|---|---|---|
| 0x0005 | Default settings request | u8 |  | RW |
| 0x373c |  | u8 |  | RO |
| 0x373d |  | u8 |  | RO |
| 0x373e |  | u8 | 0…255 | RW |
| 0x373f |  | u32 |  | RO |
| 0x3740 |  | u32 |  | RO |
| 0x3741 |  | u8 | 0…255 | RW |
| 0x3744 |  | u8 |  | RO |
| 0x3745 |  | u8 |  | RO |
| 0x3746 |  | u8 |  | RO |

### Widok 19 – BUFOR

| PID | Nazwa | Typ | Zakres | RW |
|---|---|---|---|---|
| 0x0005 | Default settings request | u8 |  | RW |
| 0x2112 | Buffer top measured temperature | s16 | 0…1500 | RO |
| 0x2113 | Buffer bottom measured temperature | s16 | 0…1500 | RO |
| 0x2115 | Buffer bottom set temperature | u16 | 7…80 | RW |
| 0x2211 | Buffer needed temp. [°C] | u16 | 0…150 | RO |
| 0x2277 | Boiler pump state | u8 | 0…1 | RO |
| 0x2280 | Buffer top set temperature | u16 | 25…80 | RO |
| 0x3171 | Buffer T1 measured temperature | s16 | -300…1500 | RO |
| 0x3172 | Buffer T2 measured temperature | s16 | -300…1500 | RO |
| 0x3173 | Buffer T3 measured temperature | s16 | -300…1500 | RO |
| 0x3174 | Buffer internal energy [%] | s16 | -100…200 | RO |

### Widok 22 – SOLARY

| PID | Nazwa | Typ | Zakres | RW |
|---|---|---|---|---|
| 0x0005 | Default settings request | u8 |  | RW |
| 0x2101 | Solar power [W] | u16 | 0…10000 | RO |
| 0x2102 | Solar temperature 2 [C] | s16 | 0…1500 | RO |
| 0x2103 | Solar temperature 3 [C] | s16 | 0…1500 | RO |
| 0x2109 | Solar temperature 1 [C] | s16 | 0…1500 | RO |
| 0x311c | Solar pump state | u8 | 65280…1 | RO |
| 0x3120 | Solar status | u8 | 65280…1 | RO |

### Widok 24 – MAGAZYN PALIWA

| PID | Nazwa | Typ | Zakres | RW |
|---|---|---|---|---|
| 0x0005 | Default settings request | u8 |  | RW |
| 0x3522 | External fuel storage motor 1 state | u8 | 0…1 | RO |
| 0x3523 | External fuel storage motor 2 state | u8 | 0…1 | RO |
| 0x3524 | External fuel storage level sens. state | u8 | 0…1 | RO |
| 0x3529 | Ext. fuel storage reserve sensor | u8 | 0…1 | RW |
| 0x352a | Ext. fuel stor. reserve sens. state | u8 | 0…1 | RO |

### Widok 26 – KASKADA

| PID | Nazwa | Typ | Zakres | RW |
|---|---|---|---|---|
| 0x0005 | Default settings request | u8 |  | RW |
| 0x2001 | Boiler temp[dC] | s16 | 0…1500 | RO |
| 0x200a | Remote boiler 1 temp[dC] | s16 | 0…1500 | RO |
| 0x200b | Remote boiler 2 temp[dC] | s16 | 0…1500 | RO |
| 0x200c | Remote boiler 3 temp[dC] | s16 | 0…1500 | RO |
| 0x200d | Remote boiler 1 requested temp[C] | u16 | 0…1535 | RO |
| 0x200e | Remote boiler 2 requested temp[C] | u16 | 0…1535 | RO |
| 0x200f | Remote boiler 3 requested temp[C] | u16 | 0…1535 | RO |
| 0x350c | Is this device cascade master | u8 | 65280…1 | RW |
| 0x3511 | Cascade master power level | u8 |  | RW |
| 0x3512 | Cascade slave 1 power level | u8 |  | RW |
| 0x3513 | Cascade slave 2 power level | u8 |  | RW |
| 0x3514 | Cascade slave 3 power level | u8 |  | RW |
| 0x3517 | Cascade time to inc power lvel [min] | u8 |  | RW |
| 0x3518 | Cascade time to dec power lvel [min] | u8 |  | RW |
| 0x3519 | Cascade current power lvel | u8 |  | RO |
| 0x351a | Cascade slaves number | u8 |  | RW |
| 0x351b | Cascade timer to inc power lvel [s] | u16 |  | RO |
| 0x351c | Cascade timer to dec power lvel [s] | u16 |  | RO |
| 0x400a | Virt. energy consumer set temp [C] | u16 | 7…150 | RW |

### Widok 28 – NASTAWY (histereza)

| PID | Nazwa | Typ | Zakres | RW |
|---|---|---|---|---|
| 0x0005 | Default settings request | u8 |  | RW |
| 0x2003 | Boiler set manual temp[C] | u16 | 60…80 | RW |
| 0x2208 | Boiler on histeresis | u16 | 0…20 | RW |
| 0x2291 | Boiler off histeresis | u16 | 0…20 | RW |

### Widok 29 – HISTORIA ALARMÓW

| PID | Nazwa | Typ | Zakres | RW |
|---|---|---|---|---|
| 0x0005 | Default settings request | u8 |  | RW |

### Widok 31 – INFO

| PID | Nazwa | Typ | Zakres | RW |
|---|---|---|---|---|
| 0x0004 | Parameters set Number | u16 | 0…65535 | RW |
| 0x0005 | Default settings request | u8 |  | RW |
| 0x3664 | soft. version | u16 | 0…65535 | RO |
| 0x3718 | Next service date timestamp | u32 |  | RW |

### Widok 33 – TEST WYJŚĆ

| PID | Nazwa | Typ | Zakres | RW |
|---|---|---|---|---|
| 0x0005 | Default settings request | u8 |  | RW |
| 0x214a | CH mixer test | u8 | 0…2 | RW |
| 0x214b | CH mixer test | u8 | 0…2 | RW |
| 0x214c | CH mixer test | u8 | 0…2 | RW |
| 0x214d | CH mixer test | u8 | 0…2 | RW |
| 0x216d | Boiler return mixer test | u8 | 0…2 | RW |
| 0x2259 | Burner storage feeder test | u8 | 0…2 | RW |
| 0x2279 | Burner grate test | u8 | 0…2 | RW |
| 0x2283 | Blower test | u8 | 0…2 | RW |
| 0x2284 | Igniter test | u8 | 0…2 | RW |
| 0x2285 | Exchanger cleaner test | u8 | 0…2 | RW |
| 0x2286 | Boiler pump test | u8 | 0…2 | RW |
| 0x2288 | Blower test power | u8 | 0…100 | RW |
| 0x2293 | Exhaust fan test | u8 | 0…2 | RW |
| 0x2295 | Burner feeder test | u8 | 0…2 | RW |
| 0x2296 | HW1 pump test | u8 |  | RW |
| 0x2298 | Exhaust fan test power | u8 | 0…100 | RW |
| 0x229d | CH pump test | u8 |  | RW |
| 0x229e | CH pump test | u8 | 65280…2 | RW |
| 0x229f | CH pump test | u8 | 65280…2 | RW |
| 0x22a0 | CH pump test | u8 | 65280…2 | RW |
| 0x311f | Solar pump test | u8 | 65280…2 | RW |
| 0x351e | External fuel storage motor 1 test | u8 | 0…2 | RW |
| 0x351f | External fuel storage motor 2 test | u8 | 0…2 | RW |
| 0x374a | HW1 circular pump test | u8 |  | RW |

### Widok 34 – PROGRAM (harmonogram Pn/Wt…)

| PID | Nazwa | Typ | Zakres | RW |
|---|---|---|---|---|
| 0x0005 | Default settings request | u8 |  | RW |
| 0x2209 | Boiler schedule monday | u32 |  | RW |
| 0x220a | Boiler schedule tuesday | u32 |  | RW |
| 0x220b | Boiler schedule wednesday | u32 |  | RW |
| 0x220c | Boiler schedule thursday | u32 |  | RW |
| 0x220d | Boiler schedule friday | u32 |  | RW |
| 0x220e | Boiler schedule saturday | u32 |  | RW |
| 0x220f | Boiler schedule sunday | u32 |  | RW |

### Widok 35 – PALNIK (<)

| PID | Nazwa | Typ | Zakres | RW |
|---|---|---|---|---|
| 0x0005 | Default settings request | u8 |  | RW |
| 0x371d | Oxygen target [0.1%] | s16 |  | RO |
| 0x371e | Airflowmeter 2 flow | u16 |  | RO |
| 0x371f | Lambda oxygen averaged [%] | s16 |  | RO |
| 0x372e | [m%] | s32 | 70000…130000 | RO |

### Widok 36 – SIEĆ

| PID | Nazwa | Typ | Zakres | RW |
|---|---|---|---|---|
| 0x0005 | Default settings request | u8 |  | RW |

## 6. Gotowy prompt dla Gemini (wklej wraz z załączonymi zrzutami `ekran_01/02/05/06/08.png` jako referencją układu)

```
Design a complete touchscreen UI kit for a pellet boiler control panel, 480x272 px landscape, capacitive touch, used in a dim boiler room.
Style: modern, dark (#1B1B1F background, #26262B panels), condensed sans-serif font (DIN / Roboto Condensed), large tabular numerals, thin-line icon family, brand accent red #E3231B (boiler color), cyan #2EC4F1 for navigation, green = OK, orange = warning, pulsing red = alarm. No heavy 3D gradients.
Fixed layout: top bar 36 px (left: "< MENU" or "EKRAN GŁ.", center: screen title, right: user icon + home icon); bottom bar 40 px (fan, feeder, status icons, settings gear button); content area 196 px. Touch targets >= 44x44 px.
Hero element: a clean illustration of a red pellet boiler with burner on the left and hopper on the right (see reference screenshots).
All labels in Polish (ąćęłńóśźż). Produce one PNG per screen, 480x272 (and 960x544 @2x):
1 Główny (boiler temp big number, state "Wyłączony/Praca/Alarm", day of week, 0-24h schedule strip, clock, outdoor temp, fuel kg, circuit tiles, MENU, on/off)
2 MENU (list with icons and ">" chevrons: Kocioł, Palnik, Ogrzewanie obwód 1, CWU, Bufor, Solary, Magazyn paliwa, Kaskada, Historia alarmów, Informacje, Internet)
3 KOCIOŁ (boiler illustration, set/actual temp, pressure bar, return temp, energy, AUTO/manual, mini schedule, hysteresis)
4 PALNIK (flame brightness, fan rpm, burner temp, power kW and %, feed kg/h) + service sub-screen (air correction, min/max power, fuel test, calorific value)
5 Paliwo (hopper level graphic, kg, "Uzupełniono" button)
6 OGRZEWANIE n (radiator, comfort/eco setpoints, manual/weather mode, hysteresis, room sensor calibration, weekly schedule, on/off)
7 CWU, 8 BUFOR (top/bottom temps, min/max), 9 SOLARY, 10 MAGAZYN PALIWA, 11 KASKADA (MASTER + SLAVE 1-3), 12 HISTORIA ALARMÓW (list), 13 INFO, 14 INTERNET, 15 TEST WYJŚĆ (output toggles grid), 16 PROGRAM (7x24 schedule grid), 17 parameter edit modal (stepper -/+, range, unit, Anuluj/Zapisz).
Also provide states: normal, pressed, disabled, error; and an alarm banner overlay.
Keep consistent spacing (8 px grid), export an icon sheet and a color/typography sheet.
```

Uwaga: wartości PID i zakresy z §5 służą jako dane zastępcze (placeholdery) w mockupach; nie wpisywać danych wrażliwych.
