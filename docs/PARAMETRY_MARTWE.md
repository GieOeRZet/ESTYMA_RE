# Parametry czytane / nieczytane przez logikę (hook odczytu RAM)

Metoda: `tools/dead_params.py` + `tools/gen_martwe.py`; pominięte odczyty przez tabelę `0x08021664`. Scenariusze: 0 = pellet, 1 = drewno (Burning type) – każdy 1300 s, zestaw 10. **Uwaga (użytkownik): zachowanie kotła zależy od konfiguracji i funkcji – parametr „nieczytany” w danym scenariuszu może działać w innej konfiguracji (CO/CWU/solar/kaskada/bufor/moduły), więc to lista kandydatów, nie dowód martwoty.**

**Runda 87:** lista z hooków dynamicznych jest nadmiarowa – analiza statyczna (`tools/static_this.py`, `docs/static_param_access.json`) znajduje odczyt dla 140 z 241 pozycji poniżej (głównie inne instancje obiektów: CO2–CO4, kaskada; oraz gałęzie nieodwiedzone: 0x226B, 0x2151, 0x3715–0x3717, 0x300E/0x3013, 0x299D). Przed uznaniem parametru za martwy sprawdź `static_param_access.json`.

Przebadano 639 z 639; czytane: 244; nieczytane: 395 (zapisywalnych 241).

## Zapisywalne, nieczytane w testowanych scenariuszach
| PID | nazwa |
|---|---|
| 0x0003 | Language |
| 0x0004 | Parameters set Number |
| 0x2010 | Hot water 1 comfort temperature |
| 0x2033 | CH comf temp set [dC] |
| 0x2034 | CH comf temp set [dC] |
| 0x2035 | CH comf temp set [dC] |
| 0x2048 | CH eco temp set [dC] |
| 0x2049 | CH eco temp set [dC] |
| 0x204a | CH eco temp set [dC] |
| 0x204b | CH eco temp set [dC] |
| 0x2065 | CH program |
| 0x2066 | CH program |
| 0x2067 | CH program |
| 0x2114 | Buffer top set temperature |
| 0x2116 | Solar flow [l/min] |
| 0x2124 | Total fuel counter[hg] |
| 0x2126 | CH schedule monday |
| 0x2127 | CH schedule monday |
| 0x2128 | CH schedule monday |
| 0x2129 | CH schedule monday |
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
| 0x2143 | CH mode |
| 0x2144 | CH mode |
| 0x2145 | CH mode |
| 0x2147 | Tch set manual [C] |
| 0x2148 | Tch set manual [C] |
| 0x2149 | Tch set manual [C] |
| 0x2154 | Hot water 1 schedule monday |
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
| 0x2167 | CH res [dC] |
| 0x2168 | CH res [dC] |
| 0x2169 | CH res [dC] |
| 0x216c | Boiler minimal return temperature |
| 0x216d | Boiler return mixer test |
| 0x216e | Boiler mixer opening time [s] |
| 0x2207 | Boiler minimal pump temperature |
| 0x2209 | Boiler schedule monday |
| 0x220a | Boiler schedule tuesday |
| 0x220b | Boiler schedule wednesday |
| 0x220c | Boiler schedule thursday |
| 0x220d | Boiler schedule friday |
| 0x220e | Boiler schedule saturday |
| 0x220f | Boiler schedule sunday |
| 0x225a | Pwr reg. speed |
| 0x2265 | blower char. 5 |
| 0x2268 | exh. fan char. 1 |
| 0x226e | exh. fan char. 2 |
| 0x226f | exh. fan char. 3 |
| 0x2273 | Burner blower corretion |
| 0x2275 | exh. fan char. 4 |
| 0x227a | exh. fan char. 5 |
| 0x227b | Pwr reg. Kp |
| 0x227c | Pwr reg. Ki |
| 0x227d | Pwr reg. Kd |
| 0x227e | Pwr reg. Ki 2 |
| 0x227f | Pwr reg. Kd 2 |
| 0x2282 | Buffer is automatic top temperature |
| 0x2286 | Boiler pump test |
| 0x2288 | Blower test power |
| 0x228a | Pwr reg. Kp 2 |
| 0x2291 | Boiler off histeresis |
| 0x2294 | User fuel counter[kg] |
| 0x2298 | Exhaust fan test power |
| 0x22b2 | CH delta source [C] |
| 0x22b3 | CH delta source [C] |
| 0x22b4 | CH delta source [C] |
| 0x22b5 | CH mixer opening time [s] |
| 0x22b6 | CH mixer opening time [s] |
| 0x22b7 | CH mixer opening time [s] |
| 0x22b8 | CH mixer opening time [s] |
| 0x22be | Room temp hysteresis [C] |
| 0x22bf | Room temp hysteresis [C] |
| 0x22c0 | Room temp hysteresis [C] |
| 0x22c5 | CH temp for -20C [C] |
| 0x22c6 | CH temp for -20C [C] |
| 0x22c7 | CH temp for -20C [C] |
| 0x22c8 | CH temp for -20C [C] |
| 0x22c9 | CH temp for 0C [C] |
| 0x22ca | CH temp for 0C [C] |
| 0x22cb | CH temp for 0C [C] |
| 0x22cc | CH temp for 0C [C] |
| 0x22cd | CH temp for -20C [C] |
| 0x22ce | CH temp for -20C [C] |
| 0x22cf | CH temp for -20C [C] |
| 0x22d0 | CH temp for -20C [C] |
| 0x22d6 | CH max temp [C] |
| 0x22d7 | CH max temp [C] |
| 0x22d8 | CH max temp [C] |
| 0x22d9 | CH correction factor [C] |
| 0x22da | CH correction factor [C] |
| 0x22db | CH correction factor [C] |
| 0x22dc | CH correction factor [C] |
| 0x22e5 | CH temp lowering [C] |
| 0x22e6 | CH temp lowering [C] |
| 0x22e7 | CH temp lowering [C] |
| 0x22e8 | CH temp lowering [C] |
| 0x22ea | Min CH temp for pump [C] |
| 0x22eb | Min CH temp for pump [C] |
| 0x22ec | Min CH temp for pump [C] |
| 0x22f2 | Permament pump |
| 0x22f3 | Permament pump |
| 0x22f4 | Permament pump |
| 0x22fa | Tch lowering for energ. consumption reduction |
| 0x22fb | Tch lowering for energ. consumption reduction |
| 0x22fc | Tch lowering for energ. consumption reduction |
| 0x2306 | CH room set temp. adjustment [dC] |
| 0x2307 | CH room set temp. adjustment [dC] |
| 0x2308 | CH room set temp. adjustment [dC] |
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
| 0x299a | Incandenscing fuel [%] |
| 0x299b | Increase source temperature [°C] |
| 0x299f | Burning type |
| 0x3000 | Modulation blower power on wood [%] |
| 0x3003 | Grate move in modulation [0.1s] |
| 0x3005 | Fireup blower power on wood [%] |
| 0x3006 | Incandescing blower power on wood [%] |
| 0x3007 | Pause blower power on wood [%] |
| 0x3008 | Sec. air modulation MIN [%] |
| 0x3009 | Sec. air modulation MAX [%] |
| 0x300b | Stop burning wood |
| 0x300e | Burner blower minimal RPM [*100] |
| 0x3010 | Grate move interval in modulation [kg] |
| 0x3011 | Burner pwr. depend of buf. energy level |
| 0x3012 | Grate move interval in modulation [min] |
| 0x3013 | Burner blower max RPM |
| 0x3118 | Solar liquid specific heat [kJ/(kg * C)] |
| 0x3122 | Exchanger cleaning interval [min] |
| 0x3123 |  |
| 0x3124 |  |
| 0x3129 | Boiler min hydraulic pressure [0.1bar] |
| 0x312a | Boiler max hydraulic pressure [0.1bar] |
| 0x3170 | Buffer pump delta min temperature |
| 0x3511 | Cascade master power level |
| 0x3512 | Cascade slave 1 power level |
| 0x3513 | Cascade slave 2 power level |
| 0x3514 | Cascade slave 3 power level |
| 0x3515 | Cascade minimal energy [%] |
| 0x3516 | Cascade maximal energy [%] |
| 0x3517 | Cascade time to inc power lvel [min] |
| 0x3518 | Cascade time to dec power lvel [min] |
| 0x351a | Cascade slaves number |
| 0x3520 | Ext. fuel storage motor 1 transport. time [s] |
| 0x3521 | Ext. fuel storage time [s] to empty transport. hose |
| 0x3526 | Ext. fuel storage motor 1 overrun time [s] |
| 0x3527 | Ext. fuel storage feeder work time [s] |
| 0x3528 | Ext. fuel storage feeder pause time [s] |
| 0x3600 | Tank capacity [kg] |
| 0x3605 | Lambda oxygen control |
| 0x3629 | Energy meter type |
| 0x3700 | Storage feeder period [s] |
| 0x3701 | Min EGT required [C] |
| 0x3702 | Nominal exhaust gas temp. [C] |
| 0x3703 | Max exhaust gas temp. [C] |
| 0x3704 | Blower power in incandescing [%] |
| 0x3705 | Blower power in hold/pause [%] |
| 0x3707 | EGT sensor type |
| 0x3708 | Boiler pump overrun [min] |
| 0x3709 | Nominal power [kW] |
| 0x370a | Boiler image selector |
| 0x370e | Pellet predose [g] |
| 0x3713 |  |
| 0x3714 |  |
| 0x3715 | Burner pause time [min] |
| 0x3716 | Burner pause power [%] |
| 0x3717 | Burner pause blower power [%] |
| 0x371b | Min airflow (blower 100%) [dm/s] |
| 0x3723 | Settings recovered count |
| 0x3727 | Burner feeder absolut work time [s] |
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
| 0x3748 | Storage feeder pause in predose[s] |
| 0x374b | Hot water 1 circular pump fork time |
| 0x374c | Hot water 1 circular pump pause time |
| 0x374d | Burner plug disc. possible |
| 0x400c | CH temp for -10C [C] |
| 0x400d | CH temp for -10C [C] |
| 0x400e | CH temp for -10C [C] |
| 0x400f | CH temp for -10C [C] |

## Czytane przez logikę
| PID | nazwa | scenariusze | PC |
|---|---|---|---|
| 0x0005 | Default settings request | 0 | 0x8028684 |
| 0x2001 | Boiler temp[dC] | 0 | 0x80209e2, 0x8020b40 |
| 0x2002 | Boiler program | 0 | 0x8068c20, 0x80690c6 |
| 0x2003 | Boiler set manual temp[C] | 0 | 0x80690f6 |
| 0x2004 | Boiler set result temp[C] | 0 | 0x8068f52 |
| 0x2005 | Boiler on/off | 0 | 0x8028328, 0x806912e |
| 0x2006 | Burner external permission | 0 | 0x8069136 |
| 0x200a | Remote boiler 1 temp[dC] | 0 | 0x8073738 |
| 0x200b | Remote boiler 2 temp[dC] | 0 | 0x8073738 |
| 0x200c | Remote boiler 3 temp[dC] | 0 | 0x8073738 |
| 0x200d | Remote boiler 1 requested temp[C] | 0 | 0x8073644, 0x8073744 |
| 0x200e | Remote boiler 2 requested temp[C] | 0 | 0x8073644, 0x8073744 |
| 0x200f | Remote boiler 3 requested temp[C] | 0 | 0x8073644, 0x8073744 |
| 0x2012 | Hot water 1 economical temperature | 0 | 0x8071e4a |
| 0x2014 | Hot water 1 program | 0 | 0x8071e38, 0x8071f74, 0x807200c |
| 0x2016 | Room measured temp | 0 | 0x806e434 |
| 0x201a | Hot water 1 result temperature | 0 | 0x8071e7c |
| 0x201c | Hot water 1 temperature max | 0 | 0x8071fe2 |
| 0x2032 | CH comf temp set [dC] | 0 | 0x806e40e |
| 0x2064 | CH program | 0 | 0x806e3e8, 0x806e464, 0x806e484 |
| 0x2102 | Solar temperature 2 [C] | 0 | 0x80737aa |
| 0x2105 | Heating configuration | 0 | 0x8028566, 0x806e3d6, 0x806e89c |
| 0x2106 | Hot water configuration | 0 | 0x8071d42, 0x8071df0 |
| 0x2107 | Buffer configuration | 0 | 0x80281e4 |
| 0x2108 | Solar configuration | 0 | 0x8028592, 0x80738e8 |
| 0x2109 | Solar temperature 1 [C] | 0 | 0x80737ae |
| 0x2110 | Hot water 1 measured temperature | 0 | 0x8071e7e, 0x8071f06, 0x8071f86 |
| 0x2111 | Hot water 1 needed temp. [C] | 0 | 0x8020d00 |
| 0x2115 | Buffer bottom set temperature | 0 | 0x8026808 |
| 0x2122 | Compatibility igneo solar pump state | 0 | 0x807267c, 0x80726aa, 0x80726da |
| 0x2123 | Lambda module presence | 0 | 0x8073d62 |
| 0x2142 | CH mode | 0 | 0x806e4e4 |
| 0x2146 | Tch set manual [C] | 0 | 0x806e4e8 |
| 0x214a | CH mixer test | 0 | 0x8069538 |
| 0x214b | CH mixer test | 0 | 0x8069538 |
| 0x214c | CH mixer test | 0 | 0x8069538 |
| 0x214d | CH mixer test | 0 | 0x8069538 |
| 0x214e | Oxygen for 30% of power [%] | 0 | 0x802648c |
| 0x2151 | Grate silence mode | 0 | 0x80634b6 |
| 0x2152 | Oxygen for 100% of power [%] | 0 | 0x8026488 |
| 0x2153 | Burner inertia [min] | 0 | 0x8062cd8 |
| 0x215f | Outside temperature | 0 | 0x806eaba |
| 0x2164 | Weather validity left time [min] | 0 | 0x806ea72 |
| 0x2165 | Compatibility timestamp | 0 | 0x80287c8, 0x807279c, 0x80728fe |
| 0x2166 | CH res [dC] | 0 | 0x806e418, 0x806e438, 0x806e632 |
| 0x216a | Exchanger cleaning request | 0 | 0x8075d50, 0x8075dda |
| 0x216b | Exchanger silence mode | 0 | 0x8068c4a |
| 0x218a | Is grate cleaning on | 0 | 0x8063418, 0x806349c, 0x80634cc |
| 0x2208 | Boiler on histeresis | 0 | 0x8068f54 |
| 0x2210 | Hot water 1 heat now | 0 | 0x8071e64 |
| 0x2211 | Buffer needed temp. [°C] | 0 | 0x8020d00 |
| 0x2212 | Hot water 1 histeresis | 0 | 0x8071e9c |
| 0x2214 | Hot water 1 source | 0 | 0x8011a98, 0x8071f78 |
| 0x2216 | Hot water 1 delta source | 0 | 0x8071eb6 |
| 0x2218 | Hot water 1 delta min temperature | 0 | 0x8071f04, 0x8071f84 |
| 0x2250 | Burner brightness | 0 | 0x8020936 |
| 0x2251 | Burner storage feeder | 0 | 0x8064092 |
| 0x2252 | Burner burner feeder | 0 | 0x8064092 |
| 0x2253 | Burner igniter | 0 | 0x8062e40 |
| 0x2254 | Burner blower | 0 | 0x802597e, 0x80259e2, 0x80259ec |
| 0x2256 | Pellet predose [s] | 0 | 0x8063554, 0x80635e6 |
| 0x2257 | Max Feeding [s] | 0 | 0x8063a18, 0x8063c6c, 0x8063d66 |
| 0x2258 | Grate cleaning number | 0 | 0x8063492 |
| 0x2259 | Burner storage feeder test | 0 | 0x8064062 |
| 0x2260 | Burner storage feeder work time during refuling [s] | 0 | 0x8062d18 |
| 0x2261 | blower char. 1 | 0 | 0x8063e80 |
| 0x2262 | blower char. 2 | 0 | 0x8063e7c, 0x8063e98 |
| 0x2263 | blower char. 3 | 0 | 0x8063e94, 0x8063eb0 |
| 0x2264 | blower char. 4 | 0 | 0x8063eac |
| 0x2266 | Refueling need request | 0 | 0x8062d12 |
| 0x226a | Brightness threshold | 0 | 0x8020934 |
| 0x226b | Burning off time [min] | 0 | 0x80637ac |
| 0x226c | Burner feeder temperature [dC] | 0 | 0x8062ecc, 0x8062ee4 |
| 0x226d | Burner storage feeding time [dS] | 0 | 0x8064044, 0x80640de |
| 0x2270 | Min power | 0 | 0x8028358 |
| 0x2271 | Max power | 0 | 0x8028356 |
| 0x2272 | Feeder rate [dkg/h] | 0 | 0x8062c3c, 0x8062d86, 0x8063ee0 |
| 0x2278 | Hot water pump state | 0 | 0x806969c, 0x80696ca, 0x80696d8 |
| 0x2279 | Burner grate test | 0 | 0x8028150 |
| 0x2281 | Buffer minimal pump temperature | 0 | 0x8026806 |
| 0x2283 | Blower test | 0 | 0x802591a |
| 0x2284 | Igniter test | 0 | 0x801dac4, 0x801dae8, 0x801daec |
| 0x2285 | Exchanger cleaner test | 0 | 0x8075d6a |
| 0x2289 | Blower power during fire up | 0 | 0x80635d2 |
| 0x228b | Grate full move time [s] | 0 | 0x806439a |
| 0x228c | Exhaust fan power | 0 | 0x80258fc, 0x8025910, 0x8025a04 |
| 0x2290 | Incandescing time [min] | 0 | 0x8063c4c |
| 0x2292 | Fuel calorific [kWh/kg] | 0 | 0x8063edc |
| 0x2293 | Exhaust fan test | 0 | 0x802591a |
| 0x2295 | Burner feeder test | 0 | 0x8062da4 |
| 0x2296 | HW1 pump test | 0 | 0x8069684 |
| 0x2297 | HW1 anti legionella | 0 | 0x8071d9c |
| 0x2299 | CH pump state | 0 | 0x806969c, 0x80696d8 |
| 0x229a | CH pump state | 0 | 0x806969c, 0x80696d8 |
| 0x229b | CH pump state | 0 | 0x806969c, 0x80696d8 |
| 0x229c | CH pump state | 0 | 0x806969c, 0x80696d8 |
| 0x229d | CH pump test | 0 | 0x8069684 |
| 0x229e | CH pump test | 0 | 0x8069684 |
| 0x229f | CH pump test | 0 | 0x8069684 |
| 0x22a0 | CH pump test | 0 | 0x8069684 |
| 0x22a1 | Room temp sensor type | 0 | 0x8011ab4, 0x80282ae, 0x806e450 |
| 0x22a2 | Room temp sensor type | 0 | 0x8011ab8, 0x80282c6, 0x806e840 |
| 0x22a3 | Room temp sensor type | 0 | 0x8011abc, 0x80282de, 0x806e840 |
| 0x22a4 | Room temp sensor type | 0 | 0x8011ac0, 0x80282f6, 0x806e840 |
| 0x22a5 | CH sensor use | 0 | 0x806e7f0, 0x806e8c2, 0x806e9c4 |
| 0x22a6 | CH sensor use | 0 | 0x806e9c4 |
| 0x22a7 | CH sensor use | 0 | 0x806e9c4 |
| 0x22a8 | CH sensor use | 0 | 0x806e9c4 |
| 0x22ad | CH temp calc | 0 | 0x806e6ba, 0x806e6de, 0x806e6f2 |
| 0x22b1 | CH delta source [C] | 0 | 0x806e6e2 |
| 0x22b9 | CH mixer state | 0 | 0x8069560 |
| 0x22ba | CH mixer state | 0 | 0x8069560 |
| 0x22bb | CH mixer state | 0 | 0x8069560 |
| 0x22bc | CH mixer state | 0 | 0x8069560 |
| 0x22bd | Room temp hysteresis [C] | 0 | 0x806e444 |
| 0x22c1 | Room sensor cal [C] | 0 | 0x806e892 |
| 0x22c2 | Room sensor cal [C] | 0 | 0x806e892 |
| 0x22c3 | Room sensor cal [C] | 0 | 0x806e892 |
| 0x22c4 | Room sensor cal [C] | 0 | 0x806e892 |
| 0x22d1 | CH source | 0 | 0x8011a7a |
| 0x22d2 | CH source | 0 | 0x8011a82 |
| 0x22d3 | CH source | 0 | 0x8011a8a |
| 0x22d4 | CH source | 0 | 0x8011a92 |
| 0x22d5 | CH max temp [C] | 0 | 0x806e6c0 |
| 0x22e9 | Min CH temp for pump [C] | 0 | 0x806e6f0 |
| 0x22f1 | Permament pump | 0 | 0x806e4a0 |
| 0x22f5 | CH needed temp. [C] | 0 | 0x8020d00 |
| 0x22f6 | CH needed temp. [C] | 0 | 0x8020d00 |
| 0x22f7 | CH needed temp. [C] | 0 | 0x8020d00 |
| 0x22f8 | CH needed temp. [C] | 0 | 0x8020d00 |
| 0x22f9 | Tch lowering for energ. consumption reduction | 0 | 0x806e666 |
| 0x2305 | CH room set temp. adjustment [dC] | 0 | 0x806e414 |
| 0x2311 | Room temp. radio sensor time since lasr rec. | 0 | 0x801f09c |
| 0x2312 | Room temp. radio sensor time since lasr rec. | 0 | 0x801f09c |
| 0x2313 | Room temp. radio sensor time since lasr rec. | 0 | 0x801f09c |
| 0x2314 | Room temp. radio sensor time since lasr rec. | 0 | 0x801f09c |
| 0x2999 | Burner max continuous work time [h] | 0 | 0x8062c9a, 0x8062cae |
| 0x299d | HALL Activated | 0 | 0x802596a, 0x8025a0a |
| 0x299e | Boiler pump work mode | 0 | 0x8068d1c, 0x8068d2e |
| 0x3001 | Start burning wood | 0 | 0x8028310 |
| 0x3004 | Virt. energy consumer requested temp [C] | 0 | 0x801dbd2 |
| 0x300c | Blower power in burning off [%] | 0 | 0x8063730 |
| 0x300d | Hot water priority | 0 | 0x8071db0 |
| 0x300f | Virt. consumer maximal power | 0 | 0x8020d02 |
| 0x3116 | Solar delta on [C] | 0 | 0x80737a8 |
| 0x3117 | Solar delta off [C] | 0 | 0x80737c4 |
| 0x3119 | Solar temperature water max [C] | 0 | 0x80737d8 |
| 0x311a | Solar temperature alarm max[C] | 0 | 0x8073834 |
| 0x311b | Solar temperature alarm min[C] | 0 | 0x807381c |
| 0x311c | Solar pump state | 0 | 0x806969c, 0x80696d8 |
| 0x311f | Solar pump test | 0 | 0x8069684 |
| 0x3120 | Solar status | 0 | 0x8073806 |
| 0x3121 | Exchanger cleaning duration [s] | 0 | 0x8075dea |
| 0x3500 | Main module type | 0 | 0x8011aa8, 0x8028482 |
| 0x3501 | Autoconfig activation | 0 | 0x8028216, 0x8028238, 0x8028278 |
| 0x3502 | CH expansion module type | 0 | 0x8011aac, 0x80284f4 |
| 0x3505 | Outside temperature sensor configuration | 0 | 0x8011aa4, 0x80281e8, 0x80286c6 |
| 0x3506 | Sound alarm activation | 0 | 0x8024f5a |
| 0x3507 | Total fuel counter[kg] | 0 | 0x806413a, 0x8068b40, 0x8068b6e |
| 0x3508 | Silence hours from | 0 | 0x80285b2, 0x8028610 |
| 0x3509 | Silence hours to | 0 | 0x80285b0, 0x802862a |
| 0x350a | Return to boiler temperature sensor | 0 | 0x8068e22, 0x8069032, 0x8069162 |
| 0x350b | Profile number | 0 | 0x8011ab0 |
| 0x350c | Is this device cascade master | 0 | 0x8011a6a, 0x80204a8 |
| 0x350d | Pressure sensor | 0 | 0x8068e72 |
| 0x351e | External fuel storage motor 1 test | 0 | 0x80756f2 |
| 0x351f | External fuel storage motor 2 test | 0 | 0x8064062 |
| 0x3522 | External fuel storage motor 1 state | 0 | 0x8075706 |
| 0x3523 | External fuel storage motor 2 state | 0 | 0x80640b0 |
| 0x3525 | Additional fuel storage | 0 | 0x802859e, 0x807de5e |
| 0x3529 | Ext. fuel storage reserve sensor | 0 | 0x8074328 |
| 0x352b | Ext. fuel storage max cycles no. | 0 | 0x80742a0 |
| 0x3601 | How much fuel left in tank [kg] | 0 | 0x8064168 |
| 0x3602 | Is fuel reserve | 0 | 0x8064180 |
| 0x3603 | Fuel reserve [kg] | 0 | 0x806416a |
| 0x3604 | Fuel reserve [kg] | 0 | 0x806416c |
| 0x3606 | Input IN17 config | 0 | 0x802836e, 0x806412e |
| 0x360a | State on closing actuator out in stop | 0 | 0x802812a |
| 0x362b | Airflow meter | 0 | 0x8063f36 |
| 0x370b | Burner feeder % of stor. feeder | 0 | 0x8063a5e, 0x8063c9c |
| 0x370c | Min fire up time [min] | 0 | 0x806360c |
| 0x370d | Igniter preheat time [s] | 0 | 0x80635ba |
| 0x370f | Burning off burner feeder work time [s] | 0 | 0x8063712 |
| 0x3712 | Blower type | 0 | 0x802833c |
| 0x3718 | Next service date timestamp | 0 | 0x8028798 |
| 0x3719 | Confirm. service date timestamp | 0 | 0x80287c6 |
| 0x371a | Airflowmeter 1 flow | 0 | 0x8073f16 |
| 0x371e | Airflowmeter 2 flow | 0 | 0x8073f16 |
| 0x371f | Lambda oxygen averaged [%] | 0 | 0x8073df8 |
| 0x3720 | Outside temp. averaging period [h] | 0 | 0x802834a |
| 0x3721 | Outside temperature averaged | 0 | 0x806ea8e, 0x806eac0, 0x806eaca |
| 0x3722 | Start settings recovery | 0 | 0x8072a00 |
| 0x3726 | Out temp. radio sensor time since lasr rec. | 0 | 0x801f09c |
| 0x372a | Summer time threshold temp. [C] | 0 | 0x806eac8 |
| 0x3747 | Outside calibration [dC] | 0 | 0x806eab6 |
| 0x3749 | Hot water circular pump state | 0 | 0x806969c, 0x80696d8 |
| 0x374a | HW1 circular pump test | 0 | 0x8069684 |
| 0x3750 | Sweep mode | 0 | 0x8068bac, 0x8068c04, 0x8068d84 |
| 0x4005 | Burner power [%] | 0 | 0x8063992, 0x80639a0, 0x8063ef0 |
| 0x4007 | Blower power [%] | 0 | 0x80258fc, 0x8025910, 0x8025a04 |
| 0x4008 | Burning type active | 0 | 0x80690aa |
| 0x400a | Virt. energy consumer set temp [C] | 0 | 0x8020d00 |
| 0x4010 | Alarm register | 0 | 0x8024e84, 0x802501e, 0x802504e |
| 0x4011 | Alarm register | 0 | 0x8024e84, 0x8025026, 0x802504e |
| 0x4012 | Alarm register | 0 | 0x8024e84, 0x802501e, 0x802504e |
| 0x4013 | Alarm register | 0 | 0x8024e84, 0x8025026, 0x802504e |
| 0x4014 | Alarm register | 0 | 0x8024e84, 0x802501e, 0x802504e |
| 0x4015 | Alarm register | 0 | 0x8024e84, 0x8025026, 0x802504e |
| 0x4016 | Alarm register | 0 | 0x8024e84, 0x802501e, 0x802504e |
| 0x4017 | Alarm register | 0 | 0x8024e84, 0x8025026, 0x802504e |
| 0x4018 | Alarm register | 0 | 0x8024e84, 0x802501e, 0x802504e |
| 0x4019 | Alarm register | 0 | 0x8024e84, 0x8025026, 0x802504e |
| 0x401a | Alarm register | 0 | 0x8024e84, 0x802501e, 0x802504e |
| 0x401b | Alarm register | 0 | 0x8024e84, 0x8025026, 0x802504e |
| 0x401c | Alarm register | 0 | 0x8024e84, 0x802501e, 0x802504e |
| 0x401d | Alarm register | 0 | 0x8024e84, 0x8025026, 0x802504e |
| 0x401e | Alarm register | 0 | 0x8024e84, 0x802501e, 0x802504e |
| 0x401f | Alarm register | 0 | 0x8024e84, 0x8025026, 0x802504e |
| 0x4020 | Alarm register | 0 | 0x8024e84, 0x802501e, 0x802504e |
| 0x4021 | Alarm register | 0 | 0x8024e84, 0x8025026, 0x802504e |
| 0x4022 | Alarm register | 0 | 0x8024e84, 0x802501e, 0x802504e |
| 0x4023 | Alarm register | 0 | 0x8024e84, 0x8025026, 0x802504e |
| 0x4024 | Alarm date timestamp | 0 | 0x8024ed8 |
| 0x4025 | Alarm date timestamp | 0 | 0x8024ed8 |
| 0x4026 | Alarm date timestamp | 0 | 0x8024ed8 |
| 0x4027 | Alarm date timestamp | 0 | 0x8024ed8 |
| 0x4028 | Alarm date timestamp | 0 | 0x8024ed8 |
| 0x4029 | Alarm date timestamp | 0 | 0x8024ed8 |
| 0x402a | Alarm date timestamp | 0 | 0x8024ed8 |
| 0x402b | Alarm date timestamp | 0 | 0x8024ed8 |
| 0x402c | Alarm date timestamp | 0 | 0x8024ed8 |
| 0x402d | Alarm date timestamp | 0 | 0x8024ed8 |
| 0x402e | Alarm date timestamp | 0 | 0x8024ed8 |
| 0x402f | Alarm date timestamp | 0 | 0x8024ed8 |
| 0x4030 | Alarm date timestamp | 0 | 0x8024ed8 |
| 0x4031 | Alarm date timestamp | 0 | 0x8024ed8 |
| 0x4032 | Alarm date timestamp | 0 | 0x8024ed8 |
| 0x4033 | Alarm date timestamp | 0 | 0x8024ed8 |
| 0x4034 | Alarm date timestamp | 0 | 0x8024ed8 |
| 0x4035 | Alarm date timestamp | 0 | 0x8024ed8 |
| 0x4036 | Alarm date timestamp | 0 | 0x8024ed8 |
| 0x4037 | Alarm date timestamp | 0 | 0x8024ed8 |
| 0x404d | Number of alarms | 0 | 0x8024fc4 |
| 0x404e | Request reset alarm memory | 0 | 0x8024f08 |

## Runda 88 – klasyfikacja listy „zapisywalne nieczytane” po analizie statycznej v2 (`tools/static_access.py` CFG, `tools/static_this.py`)
Z 241 pozycji: **143 ma odczyt w kodzie** (gałąź nieodwiedzona w testach albo inna instancja obiektu), **98 bez odczytu** ani dynamicznego, ani statycznego. Tracker v2 śledzi przepływ danych po grafie sterowania (tbb/tbh, bloki IT, tail call); pokrycie: 214 funkcji z ustalonym this. Odczyty przez adres liczony w pętli/indeksie (tablice: harmonogramy, sloty alarmów, instancje CO przez indeks) **nie są widoczne** – brak odczytu = kandydat, nie dowód [Ś].
Nowe względem rundy 87: krzywa dmuchawy 0x2263–0x2265 (`0x08063E5C`), wentylator spalin 0x2275/0x227A (`0x080691DE`), odczyty z bloków IT w selektorze stanów `0x08063240`.

### Czytane statycznie (funkcja @ instrukcja)
| PID | nazwa | odczyt |
|---|---|---|
| 0x0004 | Parameters set Number | 0x0802446C@0x08024476, 0x08024494@0x0802449E, 0x0806F458@0x0806F60E |
| 0x2010 | Hot water 1 comfort temperature | 0x08071E30@0x08071E60, 0x08071E30@0x08071E68 |
| 0x2033 | CH comf temp set [dC] | 0x0806E3C4@0x0806E40E |
| 0x2034 | CH comf temp set [dC] | 0x0806E3C4@0x0806E40E |
| 0x2035 | CH comf temp set [dC] | 0x0806E3C4@0x0806E40E |
| 0x2048 | CH eco temp set [dC] | 0x0806E3C4@0x0806E408 |
| 0x2049 | CH eco temp set [dC] | 0x0806E3C4@0x0806E408 |
| 0x204A | CH eco temp set [dC] | 0x0806E3C4@0x0806E408 |
| 0x204B | CH eco temp set [dC] | 0x0806E3C4@0x0806E408 |
| 0x2065 | CH program | 0x0806E3C4@0x0806E3E8, 0x0806E3C4@0x0806E464, 0x0806E3C4@0x0806E484 |
| 0x2066 | CH program | 0x0806E3C4@0x0806E3E8, 0x0806E3C4@0x0806E464, 0x0806E3C4@0x0806E484 |
| 0x2067 | CH program | 0x0806E3C4@0x0806E3E8, 0x0806E3C4@0x0806E464, 0x0806E3C4@0x0806E484 |
| 0x2114 | Buffer top set temperature | 0x080264F4@0x0802654E |
| 0x2116 | Solar flow [l/min] | 0x08073798@0x0807385C |
| 0x2143 | CH mode | 0x0806E3C4@0x0806E4E4 |
| 0x2144 | CH mode | 0x0806E3C4@0x0806E4E4 |
| 0x2145 | CH mode | 0x0806E3C4@0x0806E4E4 |
| 0x2147 | Tch set manual [C] | 0x0806E3C4@0x0806E4E8, 0x0806E3C4@0x0806E75A |
| 0x2148 | Tch set manual [C] | 0x0806E3C4@0x0806E4E8, 0x0806E3C4@0x0806E75A |
| 0x2149 | Tch set manual [C] | 0x0806E3C4@0x0806E4E8, 0x0806E3C4@0x0806E75A |
| 0x2167 | CH res [dC] | 0x0806E3C4@0x0806E418, 0x0806E3C4@0x0806E438, 0x0806E3C4@0x0806E4FA |
| 0x2168 | CH res [dC] | 0x0806E3C4@0x0806E418, 0x0806E3C4@0x0806E438, 0x0806E3C4@0x0806E4FA |
| 0x2169 | CH res [dC] | 0x0806E3C4@0x0806E418, 0x0806E3C4@0x0806E438, 0x0806E3C4@0x0806E4FA |
| 0x216C | Boiler minimal return temperature | 0x08068A68@0x08068E2A, 0x08069158@0x08069188 |
| 0x216D | Boiler return mixer test | 0x08069460@0x08069538 |
| 0x216E | Boiler mixer opening time [s] | 0x08069460@0x0806949C, 0x08069460@0x080694BE, 0x08069460@0x08069508 |
| 0x2207 | Boiler minimal pump temperature | 0x08068A68@0x08068CA4, 0x08068A68@0x08068D50, 0x08068A68@0x08068D7C |
| 0x225A | Pwr reg. speed | 0x0806926C@0x080692DC, 0x0806926C@0x08069362, 0x0806926C@0x080693CC |
| 0x2265 | blower char. 5 | 0x08063E5C@0x08063EB8 |
| 0x2268 | exh. fan char. 1 | 0x080691DE@0x080691EC, 0x080691DE@0x08069202 |
| 0x226E | exh. fan char. 2 | 0x080691DE@0x080691FE, 0x080691DE@0x0806921A |
| 0x226F | exh. fan char. 3 | 0x08068A68@0x08068E0E, 0x080691DE@0x08069216, 0x080691DE@0x08069232 |
| 0x2273 | Burner blower corretion | 0x08063F24@0x08063F42 |
| 0x2275 | exh. fan char. 4 | 0x080691DE@0x0806922E, 0x080691DE@0x08069248 |
| 0x227A | exh. fan char. 5 | 0x080691DE@0x0806923A |
| 0x227B | Pwr reg. Kp | 0x0806926C@0x080693B4, 0x0806926C@0x08069412 |
| 0x227C | Pwr reg. Ki | 0x0806926C@0x0806939A, 0x0806926C@0x080693FC |
| 0x227D | Pwr reg. Kd | 0x0806926C@0x08069378, 0x0806926C@0x080693E2 |
| 0x227E | Pwr reg. Ki 2 | 0x0806926C@0x0806930C |
| 0x227F | Pwr reg. Kd 2 | 0x0806926C@0x080692F2 |
| 0x2282 | Buffer is automatic top temperature | 0x080264F4@0x0802652C |
| 0x2286 | Boiler pump test | 0x0806967C@0x08069684 |
| 0x2288 | Blower test power | 0x080258D8@0x0802595C |
| 0x228A | Pwr reg. Kp 2 | 0x0806926C@0x08069322 |
| 0x2291 | Boiler off histeresis | 0x08068A68@0x08068F6C |
| 0x2298 | Exhaust fan test power | 0x080258D8@0x0802595C |
| 0x22B2 | CH delta source [C] | 0x0806E3C4@0x0806E6E2 |
| 0x22B3 | CH delta source [C] | 0x0806E3C4@0x0806E6E2 |
| 0x22B4 | CH delta source [C] | 0x0806E3C4@0x0806E6E2 |
| 0x22B5 | CH mixer opening time [s] | 0x08069460@0x0806949C, 0x08069460@0x080694BE, 0x08069460@0x08069508 |
| 0x22B6 | CH mixer opening time [s] | 0x08069460@0x0806949C, 0x08069460@0x080694BE, 0x08069460@0x08069508 |
| 0x22B7 | CH mixer opening time [s] | 0x08069460@0x0806949C, 0x08069460@0x080694BE, 0x08069460@0x08069508 |
| 0x22B8 | CH mixer opening time [s] | 0x08069460@0x0806949C, 0x08069460@0x080694BE, 0x08069460@0x08069508 |
| 0x22BE | Room temp hysteresis [C] | 0x0806E3C4@0x0806E444 |
| 0x22BF | Room temp hysteresis [C] | 0x0806E3C4@0x0806E444 |
| 0x22C0 | Room temp hysteresis [C] | 0x0806E3C4@0x0806E444 |
| 0x22C5 | CH temp for -20C [C] | 0x0806E3C4@0x0806E57A |
| 0x22C6 | CH temp for -20C [C] | 0x0806E3C4@0x0806E57A |
| 0x22C7 | CH temp for -20C [C] | 0x0806E3C4@0x0806E57A |
| 0x22C8 | CH temp for -20C [C] | 0x0806E3C4@0x0806E57A |
| 0x22C9 | CH temp for 0C [C] | 0x0806E3C4@0x0806E516, 0x0806E3C4@0x0806E554 |
| 0x22CA | CH temp for 0C [C] | 0x0806E3C4@0x0806E516, 0x0806E3C4@0x0806E554 |
| 0x22CB | CH temp for 0C [C] | 0x0806E3C4@0x0806E516, 0x0806E3C4@0x0806E554 |
| 0x22CC | CH temp for 0C [C] | 0x0806E3C4@0x0806E516, 0x0806E3C4@0x0806E554 |
| 0x22CD | CH temp for -20C [C] | 0x0806E3C4@0x0806E50C |
| 0x22CE | CH temp for -20C [C] | 0x0806E3C4@0x0806E50C |
| 0x22CF | CH temp for -20C [C] | 0x0806E3C4@0x0806E50C |
| 0x22D0 | CH temp for -20C [C] | 0x0806E3C4@0x0806E50C |
| 0x22D6 | CH max temp [C] | 0x0806E3C4@0x0806E6C0, 0x0806E3C4@0x0806E75C, 0x0806E3C4@0x0806E782 |
| 0x22D7 | CH max temp [C] | 0x0806E3C4@0x0806E6C0, 0x0806E3C4@0x0806E75C, 0x0806E3C4@0x0806E782 |
| 0x22D8 | CH max temp [C] | 0x0806E3C4@0x0806E6C0, 0x0806E3C4@0x0806E75C, 0x0806E3C4@0x0806E782 |
| 0x22D9 | CH correction factor [C] | 0x0806E3C4@0x0806E5B6, 0x0806E3C4@0x0806E5D4 |
| 0x22DA | CH correction factor [C] | 0x0806E3C4@0x0806E5B6, 0x0806E3C4@0x0806E5D4 |
| 0x22DB | CH correction factor [C] | 0x0806E3C4@0x0806E5B6, 0x0806E3C4@0x0806E5D4 |
| 0x22DC | CH correction factor [C] | 0x0806E3C4@0x0806E5B6, 0x0806E3C4@0x0806E5D4 |
| 0x22E5 | CH temp lowering [C] | 0x0806E3C4@0x0806E62C |
| 0x22E6 | CH temp lowering [C] | 0x0806E3C4@0x0806E62C |
| 0x22E7 | CH temp lowering [C] | 0x0806E3C4@0x0806E62C |
| 0x22E8 | CH temp lowering [C] | 0x0806E3C4@0x0806E62C |
| 0x22EA | Min CH temp for pump [C] | 0x0806E3C4@0x0806E6A4, 0x0806E3C4@0x0806E6F0 |
| 0x22EB | Min CH temp for pump [C] | 0x0806E3C4@0x0806E6A4, 0x0806E3C4@0x0806E6F0 |
| 0x22EC | Min CH temp for pump [C] | 0x0806E3C4@0x0806E6A4, 0x0806E3C4@0x0806E6F0 |
| 0x22F2 | Permament pump | 0x0806E3C4@0x0806E47A, 0x0806E3C4@0x0806E4A0 |
| 0x22F3 | Permament pump | 0x0806E3C4@0x0806E47A, 0x0806E3C4@0x0806E4A0 |
| 0x22F4 | Permament pump | 0x0806E3C4@0x0806E47A, 0x0806E3C4@0x0806E4A0 |
| 0x22FA | Tch lowering for energ. consumption reduction | 0x0806E3C4@0x0806E666 |
| 0x22FB | Tch lowering for energ. consumption reduction | 0x0806E3C4@0x0806E666 |
| 0x22FC | Tch lowering for energ. consumption reduction | 0x0806E3C4@0x0806E666 |
| 0x2306 | CH room set temp. adjustment [dC] | 0x0806E3C4@0x0806E414 |
| 0x2307 | CH room set temp. adjustment [dC] | 0x0806E3C4@0x0806E414 |
| 0x2308 | CH room set temp. adjustment [dC] | 0x0806E3C4@0x0806E414 |
| 0x2315 | Automatic summer recognition | 0x0806E3C4@0x0806E4C2, 0x0806E3C4@0x0806E648 |
| 0x2316 | Automatic summer recognition | 0x0806E3C4@0x0806E4C2, 0x0806E3C4@0x0806E648 |
| 0x2317 | Automatic summer recognition | 0x0806E3C4@0x0806E4C2, 0x0806E3C4@0x0806E648 |
| 0x2318 | Automatic summer recognition | 0x0806E3C4@0x0806E4C2, 0x0806E3C4@0x0806E648 |
| 0x299A | Incandenscing fuel [%] | 0x08063C04@0x08063C6A |
| 0x299B | Increase source temperature [°C] | 0x080264F4@0x08026568 |
| 0x299F | Burning type | 0x08062B0C@0x08062B7E, 0x08062B0C@0x08062C5A, 0x08062E36@0x08062E68 |
| 0x3000 | Modulation blower power on wood [%] | 0x080630D4@0x08063136 |
| 0x3003 | Grate move in modulation [0.1s] | 0x08062B0C@0x08062C4C, 0x0806391C@0x08063A00 |
| 0x3005 | Fireup blower power on wood [%] | 0x080631C6@0x08063220 |
| 0x3006 | Incandescing blower power on wood [%] | 0x08063026@0x08063072 |
| 0x3007 | Pause blower power on wood [%] | 0x08063174@0x080631A6 |
| 0x300B | Stop burning wood | 0x08062F20@0x08062F5A, 0x08062F20@0x08062F92, 0x08063F88@0x08063FAA |
| 0x300E | Burner blower minimal RPM [*100] | 0x080258D8@0x08025994, 0x08025A0A@0x08025A14 |
| 0x3011 | Burner pwr. depend of buf. energy level | 0x080264F4@0x080265AC |
| 0x3013 | Burner blower max RPM | 0x080258D8@0x08025990 |
| 0x3118 | Solar liquid specific heat [kJ/(kg * C)] | 0x08073798@0x08073866 |
| 0x3122 | Exchanger cleaning interval [min] | 0x08068A68@0x08068B8A |
| 0x3123 |  | 0x08068A68@0x08068B4A |
| 0x3124 |  | 0x08068A68@0x08068B1A |
| 0x3129 | Boiler min hydraulic pressure [0.1bar] | 0x08068A68@0x08068E8C |
| 0x312A | Boiler max hydraulic pressure [0.1bar] | 0x08068A68@0x08068E7C |
| 0x3170 | Buffer pump delta min temperature | 0x080264F4@0x0802658A |
| 0x3511 | Cascade master power level | 0x080204A4@0x080204D2, 0x08020604@0x08020606 |
| 0x3512 | Cascade slave 1 power level | 0x080204A4@0x080204EA, 0x08020604@0x0802060E |
| 0x3513 | Cascade slave 2 power level | 0x080204A4@0x080204FE, 0x08020604@0x08020614 |
| 0x3514 | Cascade slave 3 power level | 0x080204A4@0x08020512, 0x08020604@0x0802061A |
| 0x3515 | Cascade minimal energy [%] | 0x08020530@0x0802053E |
| 0x3516 | Cascade maximal energy [%] | 0x08020530@0x080205A4 |
| 0x3517 | Cascade time to inc power lvel [min] | 0x08020530@0x08020574 |
| 0x3518 | Cascade time to dec power lvel [min] | 0x08020530@0x080205C8 |
| 0x351A | Cascade slaves number | 0x08020604@0x08020632 |
| 0x3520 | Ext. fuel storage motor 1 transport. time [s] | 0x08075630@0x0807565E |
| 0x3521 | Ext. fuel storage time [s] to empty transport. hose | 0x08075630@0x08075696 |
| 0x3526 | Ext. fuel storage motor 1 overrun time [s] | 0x08075630@0x0807567A |
| 0x3527 | Ext. fuel storage feeder work time [s] | 0x0807439C@0x080743AC |
| 0x3528 | Ext. fuel storage feeder pause time [s] | 0x0807439C@0x080743A6 |
| 0x3605 | Lambda oxygen control | 0x0806391C@0x080639DE |
| 0x3629 | Energy meter type | 0x08010DE8@0x08010F76, 0x08010DE8@0x08010FAC |
| 0x3700 | Storage feeder period [s] | 0x08062B0C@0x08062B36 |
| 0x3704 | Blower power in incandescing [%] | 0x08063C04@0x08063C30, 0x08063C04@0x08063C60 |
| 0x3708 | Boiler pump overrun [min] | 0x08020EAA@0x08020EF8, 0x08068A68@0x08068CEA |
| 0x3715 | Burner pause time [min] | 0x08063B42@0x08063B7E |
| 0x3716 | Burner pause power [%] | 0x08063B42@0x08063B8C |
| 0x3717 | Burner pause blower power [%] | 0x08063B42@0x08063BC4 |
| 0x374B | Hot water 1 circular pump fork time | 0x08072004@0x08072032 |
| 0x374C | Hot water 1 circular pump pause time | 0x08072004@0x08072030 |
| 0x374D | Burner plug disc. possible | 0x08062E36@0x08062E60, 0x08062E76@0x08062E7A |
| 0x400C | CH temp for -10C [C] | 0x0806E3C4@0x0806E542 |
| 0x400D | CH temp for -10C [C] | 0x0806E3C4@0x0806E542 |
| 0x400E | CH temp for -10C [C] | 0x0806E3C4@0x0806E542 |
| 0x400F | CH temp for -10C [C] | 0x0806E3C4@0x0806E542 |

### Bez odczytu (dynamicznie i statycznie)
| PID | nazwa | uwaga |
|---|---|---|
| 0x0003 | Language | GUI / tekst |
| 0x2124 | Total fuel counter[hg] | licznik (zapis/odczyt przez statystyki) [W kod: zapis `0x08064142`] |
| 0x2126 | CH schedule monday | harmonogram czytany przez `0x08069714` (adres liczony z dnia, tracker go nie widzi) [W emulacja r.98] |
| 0x2127 | CH schedule monday | harmonogram czytany przez `0x08069714` (adres liczony z dnia, tracker go nie widzi) [W emulacja r.98] |
| 0x2128 | CH schedule monday | harmonogram czytany przez `0x08069714` (adres liczony z dnia, tracker go nie widzi) [W emulacja r.98] |
| 0x2129 | CH schedule monday | harmonogram czytany przez `0x08069714` (adres liczony z dnia, tracker go nie widzi) [W emulacja r.98] |
| 0x212A | CH schedule tuesday | harmonogram czytany przez `0x08069714` (adres liczony z dnia, tracker go nie widzi) [W emulacja r.98] |
| 0x212B | CH schedule tuesday | harmonogram czytany przez `0x08069714` (adres liczony z dnia, tracker go nie widzi) [W emulacja r.98] |
| 0x212C | CH schedule tuesday | harmonogram czytany przez `0x08069714` (adres liczony z dnia, tracker go nie widzi) [W emulacja r.98] |
| 0x212D | CH schedule tuesday | harmonogram czytany przez `0x08069714` (adres liczony z dnia, tracker go nie widzi) [W emulacja r.98] |
| 0x212E | CH schedule wednesday | harmonogram czytany przez `0x08069714` (adres liczony z dnia, tracker go nie widzi) [W emulacja r.98] |
| 0x212F | CH schedule wednesday | harmonogram czytany przez `0x08069714` (adres liczony z dnia, tracker go nie widzi) [W emulacja r.98] |
| 0x2130 | CH schedule wednesday | harmonogram czytany przez `0x08069714` (adres liczony z dnia, tracker go nie widzi) [W emulacja r.98] |
| 0x2131 | CH schedule wednesday | harmonogram czytany przez `0x08069714` (adres liczony z dnia, tracker go nie widzi) [W emulacja r.98] |
| 0x2132 | CH schedule thursday | harmonogram czytany przez `0x08069714` (adres liczony z dnia, tracker go nie widzi) [W emulacja r.98] |
| 0x2133 | CH schedule thursday | harmonogram czytany przez `0x08069714` (adres liczony z dnia, tracker go nie widzi) [W emulacja r.98] |
| 0x2134 | CH schedule thursday | harmonogram czytany przez `0x08069714` (adres liczony z dnia, tracker go nie widzi) [W emulacja r.98] |
| 0x2135 | CH schedule thursday | harmonogram czytany przez `0x08069714` (adres liczony z dnia, tracker go nie widzi) [W emulacja r.98] |
| 0x2136 | CH schedule friday | harmonogram czytany przez `0x08069714` (adres liczony z dnia, tracker go nie widzi) [W emulacja r.98] |
| 0x2137 | CH schedule friday | harmonogram czytany przez `0x08069714` (adres liczony z dnia, tracker go nie widzi) [W emulacja r.98] |
| 0x2138 | CH schedule friday | harmonogram czytany przez `0x08069714` (adres liczony z dnia, tracker go nie widzi) [W emulacja r.98] |
| 0x2139 | CH schedule friday | harmonogram czytany przez `0x08069714` (adres liczony z dnia, tracker go nie widzi) [W emulacja r.98] |
| 0x213A | CH schedule saturday | harmonogram czytany przez `0x08069714` (adres liczony z dnia, tracker go nie widzi) [W emulacja r.98] |
| 0x213B | CH schedule saturday | harmonogram czytany przez `0x08069714` (adres liczony z dnia, tracker go nie widzi) [W emulacja r.98] |
| 0x213C | CH schedule saturday | harmonogram czytany przez `0x08069714` (adres liczony z dnia, tracker go nie widzi) [W emulacja r.98] |
| 0x213D | CH schedule saturday | harmonogram czytany przez `0x08069714` (adres liczony z dnia, tracker go nie widzi) [W emulacja r.98] |
| 0x213E | CH schedule sunday | harmonogram czytany przez `0x08069714` (adres liczony z dnia, tracker go nie widzi) [W emulacja r.98] |
| 0x213F | CH schedule sunday | harmonogram czytany przez `0x08069714` (adres liczony z dnia, tracker go nie widzi) [W emulacja r.98] |
| 0x2140 | CH schedule sunday | harmonogram czytany przez `0x08069714` (adres liczony z dnia, tracker go nie widzi) [W emulacja r.98] |
| 0x2141 | CH schedule sunday | harmonogram czytany przez `0x08069714` (adres liczony z dnia, tracker go nie widzi) [W emulacja r.98] |
| 0x2154 | Hot water 1 schedule monday | harmonogram czytany przez `0x08069714` (adres liczony z dnia, tracker go nie widzi) [W emulacja r.98] |
| 0x2155 | Hot water 1 schedule tuesday | harmonogram czytany przez `0x08069714` (adres liczony z dnia, tracker go nie widzi) [W emulacja r.98] |
| 0x2156 | Hot water 1 schedule wednesday | harmonogram czytany przez `0x08069714` (adres liczony z dnia, tracker go nie widzi) [W emulacja r.98] |
| 0x2157 | Hot water 1 schedule thursday | harmonogram czytany przez `0x08069714` (adres liczony z dnia, tracker go nie widzi) [W emulacja r.98] |
| 0x2158 | Hot water 1 schedule friday | harmonogram czytany przez `0x08069714` (adres liczony z dnia, tracker go nie widzi) [W emulacja r.98] |
| 0x2159 | Hot water 1 schedule saturday | harmonogram czytany przez `0x08069714` (adres liczony z dnia, tracker go nie widzi) [W emulacja r.98] |
| 0x215A | Airflow speed for 30% of power [m/s] | przepływomierz powietrza – brak w FW2213 [Ś: bez odczytu w logice, ani w hookach, ani w analizie statycznej] |
| 0x215B | Airflow speed for 100% of power [m/s] | przepływomierz powietrza – brak w FW2213 [Ś: bez odczytu w logice, ani w hookach, ani w analizie statycznej] |
| 0x2160 | Hot water 1 schedule sunday | harmonogram czytany przez `0x08069714` (adres liczony z dnia, tracker go nie widzi) [W emulacja r.98] |
| 0x2161 | Weather forecast 0 | pisze moduł internetowy; tylko wyświetlanie [Ś] |
| 0x2162 | Weather forecast 1 | pisze moduł internetowy; tylko wyświetlanie [Ś] |
| 0x2163 | Weather forecast 2 | pisze moduł internetowy; tylko wyświetlanie [Ś] |
| 0x2209 | Boiler schedule monday | harmonogram czytany przez `0x08069714` (adres liczony z dnia, tracker go nie widzi) [W emulacja r.98] |
| 0x220A | Boiler schedule tuesday | harmonogram czytany przez `0x08069714` (adres liczony z dnia, tracker go nie widzi) [W emulacja r.98] |
| 0x220B | Boiler schedule wednesday | harmonogram czytany przez `0x08069714` (adres liczony z dnia, tracker go nie widzi) [W emulacja r.98] |
| 0x220C | Boiler schedule thursday | harmonogram czytany przez `0x08069714` (adres liczony z dnia, tracker go nie widzi) [W emulacja r.98] |
| 0x220D | Boiler schedule friday | harmonogram czytany przez `0x08069714` (adres liczony z dnia, tracker go nie widzi) [W emulacja r.98] |
| 0x220E | Boiler schedule saturday | harmonogram czytany przez `0x08069714` (adres liczony z dnia, tracker go nie widzi) [W emulacja r.98] |
| 0x220F | Boiler schedule sunday | harmonogram czytany przez `0x08069714` (adres liczony z dnia, tracker go nie widzi) [W emulacja r.98] |
| 0x2294 | User fuel counter[kg] | licznik (zapis/odczyt przez statystyki) [Ś: bez odczytu w logice, ani w hookach, ani w analizie statycznej] |
| 0x2321 | CH circuit name part1 | GUI / tekst |
| 0x2322 | CH circuit name part1 | GUI / tekst |
| 0x2323 | CH circuit name part1 | GUI / tekst |
| 0x2324 | CH circuit name part1 | GUI / tekst |
| 0x2325 | CH circuit name part2 | GUI / tekst |
| 0x2326 | CH circuit name part2 | GUI / tekst |
| 0x2327 | CH circuit name part2 | GUI / tekst |
| 0x2328 | CH circuit name part2 | GUI / tekst |
| 0x2329 | CH circuit name part3 | GUI / tekst |
| 0x232A | CH circuit name part3 | GUI / tekst |
| 0x232B | CH circuit name part3 | GUI / tekst |
| 0x232C | CH circuit name part3 | GUI / tekst |
| 0x3008 | Sec. air modulation MIN [%] | powietrze wtórne – brak wyjścia w FW2213 [Ś] |
| 0x3009 | Sec. air modulation MAX [%] | powietrze wtórne – brak wyjścia w FW2213 [Ś] |
| 0x3010 | Grate move interval in modulation [kg] | martwy w FW2213 (runda 87, potwierdzone v2) [Ś] |
| 0x3012 | Grate move interval in modulation [min] | martwy w FW2213 (runda 87, potwierdzone v2) [Ś] |
| 0x3600 | Tank capacity [kg] | czytany przy `0x3606` = 1: czujnik rezerwy ustawia zapas = pojemność [W emulacja r.99] |
| 0x3701 | Min EGT required [C] | EGT (temperatura spalin): brak czujnika w konfiguracji/logika w module [Ś: bez odczytu w logice, ani w hookach, ani w analizie statycznej] |
| 0x3702 | Nominal exhaust gas temp. [C] | EGT (temperatura spalin): brak czujnika w konfiguracji/logika w module [Ś: bez odczytu w logice, ani w hookach, ani w analizie statycznej] |
| 0x3703 | Max exhaust gas temp. [C] | EGT (temperatura spalin): brak czujnika w konfiguracji/logika w module [Ś: bez odczytu w logice, ani w hookach, ani w analizie statycznej] |
| 0x3705 | Blower power in hold/pause [%] | martwy w FW2213 (runda 87, potwierdzone v2) [Ś] |
| 0x3707 | EGT sensor type | EGT (temperatura spalin): brak czujnika w konfiguracji/logika w module [Ś: bez odczytu w logice, ani w hookach, ani w analizie statycznej] |
| 0x3709 | Nominal power [kW] | informacyjny / statystyka / GUI [Ś: bez odczytu w logice, ani w hookach, ani w analizie statycznej] |
| 0x370A | Boiler image selector | GUI / tekst |
| 0x370E | Pellet predose [g] | martwy w FW2213 (runda 87, potwierdzone v2) [Ś] |
| 0x3713 |  |  |
| 0x3714 |  |  |
| 0x371B | Min airflow (blower 100%) [dm/s] | przepływomierz powietrza – brak w FW2213 [Ś: bez odczytu w logice, ani w hookach, ani w analizie statycznej] |
| 0x3723 | Settings recovered count | informacyjny / statystyka / GUI [Ś: bez odczytu w logice, ani w hookach, ani w analizie statycznej] |
| 0x3727 | Burner feeder absolut work time [s] | informacyjny / statystyka / GUI [Ś: bez odczytu w logice, ani w hookach, ani w analizie statycznej] |
| 0x372F | Is automatic time synchronization | informacyjny / statystyka / GUI [Ś: bez odczytu w logice, ani w hookach, ani w analizie statycznej] |
| 0x3730 | SSID part 1 | Wi-Fi: czyta moduł internetowy przez SDO, nie logika panelu [Ś] |
| 0x3731 | SSID part 2 | Wi-Fi: czyta moduł internetowy przez SDO, nie logika panelu [Ś] |
| 0x3732 | SSID part 3 | Wi-Fi: czyta moduł internetowy przez SDO, nie logika panelu [Ś] |
| 0x3733 | SSID part 4 | Wi-Fi: czyta moduł internetowy przez SDO, nie logika panelu [Ś] |
| 0x3734 | SSID part 5 | Wi-Fi: czyta moduł internetowy przez SDO, nie logika panelu [Ś] |
| 0x3735 | SSID part 6 | Wi-Fi: czyta moduł internetowy przez SDO, nie logika panelu [Ś] |
| 0x3736 | KEY part 1 | Wi-Fi: czyta moduł internetowy przez SDO, nie logika panelu [Ś] |
| 0x3737 | KEY part 2 | Wi-Fi: czyta moduł internetowy przez SDO, nie logika panelu [Ś] |
| 0x3738 | KEY part 3 | Wi-Fi: czyta moduł internetowy przez SDO, nie logika panelu [Ś] |
| 0x3739 | KEY part 4 | Wi-Fi: czyta moduł internetowy przez SDO, nie logika panelu [Ś] |
| 0x373A | KEY part 5 | Wi-Fi: czyta moduł internetowy przez SDO, nie logika panelu [Ś] |
| 0x373B | KEY part 6 | Wi-Fi: czyta moduł internetowy przez SDO, nie logika panelu [Ś] |
| 0x373E |  |  |
| 0x3741 |  |  |
| 0x3742 |  |  |
| 0x3743 |  |  |
| 0x3748 | Storage feeder pause in predose[s] | martwy w FW2213 (runda 87, potwierdzone v2) [Ś] |
