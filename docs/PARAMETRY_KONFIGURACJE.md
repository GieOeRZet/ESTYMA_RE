# Parametry a konfiguracje – które czyta logika (hook odczytu RAM, `tools/param_reads.py`)

Scenariusze (preset 180, 1300 s): P180 = pellet; W180 = drewno (Burning type 1); C180 = 2 obwody CO + CWU + bufor + solar (0x2105=2, 0x2106/7/8=1); K180 = kaskada master (0x350c=1, 0x351a=2, 0x2105=1).

Zakres: hook na 8 zakresach RAM parametrów (bez 0x20023F6A..0x200246CA – pamięć zewn. magazynu/zdalnych kotłów, hook psuje emulację; sprawdzane statycznie). Odczyty w blokach IT (3 parametry) dopisane ręcznie z analizy statycznej.

Scenariusze: C180=262, D180=304, E180=247, F180=223, K180=248, P180=247, W180=229; wspólne dla wszystkich: 219; razem czytane: 315 z 655; nieczytane w żadnym: 340 (zapisywalnych 172).


## Czytane tylko w C180 (1)
| PID | nazwa | PC |
|---|---|---|
| 0x2147 | Tch set manual [C] | 0x806e4e8 |

## Czytane tylko w D180 (44)
| PID | nazwa | PC |
|---|---|---|
| 0x2018 | Room measured temp | 0x806e434 |
| 0x2019 | Room measured temp | 0x806e434 |
| 0x2049 | CH eco temp set [dC] | 0x806e408 |
| 0x204a | CH eco temp set [dC] | 0x806e408 |
| 0x204b | CH eco temp set [dC] | 0x806e408 |
| 0x2066 | CH program | 0x806e3e8, 0x806e464, 0x806e484 |
| 0x2067 | CH program | 0x806e3e8, 0x806e464, 0x806e484 |
| 0x2127 | CH schedule monday | 0x8069786 |
| 0x2128 | CH schedule monday | 0x8069786 |
| 0x2129 | CH schedule monday | 0x8069786 |
| 0x2144 | CH mode | 0x806e4e4 |
| 0x2145 | CH mode | 0x806e4e4 |
| 0x2168 | CH res [dC] | 0x806e418, 0x806e438, 0x806e632 |
| 0x2169 | CH res [dC] | 0x806e418, 0x806e438, 0x806e632 |
| 0x22af | CH temp calc | 0x806e62a, 0x806e6ba, 0x806e6de |
| 0x22b0 | CH temp calc | 0x806e62a, 0x806e6ba, 0x806e6de |
| 0x22b3 | CH delta source [C] | 0x806e6e2 |
| 0x22b4 | CH delta source [C] | 0x806e6e2 |
| 0x22bf | Room temp hysteresis [C] | 0x806e444 |
| 0x22c0 | Room temp hysteresis [C] | 0x806e444 |
| 0x22c9 | CH temp for 0C [C] | 0x806e516, 0x806e554 |
| 0x22ca | CH temp for 0C [C] | 0x806e516, 0x806e554 |
| 0x22cb | CH temp for 0C [C] | 0x806e516, 0x806e554 |
| 0x22cc | CH temp for 0C [C] | 0x806e516, 0x806e554 |
| 0x22cd | CH temp for -20C [C] | 0x806e50c |
| 0x22ce | CH temp for -20C [C] | 0x806e50c |
| 0x22cf | CH temp for -20C [C] | 0x806e50c |
| 0x22d0 | CH temp for -20C [C] | 0x806e50c |
| 0x22d7 | CH max temp [C] | 0x806e6c0 |
| 0x22d8 | CH max temp [C] | 0x806e6c0 |
| 0x22e7 | CH temp lowering [C] | 0x806e62c |
| 0x22e8 | CH temp lowering [C] | 0x806e62c |
| 0x22eb | Min CH temp for pump [C] | 0x806e6f0 |
| 0x22ec | Min CH temp for pump [C] | 0x806e6f0 |
| 0x22f3 | Permament pump | 0x806e47a, 0x806e4a0 |
| 0x22f4 | Permament pump | 0x806e47a, 0x806e4a0 |
| 0x22fb | Tch lowering for energ. consumption reduction | 0x806e666 |
| 0x22fc | Tch lowering for energ. consumption reduction | 0x806e666 |
| 0x2307 | CH room set temp. adjustment [dC] | 0x806e414 |
| 0x2308 | CH room set temp. adjustment [dC] | 0x806e414 |
| 0x400c | CH temp for -10C [C] | 0x806e542 |
| 0x400d | CH temp for -10C [C] | 0x806e542 |
| 0x400e | CH temp for -10C [C] | 0x806e542 |
| 0x400f | CH temp for -10C [C] | 0x806e542 |

## Czytane tylko w E180 (0)
| PID | nazwa | PC |
|---|---|---|

## Czytane tylko w F180 (3)
| PID | nazwa | PC |
|---|---|---|
| 0x2003 | Boiler set manual temp[C] | 0x80690f6 |
| 0x2154 | Hot water 1 schedule monday | 0x8069786 |
| 0x2209 | Boiler schedule monday | 0x8069786 |

## Czytane tylko w K180 (1)
| PID | nazwa | PC |
|---|---|---|
| 0x3174 | Buffer internal energy [%] | 0x8026836 |

## Czytane tylko w P180 (0)
| PID | nazwa | PC |
|---|---|---|

## Czytane tylko w W180 (5)
| PID | nazwa | PC |
|---|---|---|
| 0x3000 | Modulation blower power on wood [%] | 0x8063136 |
| 0x3005 | Fireup blower power on wood [%] | 0x8063220 |
| 0x3006 | Incandescing blower power on wood [%] | 0x8063072 |
| 0x3007 | Pause blower power on wood [%] | 0x80631a6 |
| 0x300b | Stop burning wood | 0x8062f5a, 0x8062f92 |

## Nieczytane w żadnym scenariuszu – zapisywalne (kandydaci na martwe/zależne od funkcji)
| PID | nazwa |
|---|---|
| 0x0003 | Language |
| 0x0004 | Parameters set Number |
| 0x2010 | Hot water 1 comfort temperature |
| 0x2033 | CH comf temp set [dC] |
| 0x2034 | CH comf temp set [dC] |
| 0x2035 | CH comf temp set [dC] |
| 0x2048 | CH eco temp set [dC] |
| 0x2114 | Buffer top set temperature |
| 0x2116 | Solar flow [l/min] |
| 0x2124 | Total fuel counter[hg] |
| 0x2126 | CH schedule monday |
| 0x212a | CH schedule tuesday |
| 0x212b | CH schedule tuesday |
| 0x212c | CH schedule tuesday |
| 0x212d | CH schedule tuesday |
| 0x212e | CH schedule wednesday |
| 0x212f | CH schedule wednesday |
| 0x2130 | CH schedule wednesday |
| 0x2131 | CH schedule wednesday |
| 0x2132 | CH schedule thursday |
| 0x2133 | CH schedule thursday |
| 0x2134 | CH schedule thursday |
| 0x2135 | CH schedule thursday |
| 0x2136 | CH schedule friday |
| 0x2137 | CH schedule friday |
| 0x2138 | CH schedule friday |
| 0x2139 | CH schedule friday |
| 0x213a | CH schedule saturday |
| 0x213b | CH schedule saturday |
| 0x213c | CH schedule saturday |
| 0x213d | CH schedule saturday |
| 0x213e | CH schedule sunday |
| 0x213f | CH schedule sunday |
| 0x2140 | CH schedule sunday |
| 0x2141 | CH schedule sunday |
| 0x2148 | Tch set manual [C] |
| 0x2149 | Tch set manual [C] |
| 0x2151 | Grate silence mode |
| 0x2155 | Hot water 1 schedule tuesday |
| 0x2156 | Hot water 1 schedule wednesday |
| 0x2157 | Hot water 1 schedule thursday |
| 0x2158 | Hot water 1 schedule friday |
| 0x2159 | Hot water 1 schedule saturday |
| 0x215a | Airflow speed for 30% of power [m/s] |
| 0x215b | Airflow speed for 100% of power [m/s] |
| 0x2160 | Hot water 1 schedule sunday |
| 0x2161 | Weather forecast 0 |
| 0x2162 | Weather forecast 1 |
| 0x2163 | Weather forecast 2 |
| 0x2164 | Weather validity left time [min] |
| 0x216c | Boiler minimal return temperature |
| 0x216e | Boiler mixer opening time [s] |
| 0x220a | Boiler schedule tuesday |
| 0x220b | Boiler schedule wednesday |
| 0x220c | Boiler schedule thursday |
| 0x220d | Boiler schedule friday |
| 0x220e | Boiler schedule saturday |
| 0x220f | Boiler schedule sunday |
| 0x2258 | Grate cleaning number |
| 0x2264 | blower char. 4 |
| 0x2265 | blower char. 5 |
| 0x226b | Burning off time [min] |
| 0x2275 | exh. fan char. 4 |
| 0x227a | exh. fan char. 5 |
| 0x227e | Pwr reg. Ki 2 |
| 0x227f | Pwr reg. Kd 2 |
| 0x2282 | Buffer is automatic top temperature |
| 0x2284 | Igniter test |
| 0x2285 | Exchanger cleaner test |
| 0x2288 | Blower test power |
| 0x228a | Pwr reg. Kp 2 |
| 0x2294 | User fuel counter[kg] |
| 0x2298 | Exhaust fan test power |
| 0x22b5 | CH mixer opening time [s] |
| 0x22b6 | CH mixer opening time [s] |
| 0x22b7 | CH mixer opening time [s] |
| 0x22b8 | CH mixer opening time [s] |
| 0x22c5 | CH temp for -20C [C] |
| 0x22c6 | CH temp for -20C [C] |
| 0x22c7 | CH temp for -20C [C] |
| 0x22c8 | CH temp for -20C [C] |
| 0x22d9 | CH correction factor [C] |
| 0x22da | CH correction factor [C] |
| 0x22db | CH correction factor [C] |
| 0x22dc | CH correction factor [C] |
| 0x22e5 | CH temp lowering [C] |
| 0x2315 | Automatic summer recognition |
| 0x2316 | Automatic summer recognition |
| 0x2317 | Automatic summer recognition |
| 0x2318 | Automatic summer recognition |
| 0x2321 | CH circuit name part1 |
| 0x2322 | CH circuit name part1 |
| 0x2323 | CH circuit name part1 |
| 0x2324 | CH circuit name part1 |
| 0x2325 | CH circuit name part2 |
| 0x2326 | CH circuit name part2 |
| 0x2327 | CH circuit name part2 |
| 0x2328 | CH circuit name part2 |
| 0x2329 | CH circuit name part3 |
| 0x232a | CH circuit name part3 |
| 0x232b | CH circuit name part3 |
| 0x232c | CH circuit name part3 |
| 0x299b | Increase source temperature [°C] |
| 0x3008 | Sec. air modulation MIN [%] |
| 0x3009 | Sec. air modulation MAX [%] |
| 0x300e | Burner blower minimal RPM [*100] |
| 0x3010 | Grate move interval in modulation [kg] |
| 0x3011 | Burner pwr. depend of buf. energy level |
| 0x3012 | Grate move interval in modulation [min] |
| 0x3013 | Burner blower max RPM |
| 0x3118 | Solar liquid specific heat [kJ/(kg * C)] |
| 0x3121 | Exchanger cleaning duration [s] |
| 0x3129 | Boiler min hydraulic pressure [0.1bar] |
| 0x312a | Boiler max hydraulic pressure [0.1bar] |
| 0x3170 | Buffer pump delta min temperature |
| 0x350c | Is this device cascade master |
| 0x3511 | Cascade master power level |
| 0x3512 | Cascade slave 1 power level |
| 0x3513 | Cascade slave 2 power level |
| 0x3514 | Cascade slave 3 power level |
| 0x3515 | Cascade minimal energy [%] |
| 0x3516 | Cascade maximal energy [%] |
| 0x3517 | Cascade time to inc power lvel [min] |
| 0x3518 | Cascade time to dec power lvel [min] |
| 0x351a | Cascade slaves number |
| 0x351e | External fuel storage motor 1 test |
| 0x3520 | Ext. fuel storage motor 1 transport. time [s] |
| 0x3521 | Ext. fuel storage time [s] to empty transport. hose |
| 0x3526 | Ext. fuel storage motor 1 overrun time [s] |
| 0x3527 | Ext. fuel storage feeder work time [s] |
| 0x3528 | Ext. fuel storage feeder pause time [s] |
| 0x3600 | Tank capacity [kg] |
| 0x3629 | Energy meter type |
| 0x3701 | Min EGT required [C] |
| 0x3702 | Nominal exhaust gas temp. [C] |
| 0x3703 | Max exhaust gas temp. [C] |
| 0x3705 | Blower power in hold/pause [%] |
| 0x3707 | EGT sensor type |
| 0x3708 | Boiler pump overrun [min] |
| 0x3709 | Nominal power [kW] |
| 0x370a | Boiler image selector |
| 0x370e | Pellet predose [g] |
| 0x3713 |  |
| 0x3714 |  |
| 0x3716 | Burner pause power [%] |
| 0x3717 | Burner pause blower power [%] |
| 0x371b | Min airflow (blower 100%) [dm/s] |
| 0x3722 | Start settings recovery |
| 0x3723 | Settings recovered count |
| 0x3727 | Burner feeder absolut work time [s] |
| 0x372a | Summer time threshold temp. [C] |
| 0x372f | Is automatic time synchronization |
| 0x3730 | SSID part 1 |
| 0x3731 | SSID part 2 |
| 0x3732 | SSID part 3 |
| 0x3733 | SSID part 4 |
| 0x3734 | SSID part 5 |
| 0x3735 | SSID part 6 |
| 0x3736 | KEY part 1 |
| 0x3737 | KEY part 2 |
| 0x3738 | KEY part 3 |
| 0x3739 | KEY part 4 |
| 0x373a | KEY part 5 |
| 0x373b | KEY part 6 |
| 0x373e |  |
| 0x3741 |  |
| 0x3742 |  |
| 0x3743 |  |
| 0x3747 | Outside calibration [dC] |
| 0x3748 | Storage feeder pause in predose[s] |
| 0x374b | Hot water 1 circular pump fork time |
| 0x374c | Hot water 1 circular pump pause time |

## Wnioski (runda 56)
- Pełne drzewo odczytów zależy od konfiguracji: pellet 247, drewno 229 (+5 parametrów „on wood”: 0x3000/3005/3006/3007/300B, a bez 18 pellet-owych), 2 obwody CO+CWU+bufor+solar 262 (+15: obwód CO 2 – program, tryb, temp. ręczna, histereza, temp. max, obniżenie, min. pompy, pompa stała…), kaskada master 248 (+1: Buffer internal energy), **4 obwody CO + pogodowy + harmonogram: 304 (+44: krzywa grzewcza −20/−10/0 °C, harmonogram, obwody 3 i 4)**.
- Zapisanie parametrów testów (blower/igniter/grate/exchanger/pump tests = 1) nie uruchomiło ich w scenariuszu E (247 = jak pellet) – testy wymagają warunku (np. palnik wyłączony/menu serwisowe), do zbadania.
- Kaskada i bufor/solar bez fizycznych modułów CAN (czujniki, rozszerzenia) prawie nic nie dodają – logika czeka na dane z modułów.
