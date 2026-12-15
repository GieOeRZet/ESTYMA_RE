# Drzewo parametrów wg funkcji (wszystkie PID-y)

Automatyczne grupowanie `parametry.csv` po słowach kluczowych nazwy (pierwsze dopasowanie). Kolumna RW=1 → zapisywalny przez SDO/GUI. Służy jako „drzewo ustawień” dla sterownika zastępczego.


## CO/obiegi (205 PID, w tym RW: 143)

| PID | Nazwa | Typ | Min | Max | Def | RW |
|---|---|---|---|---|---|---|
| 0x2016 | Room measured temp | s16 | 537067420 | 1500 | 0 | RO |
| 0x2017 | Room measured temp | s16 | -100 | 1500 | 0 | RO |
| 0x2018 | Room measured temp | s16 | -100 | 1500 | 0 | RO |
| 0x2019 | Room measured temp | s16 | -100 | 1500 | 0 | RO |
| 0x2032 | CH comf temp set [dC] | u16 | 537002134 | 300 | 210 | RW |
| 0x2033 | CH comf temp set [dC] | u16 | 150 | 4294902060 | 210 | RW |
| 0x2034 | CH comf temp set [dC] | u16 | 150 | 4294902060 | 210 | RW |
| 0x2035 | CH comf temp set [dC] | u16 | 150 | 4294902060 | 210 | RW |
| 0x2048 | CH eco temp set [dC] | u16 | 537002084 | 300 | 180 | RW |
| 0x2049 | CH eco temp set [dC] | u16 | 100 | 4294902060 | 180 | RW |
| 0x204a | CH eco temp set [dC] | u16 | 100 | 4294902060 | 180 | RW |
| 0x204b | CH eco temp set [dC] | u16 | 100 | 4294902060 | 180 | RW |
| 0x2064 | CH program | u8 | 537001984 | 259 | 0 | RW |
| 0x2065 | CH program | u8 | 0 | 4294902019 | 0 | RW |
| 0x2066 | CH program | u8 | 0 | 4294902019 | 0 | RW |
| 0x2067 | CH program | u8 | 0 | 4294902019 | 0 | RW |
| 0x2105 | Heating configuration | u8 | 65280 | 4 | 1 | RW |
| 0x2126 | CH schedule monday | u32 | 0 | 16777215 | 4194240 | RW |
| 0x2127 | CH schedule monday | u32 | 0 | 16777215 | 4194240 | RW |
| 0x2128 | CH schedule monday | u32 | 0 | 16777215 | 4194240 | RW |
| 0x2129 | CH schedule monday | u32 | 0 | 16777215 | 4194240 | RW |
| 0x212a | CH schedule tuesday | u32 | 0 | 16777215 | 4194240 | RW |
| 0x212b | CH schedule tuesday | u32 | 0 | 16777215 | 4194240 | RW |
| 0x212c | CH schedule tuesday | u32 | 0 | 16777215 | 4194240 | RW |
| 0x212d | CH schedule tuesday | u32 | 0 | 16777215 | 4194240 | RW |
| 0x212e | CH schedule wednesday | u32 | 0 | 16777215 | 4194240 | RW |
| 0x212f | CH schedule wednesday | u32 | 0 | 16777215 | 4194240 | RW |
| 0x2130 | CH schedule wednesday | u32 | 0 | 16777215 | 4194240 | RW |
| 0x2131 | CH schedule wednesday | u32 | 0 | 16777215 | 4194240 | RW |
| 0x2132 | CH schedule thursday | u32 | 0 | 16777215 | 4194240 | RW |
| 0x2133 | CH schedule thursday | u32 | 0 | 16777215 | 4194240 | RW |
| 0x2134 | CH schedule thursday | u32 | 0 | 16777215 | 4194240 | RW |
| 0x2135 | CH schedule thursday | u32 | 0 | 16777215 | 4194240 | RW |
| 0x2136 | CH schedule friday | u32 | 0 | 16777215 | 4194240 | RW |
| 0x2137 | CH schedule friday | u32 | 0 | 16777215 | 4194240 | RW |
| 0x2138 | CH schedule friday | u32 | 0 | 16777215 | 4194240 | RW |
| 0x2139 | CH schedule friday | u32 | 0 | 16777215 | 4194240 | RW |
| 0x213a | CH schedule saturday | u32 | 0 | 16777215 | 4194240 | RW |
| 0x213b | CH schedule saturday | u32 | 0 | 16777215 | 4194240 | RW |
| 0x213c | CH schedule saturday | u32 | 0 | 16777215 | 4194240 | RW |
| 0x213d | CH schedule saturday | u32 | 0 | 16777215 | 4194240 | RW |
| 0x213e | CH schedule sunday | u32 | 0 | 16777215 | 4194240 | RW |
| 0x213f | CH schedule sunday | u32 | 0 | 16777215 | 4194240 | RW |
| 0x2140 | CH schedule sunday | u32 | 0 | 16777215 | 4194240 | RW |
| 0x2141 | CH schedule sunday | u32 | 0 | 16777215 | 4194240 | RW |
| 0x2142 | CH mode | u8 | 0 | 1 | 0 | RW |
| 0x2143 | CH mode | u8 | 0 | 1 | 0 | RW |
| 0x2144 | CH mode | u8 | 0 | 1 | 0 | RW |
| 0x2145 | CH mode | u8 | 0 | 1 | 0 | RW |
| 0x2146 | Tch set manual [C] | u8 | 20 | 80 | 50 | RW |
| 0x2147 | Tch set manual [C] | u8 | 20 | 80 | 50 | RW |
| 0x2148 | Tch set manual [C] | u8 | 20 | 80 | 50 | RW |
| 0x2149 | Tch set manual [C] | u8 | 20 | 80 | 50 | RW |
| 0x214a | CH mixer test | u8 | 0 | 2 | 0 | RW |
| 0x214b | CH mixer test | u8 | 0 | 2 | 0 | RW |
| 0x214c | CH mixer test | u8 | 0 | 2 | 0 | RW |
| 0x214d | CH mixer test | u8 | 0 | 2 | 0 | RW |
| 0x2166 | CH res [dC] | s16 | 537001984 | 500 | 5678 | RW |
| 0x2167 | CH res [dC] | s16 | 0 | 4294902260 | 5678 | RW |
| 0x2168 | CH res [dC] | s16 | 0 | 4294902260 | 5678 | RW |
| 0x2169 | CH res [dC] | s16 | 0 | 4294902260 | 5678 | RW |
| 0x216f | CH mixer state | u8 | 0 | 2 | 0 | RO |
| 0x2170 | VideRoom PIN | u16 | 0 | 65535 | 5678 | RO |
| 0x2299 | CH pump state | u8 | 537067264 | 1 | 5678 | RO |
| 0x229a | CH pump state | u8 | 65280 | 1 | 5678 | RO |
| 0x229b | CH pump state | u8 | 65280 | 1 | 5678 | RO |
| 0x229c | CH pump state | u8 | 65280 | 1 | 5678 | RO |
| 0x229d | CH pump test | u8 | 537067264 | 2 | 0 | RW |
| 0x229e | CH pump test | u8 | 65280 | 2 | 0 | RW |
| 0x229f | CH pump test | u8 | 65280 | 2 | 0 | RW |
| 0x22a0 | CH pump test | u8 | 65280 | 2 | 0 | RW |
| 0x22a1 | Room temp sensor type | u8 | 537067264 | 5 | 0 | RW |
| 0x22a2 | Room temp sensor type | u8 | 65280 | 5 | 0 | RW |
| 0x22a3 | Room temp sensor type | u8 | 65280 | 5 | 0 | RW |
| 0x22a4 | Room temp sensor type | u8 | 65280 | 5 | 0 | RW |
| 0x22a5 | CH sensor use | u8 | 537067264 | 1 | 0 | RW |
| 0x22a6 | CH sensor use | u8 | 65280 | 1 | 0 | RW |
| 0x22a7 | CH sensor use | u8 | 65280 | 1 | 0 | RW |
| 0x22a8 | CH sensor use | u8 | 65280 | 1 | 0 | RW |
| 0x22ad | CH temp calc | s16 | 537001994 | 90 | 0 | RO |
| 0x22ae | CH temp calc | s16 | 10 | 90 | 0 | RO |
| 0x22af | CH temp calc | s16 | 10 | 90 | 0 | RO |
| 0x22b0 | CH temp calc | s16 | 10 | 90 | 0 | RO |
| 0x22b1 | CH delta source [C] | u8 | 537001984 | 30 | 10 | RW |
| 0x22b2 | CH delta source [C] | u8 | 0 | 30 | 10 | RW |
| 0x22b3 | CH delta source [C] | u8 | 0 | 30 | 10 | RW |
| 0x22b4 | CH delta source [C] | u8 | 0 | 30 | 10 | RW |
| 0x22b5 | CH mixer opening time [s] | u16 | 60 | 360 | 180 | RW |
| 0x22b6 | CH mixer opening time [s] | u16 | 60 | 360 | 180 | RW |
| 0x22b7 | CH mixer opening time [s] | u16 | 60 | 360 | 180 | RW |
| 0x22b8 | CH mixer opening time [s] | u16 | 60 | 360 | 180 | RW |
| 0x22b9 | CH mixer state | u8 | 0 | 2 | 0 | RO |
| 0x22ba | CH mixer state | u8 | 0 | 2 | 0 | RO |
| 0x22bb | CH mixer state | u8 | 0 | 2 | 0 | RO |
| 0x22bc | CH mixer state | u8 | 0 | 2 | 0 | RO |
| 0x22bd | Room temp hysteresis [C] | u8 | 0 | 50 | 5 | RW |
| 0x22be | Room temp hysteresis [C] | u8 | 0 | 50 | 5 | RW |
| 0x22bf | Room temp hysteresis [C] | u8 | 0 | 50 | 5 | RW |
| 0x22c0 | Room temp hysteresis [C] | u8 | 0 | 50 | 5 | RW |
| 0x22c1 | Room sensor cal [C] | s16 | -30 | 30 | 0 | RW |
| 0x22c2 | Room sensor cal [C] | s16 | -30 | 30 | 0 | RW |
| 0x22c3 | Room sensor cal [C] | s16 | -30 | 30 | 0 | RW |
| 0x22c4 | Room sensor cal [C] | s16 | -30 | 30 | 0 | RW |
| 0x22c5 | CH temp for -20C [C] | u8 | 65300 | 80 | 55 | RW |
| 0x22c6 | CH temp for -20C [C] | u8 | 65300 | 80 | 55 | RW |
| 0x22c7 | CH temp for -20C [C] | u8 | 65300 | 80 | 55 | RW |
| 0x22c8 | CH temp for -20C [C] | u8 | 65300 | 80 | 55 | RW |
| 0x22c9 | CH temp for 0C [C] | u8 | 65300 | 80 | 45 | RW |
| 0x22ca | CH temp for 0C [C] | u8 | 65300 | 80 | 45 | RW |
| 0x22cb | CH temp for 0C [C] | u8 | 65300 | 80 | 45 | RW |
| 0x22cc | CH temp for 0C [C] | u8 | 65300 | 80 | 45 | RW |
| 0x22cd | CH temp for -20C [C] | u8 | 65300 | 80 | 30 | RW |
| 0x22ce | CH temp for -20C [C] | u8 | 65300 | 80 | 30 | RW |
| 0x22cf | CH temp for -20C [C] | u8 | 65300 | 80 | 30 | RW |
| 0x22d0 | CH temp for -20C [C] | u8 | 65300 | 80 | 30 | RW |
| 0x22d1 | CH source | u8 | 65280 | 1 | 0 | RW |
| 0x22d2 | CH source | u8 | 65280 | 1 | 0 | RW |
| 0x22d3 | CH source | u8 | 65280 | 1 | 0 | RW |
| 0x22d4 | CH source | u8 | 65280 | 1 | 0 | RW |
| 0x22d5 | CH max temp [C] | u8 | 65310 | 80 | 70 | RW |
| 0x22d6 | CH max temp [C] | u8 | 65310 | 80 | 70 | RW |
| 0x22d7 | CH max temp [C] | u8 | 65310 | 80 | 70 | RW |
| 0x22d8 | CH max temp [C] | u8 | 65310 | 80 | 70 | RW |
| 0x22d9 | CH correction factor [C] | u8 | 65280 | 20 | 6 | RW |
| 0x22da | CH correction factor [C] | u8 | 65280 | 20 | 6 | RW |
| 0x22db | CH correction factor [C] | u8 | 65280 | 20 | 6 | RW |
| 0x22dc | CH correction factor [C] | u8 | 65280 | 20 | 6 | RW |
| 0x22e5 | CH temp lowering [C] | u8 | 65280 | 40 | 5 | RW |
| 0x22e6 | CH temp lowering [C] | u8 | 65280 | 40 | 5 | RW |
| 0x22e7 | CH temp lowering [C] | u8 | 65280 | 40 | 5 | RW |
| 0x22e8 | CH temp lowering [C] | u8 | 65280 | 40 | 5 | RW |
| 0x22e9 | Min CH temp for pump [C] | u8 | 65300 | 60 | 20 | RW |
| 0x22ea | Min CH temp for pump [C] | u8 | 65300 | 60 | 20 | RW |
| 0x22eb | Min CH temp for pump [C] | u8 | 65300 | 60 | 20 | RW |
| 0x22ec | Min CH temp for pump [C] | u8 | 65300 | 60 | 20 | RW |
| 0x22f5 | CH needed temp. [C] | u16 | 0 | 150 | 5678 | RO |
| 0x22f6 | CH needed temp. [C] | u16 | 0 | 150 | 5678 | RO |
| 0x22f7 | CH needed temp. [C] | u16 | 0 | 150 | 5678 | RO |
| 0x22f8 | CH needed temp. [C] | u16 | 0 | 150 | 5678 | RO |
| 0x22f9 | Tch lowering for energ. consumption reduction | u8 | 0 | 1 | 0 | RW |
| 0x22fa | Tch lowering for energ. consumption reduction | u8 | 0 | 1 | 0 | RW |
| 0x22fb | Tch lowering for energ. consumption reduction | u8 | 0 | 1 | 0 | RW |
| 0x22fc | Tch lowering for energ. consumption reduction | u8 | 0 | 1 | 0 | RW |
| 0x22fd | CH status | u8 | 0 | 255 | 5678 | RO |
| 0x22fe | CH status | u8 | 0 | 255 | 5678 | RO |
| 0x22ff | CH status | u8 | 0 | 255 | 5678 | RO |
| 0x2300 | CH status | u8 | 0 | 255 | 5678 | RO |
| 0x2301 | CH thermostat state | u8 | 0 | 1 | 5678 | RO |
| 0x2302 | CH thermostat state | u8 | 0 | 1 | 5678 | RO |
| 0x2303 | CH thermostat state | u8 | 0 | 1 | 5678 | RO |
| 0x2304 | CH thermostat state | u8 | 0 | 1 | 5678 | RO |
| 0x2305 | CH room set temp. adjustment [dC] | s16 | -110 | 40 | 5678 | RW |
| 0x2306 | CH room set temp. adjustment [dC] | s16 | -110 | 40 | 5678 | RW |
| 0x2307 | CH room set temp. adjustment [dC] | s16 | -110 | 40 | 5678 | RW |
| 0x2308 | CH room set temp. adjustment [dC] | s16 | -110 | 40 | 5678 | RW |
| 0x2309 | Room temp. radio sensor batt. volt [mV] | u16 | 0 | 65535 | 5678 | RO |
| 0x230a | Room temp. radio sensor batt. volt [mV] | u16 | 0 | 65535 | 5678 | RO |
| 0x230b | Room temp. radio sensor batt. volt [mV] | u16 | 0 | 65535 | 5678 | RO |
| 0x230c | Room temp. radio sensor batt. volt [mV] | u16 | 0 | 65535 | 5678 | RO |
| 0x230d | Room temp. radio sensor signal [%] | u8 | 0 | 255 | 5678 | RO |
| 0x230e | Room temp. radio sensor signal [%] | u8 | 0 | 255 | 5678 | RO |
| 0x230f | Room temp. radio sensor signal [%] | u8 | 0 | 255 | 5678 | RO |
| 0x2310 | Room temp. radio sensor signal [%] | u8 | 0 | 255 | 5678 | RO |
| 0x2311 | Room temp. radio sensor time since lasr rec. | u16 | 0 | 65535 | 5678 | RO |
| 0x2312 | Room temp. radio sensor time since lasr rec. | u16 | 0 | 65535 | 5678 | RO |
| 0x2313 | Room temp. radio sensor time since lasr rec. | u16 | 0 | 65535 | 5678 | RO |
| 0x2314 | Room temp. radio sensor time since lasr rec. | u16 | 0 | 65535 | 5678 | RO |
| 0x2319 | Room temp. radio sensor soft. ver. before dot | u8 | 0 | 255 | 5678 | RO |
| 0x231a | Room temp. radio sensor soft. ver. before dot | u8 | 0 | 255 | 5678 | RO |
| 0x231b | Room temp. radio sensor soft. ver. before dot | u8 | 0 | 255 | 5678 | RO |
| 0x231c | Room temp. radio sensor soft. ver. before dot | u8 | 0 | 255 | 5678 | RO |
| 0x231d | Room temp. radio sensor soft. ver. after dot | u8 | 0 | 255 | 5678 | RO |
| 0x231e | Room temp. radio sensor soft. ver. after dot | u8 | 0 | 255 | 5678 | RO |
| 0x231f | Room temp. radio sensor soft. ver. after dot | u8 | 0 | 255 | 5678 | RO |
| 0x2320 | Room temp. radio sensor soft. ver. after dot | u8 | 0 | 255 | 5678 | RO |
| 0x2321 | CH circuit name part1 | u32 | 0 | 4294967295 | 0 | RW |
| 0x2322 | CH circuit name part1 | u32 | 0 | 4294967295 | 0 | RW |
| 0x2323 | CH circuit name part1 | u32 | 0 | 4294967295 | 0 | RW |
| 0x2324 | CH circuit name part1 | u32 | 0 | 4294967295 | 0 | RW |
| 0x2325 | CH circuit name part2 | u32 | 0 | 4294967295 | 0 | RW |
| 0x2326 | CH circuit name part2 | u32 | 0 | 4294967295 | 0 | RW |
| 0x2327 | CH circuit name part2 | u32 | 0 | 4294967295 | 0 | RW |
| 0x2328 | CH circuit name part2 | u32 | 0 | 4294967295 | 0 | RW |
| 0x2329 | CH circuit name part3 | u32 | 0 | 4294967295 | 0 | RW |
| 0x232a | CH circuit name part3 | u32 | 0 | 4294967295 | 0 | RW |
| 0x232b | CH circuit name part3 | u32 | 0 | 4294967295 | 0 | RW |
| 0x232c | CH circuit name part3 | u32 | 0 | 4294967295 | 0 | RW |
| 0x3502 | CH expansion module type | u8 | 0 | 1 | 0 | RW |
| 0x3601 | How much fuel left in tank [kg] | u16 | 0 | 65535 | 180 | RW |
| 0x365c | Vide room 1 sw. ver. before dot | u8 | 0 | 255 | 5678 | RO |
| 0x365d | Vide room 2 sw. ver. before dot | u8 | 0 | 255 | 5678 | RO |
| 0x365e | Vide room 3 sw. ver. before dot | u8 | 0 | 255 | 5678 | RO |
| 0x365f | Vide room 4 sw. ver. before dot | u8 | 0 | 255 | 5678 | RO |
| 0x3660 | Vide room 1 sw. ver. after dot | u8 | 0 | 255 | 5678 | RO |
| 0x3661 | Vide room 2 sw. ver. after dot | u8 | 0 | 255 | 5678 | RO |
| 0x3662 | Vide room 3 sw. ver. after dot | u8 | 0 | 255 | 5678 | RO |
| 0x3663 | Vide room 4 sw. ver. after dot | u8 | 0 | 255 | 5678 | RO |
| 0x4001 | CH temp measured | s16 | 537067420 | 1500 | 0 | RO |
| 0x4002 | CH temp measured | s16 | -100 | 1500 | 0 | RO |
| 0x4003 | CH temp measured | s16 | -100 | 1500 | 0 | RO |
| 0x4004 | CH temp measured | s16 | -100 | 1500 | 0 | RO |
| 0x400c | CH temp for -10C [C] | u8 | 65300 | 80 | 50 | RW |
| 0x400d | CH temp for -10C [C] | u8 | 65300 | 80 | 50 | RW |
| 0x400e | CH temp for -10C [C] | u8 | 65300 | 80 | 50 | RW |
| 0x400f | CH temp for -10C [C] | u8 | 65300 | 80 | 50 | RW |

## Inne (121 PID, w tym RW: 66)

| PID | Nazwa | Typ | Min | Max | Def | RW |
|---|---|---|---|---|---|---|
| 0x0004 | Parameters set Number | u16 | 0 | 65535 | 10 | RW |
| 0x2119 | Exhaust gas temperature (2) [C] | s16 | -50 | 350 | 0 | RO |
| 0x2125 | Device type | u32 | 0 | 4294967295 | 1000070001 | RO |
| 0x215a | Airflow speed for 30% of power [m/s] | u16 | 5 | 500 | 50 | RW |
| 0x215b | Airflow speed for 100% of power [m/s] | u16 | 10 | 500 | 150 | RW |
| 0x2161 | Weather forecast 0 | u16 | 0 | 65535 | 5678 | RW |
| 0x2162 | Weather forecast 1 | u16 | 0 | 65535 | 5678 | RW |
| 0x2163 | Weather forecast 2 | u16 | 0 | 65535 | 5678 | RW |
| 0x216a | Exchanger cleaning request | u8 | 0 | 1 | 0 | RO |
| 0x216b | Exchanger silence mode | u8 | 0 | 1 | 0 | RW |
| 0x2256 | Pellet predose [s] | u16 | 10 | 200 | 15 | RW |
| 0x2257 | Max Feeding [s] | u16 | 10 | 150 | 30 | RW |
| 0x225a | Pwr reg. speed | u8 | 65538 | 30 | 10 | RW |
| 0x2268 | exh. fan char. 1 | u16 | 0 | 100 | 20 | RW |
| 0x226e | exh. fan char. 2 | u16 | 0 | 100 | 30 | RW |
| 0x226f | exh. fan char. 3 | u16 | 0 | 100 | 40 | RW |
| 0x2270 | Min power | u8 | 65566 | 100 | 50 | RW |
| 0x2271 | Max power | u8 | 65566 | 100 | 100 | RW |
| 0x2272 | Feeder rate [dkg/h] | u16 | 50 | 1000 | 130 | RW |
| 0x2275 | exh. fan char. 4 | u16 | 0 | 100 | 50 | RW |
| 0x227a | exh. fan char. 5 | u16 | 0 | 100 | 60 | RW |
| 0x227b | Pwr reg. Kp | u16 | 65536 | 2000 | 60 | RW |
| 0x227c | Pwr reg. Ki | u16 | 65536 | 2000 | 8 | RW |
| 0x227d | Pwr reg. Kd | u16 | 65536 | 10000 | 400 | RW |
| 0x227e | Pwr reg. Ki 2 | u16 | 65536 | 2000 | 40 | RW |
| 0x227f | Pwr reg. Kd 2 | u16 | 65536 | 10000 | 1400 | RW |
| 0x2285 | Exchanger cleaner test | u8 | 0 | 2 | 0 | RW |
| 0x228a | Pwr reg. Kp 2 | u16 | 65536 | 2000 | 150 | RW |
| 0x228c | Exhaust fan power | u8 | 0 | 100 | 0 | RO |
| 0x2293 | Exhaust fan test | u8 | 0 | 2 | 0 | RW |
| 0x2298 | Exhaust fan test power | u8 | 0 | 100 | 50 | RW |
| 0x2315 | Automatic summer recognition | u8 | 0 | 1 | 1 | RW |
| 0x2316 | Automatic summer recognition | u8 | 0 | 1 | 1 | RW |
| 0x2317 | Automatic summer recognition | u8 | 0 | 1 | 1 | RW |
| 0x2318 | Automatic summer recognition | u8 | 0 | 1 | 1 | RW |
| 0x299b | Increase source temperature [°C] | u8 | 3 | 30 | 20 | RW |
| 0x299d | HALL Activated | u8 | 0 | 1 | 0 | RW |
| 0x3004 | Virt. energy consumer requested temp [C] | u8 | 7 | 150 | 7 | RW |
| 0x300f | Virt. consumer maximal power | u8 | 0 | 100 | 100 | RW |
| 0x3121 | Exchanger cleaning duration [s] | u16 | 0 | 30 | 0 | RW |
| 0x3122 | Exchanger cleaning interval [min] | u16 | 10 | 600 | 180 | RW |
| 0x3123 |  | u8 | 0 | 1 | 0 | RW |
| 0x3124 |  | u8 | 0 | 1 | 0 | RW |
| 0x3125 |  | u32 | 0 | 4294967295 | 0 | RO |
| 0x3126 |  | u32 | 0 | 4294967295 | 0 | RO |
| 0x3128 | Clean exchanger monit period [kg] | u16 | 0 | 65535 | 1500 | RO |
| 0x3500 | Main module type | u8 | 0 | 1 | 0 | RW |
| 0x3501 | Autoconfig activation | u8 | 65280 | 1 | 1 | RW |
| 0x3508 | Silence hours from | u8 | 65280 | 24 | 22 | RW |
| 0x3509 | Silence hours to | u8 | 65280 | 24 | 6 | RW |
| 0x350b | Profile number | u8 | 1 | 3 | 2 | RW |
| 0x360a | State on closing actuator out in stop | u8 | 0 | 1 | 0 | RW |
| 0x3618 | Statistics - Exchanger cleaning count | u32 | 0 | 65535 | 5678 | RO |
| 0x3620 | Inside temp [C] CAN IO 5 | s16 | -32768 | 32767 | 5678 | RO |
| 0x3621 | Inside temp [C] CAN IO 6 | s16 | -32768 | 32767 | 5678 | RO |
| 0x3622 | Inside temp [C] CAN IO 7 | s16 | -32768 | 32767 | 5678 | RO |
| 0x3623 | Inside temp [C] CAN IO 4 | s16 | -32768 | 32767 | 5678 | RO |
| 0x3624 | Inside temp [C] CAN IO 3 | s16 | -32768 | 32767 | 5678 | RO |
| 0x3625 | Inside temp [C] CAN IO 2 | s16 | -32768 | 32767 | 5678 | RO |
| 0x3626 | Inside temp [C] CAN IO 1 | s16 | -32768 | 32767 | 5678 | RO |
| 0x3627 | Inside temp [C] CAN IO 0 | s16 | -32768 | 32767 | 5678 | RO |
| 0x3628 | Statistics - total energy produced [kWh] | u32 | 0 | 4294967295 | 5678 | RO |
| 0x3629 | Energy meter type | u8 | 65280 | 2 | 0 | RW |
| 0x362a | Statistics - reset count | u16 | 0 | 65535 | 5678 | RO |
| 0x362b | Airflow meter | u8 | 65280 | 1 | 0 | RW |
| 0x3630 | CAN IO 0 sw. ver. before dot | u8 | 32768 | 255 | 5678 | RO |
| 0x3631 | CAN IO 1 sw. ver. before dot | u8 | 32768 | 255 | 5678 | RO |
| 0x3632 | CAN IO 2 sw. ver. before dot | u8 | 32768 | 255 | 5678 | RO |
| 0x3633 | CAN IO 3 sw. ver. before dot | u8 | 32768 | 255 | 5678 | RO |
| 0x3634 | CAN IO 4 sw. ver. before dot | u8 | 32768 | 255 | 5678 | RO |
| 0x3635 | CAN IO 5 sw. ver. before dot | u8 | 32768 | 255 | 5678 | RO |
| 0x3636 | CAN IO 6 sw. ver. before dot | u8 | 32768 | 255 | 5678 | RO |
| 0x3637 | CAN IO 7 sw. ver. before dot | u8 | 32768 | 255 | 5678 | RO |
| 0x3638 | CAN IO 0 sw. ver. after dot | u8 | 32768 | 255 | 5678 | RO |
| 0x3639 | CAN IO 1 sw. ver. after dot | u8 | 32768 | 255 | 5678 | RO |
| 0x363a | CAN IO 2 sw. ver. after dot | u8 | 32768 | 255 | 5678 | RO |
| 0x363b | CAN IO 3 sw. ver. after dot | u8 | 32768 | 255 | 5678 | RO |
| 0x363c | CAN IO 4 sw. ver. after dot | u8 | 0 | 255 | 5678 | RO |
| 0x363d | CAN IO 5 sw. ver. after dot | u8 | 0 | 255 | 5678 | RO |
| 0x363e | CAN IO 6 sw. ver. after dot | u8 | 537007872 | 255 | 5678 | RO |
| 0x363f | CAN IO 7 sw. ver. after dot | u8 | 537007872 | 255 | 5678 | RO |
| 0x3640 | Inside temp [C] CAN IO Mini 0 | s16 | 537034752 | 32767 | 5678 | RO |
| 0x3648 | CAN IO Mini 0 sw. ver. before dot | u8 | 537034752 | 255 | 5678 | RO |
| 0x3650 | CAN IO Mini 0 sw. ver. after dot | u8 | 537034752 | 255 | 5678 | RO |
| 0x3658 | CAN IO Big sw. ver. before dot | u8 | 537034752 | 255 | 5678 | RO |
| 0x3659 | CAN IO Big sw. ver. after dot | u8 | 537034752 | 255 | 5678 | RO |
| 0x3666 | Airflowmeter 1 sw. ver. before dot | u8 | 537034752 | 255 | 5678 | RO |
| 0x3667 | Airflowmeter 1 sw. ver. after dot | u8 | 537034752 | 255 | 5678 | RO |
| 0x3701 | Min EGT required [C] | u16 | 70 | 120 | 90 | RW |
| 0x3702 | Nominal exhaust gas temp. [C] | u16 | 90 | 240 | 120 | RW |
| 0x3703 | Max exhaust gas temp. [C] | u16 | 180 | 280 | 220 | RW |
| 0x3709 | Nominal power [kW] | u16 | 4 | 200 | 10 | RW |
| 0x370e | Pellet predose [g] | u16 | 0 | 500 | 100 | RW |
| 0x3713 |  | u16 | 30 | 240 | 60 | RW |
| 0x3714 |  | u8 | 1 | 30 | 5 | RW |
| 0x371a | Airflowmeter 1 flow | u16 | 537001984 | 65535 | 0 | RO |
| 0x371e | Airflowmeter 2 flow | u16 | 537001984 | 65535 | 0 | RO |
| 0x3728 | Is reset required | u8 | 4294967040 | 1 | 0 | RO |
| 0x372d |  | u8 | 537001984 | 1 | 0 | RO |
| 0x372e | [m%] | s32 | 70000 | 130000 | 5678 | RO |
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
| 0x3742 |  | u8 | 0 | 255 | 0 | RW |
| 0x3743 |  | u8 | 0 | 255 | 0 | RW |
| 0x3744 |  | u8 | 537034752 | 255 | 5678 | RO |
| 0x3745 |  | u8 | 537034752 | 255 | 5678 | RO |
| 0x3746 |  | u8 | 537034752 | 255 | 5678 | RO |
| 0x3750 | Sweep mode | u8 | 0 | 1 | 0 | RW |
| 0x4006 | Power regulator [%] | s16 | 0 | -1 | 5678 | RO |
| 0x4009 | Exhaust gas temperature (2) [C] | s16 | -50 | 350 | 0 | RO |
| 0x400a | Virt. energy consumer set temp [C] | u16 | 7 | 150 | 7 | RW |

## Palnik/dmuchawa/rozpalanie (86 PID, w tym RW: 51)

| PID | Nazwa | Typ | Min | Max | Def | RW |
|---|---|---|---|---|---|---|
| 0x2006 | Burner external permission | u8 | 0 | 1 | 0 | RO |
| 0x2007 | Burner state | u8 | 0 | 100 | 0 | RO |
| 0x2120 | Lambda oxygen [%] | u16 | 65536 | 65535 | 0 | RO |
| 0x2123 | Lambda module presence | u8 | 65280 | 1 | 0 | RW |
| 0x214e | Oxygen for 30% of power [%] | u8 | 60 | 150 | 120 | RW |
| 0x2151 | Grate silence mode | u8 | 0 | 1 | 0 | RW |
| 0x2152 | Oxygen for 100% of power [%] | u8 | 80 | 150 | 80 | RW |
| 0x2153 | Burner inertia [min] | u8 | 1 | 60 | 5 | RW |
| 0x218a | Is grate cleaning on | u8 | 1 | 1 | 1 | RW |
| 0x2250 | Burner brightness | u16 | 0 | 100 | 0 | RO |
| 0x2251 | Burner storage feeder | u8 | 0 | 100 | 0 | RO |
| 0x2252 | Burner burner feeder | u8 | 0 | 100 | 0 | RO |
| 0x2253 | Burner igniter | u16 | 0 | 100 | 0 | RO |
| 0x2254 | Burner blower | u8 | 0 | 100 | 0 | RO |
| 0x2258 | Grate cleaning number | u8 | 1 | 3 | 1 | RW |
| 0x2259 | Burner storage feeder test | u8 | 0 | 2 | 0 | RW |
| 0x2260 | Burner storage feeder work time during refuling [s] | u16 | 0 | 3600 | 30 | RO |
| 0x2261 | blower char. 1 | u16 | 0 | 100 | 30 | RW |
| 0x2262 | blower char. 2 | u16 | 0 | 100 | 35 | RW |
| 0x2263 | blower char. 3 | u16 | 0 | 100 | 40 | RW |
| 0x2264 | blower char. 4 | u16 | 0 | 100 | 47 | RW |
| 0x2265 | blower char. 5 | u16 | 0 | 100 | 55 | RW |
| 0x2267 | Burner storage feeder left time during refuling [s] | u16 | 0 | 3600 | 0 | RO |
| 0x226b | Burning off time [min] | u8 | 2 | 6 | 3 | RW |
| 0x226c | Burner feeder temperature [dC] | s16 | 0 | 1500 | 0 | RO |
| 0x226d | Burner storage feeding time [dS] | u16 | 0 | 1000 | 0 | RO |
| 0x2273 | Burner blower corretion | s16 | -10 | 40 | 0 | RW |
| 0x2276 | Grate move indicator | u8 | 0 | 2 | 0 | RO |
| 0x2279 | Burner grate test | u8 | 0 | 2 | 0 | RW |
| 0x2283 | Blower test | u8 | 0 | 2 | 0 | RW |
| 0x2284 | Igniter test | u8 | 0 | 2 | 0 | RW |
| 0x2288 | Blower test power | u8 | 0 | 100 | 100 | RW |
| 0x2289 | Blower power during fire up | u8 | 20 | 100 | 30 | RW |
| 0x228b | Grate full move time [s] | u16 | 3 | 500 | 120 | RW |
| 0x2295 | Burner feeder test | u8 | 0 | 2 | 0 | RW |
| 0x2999 | Burner max continuous work time [h] | u16 | 1 | 12 | 3 | RW |
| 0x299c | Burner blower RPM | u16 | 0 | 65535 | 0 | RO |
| 0x299f | Burning type | u8 | 0 | 2 | 0 | RW |
| 0x3000 | Modulation blower power on wood [%] | u8 | 65546 | 100 | 70 | RW |
| 0x3001 | Start burning wood | u8 | 0 | 1 | 5678 | RW |
| 0x3003 | Grate move in modulation [0.1s] | u16 | 0 | 200 | 0 | RW |
| 0x3005 | Fireup blower power on wood [%] | u8 | 65541 | 100 | 20 | RW |
| 0x3006 | Incandescing blower power on wood [%] | u8 | 65537 | 100 | 30 | RW |
| 0x3007 | Pause blower power on wood [%] | u8 | 0 | 50 | 20 | RW |
| 0x3008 | Sec. air modulation MIN [%] | u8 | 65537 | 100 | 20 | RW |
| 0x3009 | Sec. air modulation MAX [%] | u8 | 65537 | 100 | 80 | RW |
| 0x300a | Sec. air mixer position [%] | u8 | 65536 | 100 | 0 | RO |
| 0x300b | Stop burning wood | u8 | 0 | 1 | 5678 | RW |
| 0x300c | Blower power in burning off [%] | u8 | 25 | 100 | 50 | RW |
| 0x300e | Burner blower minimal RPM [*100] | u16 | 0 | 5 | 5 | RW |
| 0x3010 | Grate move interval in modulation [kg] | u8 | 1 | 20 | 5 | RW |
| 0x3011 | Burner pwr. depend of buf. energy level | u8 | 0 | 1 | 0 | RW |
| 0x3012 | Grate move interval in modulation [min] | u16 | 1 | 720 | 10 | RW |
| 0x3013 | Burner blower max RPM | u16 | 500 | 5000 | 2750 | RW |
| 0x3127 | Clean burner monit period [kg] | u16 | 0 | 65535 | 300 | RO |
| 0x3605 | Lambda oxygen control | u8 | 0 | 1 | 0 | RW |
| 0x3608 | Statistics - Ignition cnt | u16 | 0 | 65535 | 5678 | RO |
| 0x3609 | Statistics - Avg ignition time [s] | u16 | 0 | 65535 | 5678 | RO |
| 0x3610 | Statistics - Avg burner power [%] | u8 | 0 | 100 | 5678 | RO |
| 0x3613 | Average oxygen for 30% pwr [%] | u8 | 0 | 255 | 5678 | RO |
| 0x3614 | Average oxygen for 50% pwr [%] | u8 | 0 | 255 | 5678 | RO |
| 0x3615 | Average oxygen for 70% pwr [%] | u8 | 0 | 255 | 5678 | RO |
| 0x3616 | Average oxygen for 90% pwr [%] | u8 | 0 | 255 | 5678 | RO |
| 0x3617 | Statistics - Grate cleaning count | u32 | 0 | 4294967295 | 5678 | RO |
| 0x362c | Total grate unblock try count | u16 | 0 | 65535 | 5678 | RO |
| 0x365a | Lambda module sw. ver. before dot | u8 | 537034752 | 255 | 5678 | RO |
| 0x365b | Lambda module sw. ver. after dot | u8 | 537034752 | 255 | 5678 | RO |
| 0x3704 | Blower power in incandescing [%] | u8 | 30 | 100 | 40 | RW |
| 0x3705 | Blower power in hold/pause [%] | u8 | 10 | 100 | 20 | RW |
| 0x3706 | Current burner power [dkW] | u16 | 0 | 65535 | 0 | RO |
| 0x370b | Burner feeder % of stor. feeder | u16 | 50 | 500 | 400 | RW |
| 0x370d | Igniter preheat time [s] | u16 | 537001984 | 300 | 30 | RW |
| 0x370f | Burning off burner feeder work time [s] | u16 | 537001984 | 180 | 60 | RW |
| 0x3711 | Time to grate cleaning [min] | u16 | 0 | 65535 | 0 | RO |
| 0x3712 | Blower type | u8 | 0 | 255 | 3 | RO |
| 0x3715 | Burner pause time [min] | u8 | 537001984 | 120 | 0 | RW |
| 0x3716 | Burner pause power [%] | u8 | 537001984 | 30 | 10 | RW |
| 0x3717 | Burner pause blower power [%] | u8 | 537001984 | 50 | 20 | RW |
| 0x371b | Min airflow (blower 100%) [dm/s] | u16 | 537001994 | 1000 | 20 | RW |
| 0x371d | Oxygen target [0.1%] | s16 | -32768 | 32767 | 0 | RO |
| 0x371f | Lambda oxygen averaged [%] | s16 | -32768 | 32767 | 0 | RO |
| 0x3727 | Burner feeder absolut work time [s] | u8 | 65536 | 60 | 10 | RW |
| 0x374d | Burner plug disc. possible | u8 | 537001984 | 1 | 0 | RW |
| 0x4005 | Burner power [%] | u16 | 0 | 100 | 0 | RO |
| 0x4007 | Blower power [%] | u8 | 0 | 255 | 0 | RO |
| 0x4008 | Burning type active | u8 | 0 | 2 | 0 | RO |

## Harmonogramy (52 PID, w tym RW: 8)

| PID | Nazwa | Typ | Min | Max | Def | RW |
|---|---|---|---|---|---|---|
| 0x2164 | Weather validity left time [min] | u8 | 0 | 255 | 5678 | RW |
| 0x2165 | Compatibility timestamp | u32 | 0 | 4294967295 | 5678 | RW |
| 0x2290 | Incandescing time [min] | u8 | 1 | 10 | 1 | RW |
| 0x3611 | Feeder 1 total work time [h] | u32 | 0 | 4294967295 | 5678 | RO |
| 0x3612 | Feeder 2 total work time [h] | u32 | 0 | 4294967295 | 5678 | RO |
| 0x370c | Min fire up time [min] | u8 | 537005313 | 6 | 1 | RW |
| 0x3718 | Next service date timestamp | u32 | 0 | 4294967295 | 0 | RW |
| 0x3719 | Confirm. service date timestamp | u32 | 0 | 4294967295 | 0 | RW |
| 0x3726 | Out temp. radio sensor time since lasr rec. | u16 | 0 | 65535 | 5678 | RO |
| 0x3729 | Is summer time | u8 | 0 | 1 | 5678 | RO |
| 0x372a | Summer time threshold temp. [C] | u8 | 5 | 25 | 18 | RW |
| 0x372f | Is automatic time synchronization | u8 | 0 | 1 | 0 | RW |
| 0x4024 | Alarm date timestamp | u32 | 0 | 4294967295 | 0 | RO |
| 0x4025 | Alarm date timestamp | u32 | 0 | 4294967295 | 0 | RO |
| 0x4026 | Alarm date timestamp | u32 | 0 | 4294967295 | 0 | RO |
| 0x4027 | Alarm date timestamp | u32 | 0 | 4294967295 | 0 | RO |
| 0x4028 | Alarm date timestamp | u32 | 0 | 4294967295 | 0 | RO |
| 0x4029 | Alarm date timestamp | u32 | 0 | 4294967295 | 0 | RO |
| 0x402a | Alarm date timestamp | u32 | 0 | 4294967295 | 0 | RO |
| 0x402b | Alarm date timestamp | u32 | 0 | 4294967295 | 0 | RO |
| 0x402c | Alarm date timestamp | u32 | 0 | 4294967295 | 0 | RO |
| 0x402d | Alarm date timestamp | u32 | 0 | 4294967295 | 0 | RO |
| 0x402e | Alarm date timestamp | u32 | 0 | 4294967295 | 0 | RO |
| 0x402f | Alarm date timestamp | u32 | 0 | 4294967295 | 0 | RO |
| 0x4030 | Alarm date timestamp | u32 | 0 | 4294967295 | 0 | RO |
| 0x4031 | Alarm date timestamp | u32 | 0 | 4294967295 | 0 | RO |
| 0x4032 | Alarm date timestamp | u32 | 0 | 4294967295 | 0 | RO |
| 0x4033 | Alarm date timestamp | u32 | 0 | 4294967295 | 0 | RO |
| 0x4034 | Alarm date timestamp | u32 | 0 | 4294967295 | 0 | RO |
| 0x4035 | Alarm date timestamp | u32 | 0 | 4294967295 | 0 | RO |
| 0x4036 | Alarm date timestamp | u32 | 0 | 4294967295 | 0 | RO |
| 0x4037 | Alarm date timestamp | u32 | 0 | 4294967295 | 0 | RO |
| 0x4038 | Alarm confirm timestamp | u32 | 0 | 4294967295 | 5678 | RO |
| 0x4039 | Alarm confirm timestamp | u32 | 0 | 4294967295 | 5678 | RO |
| 0x403a | Alarm confirm timestamp | u32 | 0 | 4294967295 | 5678 | RO |
| 0x403b | Alarm confirm timestamp | u32 | 0 | 4294967295 | 5678 | RO |
| 0x403c | Alarm confirm timestamp | u32 | 0 | 4294967295 | 5678 | RO |
| 0x403d | Alarm confirm timestamp | u32 | 0 | 4294967295 | 5678 | RO |
| 0x403e | Alarm confirm timestamp | u32 | 0 | 4294967295 | 5678 | RO |
| 0x403f | Alarm confirm timestamp | u32 | 0 | 4294967295 | 5678 | RO |
| 0x4040 | Alarm confirm timestamp | u32 | 0 | 4294967295 | 5678 | RO |
| 0x4041 | Alarm confirm timestamp | u32 | 0 | 4294967295 | 5678 | RO |
| 0x4042 | Alarm confirm timestamp | u32 | 0 | 4294967295 | 5678 | RO |
| 0x4043 | Alarm confirm timestamp | u32 | 0 | 4294967295 | 5678 | RO |
| 0x4044 | Alarm confirm timestamp | u32 | 0 | 4294967295 | 5678 | RO |
| 0x4045 | Alarm confirm timestamp | u32 | 0 | 4294967295 | 5678 | RO |
| 0x4046 | Alarm confirm timestamp | u32 | 0 | 4294967295 | 5678 | RO |
| 0x4047 | Alarm confirm timestamp | u32 | 0 | 4294967295 | 5678 | RO |
| 0x4048 | Alarm confirm timestamp | u32 | 0 | 4294967295 | 5678 | RO |
| 0x4049 | Alarm confirm timestamp | u32 | 0 | 4294967295 | 5678 | RO |
| 0x404a | Alarm confirm timestamp | u32 | 0 | 4294967295 | 5678 | RO |
| 0x404b | Alarm confirm timestamp | u32 | 0 | 4294967295 | 5678 | RO |

## Kocioł (37 PID, w tym RW: 23)

| PID | Nazwa | Typ | Min | Max | Def | RW |
|---|---|---|---|---|---|---|
| 0x2001 | Boiler temp[dC] | s16 | 0 | 1500 | 0 | RO |
| 0x2002 | Boiler program | u16 | 0 | 3 | 2 | RW |
| 0x2003 | Boiler set manual temp[C] | u16 | 60 | 80 | 65 | RW |
| 0x2004 | Boiler set result temp[C] | u16 | 60 | 150 | 7 | RO |
| 0x2005 | Boiler on/off | u8 | 0 | 1 | 1 | RW |
| 0x200a | Remote boiler 1 temp[dC] | s16 | 0 | 1500 | 0 | RO |
| 0x200b | Remote boiler 2 temp[dC] | s16 | 0 | 1500 | 0 | RO |
| 0x200c | Remote boiler 3 temp[dC] | s16 | 0 | 1500 | 0 | RO |
| 0x200d | Remote boiler 1 requested temp[C] | u16 | 0 | 1535 | 0 | RO |
| 0x200e | Remote boiler 2 requested temp[C] | u16 | 0 | 1535 | 0 | RO |
| 0x200f | Remote boiler 3 requested temp[C] | u16 | 0 | 1535 | 0 | RO |
| 0x216c | Boiler minimal return temperature | u16 | 35 | 75 | 50 | RW |
| 0x216d | Boiler return mixer test | u8 | 0 | 2 | 0 | RW |
| 0x216e | Boiler mixer opening time [s] | u16 | 15 | 360 | 180 | RW |
| 0x2207 | Boiler minimal pump temperature | u16 | 20 | 70 | 45 | RW |
| 0x2208 | Boiler on histeresis | u16 | 0 | 20 | 10 | RW |
| 0x2209 | Boiler schedule monday | u32 | 0 | 16777215 | 507967 | RW |
| 0x220a | Boiler schedule tuesday | u32 | 0 | 16777215 | 507967 | RW |
| 0x220b | Boiler schedule wednesday | u32 | 0 | 16777215 | 131071 | RW |
| 0x220c | Boiler schedule thursday | u32 | 0 | 16777215 | 131071 | RW |
| 0x220d | Boiler schedule friday | u32 | 0 | 16777215 | 131071 | RW |
| 0x220e | Boiler schedule saturday | u32 | 0 | 16777215 | 131071 | RW |
| 0x220f | Boiler schedule sunday | u32 | 0 | 16777215 | 131071 | RW |
| 0x2277 | Boiler pump state | u8 | 0 | 1 | 0 | RO |
| 0x2286 | Boiler pump test | u8 | 0 | 2 | 0 | RW |
| 0x2291 | Boiler off histeresis | u16 | 0 | 20 | 0 | RW |
| 0x299e | Boiler pump work mode | u8 | 0 | 2 | 0 | RW |
| 0x3129 | Boiler min hydraulic pressure [0.1bar] | u8 | 1 | 15 | 1 | RW |
| 0x312a | Boiler max hydraulic pressure [0.1bar] | u8 | 4 | 25 | 20 | RW |
| 0x3333 | Boiler pressure[mbar] | u16 | 0 | 65535 | 0 | RO |
| 0x350a | Return to boiler temperature sensor | u8 | 65280 | 1 | 0 | RW |
| 0x3619 | Statistics - Boiler overheat count | u16 | 0 | 65535 | 5678 | RO |
| 0x3665 | igneTouch boiler short name | u32 | 0 | 4294967295 | 5678 | RO |
| 0x3708 | Boiler pump overrun [min] | u8 | 0 | 120 | 0 | RW |
| 0x370a | Boiler image selector | u8 | 65281 | 3 | 3 | RW |
| 0x371c | Boiler efficiency [d%] | u16 | 0 | 65535 | 0 | RO |
| 0x4000 | Boiler return temp [dC] | s16 | 0 | 1500 | 0 | RO |

## CWU (28 PID, w tym RW: 23)

| PID | Nazwa | Typ | Min | Max | Def | RW |
|---|---|---|---|---|---|---|
| 0x2010 | Hot water 1 comfort temperature | u16 | 537002004 | 70 | 45 | RW |
| 0x2012 | Hot water 1 economical temperature | u16 | 537002004 | 70 | 30 | RW |
| 0x2014 | Hot water 1 program | u8 | 537001984 | 3 | 1 | RW |
| 0x201a | Hot water 1 result temperature | u16 | 537001984 | 500 | 0 | RO |
| 0x201c | Hot water 1 temperature max | u8 | 537002024 | 80 | 70 | RW |
| 0x2106 | Hot water configuration | u8 | 65280 | 1 | 0 | RW |
| 0x2110 | Hot water 1 measured temperature | s16 | 537067420 | 1500 | 0 | RO |
| 0x2111 | Hot water 1 needed temp. [C] | u16 | 0 | 150 | 0 | RO |
| 0x2154 | Hot water 1 schedule monday | u32 | 0 | 16777215 | 4194240 | RW |
| 0x2155 | Hot water 1 schedule tuesday | u32 | 0 | 16777215 | 4194240 | RW |
| 0x2156 | Hot water 1 schedule wednesday | u32 | 0 | 16777215 | 4194240 | RW |
| 0x2157 | Hot water 1 schedule thursday | u32 | 0 | 16777215 | 4194240 | RW |
| 0x2158 | Hot water 1 schedule friday | u32 | 0 | 16777215 | 4194240 | RW |
| 0x2159 | Hot water 1 schedule saturday | u32 | 0 | 16777215 | 4194240 | RW |
| 0x2160 | Hot water 1 schedule sunday | u32 | 0 | 16777215 | 4194240 | RW |
| 0x2210 | Hot water 1 heat now | u8 | 537001984 | 1 | 0 | RW |
| 0x2212 | Hot water 1 histeresis | u16 | 5 | 30 | 5 | RW |
| 0x2214 | Hot water 1 source | u8 | 537001984 | 1 | 0 | RW |
| 0x2216 | Hot water 1 delta source | u8 | 537001986 | 30 | 5 | RW |
| 0x2218 | Hot water 1 delta min temperature | u8 | 537001986 | 20 | 5 | RW |
| 0x2278 | Hot water pump state | u8 | 537001984 | 1 | 0 | RO |
| 0x2296 | HW1 pump test | u8 | 537001984 | 2 | 0 | RW |
| 0x2297 | HW1 anti legionella | u8 | 537001984 | 1 | 0 | RW |
| 0x300d | Hot water priority | u8 | 0 | 1 | 0 | RW |
| 0x3749 | Hot water circular pump state | u8 | 537001984 | 1 | 0 | RO |
| 0x374a | HW1 circular pump test | u8 | 537001984 | 2 | 0 | RW |
| 0x374b | Hot water 1 circular pump fork time | u8 | 537001984 | 10 | 2 | RW |
| 0x374c | Hot water 1 circular pump pause time | u8 | 537001984 | 60 | 10 | RW |

## Magazyn paliwa (28 PID, w tym RW: 21)

| PID | Nazwa | Typ | Min | Max | Def | RW |
|---|---|---|---|---|---|---|
| 0x2124 | Total fuel counter[hg] | u32 | 0 | 4294967295 | 0 | RW |
| 0x2266 | Refueling need request | u8 | 0 | 1 | 0 | RW |
| 0x2292 | Fuel calorific [kWh/kg] | u8 | 20 | 100 | 50 | RW |
| 0x2294 | User fuel counter[kg] | u16 | 0 | 65535 | 0 | RW |
| 0x299a | Incandenscing fuel [%] | u8 | 20 | 50 | 20 | RW |
| 0x3507 | Total fuel counter[kg] | u32 | 0 | 4294967295 | 0 | RW |
| 0x351e | External fuel storage motor 1 test | u8 | 0 | 2 | 0 | RW |
| 0x351f | External fuel storage motor 2 test | u8 | 0 | 2 | 0 | RW |
| 0x3520 | Ext. fuel storage motor 1 transport. time [s] | u16 | 5 | 60 | 30 | RW |
| 0x3521 | Ext. fuel storage time [s] to empty transport. hose | u16 | 0 | 30 | 15 | RW |
| 0x3522 | External fuel storage motor 1 state | u8 | 0 | 1 | 5678 | RO |
| 0x3523 | External fuel storage motor 2 state | u8 | 0 | 1 | 5678 | RO |
| 0x3524 | External fuel storage level sens. state | u8 | 0 | 1 | 5678 | RO |
| 0x3525 | Additional fuel storage | u8 | 65280 | 1 | 0 | RW |
| 0x3526 | Ext. fuel storage motor 1 overrun time [s] | u16 | 3 | 15 | 5 | RW |
| 0x3527 | Ext. fuel storage feeder work time [s] | u16 | 1 | 60 | 10 | RW |
| 0x3528 | Ext. fuel storage feeder pause time [s] | u16 | 0 | 30 | 10 | RW |
| 0x3529 | Ext. fuel storage reserve sensor | u8 | 0 | 1 | 0 | RW |
| 0x352a | Ext. fuel stor. reserve sens. state | u8 | 0 | 1 | 5678 | RO |
| 0x352b | Ext. fuel storage max cycles no. | u8 | 5 | 100 | 15 | RW |
| 0x3600 | Tank capacity [kg] | u16 | 10 | 1500 | 135 | RW |
| 0x3602 | Is fuel reserve | u8 | 0 | 1 | 5678 | RO |
| 0x3603 | Fuel reserve [kg] | u16 | 0 | 100 | 40 | RW |
| 0x3604 | Fuel reserve [kg] | u16 | 0 | 100 | 0 | RW |
| 0x3607 | Reserve sensor state | u8 | 0 | 1 | 5678 | RO |
| 0x3700 | Storage feeder period [s] | u16 | 5 | 180 | 20 | RW |
| 0x3710 | Fuel consumption [Dkg/h] | u16 | 0 | 65535 | 0 | RO |
| 0x3748 | Storage feeder pause in predose[s] | u8 | 65537 | 8 | 2 | RW |

## Alarmy (24 PID, w tym RW: 22)

| PID | Nazwa | Typ | Min | Max | Def | RW |
|---|---|---|---|---|---|---|
| 0x3506 | Sound alarm activation | u8 | 65280 | 1 | 1 | RW |
| 0x4010 | Alarm register | u32 | 0 | 4294967295 | 0 | RW |
| 0x4011 | Alarm register | u32 | 0 | 4294967295 | 0 | RW |
| 0x4012 | Alarm register | u32 | 0 | 4294967295 | 0 | RW |
| 0x4013 | Alarm register | u32 | 0 | 4294967295 | 0 | RW |
| 0x4014 | Alarm register | u32 | 0 | 4294967295 | 0 | RW |
| 0x4015 | Alarm register | u32 | 0 | 4294967295 | 0 | RW |
| 0x4016 | Alarm register | u32 | 0 | 4294967295 | 0 | RW |
| 0x4017 | Alarm register | u32 | 0 | 4294967295 | 0 | RW |
| 0x4018 | Alarm register | u32 | 0 | 4294967295 | 0 | RW |
| 0x4019 | Alarm register | u32 | 0 | 4294967295 | 0 | RW |
| 0x401a | Alarm register | u32 | 0 | 4294967295 | 0 | RW |
| 0x401b | Alarm register | u32 | 0 | 4294967295 | 0 | RW |
| 0x401c | Alarm register | u32 | 0 | 4294967295 | 0 | RW |
| 0x401d | Alarm register | u32 | 0 | 4294967295 | 0 | RW |
| 0x401e | Alarm register | u32 | 0 | 4294967295 | 0 | RW |
| 0x401f | Alarm register | u32 | 0 | 4294967295 | 0 | RW |
| 0x4020 | Alarm register | u32 | 0 | 4294967295 | 0 | RW |
| 0x4021 | Alarm register | u32 | 0 | 4294967295 | 0 | RW |
| 0x4022 | Alarm register | u32 | 0 | 4294967295 | 0 | RW |
| 0x4023 | Alarm register | u32 | 0 | 4294967295 | 0 | RW |
| 0x404c | Alarm next index | u8 | 4294967040 | 19 | 1 | RO |
| 0x404d | Number of alarms | u8 | 4294967040 | 20 | 0 | RO |
| 0x404e | Request reset alarm memory | u8 | 4294967040 | 1 | 0 | RW |

## Solar (17 PID, w tym RW: 9)

| PID | Nazwa | Typ | Min | Max | Def | RW |
|---|---|---|---|---|---|---|
| 0x2101 | Solar power [W] | u16 | 0 | 10000 | 5678 | RO |
| 0x2102 | Solar temperature 2 [C] | s16 | 0 | 1500 | 5678 | RO |
| 0x2103 | Solar temperature 3 [C] | s16 | 0 | 1500 | 5678 | RO |
| 0x2104 | Solar temperature 4 [C] | s16 | 0 | 1500 | 5678 | RO |
| 0x2108 | Solar configuration | u8 | 65280 | 1 | 0 | RW |
| 0x2109 | Solar temperature 1 [C] | s16 | 0 | 1500 | 5678 | RO |
| 0x2116 | Solar flow [l/min] | s16 | 7 | 200 | 40 | RW |
| 0x2122 | Compatibility igneo solar pump state | u32 | 0 | 4294967295 | 5678 | RO |
| 0x3116 | Solar delta on [C] | u8 | 0 | 20 | 3 | RW |
| 0x3117 | Solar delta off [C] | u8 | 0 | 10 | 2 | RW |
| 0x3118 | Solar liquid specific heat [kJ/(kg * C)] | u16 | 15 | 60 | 25 | RW |
| 0x3119 | Solar temperature water max [C] | s16 | 70 | 95 | 70 | RW |
| 0x311a | Solar temperature alarm max[C] | s16 | 90 | 145 | 90 | RW |
| 0x311b | Solar temperature alarm min[C] | s16 | -40 | 0 | -34 | RW |
| 0x311c | Solar pump state | u8 | 65280 | 1 | 5678 | RO |
| 0x311f | Solar pump test | u8 | 65280 | 2 | 0 | RW |
| 0x3120 | Solar status | u8 | 65280 | 1 | 5678 | RO |

## Bufor (14 PID, w tym RW: 6)

| PID | Nazwa | Typ | Min | Max | Def | RW |
|---|---|---|---|---|---|---|
| 0x2107 | Buffer configuration | u8 | 65280 | 1 | 0 | RW |
| 0x2112 | Buffer top measured temperature | s16 | 0 | 1500 | 0 | RO |
| 0x2113 | Buffer bottom measured temperature | s16 | 0 | 1500 | 0 | RO |
| 0x2114 | Buffer top set temperature | u16 | 7 | 80 | 45 | RW |
| 0x2115 | Buffer bottom set temperature | u16 | 7 | 80 | 65 | RW |
| 0x2211 | Buffer needed temp. [°C] | u16 | 0 | 150 | 0 | RO |
| 0x2280 | Buffer top set temperature | u16 | 25 | 80 | 0 | RO |
| 0x2281 | Buffer minimal pump temperature | u8 | 15 | 60 | 25 | RW |
| 0x2282 | Buffer is automatic top temperature | u8 | 0 | 1 | 0 | RW |
| 0x3170 | Buffer pump delta min temperature | u8 | 2 | 20 | 5 | RW |
| 0x3171 | Buffer T1 measured temperature | s16 | -300 | 1500 | 5678 | RO |
| 0x3172 | Buffer T2 measured temperature | s16 | -300 | 1500 | 5678 | RO |
| 0x3173 | Buffer T3 measured temperature | s16 | -300 | 1500 | 5678 | RO |
| 0x3174 | Buffer internal energy [%] | s16 | -100 | 200 | 5678 | RO |

## Kaskada (13 PID, w tym RW: 10)

| PID | Nazwa | Typ | Min | Max | Def | RW |
|---|---|---|---|---|---|---|
| 0x350c | Is this device cascade master | u8 | 65280 | 1 | 0 | RW |
| 0x3511 | Cascade master power level | u8 | 537005057 | 4 | 1 | RW |
| 0x3512 | Cascade slave 1 power level | u8 | 537005057 | 4 | 2 | RW |
| 0x3513 | Cascade slave 2 power level | u8 | 537005057 | 4 | 3 | RW |
| 0x3514 | Cascade slave 3 power level | u8 | 537005057 | 4 | 4 | RW |
| 0x3515 | Cascade minimal energy [%] | u8 | 537005056 | 100 | 50 | RW |
| 0x3516 | Cascade maximal energy [%] | u8 | 537005056 | 100 | 80 | RW |
| 0x3517 | Cascade time to inc power lvel [min] | u8 | 537005056 | 240 | 30 | RW |
| 0x3518 | Cascade time to dec power lvel [min] | u8 | 537005056 | 240 | 30 | RW |
| 0x3519 | Cascade current power lvel | u8 | 537001984 | 255 | 5678 | RO |
| 0x351a | Cascade slaves number | u8 | 537001985 | 3 | 1 | RW |
| 0x351b | Cascade timer to inc power lvel [s] | u16 | 537001984 | 65535 | 5678 | RO |
| 0x351c | Cascade timer to dec power lvel [s] | u16 | 537001984 | 65535 | 5678 | RO |

## Temperatura zewn./czujniki (12 PID, w tym RW: 6)

| PID | Nazwa | Typ | Min | Max | Def | RW |
|---|---|---|---|---|---|---|
| 0x215f | Outside temperature | s16 | -500 | 1000 | 0 | RO |
| 0x3505 | Outside temperature sensor configuration | u8 | 65280 | 2 | 0 | RW |
| 0x350d | Pressure sensor | u8 | 65280 | 1 | 0 | RW |
| 0x3606 | Input IN17 config | u8 | 0 | 2 | 0 | RW |
| 0x3707 | EGT sensor type | u8 | 65280 | 1 | 1 | RW |
| 0x3720 | Outside temp. averaging period [h] | u8 | 0 | 48 | 12 | RW |
| 0x3721 | Outside temperature averaged | s16 | -500 | 1000 | 0 | RO |
| 0x3724 | Out temp. radio sensor batt. volt [mV] | u16 | 0 | 65535 | 5678 | RO |
| 0x3725 | Out temp. radio sensor signal [%] | u8 | 0 | 255 | 5678 | RO |
| 0x372b | Out temp. radio sensor sw. ver. before dot | u8 | 0 | 255 | 5678 | RO |
| 0x372c | Out temp. radio sensor sw. ver. after dot | u8 | 0 | 255 | 5678 | RO |
| 0x3747 | Outside calibration [dC] | s16 | -30 | 30 | 0 | RW |

## Sieć/Internet/WiFi (8 PID, w tym RW: 6)

| PID | Nazwa | Typ | Min | Max | Def | RW |
|---|---|---|---|---|---|---|
| 0x366a | RadioGateway sw. ver. before dot | u8 | 537034752 | 255 | 5678 | RO |
| 0x366b | RadioGateway sw. ver. after dot | u8 | 537034752 | 255 | 5678 | RO |
| 0x3730 | SSID part 1 | u32 | 0 | 4294967295 | 0 | RW |
| 0x3731 | SSID part 2 | u32 | 0 | 4294967295 | 0 | RW |
| 0x3732 | SSID part 3 | u32 | 0 | 4294967295 | 0 | RW |
| 0x3733 | SSID part 4 | u32 | 0 | 4294967295 | 0 | RW |
| 0x3734 | SSID part 5 | u32 | 0 | 4294967295 | 0 | RW |
| 0x3735 | SSID part 6 | u32 | 0 | 4294967295 | 0 | RW |

## Ekran/system (6 PID, w tym RW: 5)

| PID | Nazwa | Typ | Min | Max | Def | RW |
|---|---|---|---|---|---|---|
| 0x0003 | Language | u8 | 0 | 30 | 0 | RW |
| 0x0005 | Default settings request | u8 | 4294967040 | 1 | 1 | RW |
| 0x226a | Brightness threshold | u8 | 5 | 100 | 20 | RW |
| 0x3664 | soft. version | u16 | 0 | 65535 | 2213 | RO |
| 0x3722 | Start settings recovery | u8 | 0 | 1 | 0 | RW |
| 0x3723 | Settings recovered count | u16 | 0 | 65535 | 0 | RW |

## Pompy (4 PID, w tym RW: 4)

| PID | Nazwa | Typ | Min | Max | Def | RW |
|---|---|---|---|---|---|---|
| 0x22f1 | Permament pump | u8 | 65280 | 1 | 0 | RW |
| 0x22f2 | Permament pump | u8 | 65280 | 1 | 0 | RW |
| 0x22f3 | Permament pump | u8 | 65280 | 1 | 0 | RW |
| 0x22f4 | Permament pump | u8 | 65280 | 1 | 0 | RW |
