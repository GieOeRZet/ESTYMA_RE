# Drzewo ustawień i powiązanie ekranów z parametrami (PID)

Wygenerowano z `ekrany_wiazania.json` (hook odczytu parametrów podczas rysowania każdego widoku w emulatorze) + `parametry.csv`. Dla każdego widoku: lista parametrów, które GUI czyta, z zakresem, wartością domyślną i RW/RO. Struktura nawigacji (kto otwiera kogo): `KATALOG_EKRANOW.md` §„Drzewo menu”. Wartości min/max rzędu 5376xxxxx to wskaźniki do parametrów-limitów (zakres dynamiczny).

**Nawigacja (konfiguracja domyślna):** Ekran główny → [MENU] → {KOCIOŁ (Set temperature, Histeresis ON/OFF) | PALNIK (Air correction, Min/Max power, Test fuel mass) | OGRZEWANIE 1 (Comfort, Economical, Histeresis, Work mode: ręczny/pogodowy, kalibracja czujnika pokojowego) | HISTORIA ALARMÓW | INFO}. Pozycje BUFOR/SOLARY/MAGAZYN/KASKADA/CWU/OGRZEWANIE 2 pojawiają się warunkowo (konfiguracje 8453/8455/13580 – patrz katalog).


## Widok 1 – Ekran główny (kafle: Ogrzewanie 1/2, CWU, Kocioł; pasek dolny) (`0x803bdf0`)

| PID | Nazwa | Typ | Min | Max | Domyślnie | RW |
|---|---|---|---|---|---|---|
| 0x0005 | Default settings request | u8 | 4294967040 | 1 | 1 | RW |
| 0x2001 | Boiler temp[dC] | s16 | 0 | 1500 | 0 | RO |
| 0x2002 | Boiler program | u16 | 0 | 3 | 2 | RW |
| 0x2004 | Boiler set result temp[C] | u16 | 60 | 150 | 7 | RO |
| 0x2005 | Boiler on/off | u8 | 0 | 1 | 1 | RW |
| 0x2006 | Burner external permission | u8 | 0 | 1 | 0 | RO |
| 0x2007 | Burner state | u8 | 0 | 100 | 0 | RO |
| 0x2014 | Hot water 1 program | u8 | 537001984 | 3 | 1 | RW |
| 0x2064 | CH program | u8 | 537001984 | 259 | 0 | RW |
| 0x2065 | CH program | u8 | 0 | 4294902019 | 0 | RW |
| 0x2105 | Heating configuration | u8 | 65280 | 4 | 1 | RW |
| 0x2106 | Hot water configuration | u8 | 65280 | 1 | 0 | RW |
| 0x2107 | Buffer configuration | u8 | 65280 | 1 | 0 | RW |
| 0x215f | Outside temperature | s16 | -500 | 1000 | 0 | RO |
| 0x2209 | Boiler schedule monday | u32 | 0 | 16777215 | 507967 | RW |
| 0x2266 | Refueling need request | u8 | 0 | 1 | 0 | RW |
| 0x2267 | Burner storage feeder left time during refuling [s] | u16 | 0 | 3600 | 0 | RO |
| 0x3505 | Outside temperature sensor configuration | u8 | 65280 | 2 | 0 | RW |
| 0x3600 | Tank capacity [kg] | u16 | 10 | 1500 | 135 | RW |
| 0x3601 | How much fuel left in tank [kg] | u16 | 0 | 65535 | 180 | RW |
| 0x3602 | Is fuel reserve | u8 | 0 | 1 | 5678 | RO |
| 0x3607 | Reserve sensor state | u8 | 0 | 1 | 5678 | RO |
| 0x370a | Boiler image selector | u8 | 65281 | 3 | 3 | RW |
| 0x3721 | Outside temperature averaged | s16 | -500 | 1000 | 0 | RO |
| 0x3722 | Start settings recovery | u8 | 0 | 1 | 0 | RW |
| 0x3723 | Settings recovered count | u16 | 0 | 65535 | 0 | RW |
| 0x3724 | Out temp. radio sensor batt. volt [mV] | u16 | 0 | 65535 | 5678 | RO |
| 0x3725 | Out temp. radio sensor signal [%] | u8 | 0 | 255 | 5678 | RO |
| 0x3726 | Out temp. radio sensor time since lasr rec. | u16 | 0 | 65535 | 5678 | RO |
| 0x3728 | Is reset required | u8 | 4294967040 | 1 | 0 | RO |
| 0x3729 | Is summer time | u8 | 0 | 1 | 5678 | RO |
| 0x372b | Out temp. radio sensor sw. ver. before dot | u8 | 0 | 255 | 5678 | RO |
| 0x372c | Out temp. radio sensor sw. ver. after dot | u8 | 0 | 255 | 5678 | RO |
| 0x373c |  | u8 | 537034752 | 255 | 5678 | RO |
| 0x373d |  | u8 | 537034752 | 255 | 5678 | RO |

## Widok 2 – MENU (lista; pozycje warunkowe) (`0x804bf7c`)

| PID | Nazwa | Typ | Min | Max | Domyślnie | RW |
|---|---|---|---|---|---|---|
| 0x0005 | Default settings request | u8 | 4294967040 | 1 | 1 | RW |
| 0x2105 | Heating configuration | u8 | 65280 | 4 | 1 | RW |
| 0x2106 | Hot water configuration | u8 | 65280 | 1 | 0 | RW |
| 0x2107 | Buffer configuration | u8 | 65280 | 1 | 0 | RW |
| 0x2108 | Solar configuration | u8 | 65280 | 1 | 0 | RW |
| 0x350c | Is this device cascade master | u8 | 65280 | 1 | 0 | RW |
| 0x3525 | Additional fuel storage | u8 | 65280 | 1 | 0 | RW |

## Widok 5 – KOCIOŁ (ciśnienie, energia, T. powrotu) (`0x804c33e`)

| PID | Nazwa | Typ | Min | Max | Domyślnie | RW |
|---|---|---|---|---|---|---|
| 0x0005 | Default settings request | u8 | 4294967040 | 1 | 1 | RW |
| 0x2001 | Boiler temp[dC] | s16 | 0 | 1500 | 0 | RO |
| 0x2002 | Boiler program | u16 | 0 | 3 | 2 | RW |
| 0x2004 | Boiler set result temp[C] | u16 | 60 | 150 | 7 | RO |
| 0x2005 | Boiler on/off | u8 | 0 | 1 | 1 | RW |
| 0x216a | Exchanger cleaning request | u8 | 0 | 1 | 0 | RO |
| 0x216f | CH mixer state | u8 | 0 | 2 | 0 | RO |
| 0x2277 | Boiler pump state | u8 | 0 | 1 | 0 | RO |
| 0x3333 | Boiler pressure[mbar] | u16 | 0 | 65535 | 0 | RO |
| 0x350a | Return to boiler temperature sensor | u8 | 65280 | 1 | 0 | RW |
| 0x350d | Pressure sensor | u8 | 65280 | 1 | 0 | RW |
| 0x3629 | Energy meter type | u8 | 65280 | 2 | 0 | RW |
| 0x370a | Boiler image selector | u8 | 65281 | 3 | 3 | RW |
| 0x4000 | Boiler return temp [dC] | s16 | 0 | 1500 | 0 | RO |

## Widok 8 – PALNIK (jasność, obroty, T. palnika) (`0x804cce0`)

| PID | Nazwa | Typ | Min | Max | Domyślnie | RW |
|---|---|---|---|---|---|---|
| 0x0005 | Default settings request | u8 | 4294967040 | 1 | 1 | RW |
| 0x2007 | Burner state | u8 | 0 | 100 | 0 | RO |
| 0x2120 | Lambda oxygen [%] | u16 | 65536 | 65535 | 0 | RO |
| 0x2123 | Lambda module presence | u8 | 65280 | 1 | 0 | RW |
| 0x2250 | Burner brightness | u16 | 0 | 100 | 0 | RO |
| 0x2251 | Burner storage feeder | u8 | 0 | 100 | 0 | RO |
| 0x2252 | Burner burner feeder | u8 | 0 | 100 | 0 | RO |
| 0x2253 | Burner igniter | u16 | 0 | 100 | 0 | RO |
| 0x2254 | Burner blower | u8 | 0 | 100 | 0 | RO |
| 0x226c | Burner feeder temperature [dC] | s16 | 0 | 1500 | 0 | RO |
| 0x226d | Burner storage feeding time [dS] | u16 | 0 | 1000 | 0 | RO |
| 0x2276 | Grate move indicator | u8 | 0 | 2 | 0 | RO |
| 0x2283 | Blower test | u8 | 0 | 2 | 0 | RW |
| 0x228c | Exhaust fan power | u8 | 0 | 100 | 0 | RO |
| 0x299c | Burner blower RPM | u16 | 0 | 65535 | 0 | RO |
| 0x299d | HALL Activated | u8 | 0 | 1 | 0 | RW |
| 0x300a | Sec. air mixer position [%] | u8 | 65536 | 100 | 0 | RO |
| 0x300b | Stop burning wood | u8 | 0 | 1 | 5678 | RW |
| 0x3606 | Input IN17 config | u8 | 0 | 2 | 0 | RW |
| 0x362b | Airflow meter | u8 | 65280 | 1 | 0 | RW |
| 0x3706 | Current burner power [dkW] | u16 | 0 | 65535 | 0 | RO |
| 0x3710 | Fuel consumption [Dkg/h] | u16 | 0 | 65535 | 0 | RO |
| 0x3711 | Time to grate cleaning [min] | u16 | 0 | 65535 | 0 | RO |
| 0x371a | Airflowmeter 1 flow | u16 | 537001984 | 65535 | 0 | RO |
| 0x4005 | Burner power [%] | u16 | 0 | 100 | 0 | RO |
| 0x4008 | Burning type active | u8 | 0 | 2 | 0 | RO |
| 0x4009 | Exhaust gas temperature (2) [C] | s16 | -50 | 350 | 0 | RO |

## Widok 11 – Ogrzewanie/CWU – tryb (A) (`0x804d19c`)

| PID | Nazwa | Typ | Min | Max | Domyślnie | RW |
|---|---|---|---|---|---|---|
| 0x0005 | Default settings request | u8 | 4294967040 | 1 | 1 | RW |
| 0x2016 | Room measured temp | s16 | 537067420 | 1500 | 0 | RO |
| 0x2064 | CH program | u8 | 537001984 | 259 | 0 | RW |
| 0x2126 | CH schedule monday | u32 | 0 | 16777215 | 4194240 | RW |
| 0x2166 | CH res [dC] | s16 | 537001984 | 500 | 5678 | RW |
| 0x2299 | CH pump state | u8 | 537067264 | 1 | 5678 | RO |
| 0x22a1 | Room temp sensor type | u8 | 537067264 | 5 | 0 | RW |
| 0x22a5 | CH sensor use | u8 | 537067264 | 1 | 0 | RW |
| 0x22ad | CH temp calc | s16 | 537001994 | 90 | 0 | RO |
| 0x22b9 | CH mixer state | u8 | 0 | 2 | 0 | RO |
| 0x22f5 | CH needed temp. [C] | u16 | 0 | 150 | 5678 | RO |
| 0x22fd | CH status | u8 | 0 | 255 | 5678 | RO |
| 0x2301 | CH thermostat state | u8 | 0 | 1 | 5678 | RO |
| 0x2309 | Room temp. radio sensor batt. volt [mV] | u16 | 0 | 65535 | 5678 | RO |
| 0x230d | Room temp. radio sensor signal [%] | u8 | 0 | 255 | 5678 | RO |
| 0x2311 | Room temp. radio sensor time since lasr rec. | u16 | 0 | 65535 | 5678 | RO |
| 0x2319 | Room temp. radio sensor soft. ver. before dot | u8 | 0 | 255 | 5678 | RO |
| 0x231d | Room temp. radio sensor soft. ver. after dot | u8 | 0 | 255 | 5678 | RO |
| 0x2321 | CH circuit name part1 | u32 | 0 | 4294967295 | 0 | RW |
| 0x2325 | CH circuit name part2 | u32 | 0 | 4294967295 | 0 | RW |
| 0x2329 | CH circuit name part3 | u32 | 0 | 4294967295 | 0 | RW |
| 0x4001 | CH temp measured | s16 | 537067420 | 1500 | 0 | RO |

## Widok 14 – Ogrzewanie/CWU – tryb (B) (`0x804d5d0`)

| PID | Nazwa | Typ | Min | Max | Domyślnie | RW |
|---|---|---|---|---|---|---|
| 0x0005 | Default settings request | u8 | 4294967040 | 1 | 1 | RW |
| 0x2014 | Hot water 1 program | u8 | 537001984 | 3 | 1 | RW |
| 0x201a | Hot water 1 result temperature | u16 | 537001984 | 500 | 0 | RO |
| 0x2110 | Hot water 1 measured temperature | s16 | 537067420 | 1500 | 0 | RO |
| 0x2111 | Hot water 1 needed temp. [C] | u16 | 0 | 150 | 0 | RO |
| 0x2154 | Hot water 1 schedule monday | u32 | 0 | 16777215 | 4194240 | RW |
| 0x2278 | Hot water pump state | u8 | 537001984 | 1 | 0 | RO |
| 0x3749 | Hot water circular pump state | u8 | 537001984 | 1 | 0 | RO |

## Widok 17 – INTERNET (zmiany zdalne, WiFi) (`0x804d8a0`)

| PID | Nazwa | Typ | Min | Max | Domyślnie | RW |
|---|---|---|---|---|---|---|
| 0x0005 | Default settings request | u8 | 4294967040 | 1 | 1 | RW |
| 0x3730 | SSID part 1 | u32 | 0 | 4294967295 | 0 | RW |
| 0x3731 | SSID part 2 | u32 | 0 | 4294967295 | 0 | RW |
| 0x3732 | SSID part 3 | u32 | 0 | 4294967295 | 0 | RW |
| 0x3733 | SSID part 4 | u32 | 0 | 4294967295 | 0 | RW |
| 0x3734 | SSID part 5 | u32 | 0 | 4294967295 | 0 | RW |
| 0x3735 | SSID part 6 | u32 | 0 | 4294967295 | 0 | RW |
| 0x3736 | KEY part 1 | u32 | 0 | 4294967295 | 0 | RW |
| 0x3737 | KEY part 2 | u32 | 0 | 4294967295 | 0 | RW |
| 0x3738 | KEY part 3 | u32 | 0 | 4294967295 | 0 | RW |
| 0x3739 | KEY part 4 | u32 | 0 | 4294967295 | 0 | RW |
| 0x373a | KEY part 5 | u32 | 0 | 4294967295 | 0 | RW |
| 0x373b | KEY part 6 | u32 | 0 | 4294967295 | 0 | RW |
| 0x373c |  | u8 | 537034752 | 255 | 5678 | RO |
| 0x373d |  | u8 | 537034752 | 255 | 5678 | RO |
| 0x373e |  | u8 | 0 | 255 | 0 | RW |
| 0x373f |  | u32 | 0 | 4294967295 | 0 | RO |
| 0x3740 |  | u32 | 0 | 4294967295 | 0 | RO |
| 0x3741 |  | u8 | 0 | 255 | 0 | RW |
| 0x3744 |  | u8 | 537034752 | 255 | 5678 | RO |
| 0x3745 |  | u8 | 537034752 | 255 | 5678 | RO |
| 0x3746 |  | u8 | 537034752 | 255 | 5678 | RO |

## Widok 19 – BUFOR (`0x804de50`)

| PID | Nazwa | Typ | Min | Max | Domyślnie | RW |
|---|---|---|---|---|---|---|
| 0x0005 | Default settings request | u8 | 4294967040 | 1 | 1 | RW |
| 0x2112 | Buffer top measured temperature | s16 | 0 | 1500 | 0 | RO |
| 0x2113 | Buffer bottom measured temperature | s16 | 0 | 1500 | 0 | RO |
| 0x2115 | Buffer bottom set temperature | u16 | 7 | 80 | 65 | RW |
| 0x2211 | Buffer needed temp. [°C] | u16 | 0 | 150 | 0 | RO |
| 0x2277 | Boiler pump state | u8 | 0 | 1 | 0 | RO |
| 0x2280 | Buffer top set temperature | u16 | 25 | 80 | 0 | RO |
| 0x3171 | Buffer T1 measured temperature | s16 | -300 | 1500 | 5678 | RO |
| 0x3172 | Buffer T2 measured temperature | s16 | -300 | 1500 | 5678 | RO |
| 0x3173 | Buffer T3 measured temperature | s16 | -300 | 1500 | 5678 | RO |
| 0x3174 | Buffer internal energy [%] | s16 | -100 | 200 | 5678 | RO |

## Widok 22 – SOLARY (`0x804e020`)

| PID | Nazwa | Typ | Min | Max | Domyślnie | RW |
|---|---|---|---|---|---|---|
| 0x0005 | Default settings request | u8 | 4294967040 | 1 | 1 | RW |
| 0x2101 | Solar power [W] | u16 | 0 | 10000 | 5678 | RO |
| 0x2102 | Solar temperature 2 [C] | s16 | 0 | 1500 | 5678 | RO |
| 0x2103 | Solar temperature 3 [C] | s16 | 0 | 1500 | 5678 | RO |
| 0x2109 | Solar temperature 1 [C] | s16 | 0 | 1500 | 5678 | RO |
| 0x311c | Solar pump state | u8 | 65280 | 1 | 5678 | RO |
| 0x3120 | Solar status | u8 | 65280 | 1 | 5678 | RO |

## Widok 24 – MAGAZYN PALIWA (`0x804e1bc`)

| PID | Nazwa | Typ | Min | Max | Domyślnie | RW |
|---|---|---|---|---|---|---|
| 0x0005 | Default settings request | u8 | 4294967040 | 1 | 1 | RW |
| 0x3522 | External fuel storage motor 1 state | u8 | 0 | 1 | 5678 | RO |
| 0x3523 | External fuel storage motor 2 state | u8 | 0 | 1 | 5678 | RO |
| 0x3524 | External fuel storage level sens. state | u8 | 0 | 1 | 5678 | RO |
| 0x3529 | Ext. fuel storage reserve sensor | u8 | 0 | 1 | 0 | RW |
| 0x352a | Ext. fuel stor. reserve sens. state | u8 | 0 | 1 | 5678 | RO |

## Widok 26 – KASKADA (`0x804e34c`)

| PID | Nazwa | Typ | Min | Max | Domyślnie | RW |
|---|---|---|---|---|---|---|
| 0x0005 | Default settings request | u8 | 4294967040 | 1 | 1 | RW |
| 0x2001 | Boiler temp[dC] | s16 | 0 | 1500 | 0 | RO |
| 0x200a | Remote boiler 1 temp[dC] | s16 | 0 | 1500 | 0 | RO |
| 0x200b | Remote boiler 2 temp[dC] | s16 | 0 | 1500 | 0 | RO |
| 0x200c | Remote boiler 3 temp[dC] | s16 | 0 | 1500 | 0 | RO |
| 0x200d | Remote boiler 1 requested temp[C] | u16 | 0 | 1535 | 0 | RO |
| 0x200e | Remote boiler 2 requested temp[C] | u16 | 0 | 1535 | 0 | RO |
| 0x200f | Remote boiler 3 requested temp[C] | u16 | 0 | 1535 | 0 | RO |
| 0x350c | Is this device cascade master | u8 | 65280 | 1 | 0 | RW |
| 0x3511 | Cascade master power level | u8 | 537005057 | 4 | 1 | RW |
| 0x3512 | Cascade slave 1 power level | u8 | 537005057 | 4 | 2 | RW |
| 0x3513 | Cascade slave 2 power level | u8 | 537005057 | 4 | 3 | RW |
| 0x3514 | Cascade slave 3 power level | u8 | 537005057 | 4 | 4 | RW |
| 0x3517 | Cascade time to inc power lvel [min] | u8 | 537005056 | 240 | 30 | RW |
| 0x3518 | Cascade time to dec power lvel [min] | u8 | 537005056 | 240 | 30 | RW |
| 0x3519 | Cascade current power lvel | u8 | 537001984 | 255 | 5678 | RO |
| 0x351a | Cascade slaves number | u8 | 537001985 | 3 | 1 | RW |
| 0x351b | Cascade timer to inc power lvel [s] | u16 | 537001984 | 65535 | 5678 | RO |
| 0x351c | Cascade timer to dec power lvel [s] | u16 | 537001984 | 65535 | 5678 | RO |
| 0x400a | Virt. energy consumer set temp [C] | u16 | 7 | 150 | 7 | RW |

## Widok 28 – NASTAWY (histereza) (`0x804e5ac`)

| PID | Nazwa | Typ | Min | Max | Domyślnie | RW |
|---|---|---|---|---|---|---|
| 0x0005 | Default settings request | u8 | 4294967040 | 1 | 1 | RW |
| 0x2003 | Boiler set manual temp[C] | u16 | 60 | 80 | 65 | RW |
| 0x2208 | Boiler on histeresis | u16 | 0 | 20 | 10 | RW |
| 0x2291 | Boiler off histeresis | u16 | 0 | 20 | 0 | RW |

## Widok 29 – HISTORIA ALARMÓW (`0x804fbe6`)

| PID | Nazwa | Typ | Min | Max | Domyślnie | RW |
|---|---|---|---|---|---|---|
| 0x0005 | Default settings request | u8 | 4294967040 | 1 | 1 | RW |

## Widok 31 – INFO (`0x8050b30`)

| PID | Nazwa | Typ | Min | Max | Domyślnie | RW |
|---|---|---|---|---|---|---|
| 0x0004 | Parameters set Number | u16 | 0 | 65535 | 10 | RW |
| 0x0005 | Default settings request | u8 | 4294967040 | 1 | 1 | RW |
| 0x3664 | soft. version | u16 | 0 | 65535 | 2213 | RO |
| 0x3718 | Next service date timestamp | u32 | 0 | 4294967295 | 0 | RW |

## Widok 33 – TEST WYJŚĆ (`0x8050bc0`)

| PID | Nazwa | Typ | Min | Max | Domyślnie | RW |
|---|---|---|---|---|---|---|
| 0x0005 | Default settings request | u8 | 4294967040 | 1 | 1 | RW |
| 0x214a | CH mixer test | u8 | 0 | 2 | 0 | RW |
| 0x214b | CH mixer test | u8 | 0 | 2 | 0 | RW |
| 0x214c | CH mixer test | u8 | 0 | 2 | 0 | RW |
| 0x214d | CH mixer test | u8 | 0 | 2 | 0 | RW |
| 0x216d | Boiler return mixer test | u8 | 0 | 2 | 0 | RW |
| 0x2259 | Burner storage feeder test | u8 | 0 | 2 | 0 | RW |
| 0x2279 | Burner grate test | u8 | 0 | 2 | 0 | RW |
| 0x2283 | Blower test | u8 | 0 | 2 | 0 | RW |
| 0x2284 | Igniter test | u8 | 0 | 2 | 0 | RW |
| 0x2285 | Exchanger cleaner test | u8 | 0 | 2 | 0 | RW |
| 0x2286 | Boiler pump test | u8 | 0 | 2 | 0 | RW |
| 0x2288 | Blower test power | u8 | 0 | 100 | 100 | RW |
| 0x2293 | Exhaust fan test | u8 | 0 | 2 | 0 | RW |
| 0x2295 | Burner feeder test | u8 | 0 | 2 | 0 | RW |
| 0x2296 | HW1 pump test | u8 | 537001984 | 2 | 0 | RW |
| 0x2298 | Exhaust fan test power | u8 | 0 | 100 | 50 | RW |
| 0x229d | CH pump test | u8 | 537067264 | 2 | 0 | RW |
| 0x229e | CH pump test | u8 | 65280 | 2 | 0 | RW |
| 0x229f | CH pump test | u8 | 65280 | 2 | 0 | RW |
| 0x22a0 | CH pump test | u8 | 65280 | 2 | 0 | RW |
| 0x311f | Solar pump test | u8 | 65280 | 2 | 0 | RW |
| 0x351e | External fuel storage motor 1 test | u8 | 0 | 2 | 0 | RW |
| 0x351f | External fuel storage motor 2 test | u8 | 0 | 2 | 0 | RW |
| 0x374a | HW1 circular pump test | u8 | 537001984 | 2 | 0 | RW |

## Widok 34 – PROGRAM (harmonogram Pn/Wt…) (`0x8051100`)

| PID | Nazwa | Typ | Min | Max | Domyślnie | RW |
|---|---|---|---|---|---|---|
| 0x0005 | Default settings request | u8 | 4294967040 | 1 | 1 | RW |
| 0x2209 | Boiler schedule monday | u32 | 0 | 16777215 | 507967 | RW |
| 0x220a | Boiler schedule tuesday | u32 | 0 | 16777215 | 507967 | RW |
| 0x220b | Boiler schedule wednesday | u32 | 0 | 16777215 | 131071 | RW |
| 0x220c | Boiler schedule thursday | u32 | 0 | 16777215 | 131071 | RW |
| 0x220d | Boiler schedule friday | u32 | 0 | 16777215 | 131071 | RW |
| 0x220e | Boiler schedule saturday | u32 | 0 | 16777215 | 131071 | RW |
| 0x220f | Boiler schedule sunday | u32 | 0 | 16777215 | 131071 | RW |

## Widok 35 – PALNIK (<) (`0x80515dc`)

| PID | Nazwa | Typ | Min | Max | Domyślnie | RW |
|---|---|---|---|---|---|---|
| 0x0005 | Default settings request | u8 | 4294967040 | 1 | 1 | RW |
| 0x371d | Oxygen target [0.1%] | s16 | -32768 | 32767 | 0 | RO |
| 0x371e | Airflowmeter 2 flow | u16 | 537001984 | 65535 | 0 | RO |
| 0x371f | Lambda oxygen averaged [%] | s16 | -32768 | 32767 | 0 | RO |
| 0x372e | [m%] | s32 | 70000 | 130000 | 5678 | RO |

## Widok 36 – SIEĆ (`0x80516c4`)

| PID | Nazwa | Typ | Min | Max | Domyślnie | RW |
|---|---|---|---|---|---|---|
| 0x0005 | Default settings request | u8 | 4294967040 | 1 | 1 | RW |

---

## Tryb ręczny vs pogodowy obiegu CO – gdzie to wchodzi w logikę

Wybór trybu: parametr **0x2142..0x2145 „CH mode”** (0 = ręczny, 1 = pogodowy; ekran Ogrzewanie → „Work mode”, teksty 172 „ręczny” / 173 „pogodowy”), po jednym na obieg CO1..CO4. Wpływ (`ANALIZA_FUNKCJI.md`, funkcja obiegu CO):
- **Ręczny:** temperatura zasilania `CH temp calc` (0x22AD..B0) = **„Tch set manual”** (0x2146..2149, 20–80, domyślnie 50 °C).
- **Pogodowy:** `CH temp calc` z krzywej 3-odcinkowej po temperaturze zewnętrznej (0x215F / uśredniona 0x3721) i punktach „CH temp for −20/−10/0/+10 °C” (0x22C5..), korekta od temp. pokojowej × współczynnik, obniżenie nocne (0x22E5), limit „CH max temp” (0x22D5).
- W obu trybach dalej: `CH needed temp` (0x22F5) = calc + „CH delta source” (0x22B1..B4), pompa wg „Min CH temp for pump” (0x22E9..EC) lub „Permanent pump” (0x22F1..F4), histereza termostatu pokojowego (0x22BD..C0).
To właśnie `CH needed temp` jest żądaniem obwodu CO do kotła (pole „żądana temperatura” odbiornika) – więc tryb ręczny/pogodowy przekłada się bezpośrednio na zadaną kotła (0x2004) przy programie kotła AUTO.
