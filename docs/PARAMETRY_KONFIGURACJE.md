# Parametry a konfiguracje – które czyta logika (hook odczytu RAM, `tools/param_reads.py`)

Scenariusze (preset 180, 1300 s): P180 = pellet; W180 = drewno (Burning type 1); C180 = 2 obwody CO + CWU + bufor + solar (0x2105=2, 0x2106/7/8=1); K180 = kaskada master (0x350c=1, 0x351a=2, 0x2105=1); D/E/F180 – patrz runda 56; B180/S180/X180 = z modułem bufora/solara 0x45 (MOD45, runda 64); M1/M2/M3_180 = heartbeat+TPDO wszystkich modułów (MODS) dla P180 / pełnej instalacji / kaskady.

Zakres: hook na 8 zakresach RAM parametrów (bez 0x20023F6A..0x200246CA – pamięć zewn. magazynu/zdalnych kotłów, hook psuje emulację; sprawdzane statycznie). Odczyty w blokach IT (3 parametry) dopisane ręcznie z analizy statycznej.

Scenariusze: B180=260, C180=262, D180=304, E180=247, F180=223, H180=247, K180=248, M1_180=303, M2_180=303, M3_180=304, P180=247, S180=260, W180=229, X180=261; wspólne dla wszystkich: 219; razem czytane: 332 z 655; nieczytane w żadnym: 323 (zapisywalnych 163).


## Czytane tylko w B180 (0)
| PID | nazwa | PC |
|---|---|---|

## Czytane tylko w C180 (0)
| PID | nazwa | PC |
|---|---|---|

## Czytane tylko w D180 (18)
| PID | nazwa | PC |
|---|---|---|
| 0x2049 | CH eco temp set [dC] | 0x806e408 |
| 0x204a | CH eco temp set [dC] | 0x806e408 |
| 0x204b | CH eco temp set [dC] | 0x806e408 |
| 0x2127 | CH schedule monday | 0x8069786 |
| 0x2128 | CH schedule monday | 0x8069786 |
| 0x2129 | CH schedule monday | 0x8069786 |
| 0x22c9 | CH temp for 0C [C] | 0x806e516, 0x806e554 |
| 0x22ca | CH temp for 0C [C] | 0x806e516, 0x806e554 |
| 0x22cb | CH temp for 0C [C] | 0x806e516, 0x806e554 |
| 0x22cc | CH temp for 0C [C] | 0x806e516, 0x806e554 |
| 0x22cd | CH temp for -20C [C] | 0x806e50c |
| 0x22ce | CH temp for -20C [C] | 0x806e50c |
| 0x22cf | CH temp for -20C [C] | 0x806e50c |
| 0x22d0 | CH temp for -20C [C] | 0x806e50c |
| 0x400c | CH temp for -10C [C] | 0x806e542 |
| 0x400d | CH temp for -10C [C] | 0x806e542 |
| 0x400e | CH temp for -10C [C] | 0x806e542 |
| 0x400f | CH temp for -10C [C] | 0x806e542 |

## Czytane tylko w E180 (0)
| PID | nazwa | PC |
|---|---|---|

## Czytane tylko w F180 (2)
| PID | nazwa | PC |
|---|---|---|
| 0x2003 | Boiler set manual temp[C] | 0x80690f6 |
| 0x2209 | Boiler schedule monday | 0x8069786 |

## Czytane tylko w H180 (0)
| PID | nazwa | PC |
|---|---|---|

## Czytane tylko w K180 (0)
| PID | nazwa | PC |
|---|---|---|

## Czytane tylko w M1_180 (0)
| PID | nazwa | PC |
|---|---|---|

## Czytane tylko w M2_180 (0)
| PID | nazwa | PC |
|---|---|---|

## Czytane tylko w M3_180 (0)
| PID | nazwa | PC |
|---|---|---|

## Czytane tylko w P180 (0)
| PID | nazwa | PC |
|---|---|---|

## Czytane tylko w S180 (0)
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

## Czytane tylko w X180 (0)
| PID | nazwa | PC |
|---|---|---|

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
| 0x3008 | Sec. air modulation MIN [%] |
| 0x3009 | Sec. air modulation MAX [%] |
| 0x300e | Burner blower minimal RPM [*100] |
| 0x3010 | Grate move interval in modulation [kg] |
| 0x3012 | Grate move interval in modulation [min] |
| 0x3013 | Burner blower max RPM |
| 0x3121 | Exchanger cleaning duration [s] |
| 0x3129 | Boiler min hydraulic pressure [0.1bar] |
| 0x312a | Boiler max hydraulic pressure [0.1bar] |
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
