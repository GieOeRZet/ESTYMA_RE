# Kociol uzytkownika: realne nastawy vs domyslne vs preset 180

Zrodlo: `docs/kociol_real/params_2026-12-16.json` (HA `pelletcan.probe`, wylacznie odczyt). Generator: `tools/real_compare.py`.

- PID-y w parametry.csv: 655; podane przez panel: 449; niepodane: 206.

- Modul TeklaPellet v2 podaje nastawy w jednostkach wyswietlanych panelu (skala z `skale_wyswietlania.csv`, zrodlo: TeklaPelletCANv2 `data/device_model.json`); porownanie na wartosciach raw = wartosc/skala. Domyslne i presety sa raw.

- Ponizej: wartosci rozne od presetu (lub od domyslnej, gdy preset nie nadpisuje). To sa nastawy uzytkownika/serwisu albo pomiary (liczniki, czasy, temperatury).


## Rozne od presetu 180 (25)

| PID | nazwa | realna | domyslna | preset |
|---|---|---|---|---|
| 0x2146 | Tch set manual [C] | 32 | 50 | 50 |
| 0x2147 | Tch set manual [C] | 27 | 50 | 50 |
| 0x2208 | Boiler on histeresis | 15 | 10 | 10 |
| 0x2256 | Pellet predose [s] | 20 | 15 | 15 |
| 0x2257 | Max Feeding [s] | 5.3 (raw 53) | 30 | 45 |
| 0x2261 | blower char. 1 | 35 | 30 | 50 |
| 0x2262 | blower char. 2 | 43 | 35 | 55 |
| 0x2263 | blower char. 3 | 50 | 40 | 60 |
| 0x2264 | blower char. 4 | 57 | 47 | 67 |
| 0x2265 | blower char. 5 | 65 | 55 | 75 |
| 0x226A | Brightness threshold | 30 | 20 | 20 |
| 0x2270 | Min power | 35 | 50 | 50 |
| 0x2272 | Feeder rate [dkg/h] | 15.7 (raw 157) | 130 | 130 |
| 0x2290 | Incandescing time [min] | 2 | 1 | 1 |
| 0x2291 | Boiler off histeresis | 5 | 0 | 0 |
| 0x2292 | Fuel calorific [kWh/kg] | 4.6 (raw 46) | 50 | 50 |
| 0x22B1 | CH delta source [C] | 5 | 10 | 10 |
| 0x22E6 | CH temp lowering [C] | 15 | 5 | 5 |
| 0x22E7 | CH temp lowering [C] | 15 | 5 | 5 |
| 0x22E8 | CH temp lowering [C] | 15 | 5 | 5 |
| 0x3003 | Grate move in modulation [0.1s] | 20 (raw 200) | 0 | 50 |
| 0x3129 | Boiler min hydraulic pressure [0.1bar] | 0.5 (raw 5) | 1 | 1 |
| 0x312A | Boiler max hydraulic pressure [0.1bar] | 1.5 (raw 15) | 20 | 20 |
| 0x3704 | Blower power in incandescing [%] | 50 | 40 | 40 |
| 0x370B | Burner feeder % of stor. feeder | 150 | 400 | 400 |

## Rozne od domyslnej, preset nie nadpisuje (159)

| PID | nazwa | realna | domyslna |
|---|---|---|---|
| 0x0004 | Parameters set Number | 180 | 10 |
| 0x0005 | Default settings request | 0 | 1 |
| 0x2001 | Boiler temp[dC] | 505 | 0 |
| 0x2004 | Boiler set result temp[C] | 60 | 7 |
| 0x2006 | Burner external permission | 1 | 0 |
| 0x200A | Remote boiler 1 temp[dC] | 19990 | 0 |
| 0x200B | Remote boiler 2 temp[dC] | 19990 | 0 |
| 0x200C | Remote boiler 3 temp[dC] | 19990 | 0 |
| 0x2010 | Hot water 1 comfort temperature | 55 | 45 |
| 0x2012 | Hot water 1 economical temperature | 40 | 30 |
| 0x2014 | Hot water 1 program | 3 | 1 |
| 0x201A | Hot water 1 result temperature | 55 | 0 |
| 0x201C | Hot water 1 temperature max | 60 | 70 |
| 0x2032 | CH comf temp set [dC] | 30 (raw 300) | 210 |
| 0x2048 | CH eco temp set [dC] | 24 (raw 240) | 180 |
| 0x2064 | CH program | 3 | 0 |
| 0x2065 | CH program | 2 | 0 |
| 0x2101 | Solar power [W] | 0 | 5678 |
| 0x2102 | Solar temperature 2 [C] | 0 | 5678 |
| 0x2103 | Solar temperature 3 [C] | 0 | 5678 |
| 0x2104 | Solar temperature 4 [C] | 0 | 5678 |
| 0x2106 | Hot water configuration | 1 | 0 |
| 0x2109 | Solar temperature 1 [C] | 0 | 5678 |
| 0x2110 | Hot water 1 measured temperature | 443 | 0 |
| 0x2111 | Hot water 1 needed temp. [C] | 60 | 0 |
| 0x2122 | Compatibility igneo solar pump state | 589825 | 5678 |
| 0x2124 | Total fuel counter[hg] | 172960 | 0 |
| 0x2126 | CH schedule monday | 492028 | 4194240 |
| 0x212A | CH schedule tuesday | 492028 | 4194240 |
| 0x212E | CH schedule wednesday | 492028 | 4194240 |
| 0x2132 | CH schedule thursday | 492028 | 4194240 |
| 0x2136 | CH schedule friday | 492028 | 4194240 |
| 0x213A | CH schedule saturday | 492028 | 4194240 |
| 0x213E | CH schedule sunday | 492028 | 4194240 |
| 0x2142 | CH mode | 1 | 0 |
| 0x2153 | Burner inertia [min] | 7 | 5 |
| 0x2154 | Hot water 1 schedule monday | 16777215 | 4194240 |
| 0x2155 | Hot water 1 schedule tuesday | 16777215 | 4194240 |
| 0x2156 | Hot water 1 schedule wednesday | 16777215 | 4194240 |
| 0x2157 | Hot water 1 schedule thursday | 16777215 | 4194240 |
| 0x2158 | Hot water 1 schedule friday | 16777215 | 4194240 |
| 0x2159 | Hot water 1 schedule saturday | 16777215 | 4194240 |
| 0x215F | Outside temperature | 17 | 0 |
| 0x2160 | Hot water 1 schedule sunday | 16777215 | 4194240 |
| 0x2161 | Weather forecast 0 | 0 | 5678 |
| 0x2162 | Weather forecast 1 | 0 | 5678 |
| 0x2163 | Weather forecast 2 | 0 | 5678 |
| 0x2164 | Weather validity left time [min] | 0 | 5678 |
| 0x2165 | Compatibility timestamp | 1797456779 | 5678 |
| 0x2166 | CH res [dC] | 30 | 5678 |
| 0x2167 | CH res [dC] | 0 | 5678 |
| 0x2168 | CH res [dC] | 0 | 5678 |
| 0x2169 | CH res [dC] | 0 | 5678 |
| 0x216C | Boiler minimal return temperature | 45 | 50 |
| 0x2207 | Boiler minimal pump temperature | 30 | 45 |
| 0x2209 | Boiler schedule monday | 2097136 | 507967 |
| 0x220A | Boiler schedule tuesday | 2097136 | 507967 |
| 0x220B | Boiler schedule wednesday | 2097136 | 131071 |
| 0x220C | Boiler schedule thursday | 2097136 | 131071 |
| 0x220D | Boiler schedule friday | 2097136 | 131071 |
| 0x220E | Boiler schedule saturday | 2097136 | 131071 |
| 0x220F | Boiler schedule sunday | 2097136 | 131071 |
| 0x2211 | Buffer needed temp. [°C] | 7 | 0 |
| 0x2218 | Hot water 1 delta min temperature | 6 | 5 |
| 0x2267 | Burner storage feeder left time during refuling [s] | 30 | 0 |
| 0x226C | Burner feeder temperature [dC] | 343 | 0 |
| 0x2273 | Burner blower corretion | 18 | 0 |
| 0x2277 | Boiler pump state | 1 | 0 |
| 0x2278 | Hot water pump state | 1 | 0 |
| 0x2285 | Exchanger cleaner test | 111 | 0 |
| 0x2289 | Blower power during fire up | 46 | 30 |
| 0x2294 | User fuel counter[kg] | 17296 | 0 |
| 0x2299 | CH pump state | 1 | 5678 |
| 0x229A | CH pump state | 0 | 5678 |
| 0x229B | CH pump state | 0 | 5678 |
| 0x229C | CH pump state | 0 | 5678 |
| 0x22A1 | Room temp sensor type | 4 | 0 |
| 0x22A5 | CH sensor use | 1 | 0 |
| 0x22A6 | CH sensor use | 1 | 0 |
| 0x22AD | CH temp calc | 27 | 0 |
| 0x22B5 | CH mixer opening time [s] | 120 | 180 |
| 0x22BD | Room temp hysteresis [C] | 0 (raw 0) | 5 |
| 0x22C5 | CH temp for -20C [C] | 34 | 55 |
| 0x22C9 | CH temp for 0C [C] | 28 | 45 |
| 0x22CD | CH temp for -20C [C] | 25 | 30 |
| 0x22D5 | CH max temp [C] | 34 | 70 |
| 0x22F1 | Permament pump | 1 | 0 |
| 0x22F2 | Permament pump | 1 | 0 |
| 0x22F5 | CH needed temp. [C] | 32 | 5678 |
| 0x22F6 | CH needed temp. [C] | 7 | 5678 |
| 0x22F7 | CH needed temp. [C] | 7 | 5678 |
| 0x22F8 | CH needed temp. [C] | 7 | 5678 |
| 0x22FD | CH status | 1 | 5678 |
| 0x22FE | CH status | 0 | 5678 |
| 0x22FF | CH status | 0 | 5678 |
| 0x2300 | CH status | 0 | 5678 |
| 0x2310 | Room temp. radio sensor signal [%] | 0 | 5678 |
| 0x2311 | Room temp. radio sensor time since lasr rec. | 65535 | 5678 |
| 0x2319 | Room temp. radio sensor soft. ver. before dot | 0 | 5678 |
| 0x231A | Room temp. radio sensor soft. ver. before dot | 0 | 5678 |
| 0x231B | Room temp. radio sensor soft. ver. before dot | 0 | 5678 |
| 0x231C | Room temp. radio sensor soft. ver. before dot | 0 | 5678 |
| 0x2321 | CH circuit name part1 | 1349477484 | 0 |
| 0x299C | Burner blower RPM | 1 | 0 |
| 0x300B | Stop burning wood | 1 | 5678 |
| 0x300C | Blower power in burning off [%] | 60 | 50 |
| 0x311C | Solar pump state | 0 | 5678 |
| 0x3120 | Solar status | 0 | 5678 |
| 0x3333 | Boiler pressure[mbar] | 4000 | 0 |
| 0x3501 | Autoconfig activation | 0 | 1 |
| 0x3505 | Outside temperature sensor configuration | 1 | 0 |
| 0x3507 | Total fuel counter[kg] | 17296 | 0 |
| 0x350A | Return to boiler temperature sensor | 1 | 0 |
| 0x3519 | Cascade current power lvel | 0 | 5678 |
| 0x351B | Cascade timer to inc power lvel [s] | 0 | 5678 |
| 0x3522 | External fuel storage motor 1 state | 0 | 5678 |
| 0x3523 | External fuel storage motor 2 state | 0 | 5678 |
| 0x3524 | External fuel storage level sens. state | 0 | 5678 |
| 0x352A | Ext. fuel stor. reserve sens. state | 0 | 5678 |
| 0x3601 | How much fuel left in tank [kg] | 7 | 180 |
| 0x3602 | Is fuel reserve | 0 | 5678 |
| 0x3603 | Fuel reserve [kg] | 0 | 40 |
| 0x3608 | Statistics - Ignition cnt | 54 | 5678 |
| 0x3609 | Statistics - Avg ignition time [s] | 486 | 5678 |
| 0x3610 | Statistics - Avg burner power [%] | 59 | 5678 |
| 0x3611 | Feeder 1 total work time [h] | 8 | 5678 |
| 0x3612 | Feeder 2 total work time [h] | 7 | 5678 |
| 0x3613 | Average oxygen for 30% pwr [%] | 0 | 5678 |
| 0x3614 | Average oxygen for 50% pwr [%] | 0 | 5678 |
| 0x3615 | Average oxygen for 70% pwr [%] | 0 | 5678 |
| 0x3616 | Average oxygen for 90% pwr [%] | 0 | 5678 |
| 0x3617 | Statistics - Grate cleaning count | 96 | 5678 |
| 0x3618 | Statistics - Exchanger cleaning count | 10 | 5678 |
| 0x3619 | Statistics - Boiler overheat count | 0 | 5678 |
| 0x3620 | Inside temp [C] CAN IO 5 | 0 | 5678 |
| 0x3628 | Statistics - total energy produced [kWh] | 0 | 5678 |
| 0x362A | Statistics - reset count | 2 | 5678 |
| 0x3632 | CAN IO 2 sw. ver. before dot | 0 | 5678 |
| 0x3633 | CAN IO 3 sw. ver. before dot | 0 | 5678 |
| 0x3638 | CAN IO 0 sw. ver. after dot | 0 | 5678 |
| 0x3639 | CAN IO 1 sw. ver. after dot | 0 | 5678 |
| 0x363E | CAN IO 6 sw. ver. after dot | 0 | 5678 |
| 0x363F | CAN IO 7 sw. ver. after dot | 0 | 5678 |
| 0x3666 | Airflowmeter 1 sw. ver. before dot | 0 | 5678 |
| 0x3667 | Airflowmeter 1 sw. ver. after dot | 0 | 5678 |
| 0x3711 | Time to grate cleaning [min] | 180 | 0 |
| 0x3720 | Outside temp. averaging period [h] | 0 | 12 |
| 0x3721 | Outside temperature averaged | 17 | 0 |
| 0x3729 | Is summer time | 0 | 5678 |
| 0x372E | [m%] | 100000 | 5678 |
| 0x4000 | Boiler return temp [dC] | 444 | 0 |
| 0x4001 | CH temp measured | 274 | 0 |
| 0x400C | CH temp for -10C [C] | 30 | 50 |
| 0x4012 | Alarm register | 140 | 0 |
| 0x4013 | Alarm register | 140 | 0 |
| 0x402B | Alarm date timestamp | 1791975533 | 0 |
| 0x402C | Alarm date timestamp | 1792102337 | 0 |
| 0x4044 | Alarm confirm timestamp | 1794094956 | 5678 |
| 0x4045 | Alarm confirm timestamp | 1795330408 | 5678 |

## Rozklad (flags, writable): podane vs niepodane

| flags | writable | podane | niepodane |
|---|---|---|---|
| 0 | 0 | 123 | 85 |
| 1 | 1 | 35 | 14 |
| 2 | 0 | 4 | 40 |
| 3 | 1 | 287 | 67 |

## Niepodane przez panel (206)

0x2170 VideRoom PIN, 0x22FB Tch lowering for energ. consumption reduction, 0x22FC Tch lowering for energ. consumption reduction, 0x2301 CH thermostat state, 0x2302 CH thermostat state, 0x2303 CH thermostat state, 0x2304 CH thermostat state, 0x2305 CH room set temp. adjustment [dC], 0x2306 CH room set temp. adjustment [dC], 0x2307 CH room set temp. adjustment [dC], 0x2308 CH room set temp. adjustment [dC], 0x2309 Room temp. radio sensor batt. volt [mV], 0x230A Room temp. radio sensor batt. volt [mV], 0x230B Room temp. radio sensor batt. volt [mV], 0x230C Room temp. radio sensor batt. volt [mV], 0x230D Room temp. radio sensor signal [%], 0x230E Room temp. radio sensor signal [%], 0x230F Room temp. radio sensor signal [%], 0x2312 Room temp. radio sensor time since lasr rec., 0x2313 Room temp. radio sensor time since lasr rec., 0x2314 Room temp. radio sensor time since lasr rec., 0x2316 Automatic summer recognition, 0x2317 Automatic summer recognition, 0x2318 Automatic summer recognition, 0x231D Room temp. radio sensor soft. ver. after dot, 0x231E Room temp. radio sensor soft. ver. after dot, 0x231F Room temp. radio sensor soft. ver. after dot, 0x2320 Room temp. radio sensor soft. ver. after dot, 0x2322 CH circuit name part1, 0x2323 CH circuit name part1, 0x2324 CH circuit name part1, 0x2325 CH circuit name part2, 0x2326 CH circuit name part2, 0x2327 CH circuit name part2, 0x2328 CH circuit name part2, 0x2329 CH circuit name part3, 0x232A CH circuit name part3, 0x232B CH circuit name part3, 0x232C CH circuit name part3, 0x3001 Start burning wood, 0x3004 Virt. energy consumer requested temp [C], 0x300F Virt. consumer maximal power, 0x3123 , 0x3124 , 0x3125 , 0x3126 , 0x3127 Clean burner monit period [kg], 0x3128 Clean exchanger monit period [kg], 0x3171 Buffer T1 measured temperature, 0x3172 Buffer T2 measured temperature, 0x3173 Buffer T3 measured temperature, 0x3174 Buffer internal energy [%], 0x3506 Sound alarm activation, 0x351C Cascade timer to dec power lvel [s], 0x351E External fuel storage motor 1 test, 0x351F External fuel storage motor 2 test, 0x3607 Reserve sensor state, 0x360A State on closing actuator out in stop, 0x3621 Inside temp [C] CAN IO 6, 0x3622 Inside temp [C] CAN IO 7, 0x3623 Inside temp [C] CAN IO 4, 0x3624 Inside temp [C] CAN IO 3, 0x3625 Inside temp [C] CAN IO 2, 0x3626 Inside temp [C] CAN IO 1, 0x3627 Inside temp [C] CAN IO 0, 0x362B Airflow meter, 0x362C Total grate unblock try count, 0x3630 CAN IO 0 sw. ver. before dot, 0x3631 CAN IO 1 sw. ver. before dot, 0x3634 CAN IO 4 sw. ver. before dot, 0x3635 CAN IO 5 sw. ver. before dot, 0x3636 CAN IO 6 sw. ver. before dot, 0x3637 CAN IO 7 sw. ver. before dot, 0x363A CAN IO 2 sw. ver. after dot, 0x363B CAN IO 3 sw. ver. after dot, 0x363C CAN IO 4 sw. ver. after dot, 0x363D CAN IO 5 sw. ver. after dot, 0x3640 Inside temp [C] CAN IO Mini 0, 0x3648 CAN IO Mini 0 sw. ver. before dot, 0x3650 CAN IO Mini 0 sw. ver. after dot, 0x3658 CAN IO Big sw. ver. before dot, 0x3659 CAN IO Big sw. ver. after dot, 0x365A Lambda module sw. ver. before dot, 0x365B Lambda module sw. ver. after dot, 0x365C Vide room 1 sw. ver. before dot, 0x365D Vide room 2 sw. ver. before dot, 0x365E Vide room 3 sw. ver. before dot, 0x365F Vide room 4 sw. ver. before dot, 0x3660 Vide room 1 sw. ver. after dot, 0x3661 Vide room 2 sw. ver. after dot, 0x3662 Vide room 3 sw. ver. after dot, 0x3663 Vide room 4 sw. ver. after dot, 0x3665 igneTouch boiler short name, 0x366A RadioGateway sw. ver. before dot, 0x366B RadioGateway sw. ver. after dot, 0x3703 Max exhaust gas temp. [C], 0x3705 Blower power in hold/pause [%], 0x3707 EGT sensor type, 0x3709 Nominal power [kW], 0x370C Min fire up time [min], 0x370D Igniter preheat time [s], 0x370E Pellet predose [g], 0x370F Burning off burner feeder work time [s], 0x3712 Blower type, 0x3713 , 0x371B Min airflow (blower 100%) [dm/s], 0x371C Boiler efficiency [d%], 0x371D Oxygen target [0.1%], 0x371E Airflowmeter 2 flow, 0x371F Lambda oxygen averaged [%], 0x3723 Settings recovered count, 0x3724 Out temp. radio sensor batt. volt [mV], 0x3725 Out temp. radio sensor signal [%], 0x3726 Out temp. radio sensor time since lasr rec., 0x3727 Burner feeder absolut work time [s], 0x3728 Is reset required, 0x372B Out temp. radio sensor sw. ver. before dot, 0x372C Out temp. radio sensor sw. ver. after dot, 0x372D , 0x3731 SSID part 2, 0x3732 SSID part 3, 0x3733 SSID part 4, 0x3734 SSID part 5, 0x3735 SSID part 6, 0x3736 KEY part 1, 0x3737 KEY part 2, 0x3738 KEY part 3, 0x3739 KEY part 4, 0x373A KEY part 5, 0x373B KEY part 6, 0x373C , 0x373D , 0x373E , 0x373F , 0x3740 , 0x3741 , 0x3742 , 0x3743 , 0x3744 , 0x3745 , 0x3746 , 0x374D Burner plug disc. possible, 0x3750 Sweep mode, 0x4006 Power regulator [%], 0x4007 Blower power [%], 0x4009 Exhaust gas temperature (2) [C], 0x400A Virt. energy consumer set temp [C], 0x400D CH temp for -10C [C], 0x400E CH temp for -10C [C], 0x400F CH temp for -10C [C], 0x4010 Alarm register, 0x4011 Alarm register, 0x4014 Alarm register, 0x4015 Alarm register, 0x4016 Alarm register, 0x4017 Alarm register, 0x4018 Alarm register, 0x4019 Alarm register, 0x401A Alarm register, 0x401B Alarm register, 0x401C Alarm register, 0x401D Alarm register, 0x401E Alarm register, 0x401F Alarm register, 0x4020 Alarm register, 0x4021 Alarm register, 0x4022 Alarm register, 0x4023 Alarm register, 0x4024 Alarm date timestamp, 0x4025 Alarm date timestamp, 0x4026 Alarm date timestamp, 0x4027 Alarm date timestamp, 0x4028 Alarm date timestamp, 0x4029 Alarm date timestamp, 0x402A Alarm date timestamp, 0x402D Alarm date timestamp, 0x402E Alarm date timestamp, 0x402F Alarm date timestamp, 0x4030 Alarm date timestamp, 0x4031 Alarm date timestamp, 0x4032 Alarm date timestamp, 0x4033 Alarm date timestamp, 0x4034 Alarm date timestamp, 0x4035 Alarm date timestamp, 0x4036 Alarm date timestamp, 0x4037 Alarm date timestamp, 0x4038 Alarm confirm timestamp, 0x4039 Alarm confirm timestamp, 0x403A Alarm confirm timestamp, 0x403B Alarm confirm timestamp, 0x403C Alarm confirm timestamp, 0x403D Alarm confirm timestamp, 0x403E Alarm confirm timestamp, 0x403F Alarm confirm timestamp, 0x4040 Alarm confirm timestamp, 0x4041 Alarm confirm timestamp, 0x4042 Alarm confirm timestamp, 0x4043 Alarm confirm timestamp, 0x4046 Alarm confirm timestamp, 0x4047 Alarm confirm timestamp, 0x4048 Alarm confirm timestamp, 0x4049 Alarm confirm timestamp, 0x404A Alarm confirm timestamp, 0x404B Alarm confirm timestamp, 0x404C Alarm next index, 0x404D Number of alarms
