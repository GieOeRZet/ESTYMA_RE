# Od wyjścia wstecz (automat)

Dla każdego wyjścia i alarmu: logika, która nim steruje, jej parametry (do 3 poziomów wywołań) i funkcje dostarczające dane. To zależność dostępu do danych, nie dowód warunku; warunki są w PSEUDOKOD/ALARMY.

## Wyjścia fizyczne

### Pompa CO1 (test `0x229D`)
- logika: `0x0806E3C4` ch_circuit_control [CO1]
- nastawy: `0x2032` CH comf temp set [dC], `0x2048` CH eco temp set [dC], `0x2064` CH program, `0x2105` Heating configuration, `0x2142` CH mode, `0x2146` Tch set manual [C], `0x2165` Compatibility timestamp, `0x2166` CH res [dC], `0x22A1` Room temp sensor type, `0x22A5` CH sensor use, `0x22B1` CH delta source [C], `0x22BD` Room temp hysteresis [C], `0x22C1` Room sensor cal [C], `0x22C5` CH temp for -20C [C], `0x22C9` CH temp for 0C [C], `0x22CD` CH temp for -20C [C], `0x22D5` CH max temp [C], `0x22D9` CH correction factor [C], `0x22E5` CH temp lowering [C], `0x22E9` Min CH temp for pump [C], `0x22F1` Permament pump, `0x22F9` Tch lowering for energ. consumption reduction, `0x2305` CH room set temp. adjustment [dC], `0x2315` Automatic summer recognition, `0x3505` Outside temperature sensor configuration, `0x400C` CH temp for -10C [C]
- pomiary i stany: `0x2016` Room measured temp, `0x22AD` CH temp calc, `0x2301` CH thermostat state, `0x3721` Outside temperature averaged, `0x3729` Is summer time, `0x4001` CH temp measured, `0x404C` Alarm next index
- dane wejściowe zapisują: `0x0801FEB4` [0x200241E8], `0x0801EBC4` [0x20010420], `0x0806EA96` [T zewn.], `0x0801EBC4` [0x20010448], `0x08072638` [0x20008D1C], `0x0801EBB2` [0x20010470], `0x0806EAC8` [T zewn.], `0x08072066` [CWU]

### Pompa CO2 (test `0x229E`)
- logika: `0x0806E3C4` ch_circuit_control [CO2]
- nastawy: `0x2033` CH comf temp set [dC], `0x2049` CH eco temp set [dC], `0x2065` CH program, `0x2105` Heating configuration, `0x2143` CH mode, `0x2147` Tch set manual [C], `0x2165` Compatibility timestamp, `0x2167` CH res [dC], `0x22A2` Room temp sensor type, `0x22A6` CH sensor use, `0x22B2` CH delta source [C], `0x22BE` Room temp hysteresis [C], `0x22C2` Room sensor cal [C], `0x22C6` CH temp for -20C [C], `0x22CA` CH temp for 0C [C], `0x22CE` CH temp for -20C [C], `0x22D6` CH max temp [C], `0x22DA` CH correction factor [C], `0x22E6` CH temp lowering [C], `0x22EA` Min CH temp for pump [C], `0x22F2` Permament pump, `0x22FA` Tch lowering for energ. consumption reduction, `0x2306` CH room set temp. adjustment [dC], `0x2316` Automatic summer recognition, `0x3505` Outside temperature sensor configuration, `0x400D` CH temp for -10C [C]
- pomiary i stany: `0x2017` Room measured temp, `0x22AE` CH temp calc, `0x2302` CH thermostat state, `0x3721` Outside temperature averaged, `0x3729` Is summer time, `0x4002` CH temp measured, `0x404C` Alarm next index
- dane wejściowe zapisują: `0x0801FEB4` [0x200114CC], `0x0806EA96` [T zewn.], `0x08072638` [0x20008D1C], `0x0801EBC4` [0x20010510], `0x0801EBC4` [0x20010538], `0x0801EBB2` [0x20010470], `0x0806EAC8` [T zewn.], `0x08072066` [CWU]

### Pompa CO3 (test `0x229F`)
- logika: `0x0806E3C4` ch_circuit_control [CO3]
- nastawy: `0x2034` CH comf temp set [dC], `0x204A` CH eco temp set [dC], `0x2066` CH program, `0x2105` Heating configuration, `0x2144` CH mode, `0x2148` Tch set manual [C], `0x2165` Compatibility timestamp, `0x2168` CH res [dC], `0x22A3` Room temp sensor type, `0x22A7` CH sensor use, `0x22B3` CH delta source [C], `0x22BF` Room temp hysteresis [C], `0x22C3` Room sensor cal [C], `0x22C7` CH temp for -20C [C], `0x22CB` CH temp for 0C [C], `0x22CF` CH temp for -20C [C], `0x22D7` CH max temp [C], `0x22DB` CH correction factor [C], `0x22E7` CH temp lowering [C], `0x22EB` Min CH temp for pump [C], `0x22F3` Permament pump, `0x22FB` Tch lowering for energ. consumption reduction, `0x2307` CH room set temp. adjustment [dC], `0x2317` Automatic summer recognition, `0x3505` Outside temperature sensor configuration, `0x400E` CH temp for -10C [C]
- pomiary i stany: `0x2018` Room measured temp, `0x22AF` CH temp calc, `0x2303` CH thermostat state, `0x3721` Outside temperature averaged, `0x3729` Is summer time, `0x4003` CH temp measured, `0x404C` Alarm next index
- dane wejściowe zapisują: `0x0801FEB4` [T zewn.+0x70], `0x0806EA96` [T zewn.], `0x08072638` [0x20008D1C], `0x0801EBC4` [0x200106F0], `0x0801EBC4` [0x20010718], `0x0801EBB2` [0x20010470], `0x0806EAC8` [T zewn.], `0x08072066` [CWU]

### Pompa CO4 (test `0x22A0`)
- logika: `0x0806E3C4` ch_circuit_control [CO4]
- nastawy: `0x2035` CH comf temp set [dC], `0x204B` CH eco temp set [dC], `0x2067` CH program, `0x2105` Heating configuration, `0x2145` CH mode, `0x2149` Tch set manual [C], `0x2165` Compatibility timestamp, `0x2169` CH res [dC], `0x22A4` Room temp sensor type, `0x22A8` CH sensor use, `0x22B4` CH delta source [C], `0x22C0` Room temp hysteresis [C], `0x22C4` Room sensor cal [C], `0x22C8` CH temp for -20C [C], `0x22CC` CH temp for 0C [C], `0x22D0` CH temp for -20C [C], `0x22D8` CH max temp [C], `0x22DC` CH correction factor [C], `0x22E8` CH temp lowering [C], `0x22EC` Min CH temp for pump [C], `0x22F4` Permament pump, `0x22FC` Tch lowering for energ. consumption reduction, `0x2308` CH room set temp. adjustment [dC], `0x2318` Automatic summer recognition, `0x3505` Outside temperature sensor configuration, `0x400F` CH temp for -10C [C]
- pomiary i stany: `0x2019` Room measured temp, `0x22B0` CH temp calc, `0x2304` CH thermostat state, `0x3721` Outside temperature averaged, `0x3729` Is summer time, `0x4004` CH temp measured, `0x404C` Alarm next index
- dane wejściowe zapisują: `0x0801FEB4` [T zewn.+0x88], `0x0806EA96` [T zewn.], `0x08072638` [0x20008D1C], `0x0801EBC4` [0x20010740], `0x0801EBC4` [0x20010768], `0x0801EBB2` [0x20010470], `0x0806EAC8` [T zewn.], `0x08072066` [CWU]

### Mieszacz CO1 (test `0x214A`)
- logika: `0x0806E3C4` ch_circuit_control [CO1]
- nastawy: `0x2032` CH comf temp set [dC], `0x2048` CH eco temp set [dC], `0x2064` CH program, `0x2105` Heating configuration, `0x2142` CH mode, `0x2146` Tch set manual [C], `0x2165` Compatibility timestamp, `0x2166` CH res [dC], `0x22A1` Room temp sensor type, `0x22A5` CH sensor use, `0x22B1` CH delta source [C], `0x22BD` Room temp hysteresis [C], `0x22C1` Room sensor cal [C], `0x22C5` CH temp for -20C [C], `0x22C9` CH temp for 0C [C], `0x22CD` CH temp for -20C [C], `0x22D5` CH max temp [C], `0x22D9` CH correction factor [C], `0x22E5` CH temp lowering [C], `0x22E9` Min CH temp for pump [C], `0x22F1` Permament pump, `0x22F9` Tch lowering for energ. consumption reduction, `0x2305` CH room set temp. adjustment [dC], `0x2315` Automatic summer recognition, `0x3505` Outside temperature sensor configuration, `0x400C` CH temp for -10C [C]
- pomiary i stany: `0x2016` Room measured temp, `0x22AD` CH temp calc, `0x2301` CH thermostat state, `0x3721` Outside temperature averaged, `0x3729` Is summer time, `0x4001` CH temp measured, `0x404C` Alarm next index
- dane wejściowe zapisują: `0x0801FEB4` [0x200241E8], `0x0801EBC4` [0x20010420], `0x0806EA96` [T zewn.], `0x0801EBC4` [0x20010448], `0x08072638` [0x20008D1C], `0x0801EBB2` [0x20010470], `0x0806EAC8` [T zewn.], `0x08072066` [CWU]

### Mieszacz CO2 (test `0x214B`)
- logika: `0x0806E3C4` ch_circuit_control [CO2]
- nastawy: `0x2033` CH comf temp set [dC], `0x2049` CH eco temp set [dC], `0x2065` CH program, `0x2105` Heating configuration, `0x2143` CH mode, `0x2147` Tch set manual [C], `0x2165` Compatibility timestamp, `0x2167` CH res [dC], `0x22A2` Room temp sensor type, `0x22A6` CH sensor use, `0x22B2` CH delta source [C], `0x22BE` Room temp hysteresis [C], `0x22C2` Room sensor cal [C], `0x22C6` CH temp for -20C [C], `0x22CA` CH temp for 0C [C], `0x22CE` CH temp for -20C [C], `0x22D6` CH max temp [C], `0x22DA` CH correction factor [C], `0x22E6` CH temp lowering [C], `0x22EA` Min CH temp for pump [C], `0x22F2` Permament pump, `0x22FA` Tch lowering for energ. consumption reduction, `0x2306` CH room set temp. adjustment [dC], `0x2316` Automatic summer recognition, `0x3505` Outside temperature sensor configuration, `0x400D` CH temp for -10C [C]
- pomiary i stany: `0x2017` Room measured temp, `0x22AE` CH temp calc, `0x2302` CH thermostat state, `0x3721` Outside temperature averaged, `0x3729` Is summer time, `0x4002` CH temp measured, `0x404C` Alarm next index
- dane wejściowe zapisują: `0x0801FEB4` [0x200114CC], `0x0806EA96` [T zewn.], `0x08072638` [0x20008D1C], `0x0801EBC4` [0x20010510], `0x0801EBC4` [0x20010538], `0x0801EBB2` [0x20010470], `0x0806EAC8` [T zewn.], `0x08072066` [CWU]

### Mieszacz CO3 (test `0x214C`)
- logika: `0x0806E3C4` ch_circuit_control [CO3]
- nastawy: `0x2034` CH comf temp set [dC], `0x204A` CH eco temp set [dC], `0x2066` CH program, `0x2105` Heating configuration, `0x2144` CH mode, `0x2148` Tch set manual [C], `0x2165` Compatibility timestamp, `0x2168` CH res [dC], `0x22A3` Room temp sensor type, `0x22A7` CH sensor use, `0x22B3` CH delta source [C], `0x22BF` Room temp hysteresis [C], `0x22C3` Room sensor cal [C], `0x22C7` CH temp for -20C [C], `0x22CB` CH temp for 0C [C], `0x22CF` CH temp for -20C [C], `0x22D7` CH max temp [C], `0x22DB` CH correction factor [C], `0x22E7` CH temp lowering [C], `0x22EB` Min CH temp for pump [C], `0x22F3` Permament pump, `0x22FB` Tch lowering for energ. consumption reduction, `0x2307` CH room set temp. adjustment [dC], `0x2317` Automatic summer recognition, `0x3505` Outside temperature sensor configuration, `0x400E` CH temp for -10C [C]
- pomiary i stany: `0x2018` Room measured temp, `0x22AF` CH temp calc, `0x2303` CH thermostat state, `0x3721` Outside temperature averaged, `0x3729` Is summer time, `0x4003` CH temp measured, `0x404C` Alarm next index
- dane wejściowe zapisują: `0x0801FEB4` [T zewn.+0x70], `0x0806EA96` [T zewn.], `0x08072638` [0x20008D1C], `0x0801EBC4` [0x200106F0], `0x0801EBC4` [0x20010718], `0x0801EBB2` [0x20010470], `0x0806EAC8` [T zewn.], `0x08072066` [CWU]

### Mieszacz CO4 (test `0x214D`)
- logika: `0x0806E3C4` ch_circuit_control [CO4]
- nastawy: `0x2035` CH comf temp set [dC], `0x204B` CH eco temp set [dC], `0x2067` CH program, `0x2105` Heating configuration, `0x2145` CH mode, `0x2149` Tch set manual [C], `0x2165` Compatibility timestamp, `0x2169` CH res [dC], `0x22A4` Room temp sensor type, `0x22A8` CH sensor use, `0x22B4` CH delta source [C], `0x22C0` Room temp hysteresis [C], `0x22C4` Room sensor cal [C], `0x22C8` CH temp for -20C [C], `0x22CC` CH temp for 0C [C], `0x22D0` CH temp for -20C [C], `0x22D8` CH max temp [C], `0x22DC` CH correction factor [C], `0x22E8` CH temp lowering [C], `0x22EC` Min CH temp for pump [C], `0x22F4` Permament pump, `0x22FC` Tch lowering for energ. consumption reduction, `0x2308` CH room set temp. adjustment [dC], `0x2318` Automatic summer recognition, `0x3505` Outside temperature sensor configuration, `0x400F` CH temp for -10C [C]
- pomiary i stany: `0x2019` Room measured temp, `0x22B0` CH temp calc, `0x2304` CH thermostat state, `0x3721` Outside temperature averaged, `0x3729` Is summer time, `0x4004` CH temp measured, `0x404C` Alarm next index
- dane wejściowe zapisują: `0x0801FEB4` [T zewn.+0x88], `0x0806EA96` [T zewn.], `0x08072638` [0x20008D1C], `0x0801EBC4` [0x20010740], `0x0801EBC4` [0x20010768], `0x0801EBB2` [0x20010470], `0x0806EAC8` [T zewn.], `0x08072066` [CWU]

### Mieszacz powrotu (test `0x216D`)
- logika: `0x08068A68` boiler_main_tick [kocioł]
- nastawy: `0x2002` Boiler program, `0x2005` Boiler on/off, `0x2165` Compatibility timestamp, `0x216B` Exchanger silence mode, `0x216C` Boiler minimal return temperature, `0x2207` Boiler minimal pump temperature, `0x2208` Boiler on histeresis, `0x2268` exh. fan char. 1, `0x226E` exh. fan char. 2, `0x226F` exh. fan char. 3, `0x2270` Min power, `0x2271` Max power, `0x2275` exh. fan char. 4, `0x227A` exh. fan char. 5, `0x2291` Boiler off histeresis, `0x299E` Boiler pump work mode, `0x3121` Exchanger cleaning duration [s], `0x3122` Exchanger cleaning interval [min], `0x3123` , `0x3124` , `0x3129` Boiler min hydraulic pressure [0.1bar], `0x312A` Boiler max hydraulic pressure [0.1bar], `0x3507` Total fuel counter[kg], `0x3508` Silence hours from, `0x3509` Silence hours to, `0x350A` Return to boiler temperature sensor, `0x350D` Pressure sensor, `0x3708` Boiler pump overrun [min], `0x3750` Sweep mode
- pomiary i stany: `0x2001` Boiler temp[dC], `0x2004` Boiler set result temp[C], `0x2006` Burner external permission, `0x216A` Exchanger cleaning request, `0x2277` Boiler pump state, `0x3125` , `0x3126` , `0x3127` Clean burner monit period [kg], `0x3128` Clean exchanger monit period [kg], `0x3333` Boiler pressure[mbar], `0x4000` Boiler return temp [dC], `0x4005` Burner power [%], `0x4006` Power regulator [%], `0x4007` Blower power [%], `0x4008` Burning type active, `0x404C` Alarm next index
- dane wejściowe zapisują: `0x08063B42` [palnik], `0x080634FE` burner_fireup [palnik], `0x080636D2` [palnik], `0x080631C6` [palnik], `0x080630D4` [palnik], `0x08063174` [palnik], `0x08063026` [palnik], `0x08063C04` burner_work_cycle [palnik]

### Pompa CWU (test `0x2296`)
- logika: `0x08071D38` [CWU]
- nastawy: `0x2010` Hot water 1 comfort temperature, `0x2012` Hot water 1 economical temperature, `0x2014` Hot water 1 program, `0x201C` Hot water 1 temperature max, `0x2106` Hot water configuration, `0x2165` Compatibility timestamp, `0x2210` Hot water 1 heat now, `0x2212` Hot water 1 histeresis, `0x2214` Hot water 1 source, `0x2216` Hot water 1 delta source, `0x2218` Hot water 1 delta min temperature, `0x2297` HW1 anti legionella, `0x300D` Hot water priority, `0x374B` Hot water 1 circular pump fork time, `0x374C` Hot water 1 circular pump pause time
- pomiary i stany: `0x201A` Hot water 1 result temperature, `0x2110` Hot water 1 measured temperature, `0x3729` Is summer time, `0x404C` Alarm next index
- dane wejściowe zapisują: `0x08072638` [0x20008D1C], `0x0801EBC4` [0x20010498], `0x080285AC` [konfiguracja], `0x08024F98` [alarmy], `0x0802837C` [konfiguracja], `0x0806EAC8` [T zewn.], `0x080247C8` [–], `0x080247C8` [T zewn.+0xC0]

### Pompa cyrkulacji CWU (test `0x374A`)
- logika: `0x08071D38` [CWU]
- nastawy: `0x2010` Hot water 1 comfort temperature, `0x2012` Hot water 1 economical temperature, `0x2014` Hot water 1 program, `0x201C` Hot water 1 temperature max, `0x2106` Hot water configuration, `0x2165` Compatibility timestamp, `0x2210` Hot water 1 heat now, `0x2212` Hot water 1 histeresis, `0x2214` Hot water 1 source, `0x2216` Hot water 1 delta source, `0x2218` Hot water 1 delta min temperature, `0x2297` HW1 anti legionella, `0x300D` Hot water priority, `0x374B` Hot water 1 circular pump fork time, `0x374C` Hot water 1 circular pump pause time
- pomiary i stany: `0x201A` Hot water 1 result temperature, `0x2110` Hot water 1 measured temperature, `0x3729` Is summer time, `0x404C` Alarm next index
- dane wejściowe zapisują: `0x08072638` [0x20008D1C], `0x0801EBC4` [0x20010498], `0x080285AC` [konfiguracja], `0x08024F98` [alarmy], `0x0802837C` [konfiguracja], `0x0806EAC8` [T zewn.], `0x080247C8` [–], `0x080247C8` [T zewn.+0xC0]

### Pompa kotła (test `0x2286`)
- logika: `0x08068A68` boiler_main_tick [kocioł]
- nastawy: `0x2002` Boiler program, `0x2005` Boiler on/off, `0x2165` Compatibility timestamp, `0x216B` Exchanger silence mode, `0x216C` Boiler minimal return temperature, `0x2207` Boiler minimal pump temperature, `0x2208` Boiler on histeresis, `0x2268` exh. fan char. 1, `0x226E` exh. fan char. 2, `0x226F` exh. fan char. 3, `0x2270` Min power, `0x2271` Max power, `0x2275` exh. fan char. 4, `0x227A` exh. fan char. 5, `0x2291` Boiler off histeresis, `0x299E` Boiler pump work mode, `0x3121` Exchanger cleaning duration [s], `0x3122` Exchanger cleaning interval [min], `0x3123` , `0x3124` , `0x3129` Boiler min hydraulic pressure [0.1bar], `0x312A` Boiler max hydraulic pressure [0.1bar], `0x3507` Total fuel counter[kg], `0x3508` Silence hours from, `0x3509` Silence hours to, `0x350A` Return to boiler temperature sensor, `0x350D` Pressure sensor, `0x3708` Boiler pump overrun [min], `0x3750` Sweep mode
- pomiary i stany: `0x2001` Boiler temp[dC], `0x2004` Boiler set result temp[C], `0x2006` Burner external permission, `0x216A` Exchanger cleaning request, `0x2277` Boiler pump state, `0x3125` , `0x3126` , `0x3127` Clean burner monit period [kg], `0x3128` Clean exchanger monit period [kg], `0x3333` Boiler pressure[mbar], `0x4000` Boiler return temp [dC], `0x4005` Burner power [%], `0x4006` Power regulator [%], `0x4007` Blower power [%], `0x4008` Burning type active, `0x404C` Alarm next index
- dane wejściowe zapisują: `0x08063B42` [palnik], `0x080634FE` burner_fireup [palnik], `0x080636D2` [palnik], `0x080631C6` [palnik], `0x080630D4` [palnik], `0x08063174` [palnik], `0x08063026` [palnik], `0x08063C04` burner_work_cycle [palnik]

### Pompa solarna (test `0x311F`)
- logika: `0x08073798` [solar]
- nastawy: `0x2108` Solar configuration, `0x2116` Solar flow [l/min], `0x2165` Compatibility timestamp, `0x3116` Solar delta on [C], `0x3117` Solar delta off [C], `0x3118` Solar liquid specific heat [kJ/(kg * C)], `0x3119` Solar temperature water max [C], `0x311A` Solar temperature alarm max[C], `0x311B` Solar temperature alarm min[C]
- pomiary i stany: `0x2102` Solar temperature 2 [C], `0x2103` Solar temperature 3 [C], `0x2109` Solar temperature 1 [C], `0x3120` Solar status, `0x404C` Alarm next index
- dane wejściowe zapisują: `0x0801EBC4` [0x20010888], `0x0801EBC4` [0x200108B0], `0x0801EBC4` [0x20010838], `0x0801EBC4` [0x20010860], `0x08024F98` [alarmy], `0x08072638` [0x20008D1C], `0x0806967C` [solar+0x24], `0x0802837C` [konfiguracja]

### Ruszt (test `0x2279`)
- logika: `0x0806426C` [palnik+0xB4]
- nastawy: `0x228B` Grate full move time [s]
- pomiary i stany: –
- dane wejściowe zapisują: `0x0806441E` [palnik+0xB4], `0x0806424C` [palnik+0xB4], `0x080280FC` [palnik+0xC4], `0x08064232` [palnik+0xB4]

### Zapalarka (test `0x2284`)
- logika: `0x08062E36` [palnik]
- nastawy: `0x2284` Igniter test, `0x299F` Burning type, `0x374D` Burner plug disc. possible
- pomiary i stany: `0x2253` Burner igniter
- dane wejściowe zapisują: `0x0801DABA` [0x20024200], `0x0801E878` [0x20023F54], `0x08062B0C` burner_tick [palnik], `0x08025310` [0x20024057], `0x08025310` [0x20024058], `0x08025310` [0x20024059], `0x080634FE` burner_fireup [palnik], `0x08063CCA` burner_outputs_reset [palnik]

### Dmuchawa (test `0x2283`)
- logika: `0x080282A4` [konfiguracja], `0x08062B0C` burner_tick [palnik]
- nastawy: `0x2005` Boiler on/off, `0x2123` Lambda module presence, `0x214E` Oxygen for 30% of power [%], `0x2151` Grate silence mode, `0x2152` Oxygen for 100% of power [%], `0x2153` Burner inertia [min], `0x2165` Compatibility timestamp, `0x218A` Is grate cleaning on, `0x2256` Pellet predose [s], `0x2257` Max Feeding [s], `0x2258` Grate cleaning number, `0x2266` Refueling need request, `0x226B` Burning off time [min], `0x2270` Min power, `0x2271` Max power, `0x2272` Feeder rate [dkg/h], `0x2273` Burner blower corretion, `0x2284` Igniter test, `0x2289` Blower power during fire up, `0x2290` Incandescing time [min], `0x2292` Fuel calorific [kWh/kg], `0x2294` User fuel counter[kg], `0x2295` Burner feeder test, `0x22A1` Room temp sensor type, `0x22A2` Room temp sensor type, `0x22A3` Room temp sensor type, `0x22A4` Room temp sensor type, `0x2999` Burner max continuous work time [h], `0x299A` Incandenscing fuel [%], `0x299F` Burning type, `0x3000` Modulation blower power on wood [%], `0x3001` Start burning wood, `0x3003` Grate move in modulation [0.1s], `0x3005` Fireup blower power on wood [%], `0x3006` Incandescing blower power on wood [%], `0x3007` Pause blower power on wood [%], `0x300B` Stop burning wood, `0x300C` Blower power in burning off [%], `0x3507` Total fuel counter[kg], `0x3508` Silence hours from, `0x3509` Silence hours to, `0x3601` How much fuel left in tank [kg], `0x3605` Lambda oxygen control, `0x3606` Input IN17 config, `0x362B` Airflow meter, `0x3700` Storage feeder period [s], `0x3704` Blower power in incandescing [%], `0x370B` Burner feeder % of stor. feeder, `0x370C` Min fire up time [min], `0x370D` Igniter preheat time [s], `0x370F` Burning off burner feeder work time [s], `0x3715` Burner pause time [min], `0x3716` Burner pause power [%], `0x3717` Burner pause blower power [%], `0x3720` Outside temp. averaging period [h], `0x374D` Burner plug disc. possible
- pomiary i stany: `0x2253` Burner igniter, `0x2260` Burner storage feeder work time during refuling [s], `0x226C` Burner feeder temperature [dC], `0x226D` Burner storage feeding time [dS], `0x3712` Blower type, `0x371D` Oxygen target [0.1%], `0x4005` Burner power [%], `0x4008` Burning type active, `0x404C` Alarm next index
- dane wejściowe zapisują: `0x08064010` [palnik+0x8], `0x08028F18` [–], `0x0806426C` [palnik+0xB4], `0x0801DABA` [0x20024200], `0x08073E10` [0x200242C0], `0x0801EBC4` [0x200104E8], `0x08020924` flame_detector_update [0x20014428], `0x080209BE` [0x20014448]

### Wentylator spalin (test `0x2293`)
- logika: `0x080258D8` blower_output_ramp [regulator mocy+0x5C]
- nastawy: `0x2293` Exhaust fan test, `0x2298` Exhaust fan test power
- pomiary i stany: `0x228C` Exhaust fan power
- dane wejściowe zapisują: `0x0801DABA` [0x20010F88], `0x08063CCA` burner_outputs_reset [palnik], `0x080630D4` [palnik], `0x080631C6` [palnik], `0x08068A68` boiler_main_tick [kocioł], `0x08063174` [palnik], `0x08063026` [palnik]

### Podajnik palnika (test `0x2295`)
- logika: `0x080282A4` [konfiguracja]
- nastawy: `0x2005` Boiler on/off, `0x2270` Min power, `0x2271` Max power, `0x22A1` Room temp sensor type, `0x22A2` Room temp sensor type, `0x22A3` Room temp sensor type, `0x22A4` Room temp sensor type, `0x299F` Burning type, `0x3001` Start burning wood, `0x3005` Fireup blower power on wood [%], `0x300B` Stop burning wood, `0x3606` Input IN17 config, `0x3720` Outside temp. averaging period [h]
- pomiary i stany: `0x3712` Blower type
- dane wejściowe zapisują: `0x08062B0C` burner_tick [palnik], `0x08063FC2` [palnik], `0x080634FE` burner_fireup [palnik], `0x080636D2` [palnik], `0x080630D4` [palnik], `0x08063174` [palnik], `0x08063026` [palnik], `0x08068A68` boiler_main_tick [kocioł]

### Podajnik zasobnika (test `0x2259`)
- logika: `0x08062B0C` burner_tick [palnik]
- nastawy: `0x2123` Lambda module presence, `0x214E` Oxygen for 30% of power [%], `0x2151` Grate silence mode, `0x2152` Oxygen for 100% of power [%], `0x2153` Burner inertia [min], `0x2165` Compatibility timestamp, `0x218A` Is grate cleaning on, `0x2256` Pellet predose [s], `0x2257` Max Feeding [s], `0x2258` Grate cleaning number, `0x2266` Refueling need request, `0x226B` Burning off time [min], `0x2272` Feeder rate [dkg/h], `0x2273` Burner blower corretion, `0x2284` Igniter test, `0x2289` Blower power during fire up, `0x2290` Incandescing time [min], `0x2292` Fuel calorific [kWh/kg], `0x2294` User fuel counter[kg], `0x2295` Burner feeder test, `0x2999` Burner max continuous work time [h], `0x299A` Incandenscing fuel [%], `0x299F` Burning type, `0x3000` Modulation blower power on wood [%], `0x3003` Grate move in modulation [0.1s], `0x3005` Fireup blower power on wood [%], `0x3006` Incandescing blower power on wood [%], `0x3007` Pause blower power on wood [%], `0x300B` Stop burning wood, `0x300C` Blower power in burning off [%], `0x3507` Total fuel counter[kg], `0x3508` Silence hours from, `0x3509` Silence hours to, `0x3601` How much fuel left in tank [kg], `0x3605` Lambda oxygen control, `0x362B` Airflow meter, `0x3700` Storage feeder period [s], `0x3704` Blower power in incandescing [%], `0x370B` Burner feeder % of stor. feeder, `0x370C` Min fire up time [min], `0x370D` Igniter preheat time [s], `0x370F` Burning off burner feeder work time [s], `0x3715` Burner pause time [min], `0x3716` Burner pause power [%], `0x3717` Burner pause blower power [%], `0x374D` Burner plug disc. possible
- pomiary i stany: `0x2253` Burner igniter, `0x2260` Burner storage feeder work time during refuling [s], `0x226C` Burner feeder temperature [dC], `0x226D` Burner storage feeding time [dS], `0x371D` Oxygen target [0.1%], `0x4005` Burner power [%], `0x4008` Burning type active, `0x404C` Alarm next index
- dane wejściowe zapisują: `0x08064010` [palnik+0x8], `0x08028F18` [–], `0x0806426C` [palnik+0xB4], `0x0801DABA` [0x20024200], `0x08073E10` [0x200242C0], `0x0801EBC4` [0x200104E8], `0x08063F88` burner_state_save_load [palnik], `0x08020924` flame_detector_update [0x20014428]

### Czyszczenie wymiennika (test `0x2285`)
- logika: `0x08068A68` boiler_main_tick [kocioł]
- nastawy: `0x2002` Boiler program, `0x2005` Boiler on/off, `0x2165` Compatibility timestamp, `0x216B` Exchanger silence mode, `0x216C` Boiler minimal return temperature, `0x2207` Boiler minimal pump temperature, `0x2208` Boiler on histeresis, `0x2268` exh. fan char. 1, `0x226E` exh. fan char. 2, `0x226F` exh. fan char. 3, `0x2270` Min power, `0x2271` Max power, `0x2275` exh. fan char. 4, `0x227A` exh. fan char. 5, `0x2291` Boiler off histeresis, `0x299E` Boiler pump work mode, `0x3121` Exchanger cleaning duration [s], `0x3122` Exchanger cleaning interval [min], `0x3123` , `0x3124` , `0x3129` Boiler min hydraulic pressure [0.1bar], `0x312A` Boiler max hydraulic pressure [0.1bar], `0x3507` Total fuel counter[kg], `0x3508` Silence hours from, `0x3509` Silence hours to, `0x350A` Return to boiler temperature sensor, `0x350D` Pressure sensor, `0x3708` Boiler pump overrun [min], `0x3750` Sweep mode
- pomiary i stany: `0x2001` Boiler temp[dC], `0x2004` Boiler set result temp[C], `0x2006` Burner external permission, `0x216A` Exchanger cleaning request, `0x2277` Boiler pump state, `0x3125` , `0x3126` , `0x3127` Clean burner monit period [kg], `0x3128` Clean exchanger monit period [kg], `0x3333` Boiler pressure[mbar], `0x4000` Boiler return temp [dC], `0x4005` Burner power [%], `0x4006` Power regulator [%], `0x4007` Blower power [%], `0x4008` Burning type active, `0x404C` Alarm next index
- dane wejściowe zapisują: `0x08063B42` [palnik], `0x080634FE` burner_fireup [palnik], `0x080636D2` [palnik], `0x080631C6` [palnik], `0x080630D4` [palnik], `0x08063174` [palnik], `0x08063026` [palnik], `0x08063C04` burner_work_cycle [palnik]

### Magazyn: silnik 1 (test `0x351E`)
- logika: `0x08075630` [0x20024504], `0x080756D4` [0x20024504]
- nastawy: `0x3520` Ext. fuel storage motor 1 transport. time [s], `0x3521` Ext. fuel storage time [s] to empty transport. hose, `0x3526` Ext. fuel storage motor 1 overrun time [s]
- pomiary i stany: –
- dane wejściowe zapisują: `0x080756C0` [0x20024504]

### Magazyn: silnik 2 (test `0x351F`)
- logika: `0x0807439C` [solar+0x64]
- nastawy: `0x3527` Ext. fuel storage feeder work time [s], `0x3528` Ext. fuel storage feeder pause time [s]
- pomiary i stany: –
- dane wejściowe zapisują: –

## Kanał wejściowy → parametr

Kod pobiera wartość czujnika funkcją `getter(kanał, &parametr)`. Dla `0x0801EBA0`/`0x0801EBB2` (kod przeczytany): gdy moduł jest obecny ([kanał+0x20]+0xA = 0), wartość trafia do parametru, a funkcja zwraca status [kanał+0x1E]; gdy modułu nie ma, parametr się nie zmienia, a status = 3.

| obiekt kanału | getter | parametr |
|---|---|---|
| `0x200103F8` | `0x0801EBA0` wartość (+8) | `0x2001` Boiler temp[dC] |
| `0x20010420` | `0x0801EBA0` wartość (+8) | `0x4001` CH temp measured |
| `0x20010470` | `0x0801EBA0` wartość (+8) | `0x215F` Outside temperature |
| `0x20010470` | `0x0801EBB2` średnia (+0xC) | `0x3721` Outside temperature averaged |
| `0x20010498` | `0x0801EBA0` wartość (+8) | `0x2110` Hot water 1 measured temperature |
| `0x200104C0` | `0x0801EBA0` wartość (+8) | `0x4000` Boiler return temp [dC] |
| `0x200104E8` | `0x0801EBA0` wartość (+8) | `0x226C` Burner feeder temperature [dC] |
| `0x20010510` | `0x0801EBA0` wartość (+8) | `0x4002` CH temp measured |
| `0x20010678` | `0x0801EF3E` ciśnienie | `0x3333` Boiler pressure[mbar] |
| `0x200106F0` | `0x0801EBA0` wartość (+8) | `0x4003` CH temp measured |
| `0x20010740` | `0x0801EBA0` wartość (+8) | `0x4004` CH temp measured |
| `0x200107C0` | `0x0801EBA0` wartość (+8) | `0x2112` Buffer top measured temperature |
| `0x200107E8` | `0x0801EBA0` wartość (+8) | `0x2113` Buffer bottom measured temperature |
| `0x20010838` | `0x0801EBA0` wartość (+8) | `0x2109` Solar temperature 1 [C] |
| `0x20010860` | `0x0801EBA0` wartość (+8) | `0x2102` Solar temperature 2 [C] |
| `0x20010888` | `0x0801EBA0` wartość (+8) | `0x2103` Solar temperature 3 [C] |
| `0x200108B0` | `0x0801EBA0` wartość (+8) | `0x2104` Solar temperature 4 [C] |
| `0x200108D8` | `0x0801EBA0` wartość (+8) | `0x3171` Buffer T1 measured temperature |
| `0x20010900` | `0x0801EBA0` wartość (+8) | `0x3172` Buffer T2 measured temperature |
| `0x20010928` | `0x0801EBA0` wartość (+8) | `0x3173` Buffer T3 measured temperature |

## Alarmy

### Alarm 1 Uszkodzenie czujnika kotła
- logika: `0x08068FE4` [kocioł]
- nastawy: `0x2165` Compatibility timestamp, `0x350A` Return to boiler temperature sensor
- pomiary i stany: `0x4008` Burning type active, `0x404C` Alarm next index
- dane wejściowe zapisują: `0x0801EF4E` [0x20010678], `0x0801EBC4` [0x200103F8], `0x0801EBC4` [0x200104C0], `0x0801ECB8` [0x20010654], `0x08024F98` [alarmy], `0x08063FC2` [palnik], `0x08062B0C` burner_tick [palnik], `0x08072638` [0x20008D1C]

### Alarm 2 Przegrzanie kotła
- logika: `0x08068A68` boiler_main_tick [kocioł]
- nastawy: `0x2002` Boiler program, `0x2005` Boiler on/off, `0x2165` Compatibility timestamp, `0x216B` Exchanger silence mode, `0x216C` Boiler minimal return temperature, `0x2207` Boiler minimal pump temperature, `0x2208` Boiler on histeresis, `0x2268` exh. fan char. 1, `0x226E` exh. fan char. 2, `0x226F` exh. fan char. 3, `0x2270` Min power, `0x2271` Max power, `0x2275` exh. fan char. 4, `0x227A` exh. fan char. 5, `0x2291` Boiler off histeresis, `0x299E` Boiler pump work mode, `0x3121` Exchanger cleaning duration [s], `0x3122` Exchanger cleaning interval [min], `0x3123` , `0x3124` , `0x3129` Boiler min hydraulic pressure [0.1bar], `0x312A` Boiler max hydraulic pressure [0.1bar], `0x3507` Total fuel counter[kg], `0x3508` Silence hours from, `0x3509` Silence hours to, `0x350A` Return to boiler temperature sensor, `0x350D` Pressure sensor, `0x3708` Boiler pump overrun [min], `0x3750` Sweep mode
- pomiary i stany: `0x2001` Boiler temp[dC], `0x2004` Boiler set result temp[C], `0x2006` Burner external permission, `0x216A` Exchanger cleaning request, `0x2277` Boiler pump state, `0x3125` , `0x3126` , `0x3127` Clean burner monit period [kg], `0x3128` Clean exchanger monit period [kg], `0x3333` Boiler pressure[mbar], `0x4000` Boiler return temp [dC], `0x4005` Burner power [%], `0x4006` Power regulator [%], `0x4007` Blower power [%], `0x4008` Burning type active, `0x404C` Alarm next index
- dane wejściowe zapisują: `0x08063B42` [palnik], `0x080634FE` burner_fireup [palnik], `0x080636D2` [palnik], `0x080631C6` [palnik], `0x080630D4` [palnik], `0x08063174` [palnik], `0x08063026` [palnik], `0x08063C04` burner_work_cycle [palnik]

### Alarm 3 Uszkodzenie czujnika powrotu
- logika: `0x08068FE4` [kocioł]
- nastawy: `0x2165` Compatibility timestamp, `0x350A` Return to boiler temperature sensor
- pomiary i stany: `0x4008` Burning type active, `0x404C` Alarm next index
- dane wejściowe zapisują: `0x0801EF4E` [0x20010678], `0x0801EBC4` [0x200103F8], `0x0801EBC4` [0x200104C0], `0x0801ECB8` [0x20010654], `0x08024F98` [alarmy], `0x08063FC2` [palnik], `0x08062B0C` burner_tick [palnik], `0x08072638` [0x20008D1C]

### Alarm 4 Uszkodzenie czujnika palnika/podajnika
- logika: `0x08062E76` [palnik]
- nastawy: `0x2165` Compatibility timestamp, `0x299F` Burning type, `0x374D` Burner plug disc. possible
- pomiary i stany: `0x226C` Burner feeder temperature [dC], `0x404C` Alarm next index
- dane wejściowe zapisują: `0x0801EBC4` [0x200104E8], `0x08072638` [0x20008D1C], `0x08024F98` [alarmy], `0x08062B0C` burner_tick [palnik], `0x0801E878` [0x20023F54]

### Alarm 5 STB
- logika: `0x08068FE4` [kocioł]
- nastawy: `0x2165` Compatibility timestamp, `0x350A` Return to boiler temperature sensor
- pomiary i stany: `0x4008` Burning type active, `0x404C` Alarm next index
- dane wejściowe zapisują: `0x0801EF4E` [0x20010678], `0x0801EBC4` [0x200103F8], `0x0801EBC4` [0x200104C0], `0x0801ECB8` [0x20010654], `0x08024F98` [alarmy], `0x08063FC2` [palnik], `0x08062B0C` burner_tick [palnik], `0x08072638` [0x20008D1C]

### Alarm 6 Przegrzanie palnika/podajnika
- logika: `0x08062E76` [palnik]
- nastawy: `0x2165` Compatibility timestamp, `0x299F` Burning type, `0x374D` Burner plug disc. possible
- pomiary i stany: `0x226C` Burner feeder temperature [dC], `0x404C` Alarm next index
- dane wejściowe zapisują: `0x0801EBC4` [0x200104E8], `0x08072638` [0x20008D1C], `0x08024F98` [alarmy], `0x08062B0C` burner_tick [palnik], `0x0801E878` [0x20023F54]

### Alarm 30 Uszkodzenie czujnika CWU
- logika: `0x08071DD4` [CWU]
- nastawy: `0x2106` Hot water configuration, `0x2165` Compatibility timestamp
- pomiary i stany: `0x404C` Alarm next index
- dane wejściowe zapisują: `0x0801EBC4` [0x20010498], `0x08072638` [0x20008D1C], `0x08024F98` [alarmy], `0x0802837C` [konfiguracja], `0x0801E878` [0x20023F54]

### Alarm 31 Uszkodzenie czujnika buffora góra
- logika: `0x080266B8` buffer_update_temps [bufor]
- nastawy: `0x2107` Buffer configuration, `0x2165` Compatibility timestamp
- pomiary i stany: `0x404C` Alarm next index
- dane wejściowe zapisują: `0x0801EBC4` [0x200107E8], `0x0801EBC4` [0x20010900], `0x0801EBC4` [0x20010928], `0x0801EBC4` [0x200107C0], `0x0801EBC4` [0x200108D8], `0x08024F98` [alarmy], `0x08072638` [0x20008D1C], `0x0802837C` [konfiguracja]

### Alarm 32 Uszkodzenie czujnika buffora dół
- logika: `0x080266B8` buffer_update_temps [bufor]
- nastawy: `0x2107` Buffer configuration, `0x2165` Compatibility timestamp
- pomiary i stany: `0x404C` Alarm next index
- dane wejściowe zapisują: `0x0801EBC4` [0x200107E8], `0x0801EBC4` [0x20010900], `0x0801EBC4` [0x20010928], `0x0801EBC4` [0x200107C0], `0x0801EBC4` [0x200108D8], `0x08024F98` [alarmy], `0x08072638` [0x20008D1C], `0x0802837C` [konfiguracja]

### Alarm 36 Uszkodzenie czujnika temp. zewnętrznej
- logika: `0x080286AE` [konfiguracja]
- nastawy: `0x2165` Compatibility timestamp, `0x3505` Outside temperature sensor configuration
- pomiary i stany: `0x404C` Alarm next index
- dane wejściowe zapisują: `0x0801EBC4` [0x20010470], `0x08072638` [0x20008D1C], `0x08024F98` [alarmy], `0x0801E878` [0x20023F54]

### Alarm 40 Uszkodzenie czujnika kolektora solarnego
- logika: `0x08073898` [solar]
- nastawy: `0x2108` Solar configuration, `0x2165` Compatibility timestamp
- pomiary i stany: `0x404C` Alarm next index
- dane wejściowe zapisują: `0x0801EBC4` [0x20010888], `0x0801EBC4` [0x200108B0], `0x0801EBC4` [0x20010838], `0x0801EBC4` [0x20010860], `0x08024F98` [alarmy], `0x08072638` [0x20008D1C], `0x0802837C` [konfiguracja], `0x0801E878` [0x20021A40]

### Alarm 41 Uszkodzenie czujnika zbiornika solarnego
- logika: `0x08073898` [solar]
- nastawy: `0x2108` Solar configuration, `0x2165` Compatibility timestamp
- pomiary i stany: `0x404C` Alarm next index
- dane wejściowe zapisują: `0x0801EBC4` [0x20010888], `0x0801EBC4` [0x200108B0], `0x0801EBC4` [0x20010838], `0x0801EBC4` [0x20010860], `0x08024F98` [alarmy], `0x08072638` [0x20008D1C], `0x0802837C` [konfiguracja], `0x0801E878` [0x20021A40]

### Alarm 42 Uszkodzenie czujnika powrotu solarów
- logika: `0x08073898` [solar]
- nastawy: `0x2108` Solar configuration, `0x2165` Compatibility timestamp
- pomiary i stany: `0x404C` Alarm next index
- dane wejściowe zapisują: `0x0801EBC4` [0x20010888], `0x0801EBC4` [0x200108B0], `0x0801EBC4` [0x20010838], `0x0801EBC4` [0x20010860], `0x08024F98` [alarmy], `0x08072638` [0x20008D1C], `0x0802837C` [konfiguracja], `0x0801E878` [0x20021A40]

### Alarm 50 Rezerwa paliwa
- logika: `0x08064162` [paliwo]
- nastawy: `0x2165` Compatibility timestamp, `0x3601` How much fuel left in tank [kg], `0x3603` Fuel reserve [kg], `0x3604` Fuel reserve [kg]
- pomiary i stany: `0x3602` Is fuel reserve, `0x404C` Alarm next index
- dane wejściowe zapisują: `0x08072638` [0x20008D1C], `0x08024F98` [alarmy], `0x0806422C` [paliwo], `0x08064146` [paliwo]

### Alarm 51 Brak paliwa
- logika: `0x08064162` [paliwo]
- nastawy: `0x2165` Compatibility timestamp, `0x3601` How much fuel left in tank [kg], `0x3603` Fuel reserve [kg], `0x3604` Fuel reserve [kg]
- pomiary i stany: `0x3602` Is fuel reserve, `0x404C` Alarm next index
- dane wejściowe zapisują: `0x08072638` [0x20008D1C], `0x08024F98` [alarmy], `0x0806422C` [paliwo], `0x08064146` [paliwo]

### Alarm 52 Zalecany coroczny przegląd
- logika: `0x08028768` [konfiguracja]
- nastawy: `0x2165` Compatibility timestamp, `0x3718` Next service date timestamp, `0x3719` Confirm. service date timestamp
- pomiary i stany: `0x404C` Alarm next index
- dane wejściowe zapisują: `0x08072638` [0x20008D1C], `0x08024F98` [alarmy]

### Alarm 53 Ciśnienie kotła
- logika: `0x08068A68` boiler_main_tick [kocioł]
- nastawy: `0x2002` Boiler program, `0x2005` Boiler on/off, `0x2165` Compatibility timestamp, `0x216B` Exchanger silence mode, `0x216C` Boiler minimal return temperature, `0x2207` Boiler minimal pump temperature, `0x2208` Boiler on histeresis, `0x2268` exh. fan char. 1, `0x226E` exh. fan char. 2, `0x226F` exh. fan char. 3, `0x2270` Min power, `0x2271` Max power, `0x2275` exh. fan char. 4, `0x227A` exh. fan char. 5, `0x2291` Boiler off histeresis, `0x299E` Boiler pump work mode, `0x3121` Exchanger cleaning duration [s], `0x3122` Exchanger cleaning interval [min], `0x3123` , `0x3124` , `0x3129` Boiler min hydraulic pressure [0.1bar], `0x312A` Boiler max hydraulic pressure [0.1bar], `0x3507` Total fuel counter[kg], `0x3508` Silence hours from, `0x3509` Silence hours to, `0x350A` Return to boiler temperature sensor, `0x350D` Pressure sensor, `0x3708` Boiler pump overrun [min], `0x3750` Sweep mode
- pomiary i stany: `0x2001` Boiler temp[dC], `0x2004` Boiler set result temp[C], `0x2006` Burner external permission, `0x216A` Exchanger cleaning request, `0x2277` Boiler pump state, `0x3125` , `0x3126` , `0x3127` Clean burner monit period [kg], `0x3128` Clean exchanger monit period [kg], `0x3333` Boiler pressure[mbar], `0x4000` Boiler return temp [dC], `0x4005` Burner power [%], `0x4006` Power regulator [%], `0x4007` Blower power [%], `0x4008` Burning type active, `0x404C` Alarm next index
- dane wejściowe zapisują: `0x08063B42` [palnik], `0x080634FE` burner_fireup [palnik], `0x080636D2` [palnik], `0x080631C6` [palnik], `0x080630D4` [palnik], `0x08063174` [palnik], `0x08063026` [palnik], `0x08063C04` burner_work_cycle [palnik]

### Alarm 115 Komunikacja z modułem Lambda
- logika: `0x08073D38` [0x200242C0]
- nastawy: `0x2123` Lambda module presence, `0x2165` Compatibility timestamp
- pomiary i stany: `0x371F` Lambda oxygen averaged [%], `0x404C` Alarm next index
- dane wejściowe zapisują: `0x0801E5FC` [0x20023F54], `0x0801E5FC` [0x20021A40], `0x0801E5FC` [regulator mocy+0x324], `0x0801E5FC` [0x20021BB0], `0x0801E5FC` [0x20021D20], `0x08073766` [0x20024410], `0x08073592` slave_poll [0x20024410], `0x08073592` slave_poll [0x2002443C]

### Alarm 131 Błąd wygaszania
- logika: `0x080636D2` [palnik]
- nastawy: `0x2165` Compatibility timestamp, `0x218A` Is grate cleaning on, `0x226B` Burning off time [min], `0x300C` Blower power in burning off [%], `0x370F` Burning off burner feeder work time [s]
- pomiary i stany: `0x404C` Alarm next index
- dane wejściowe zapisują: `0x0806426C` [palnik+0xB4], `0x080631C6` [palnik], `0x080630D4` [palnik], `0x08063174` [palnik], `0x08063026` [palnik], `0x08024F98` [alarmy], `0x08072638` [0x20008D1C], `0x08020924` flame_detector_update [0x20014428]

### Alarm 139 Nieudane rozpalanie
- logika: `0x08063240` burner_state_action [palnik]
- nastawy: `0x2123` Lambda module presence, `0x214E` Oxygen for 30% of power [%], `0x2151` Grate silence mode, `0x2152` Oxygen for 100% of power [%], `0x2165` Compatibility timestamp, `0x218A` Is grate cleaning on, `0x2256` Pellet predose [s], `0x2257` Max Feeding [s], `0x2258` Grate cleaning number, `0x2261` blower char. 1, `0x2262` blower char. 2, `0x2263` blower char. 3, `0x2264` blower char. 4, `0x2265` blower char. 5, `0x226B` Burning off time [min], `0x2272` Feeder rate [dkg/h], `0x2273` Burner blower corretion, `0x2289` Blower power during fire up, `0x2290` Incandescing time [min], `0x2292` Fuel calorific [kWh/kg], `0x299A` Incandenscing fuel [%], `0x3003` Grate move in modulation [0.1s], `0x300C` Blower power in burning off [%], `0x3508` Silence hours from, `0x3509` Silence hours to, `0x3605` Lambda oxygen control, `0x362B` Airflow meter, `0x3704` Blower power in incandescing [%], `0x370B` Burner feeder % of stor. feeder, `0x370C` Min fire up time [min], `0x370D` Igniter preheat time [s], `0x370F` Burning off burner feeder work time [s], `0x3715` Burner pause time [min], `0x3716` Burner pause power [%], `0x3717` Burner pause blower power [%]
- pomiary i stany: `0x371D` Oxygen target [0.1%], `0x4005` Burner power [%], `0x404C` Alarm next index
- dane wejściowe zapisują: `0x080630D4` [palnik], `0x08062B0C` burner_tick [palnik], `0x080631C6` [palnik], `0x08063026` [palnik], `0x08063804` [palnik], `0x0806426C` [palnik+0xB4], `0x08063174` [palnik], `0x08073E10` [0x200242C0]

### Alarm 140 Brak ognia/opału
- logika: `0x0801F738` [regulator mocy+0x120], `0x08063026` [palnik], `0x0806391C` [palnik]
- nastawy: `0x2123` Lambda module presence, `0x214E` Oxygen for 30% of power [%], `0x2152` Oxygen for 100% of power [%], `0x2165` Compatibility timestamp, `0x218A` Is grate cleaning on, `0x2257` Max Feeding [s], `0x2261` blower char. 1, `0x2262` blower char. 2, `0x2263` blower char. 3, `0x2264` blower char. 4, `0x2265` blower char. 5, `0x2272` Feeder rate [dkg/h], `0x2273` Burner blower corretion, `0x2292` Fuel calorific [kWh/kg], `0x3003` Grate move in modulation [0.1s], `0x3006` Incandescing blower power on wood [%], `0x3605` Lambda oxygen control, `0x362B` Airflow meter, `0x370B` Burner feeder % of stor. feeder
- pomiary i stany: `0x371D` Oxygen target [0.1%], `0x4005` Burner power [%], `0x404C` Alarm next index
- dane wejściowe zapisują: `0x080630D4` [palnik], `0x080631C6` [palnik], `0x08063174` [palnik], `0x0801F648` [regulator mocy+0x120], `0x08063C04` burner_work_cycle [palnik], `0x08062B0C` burner_tick [palnik], `0x08073E10` [0x200242C0], `0x080636D2` [palnik]

### Alarm 150 Magazyn paliwa: brak paliwa / czujnik maks.
- logika: `0x0807423C` [solar+0x58]
- nastawy: `0x2165` Compatibility timestamp, `0x3527` Ext. fuel storage feeder work time [s], `0x3528` Ext. fuel storage feeder pause time [s], `0x3529` Ext. fuel storage reserve sensor, `0x352B` Ext. fuel storage max cycles no.
- pomiary i stany: `0x3524` External fuel storage level sens. state, `0x352A` Ext. fuel stor. reserve sens. state, `0x404C` Alarm next index
- dane wejściowe zapisują: `0x08075630` [0x20024504], `0x08074378` [solar+0x58], `0x0801ED10` [0x200103D0], `0x0801ED10` [0x200103E4], `0x08024F98` [alarmy], `0x08072638` [0x20008D1C]

### Alarm 151 Rezerwa paliwa (magazyn)
- logika: `0x0807423C` [solar+0x58]
- nastawy: `0x2165` Compatibility timestamp, `0x3527` Ext. fuel storage feeder work time [s], `0x3528` Ext. fuel storage feeder pause time [s], `0x3529` Ext. fuel storage reserve sensor, `0x352B` Ext. fuel storage max cycles no.
- pomiary i stany: `0x3524` External fuel storage level sens. state, `0x352A` Ext. fuel stor. reserve sens. state, `0x404C` Alarm next index
- dane wejściowe zapisują: `0x08075630` [0x20024504], `0x08074378` [solar+0x58], `0x0801ED10` [0x200103D0], `0x0801ED10` [0x200103E4], `0x08024F98` [alarmy], `0x08072638` [0x20008D1C]

### Alarm 160 Wyczyść wymiennik
- logika: `0x08068A68` boiler_main_tick [kocioł]
- nastawy: `0x2002` Boiler program, `0x2005` Boiler on/off, `0x2165` Compatibility timestamp, `0x216B` Exchanger silence mode, `0x216C` Boiler minimal return temperature, `0x2207` Boiler minimal pump temperature, `0x2208` Boiler on histeresis, `0x2268` exh. fan char. 1, `0x226E` exh. fan char. 2, `0x226F` exh. fan char. 3, `0x2270` Min power, `0x2271` Max power, `0x2275` exh. fan char. 4, `0x227A` exh. fan char. 5, `0x2291` Boiler off histeresis, `0x299E` Boiler pump work mode, `0x3121` Exchanger cleaning duration [s], `0x3122` Exchanger cleaning interval [min], `0x3123` , `0x3124` , `0x3129` Boiler min hydraulic pressure [0.1bar], `0x312A` Boiler max hydraulic pressure [0.1bar], `0x3507` Total fuel counter[kg], `0x3508` Silence hours from, `0x3509` Silence hours to, `0x350A` Return to boiler temperature sensor, `0x350D` Pressure sensor, `0x3708` Boiler pump overrun [min], `0x3750` Sweep mode
- pomiary i stany: `0x2001` Boiler temp[dC], `0x2004` Boiler set result temp[C], `0x2006` Burner external permission, `0x216A` Exchanger cleaning request, `0x2277` Boiler pump state, `0x3125` , `0x3126` , `0x3127` Clean burner monit period [kg], `0x3128` Clean exchanger monit period [kg], `0x3333` Boiler pressure[mbar], `0x4000` Boiler return temp [dC], `0x4005` Burner power [%], `0x4006` Power regulator [%], `0x4007` Blower power [%], `0x4008` Burning type active, `0x404C` Alarm next index
- dane wejściowe zapisują: `0x08063B42` [palnik], `0x080634FE` burner_fireup [palnik], `0x080636D2` [palnik], `0x080631C6` [palnik], `0x080630D4` [palnik], `0x08063174` [palnik], `0x08063026` [palnik], `0x08063C04` burner_work_cycle [palnik]

### Alarm 161 Wyczyść palnik
- logika: `0x08068A68` boiler_main_tick [kocioł]
- nastawy: `0x2002` Boiler program, `0x2005` Boiler on/off, `0x2165` Compatibility timestamp, `0x216B` Exchanger silence mode, `0x216C` Boiler minimal return temperature, `0x2207` Boiler minimal pump temperature, `0x2208` Boiler on histeresis, `0x2268` exh. fan char. 1, `0x226E` exh. fan char. 2, `0x226F` exh. fan char. 3, `0x2270` Min power, `0x2271` Max power, `0x2275` exh. fan char. 4, `0x227A` exh. fan char. 5, `0x2291` Boiler off histeresis, `0x299E` Boiler pump work mode, `0x3121` Exchanger cleaning duration [s], `0x3122` Exchanger cleaning interval [min], `0x3123` , `0x3124` , `0x3129` Boiler min hydraulic pressure [0.1bar], `0x312A` Boiler max hydraulic pressure [0.1bar], `0x3507` Total fuel counter[kg], `0x3508` Silence hours from, `0x3509` Silence hours to, `0x350A` Return to boiler temperature sensor, `0x350D` Pressure sensor, `0x3708` Boiler pump overrun [min], `0x3750` Sweep mode
- pomiary i stany: `0x2001` Boiler temp[dC], `0x2004` Boiler set result temp[C], `0x2006` Burner external permission, `0x216A` Exchanger cleaning request, `0x2277` Boiler pump state, `0x3125` , `0x3126` , `0x3127` Clean burner monit period [kg], `0x3128` Clean exchanger monit period [kg], `0x3333` Boiler pressure[mbar], `0x4000` Boiler return temp [dC], `0x4005` Burner power [%], `0x4006` Power regulator [%], `0x4007` Blower power [%], `0x4008` Burning type active, `0x404C` Alarm next index
- dane wejściowe zapisują: `0x08063B42` [palnik], `0x080634FE` burner_fireup [palnik], `0x080636D2` [palnik], `0x080631C6` [palnik], `0x080630D4` [palnik], `0x08063174` [palnik], `0x08063026` [palnik], `0x08063C04` burner_work_cycle [palnik]

### Alarm 201 Uszkodzenie dmuchawy palnika
- logika: `0x08062B0C` burner_tick [palnik]
- nastawy: `0x2123` Lambda module presence, `0x214E` Oxygen for 30% of power [%], `0x2151` Grate silence mode, `0x2152` Oxygen for 100% of power [%], `0x2153` Burner inertia [min], `0x2165` Compatibility timestamp, `0x218A` Is grate cleaning on, `0x2256` Pellet predose [s], `0x2257` Max Feeding [s], `0x2258` Grate cleaning number, `0x2266` Refueling need request, `0x226B` Burning off time [min], `0x2272` Feeder rate [dkg/h], `0x2273` Burner blower corretion, `0x2284` Igniter test, `0x2289` Blower power during fire up, `0x2290` Incandescing time [min], `0x2292` Fuel calorific [kWh/kg], `0x2294` User fuel counter[kg], `0x2295` Burner feeder test, `0x2999` Burner max continuous work time [h], `0x299A` Incandenscing fuel [%], `0x299F` Burning type, `0x3000` Modulation blower power on wood [%], `0x3003` Grate move in modulation [0.1s], `0x3005` Fireup blower power on wood [%], `0x3006` Incandescing blower power on wood [%], `0x3007` Pause blower power on wood [%], `0x300B` Stop burning wood, `0x300C` Blower power in burning off [%], `0x3507` Total fuel counter[kg], `0x3508` Silence hours from, `0x3509` Silence hours to, `0x3601` How much fuel left in tank [kg], `0x3605` Lambda oxygen control, `0x362B` Airflow meter, `0x3700` Storage feeder period [s], `0x3704` Blower power in incandescing [%], `0x370B` Burner feeder % of stor. feeder, `0x370C` Min fire up time [min], `0x370D` Igniter preheat time [s], `0x370F` Burning off burner feeder work time [s], `0x3715` Burner pause time [min], `0x3716` Burner pause power [%], `0x3717` Burner pause blower power [%], `0x374D` Burner plug disc. possible
- pomiary i stany: `0x2253` Burner igniter, `0x2260` Burner storage feeder work time during refuling [s], `0x226C` Burner feeder temperature [dC], `0x226D` Burner storage feeding time [dS], `0x371D` Oxygen target [0.1%], `0x4005` Burner power [%], `0x4008` Burning type active, `0x404C` Alarm next index
- dane wejściowe zapisują: `0x08064010` [palnik+0x8], `0x08028F18` [–], `0x0806426C` [palnik+0xB4], `0x0801DABA` [0x20024200], `0x08073E10` [0x200242C0], `0x0801EBC4` [0x200104E8], `0x08063F88` burner_state_save_load [palnik], `0x08020924` flame_detector_update [0x20014428]

### Alarm 203 Poziom tlenu bardzo niski
- logika: `0x08062DB2` [palnik]
- nastawy: `0x2165` Compatibility timestamp
- pomiary i stany: `0x371D` Oxygen target [0.1%], `0x404C` Alarm next index
- dane wejściowe zapisują: `0x08073E10` [0x200242C0], `0x0802647A` [palnik], `0x0806391C` [palnik], `0x08063B42` [palnik], `0x08063FC2` [palnik], `0x080634FE` burner_fireup [palnik], `0x080633C6` [palnik], `0x08063690` [palnik]
