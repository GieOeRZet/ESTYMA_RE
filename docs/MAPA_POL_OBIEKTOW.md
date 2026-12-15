# Mapa pól obiektów: palnik (BO) i kocioł → parametry (PID)

Generowane z `parametry.csv` (kolumna RAM). Pola obiektu, które w kodzie występują jako `[obiekt+offset]`, a są parametrami, mają tu swoją nazwę. Pola bez wpisu są zmiennymi roboczymi (stan, liczniki, bufory).

## Obiekt palnika BO (baza 0x20020C4C)

| Offset | Rozmiar | PID | Nazwa | Domyślnie | RW |
|---|---|---|---|---|---|
| +0xE | 1 | 0x2251 | Burner storage feeder | 0 | RO |
| +0x12 | 2 | 0x226d | Burner storage feeding time [dS] | 0 | RO |
| +0x1F | 1 | 0x2259 | Burner storage feeder test | 0 | RW |
| +0x2E | 1 | 0x2252 | Burner burner feeder | 0 | RO |
| +0x4E | 1 | 0x4007 | Blower power [%] | 0 | RO |
| +0x51 | 1 | 0x2288 | Blower test power | 100 | RW |
| +0x52 | 1 | 0x2254 | Burner blower | 0 | RO |
| +0x54 | 2 | 0x299c | Burner blower RPM | 0 | RO |
| +0x56 | 2 | 0x300e | Burner blower minimal RPM [*100] | 5 | RW |
| +0x58 | 2 | 0x3013 | Burner blower max RPM | 2750 | RW |
| +0x5A | 1 | 0x299d | HALL Activated | 0 | RW |
| +0xAD | 1 | 0x2283 | Blower test | 0 | RW |
| +0xB0 | 1 | 0x3712 | Blower type | 3 | RO |
| +0xBB | 1 | 0x2276 | Grate move indicator | 0 | RO |
| +0xBC | 2 | 0x228b | Grate full move time [s] | 120 | RW |
| +0xBE | 1 | 0x218a | Is grate cleaning on | 1 | RW |
| +0xCC | 1 | 0x2279 | Burner grate test | 0 | RW |
| +0xD9 | 1 | 0x360a | State on closing actuator out in stop | 0 | RW |
| +0xF0 | 2 | 0x4005 | Burner power [%] | 0 | RO |
| +0xF4 | 2 | 0x2256 | Pellet predose [s] | 15 | RW |
| +0xF6 | 1 | 0x3748 | Storage feeder pause in predose[s] | 2 | RW |
| +0xF8 | 2 | 0x370e | Pellet predose [g] | 100 | RW |
| +0xFA | 2 | 0x2257 | Max Feeding [s] | 30 | RW |
| +0xFC | 2 | 0x3709 | Nominal power [kW] | 10 | RW |
| +0xFE | 2 | 0x2272 | Feeder rate [dkg/h] | 130 | RW |
| +0x100 | 1 | 0x2295 | Burner feeder test | 0 | RW |
| +0x101 | 1 | 0x2266 | Refueling need request | 0 | RW |
| +0x104 | 2 | 0x2260 | Burner storage feeder work time during refuling [s] | 30 | RO |
| +0x106 | 2 | 0x2267 | Burner storage feeder left time during refuling [s] | 0 | RO |
| +0x10A | 1 | 0x2289 | Blower power during fire up | 30 | RW |
| +0x10B | 1 | 0x300c | Blower power in burning off [%] | 50 | RW |
| +0x10C | 2 | 0x370f | Burning off burner feeder work time [s] | 60 | RW |
| +0x10E | 1 | 0x2290 | Incandescing time [min] | 1 | RW |
| +0x10F | 1 | 0x370c | Min fire up time [min] | 1 | RW |
| +0x110 | 1 | 0x2153 | Burner inertia [min] | 5 | RW |
| +0x111 | 1 | 0x226b | Burning off time [min] | 3 | RW |
| +0x112 | 2 | 0x226c | Burner feeder temperature [dC] | 0 | RO |
| +0x114 | 2 | 0x370b | Burner feeder % of stor. feeder | 400 | RW |
| +0x116 | 1 | 0x3727 | Burner feeder absolut work time [s] | 10 | RW |
| +0x117 | 1 | 0x372d |  | 0 | RO |
| +0x118 | 2 | 0x2253 | Burner igniter | 0 | RO |
| +0x11A | 2 | 0x370d | Igniter preheat time [s] | 30 | RW |
| +0x120 | 2 | 0x2261 | blower char. 1 | 30 | RW |
| +0x122 | 2 | 0x2262 | blower char. 2 | 35 | RW |
| +0x124 | 2 | 0x2263 | blower char. 3 | 40 | RW |
| +0x126 | 2 | 0x2264 | blower char. 4 | 47 | RW |
| +0x128 | 2 | 0x2265 | blower char. 5 | 55 | RW |
| +0x12A | 1 | 0x2258 | Grate cleaning number | 1 | RW |
| +0x12B | 1 | 0x2292 | Fuel calorific [kWh/kg] | 50 | RW |
| +0x12C | 1 | 0x214e | Oxygen for 30% of power [%] | 120 | RW |
| +0x12D | 1 | 0x2152 | Oxygen for 100% of power [%] | 80 | RW |
| +0x12E | 2 | 0x215a | Airflow speed for 30% of power [m/s] | 50 | RW |
| +0x130 | 2 | 0x215b | Airflow speed for 100% of power [m/s] | 150 | RW |
| +0x132 | 2 | 0x3706 | Current burner power [dkW] | 0 | RO |
| +0x138 | 4 | 0x372e | [m%] | 5678 | RO |
| +0x13C | 2 | 0x2999 | Burner max continuous work time [h] | 3 | RW |
| +0x142 | 2 | 0x3710 | Fuel consumption [Dkg/h] | 0 | RO |
| +0x144 | 2 | 0x3711 | Time to grate cleaning [min] | 0 | RO |
| +0x146 | 1 | 0x2151 | Grate silence mode | 0 | RW |
| +0x148 | 2 | 0x2273 | Burner blower corretion | 0 | RW |
| +0x14A | 2 | 0x3003 | Grate move in modulation [0.1s] | 0 | RW |
| +0x14C | 1 | 0x3010 | Grate move interval in modulation [kg] | 5 | RW |
| +0x14E | 2 | 0x3012 | Grate move interval in modulation [min] | 10 | RW |
| +0x150 | 1 | 0x3605 | Lambda oxygen control | 0 | RW |
| +0x152 | 2 | 0x3702 | Nominal exhaust gas temp. [C] | 120 | RW |
| +0x154 | 2 | 0x3703 | Max exhaust gas temp. [C] | 220 | RW |
| +0x158 | 2 | 0x371d | Oxygen target [0.1%] | 0 | RO |
| +0x15E | 1 | 0x3008 | Sec. air modulation MIN [%] | 20 | RW |
| +0x15F | 1 | 0x3009 | Sec. air modulation MAX [%] | 80 | RW |
| +0x160 | 1 | 0x300a | Sec. air mixer position [%] | 0 | RO |
| +0x166 | 1 | 0x3715 | Burner pause time [min] | 0 | RW |
| +0x167 | 1 | 0x3716 | Burner pause power [%] | 10 | RW |
| +0x168 | 1 | 0x3717 | Burner pause blower power [%] | 20 | RW |
| +0x16A | 2 | 0x371c | Boiler efficiency [d%] | 0 | RO |
| +0x16C | 2 | 0x3713 |  | 60 | RW |
| +0x16E | 1 | 0x3714 |  | 5 | RW |
| +0x174 | 2 | 0x371b | Min airflow (blower 100%) [dm/s] | 20 | RW |
| +0x179 | 1 | 0x299a | Incandenscing fuel [%] | 20 | RW |
| +0x17A | 1 | 0x3704 | Blower power in incandescing [%] | 40 | RW |
| +0x17B | 1 | 0x3705 | Blower power in hold/pause [%] | 20 | RW |
| +0x17D | 1 | 0x374d | Burner plug disc. possible | 0 | RW |
| +0x1C4 | 1 | 0x299f | Burning type | 0 | RW |
| +0x1C5 | 1 | 0x4008 | Burning type active | 0 | RO |
| +0x1C7 | 1 | 0x3005 | Fireup blower power on wood [%] | 20 | RW |
| +0x1C8 | 1 | 0x3006 | Incandescing blower power on wood [%] | 30 | RW |
| +0x1C9 | 1 | 0x3000 | Modulation blower power on wood [%] | 70 | RW |
| +0x1CA | 1 | 0x3007 | Pause blower power on wood [%] | 20 | RW |
| +0x1CB | 1 | 0x300b | Stop burning wood | 5678 | RW |
| +0x272 | 2 | 0x3700 | Storage feeder period [s] | 20 | RW |
| +0x2EE | 1 | 0x3708 | Boiler pump overrun [min] | 0 | RW |
| +0x304 | 2 | 0x2001 | Boiler temp[dC] | 0 | RO |
| +0x308 | 2 | 0x3333 | Boiler pressure[mbar] | 0 | RO |
| +0x30A | 2 | 0x4000 | Boiler return temp [dC] | 0 | RO |
| +0x30F | 1 | 0x2005 | Boiler on/off | 1 | RW |
| +0x320 | 1 | 0x2007 | Burner state | 0 | RO |
| +0x322 | 2 | 0x2207 | Boiler minimal pump temperature | 45 | RW |
| +0x324 | 2 | 0x3122 | Exchanger cleaning interval [min] | 180 | RW |
| +0x334 | 1 | 0x2006 | Burner external permission | 0 | RO |
| +0x35E | 1 | 0x2277 | Boiler pump state | 0 | RO |
| +0x364 | 1 | 0x2286 | Boiler pump test | 0 | RW |
| +0x392 | 1 | 0x216d | Boiler return mixer test | 0 | RW |
| +0x39A | 2 | 0x216e | Boiler mixer opening time [s] | 180 | RW |
| +0x39E | 1 | 0x216f | CH mixer state | 0 | RO |
| +0x3A6 | 1 | 0x2270 | Min power | 50 | RW |
| +0x3A7 | 1 | 0x2271 | Max power | 100 | RW |
| +0x3A8 | 2 | 0x227b | Pwr reg. Kp | 60 | RW |
| +0x3AA | 2 | 0x227c | Pwr reg. Ki | 8 | RW |
| +0x3AC | 2 | 0x227d | Pwr reg. Kd | 400 | RW |
| +0x3AE | 2 | 0x228a | Pwr reg. Kp 2 | 150 | RW |
| +0x3B0 | 2 | 0x227e | Pwr reg. Ki 2 | 40 | RW |
| +0x3B2 | 2 | 0x227f | Pwr reg. Kd 2 | 1400 | RW |
| +0x3B4 | 1 | 0x225a | Pwr reg. speed | 10 | RW |
| +0x3B6 | 2 | 0x4006 | Power regulator [%] | 5678 | RO |
## Obiekt kotła (baza 0x20020ED4)

| Offset | Rozmiar | PID | Nazwa | Domyślnie | RW |
|---|---|---|---|---|---|
| +0x66 | 1 | 0x3708 | Boiler pump overrun [min] | 0 | RW |
| +0x7C | 2 | 0x2001 | Boiler temp[dC] | 0 | RO |
| +0x80 | 2 | 0x3333 | Boiler pressure[mbar] | 0 | RO |
| +0x82 | 2 | 0x4000 | Boiler return temp [dC] | 0 | RO |
| +0x87 | 1 | 0x2005 | Boiler on/off | 1 | RW |
| +0x98 | 1 | 0x2007 | Burner state | 0 | RO |
| +0x9A | 2 | 0x2207 | Boiler minimal pump temperature | 45 | RW |
| +0x9C | 2 | 0x3122 | Exchanger cleaning interval [min] | 180 | RW |
| +0xAC | 1 | 0x2006 | Burner external permission | 0 | RO |
| +0xD6 | 1 | 0x2277 | Boiler pump state | 0 | RO |
| +0xDC | 1 | 0x2286 | Boiler pump test | 0 | RW |
| +0x10A | 1 | 0x216d | Boiler return mixer test | 0 | RW |
| +0x112 | 2 | 0x216e | Boiler mixer opening time [s] | 180 | RW |
| +0x116 | 1 | 0x216f | CH mixer state | 0 | RO |
| +0x11E | 1 | 0x2270 | Min power | 50 | RW |
| +0x11F | 1 | 0x2271 | Max power | 100 | RW |
| +0x120 | 2 | 0x227b | Pwr reg. Kp | 60 | RW |
| +0x122 | 2 | 0x227c | Pwr reg. Ki | 8 | RW |
| +0x124 | 2 | 0x227d | Pwr reg. Kd | 400 | RW |
| +0x126 | 2 | 0x228a | Pwr reg. Kp 2 | 150 | RW |
| +0x128 | 2 | 0x227e | Pwr reg. Ki 2 | 40 | RW |
| +0x12A | 2 | 0x227f | Pwr reg. Kd 2 | 1400 | RW |
| +0x12C | 1 | 0x225a | Pwr reg. speed | 10 | RW |
| +0x12E | 2 | 0x4006 | Power regulator [%] | 5678 | RO |
| +0x17A | 1 | 0x228c | Exhaust fan power | 0 | RO |
| +0x17D | 1 | 0x2298 | Exhaust fan test power | 50 | RW |
| +0x1D9 | 1 | 0x2293 | Exhaust fan test | 0 | RW |
| +0x1DC | 1 | 0x299e | Boiler pump work mode | 0 | RW |
| +0x1E2 | 2 | 0x2003 | Boiler set manual temp[C] | 65 | RW |
| +0x1E4 | 2 | 0x2002 | Boiler program | 2 | RW |
| +0x1E8 | 4 | 0x2209 | Boiler schedule monday | 507967 | RW |
| +0x1EC | 4 | 0x220a | Boiler schedule tuesday | 507967 | RW |
| +0x1F0 | 4 | 0x220b | Boiler schedule wednesday | 131071 | RW |
| +0x1F4 | 4 | 0x220c | Boiler schedule thursday | 131071 | RW |
| +0x1F8 | 4 | 0x220d | Boiler schedule friday | 131071 | RW |
| +0x1FC | 4 | 0x220e | Boiler schedule saturday | 131071 | RW |
| +0x200 | 4 | 0x220f | Boiler schedule sunday | 131071 | RW |
| +0x204 | 2 | 0x216c | Boiler minimal return temperature | 50 | RW |
| +0x206 | 2 | 0x2208 | Boiler on histeresis | 10 | RW |
| +0x208 | 2 | 0x2291 | Boiler off histeresis | 0 | RW |
| +0x20A | 1 | 0x3124 |  | 0 | RW |
| +0x20B | 1 | 0x3123 |  | 0 | RW |
| +0x20C | 2 | 0x3127 | Clean burner monit period [kg] | 300 | RO |
| +0x20E | 2 | 0x3128 | Clean exchanger monit period [kg] | 1500 | RO |
| +0x210 | 4 | 0x3126 |  | 0 | RO |
| +0x214 | 4 | 0x3125 |  | 0 | RO |
| +0x218 | 2 | 0x2268 | exh. fan char. 1 | 20 | RW |
| +0x21A | 2 | 0x226e | exh. fan char. 2 | 30 | RW |
| +0x21C | 2 | 0x226f | exh. fan char. 3 | 40 | RW |
| +0x21E | 2 | 0x2275 | exh. fan char. 4 | 50 | RW |
| +0x220 | 2 | 0x227a | exh. fan char. 5 | 60 | RW |
| +0x222 | 1 | 0x216b | Exchanger silence mode | 0 | RW |
| +0x223 | 1 | 0x3129 | Boiler min hydraulic pressure [0.1bar] | 1 | RW |
| +0x224 | 1 | 0x312a | Boiler max hydraulic pressure [0.1bar] | 20 | RW |
| +0x226 | 2 | 0x2004 | Boiler set result temp[C] | 7 | RO |
| +0x230 | 1 | 0x3750 | Sweep mode | 0 | RW |
## Regulator mocy (pod-obiekt) (baza 0x20020FEC)

| Offset | Rozmiar | PID | Nazwa | Domyślnie | RW |
|---|---|---|---|---|---|
| +0x6 | 1 | 0x2270 | Min power | 50 | RW |
| +0x7 | 1 | 0x2271 | Max power | 100 | RW |
| +0x8 | 2 | 0x227b | Pwr reg. Kp | 60 | RW |
| +0xA | 2 | 0x227c | Pwr reg. Ki | 8 | RW |
| +0xC | 2 | 0x227d | Pwr reg. Kd | 400 | RW |
| +0xE | 2 | 0x228a | Pwr reg. Kp 2 | 150 | RW |
| +0x10 | 2 | 0x227e | Pwr reg. Ki 2 | 40 | RW |
| +0x12 | 2 | 0x227f | Pwr reg. Kd 2 | 1400 | RW |
| +0x14 | 1 | 0x225a | Pwr reg. speed | 10 | RW |
| +0x16 | 2 | 0x4006 | Power regulator [%] | 5678 | RO |
