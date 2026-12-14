# Katalog funkcji firmware (wg dostępu do parametrów)

Źródło: `tools/func_xref.py` – hook kodu w emulatorze, 4 scenariusze (jałowy, palnik 150/500/800 dC), 20000 ticków każdy; adres efektywny instrukcji ldr/str porównany z adresami RAM parametrów. **Pokrywa tylko kod wykonany w tych scenariuszach** (pewność: wysoka co do dostępu, niska co do kompletności). R = czyta, W = zapisuje.

| Funkcja | Zapisuje (W) | Czyta (R) |
|---|---|---|
| `0x8011a64` | – | Hot water 1 source(0x2214), Room temp sensor type(0x22a1), Room temp sensor type(0x22a2), Room temp sensor type(0x22a3), Room temp sensor type(0x22a4), CH source(0x22d1), CH source(0x22d2), CH source(0x22d3), CH source(0x22d4), Main module type(0x3500), CH expansion module type(0x3502), Outside temperature sensor configuration(0x3505) …+2 |
| `0x801d9ee` | – | Igniter test(0x2284) |
| `0x801db78` | – | Virt. energy consumer requested temp [C](0x3004) |
| `0x801eb68` | Boiler temp[dC](0x2001), Hot water 1 measured temperature(0x2110), Outside temperature(0x215f), Burner feeder temperature [dC](0x226c), Outside temperature averaged(0x3721) | – |
| `0x801ed10` | External fuel storage level sens. state(0x3524), Reserve sensor state(0x3607) | – |
| `0x801eda8` | Burner brightness(0x2250) | – |
| `0x801ef04` | Boiler pressure[mbar](0x3333) | – |
| `0x801efe0` | Room temp. radio sensor time since lasr rec.(0x2311), Room temp. radio sensor time since lasr rec.(0x2312), Room temp. radio sensor time since lasr rec.(0x2313), Room temp. radio sensor time since lasr rec.(0x2314), Out temp. radio sensor time since lasr rec.(0x3726) | Room temp. radio sensor time since lasr rec.(0x2311), Room temp. radio sensor time since lasr rec.(0x2312), Room temp. radio sensor time since lasr rec.(0x2313), Room temp. radio sensor time since lasr rec.(0x2314), Out temp. radio sensor time since lasr rec.(0x3726) |
| `0x80204a4` | – | Is this device cascade master(0x350c) |
| `0x8020924` | – | Burner brightness(0x2250), Brightness threshold(0x226a) |
| `0x80209be` | – | Boiler temp[dC](0x2001) |
| `0x8020b10` | Exhaust gas temperature (2) [C](0x4009) | – |
| `0x8020cd2` | – | Hot water 1 needed temp. [C](0x2111), Buffer needed temp. [°C](0x2211), CH needed temp. [C](0x22f5), CH needed temp. [C](0x22f6), CH needed temp. [C](0x22f7), CH needed temp. [C](0x22f8), Virt. consumer maximal power(0x300f), Virt. energy consumer set temp [C](0x400a) |
| `0x8020eaa` | – | Boiler pump overrun [min](0x3708) |
| `0x8024e6c` | Number of alarms(0x404d) | Sound alarm activation(0x3506), Alarm register(0x4010), Alarm register(0x4011), Alarm register(0x4012), Alarm register(0x4013), Alarm register(0x4014), Alarm register(0x4015), Alarm register(0x4016), Alarm register(0x4017), Alarm register(0x4018), Alarm register(0x4019), Alarm register(0x401a) …+31 |
| `0x802503c` | – | Alarm register(0x4010), Alarm register(0x4011), Alarm register(0x4012), Alarm register(0x4013), Alarm register(0x4014), Alarm register(0x4015), Alarm register(0x4016), Alarm register(0x4017), Alarm register(0x4018), Alarm register(0x4019), Alarm register(0x401a), Alarm register(0x401b) …+8 |
| `0x80258d8` | Burner blower(0x2254), Blower test(0x2283), Exhaust fan test(0x2293), Burner blower RPM(0x299c) | Burner blower(0x2254), Blower test(0x2283), Exhaust fan power(0x228c), Exhaust fan test(0x2293), HALL Activated(0x299d), Blower power [%](0x4007) |
| `0x80264f4` | Buffer needed temp. [°C](0x2211), Buffer internal energy [%](0x3174) | – |
| `0x80266b8` | Buffer T1 measured temperature(0x3171), Buffer T2 measured temperature(0x3172), Buffer T3 measured temperature(0x3173) | Buffer bottom set temperature(0x2115), Buffer minimal pump temperature(0x2281) |
| `0x8028148` | – | Buffer configuration(0x2107), Burner grate test(0x2279), Outside temperature sensor configuration(0x3505) |
| `0x80281ec` | VideRoom PIN(0x2170), Is reset required(0x3728) | Autoconfig activation(0x3501) |
| `0x80282a4` | Burner storage feeder work time during refuling [s](0x2260), Min power(0x2270) | Boiler on/off(0x2005), Min power(0x2270), Max power(0x2271), Room temp sensor type(0x22a1), Room temp sensor type(0x22a2), Room temp sensor type(0x22a3), Room temp sensor type(0x22a4), Start burning wood(0x3001), Input IN17 config(0x3606), Blower type(0x3712), Outside temp. averaging period [h](0x3720) |
| `0x802837c` | Hot water configuration(0x2106) | Heating configuration(0x2105), Solar configuration(0x2108), Main module type(0x3500), CH expansion module type(0x3502), Additional fuel storage(0x3525) |
| `0x80285ac` | – | Silence hours from(0x3508), Silence hours to(0x3509) |
| `0x8028634` | – | Default settings request(0x5) |
| `0x80286ae` | – | Outside temperature sensor configuration(0x3505) |
| `0x8028768` | Confirm. service date timestamp(0x3719) | Compatibility timestamp(0x2165), Next service date timestamp(0x3718), Confirm. service date timestamp(0x3719) |
| `0x8062b0c` | Burner storage feeder test(0x2259), Burner storage feeder left time during refuling [s](0x2267), Fuel consumption [Dkg/h](0x3710), Time to grate cleaning [min](0x3711), Burner power [%](0x4005), Burning type active(0x4008) | Burner inertia [min](0x2153), Burner storage feeder work time during refuling [s](0x2260), Refueling need request(0x2266), Feeder rate [dkg/h](0x2272), Burner feeder test(0x2295), Burner max continuous work time [h](0x2999), Burning type(0x299f), Grate move in modulation [0.1s](0x3003), Storage feeder period [s](0x3700), Burning type active(0x4008) |
| `0x8062e36` | – | Burner igniter(0x2253), Igniter test(0x2284), Burner plug disc. possible(0x374d) |
| `0x8062e76` | – | Burner feeder temperature [dC](0x226c), Burner plug disc. possible(0x374d) |
| `0x8062f20` | – | Stop burning wood(0x300b) |
| `0x80631c6` | Blower power [%](0x4007) | Fireup blower power on wood [%](0x3005) |
| `0x8063690` | Current burner power [dkW](0x3706) | – |
| `0x80636d2` | Current burner power [dkW](0x3706), Blower power [%](0x4007) | Blower power in burning off [%](0x300c), Burning off burner feeder work time [s](0x370f) |
| `0x8063c04` | Burner igniter(0x2253), Burner storage feeding time [dS](0x226d), Blower power [%](0x4007) | – |
| `0x8063d44` | – | Max Feeding [s](0x2257) |
| `0x8063f88` | Burner storage feeder(0x2251), Burner burner feeder(0x2252), Burner storage feeder test(0x2259), Burner storage feeding time [dS](0x226d), External fuel storage motor 2 test(0x351f), External fuel storage motor 2 state(0x3523), Burning type active(0x4008) | Burner storage feeder(0x2251), Burner burner feeder(0x2252), Burner storage feeder test(0x2259), Burner storage feeding time [dS](0x226d), External fuel storage motor 2 test(0x351f), External fuel storage motor 2 state(0x3523), Burning type active(0x4008) |
| `0x8064104` | Total fuel counter[hg](0x2124) | Total fuel counter[kg](0x3507), Input IN17 config(0x3606) |
| `0x8064162` | Is fuel reserve(0x3602) | How much fuel left in tank [kg](0x3601), Is fuel reserve(0x3602), Fuel reserve [kg](0x3603), Fuel reserve [kg](0x3604) |
| `0x806426c` | Grate move indicator(0x2276) | – |
| `0x8068a68` | Boiler set result temp[C](0x2004), Burner state(0x2007), Exhaust fan power(0x228c), param_3125(0x3125), param_3126(0x3126) | Boiler temp[dC](0x2001), Boiler program(0x2002), Boiler set result temp[C](0x2004), Boiler on/off(0x2005), Burner external permission(0x2006), Exchanger silence mode(0x216b), Boiler minimal pump temperature(0x2207), Boiler on histeresis(0x2208), exh. fan char. 3(0x226f), Min power(0x2270), Max power(0x2271), Boiler off histeresis(0x2291) …+13 |
| `0x8068fe4` | Burner external permission(0x2006) | Return to boiler temperature sensor(0x350a), Burning type active(0x4008) |
| `0x80690ba` | – | Boiler program(0x2002), Boiler on/off(0x2005), Burner external permission(0x2006) |
| `0x8069158` | – | Return to boiler temperature sensor(0x350a) |
| `0x80691aa` | – | Boiler temp[dC](0x2001) |
| `0x8069428` | CH mixer state(0x216f), CH mixer state(0x22b9), CH mixer state(0x22ba), CH mixer state(0x22bb), CH mixer state(0x22bc) | CH mixer test(0x214a), CH mixer test(0x214b), CH mixer test(0x214c), CH mixer test(0x214d), Boiler return mixer test(0x216d) |
| `0x806955e` | – | CH mixer state(0x216f), CH mixer state(0x22b9), CH mixer state(0x22ba), CH mixer state(0x22bb), CH mixer state(0x22bc) |
| `0x806967c` | Boiler pump state(0x2277), Hot water pump state(0x2278), CH pump state(0x2299), CH pump state(0x229a), CH pump state(0x229b), CH pump state(0x229c), Solar pump state(0x311c), Hot water circular pump state(0x3749) | Boiler pump state(0x2277), Hot water pump state(0x2278), Boiler pump test(0x2286), HW1 pump test(0x2296), CH pump state(0x2299), CH pump state(0x229a), CH pump state(0x229b), CH pump state(0x229c), CH pump test(0x229d), CH pump test(0x229e), CH pump test(0x229f), CH pump test(0x22a0) …+4 |
| `0x806e3c4` | CH res [dC](0x2166), CH temp calc(0x22ad), CH needed temp. [C](0x22f5), CH needed temp. [C](0x22f6), CH needed temp. [C](0x22f7), CH needed temp. [C](0x22f8) | Room measured temp(0x2016), CH program(0x2064), Heating configuration(0x2105), CH mode(0x2142), Tch set manual [C](0x2146), CH res [dC](0x2166), Room temp sensor type(0x22a1), CH sensor use(0x22a5), CH temp calc(0x22ad), CH delta source [C](0x22b1), Room temp hysteresis [C](0x22bd), CH max temp [C](0x22d5) …+5 |
| `0x806e834` | Room measured temp(0x2016), Room measured temp(0x2017), Room measured temp(0x2018), Room measured temp(0x2019), CH status(0x22fd) | Heating configuration(0x2105), Room temp sensor type(0x22a1), Room temp sensor type(0x22a2), Room temp sensor type(0x22a3), Room temp sensor type(0x22a4), CH sensor use(0x22a5), CH sensor use(0x22a6), CH sensor use(0x22a7), CH sensor use(0x22a8), Room sensor cal [C](0x22c1), Room sensor cal [C](0x22c2), Room sensor cal [C](0x22c3) …+1 |
| `0x806ea62` | – | Outside temperature averaged(0x3721) |
| `0x806ea96` | Outside temperature(0x215f), Outside temperature averaged(0x3721), Is summer time(0x3729) | Outside temperature(0x215f), Outside temperature averaged(0x3721), Is summer time(0x3729), Summer time threshold temp. [C](0x372a), Outside calibration [dC](0x3747) |
| `0x8071d38` | Hot water 1 needed temp. [C](0x2111) | Hot water configuration(0x2106), HW1 anti legionella(0x2297) |
| `0x8071dd4` | – | Hot water configuration(0x2106) |
| `0x8071e30` | Hot water 1 result temperature(0x201a) | Hot water 1 economical temperature(0x2012), Hot water 1 program(0x2014), Hot water 1 result temperature(0x201a), Hot water 1 measured temperature(0x2110), Hot water 1 heat now(0x2210), Hot water 1 histeresis(0x2212) |
| `0x8071eec` | – | Hot water 1 program(0x2014), Hot water 1 temperature max(0x201c), Hot water 1 measured temperature(0x2110), Hot water 1 source(0x2214), Hot water 1 delta min temperature(0x2218) |
| `0x8072004` | – | Hot water 1 program(0x2014) |
| `0x8072638` | Compatibility igneo solar pump state(0x2122), Compatibility timestamp(0x2165) | Compatibility igneo solar pump state(0x2122), Compatibility timestamp(0x2165) |
| `0x80729fc` | Settings recovered count(0x3723) | Start settings recovery(0x3722) |
| `0x8073592` | Remote boiler 1 temp[dC](0x200a), Remote boiler 2 temp[dC](0x200b), Remote boiler 3 temp[dC](0x200c) | Remote boiler 1 requested temp[C](0x200d), Remote boiler 2 requested temp[C](0x200e), Remote boiler 3 requested temp[C](0x200f) |
| `0x807369e` | – | Remote boiler 1 temp[dC](0x200a), Remote boiler 2 temp[dC](0x200b), Remote boiler 3 temp[dC](0x200c) |
| `0x8073798` | Solar power [W](0x2101), Solar status(0x3120) | Solar temperature 2 [C](0x2102), Solar temperature 1 [C](0x2109), Solar delta on [C](0x3116), Solar delta off [C](0x3117), Solar temperature water max [C](0x3119), Solar temperature alarm max[C](0x311a), Solar temperature alarm min[C](0x311b), Solar status(0x3120) |
| `0x8073898` | – | Solar configuration(0x2108) |
| `0x8073d38` | Lambda oxygen averaged [%](0x371f) | Lambda module presence(0x2123), Lambda oxygen averaged [%](0x371f) |
| `0x8073ecc` | Airflowmeter 1 flow(0x371a), Airflowmeter 2 flow(0x371e) | Airflowmeter 1 flow(0x371a), Airflowmeter 2 flow(0x371e) |
| `0x807423c` | – | Ext. fuel storage reserve sensor(0x3529), Ext. fuel storage max cycles no.(0x352b) |
| `0x80756d4` | External fuel storage motor 1 state(0x3522) | External fuel storage motor 1 test(0x351e), External fuel storage motor 1 state(0x3522) |
| `0x8075ca0` | Exchanger cleaning request(0x216a), Exchanger cleaner test(0x2285) | Exchanger cleaning request(0x216a), Exchanger cleaner test(0x2285) |
| `0x8075dd6` | Exchanger cleaning request(0x216a) | Exchanger cleaning request(0x216a), Exchanger cleaning duration [s](0x3121) |
| `0x807de58` | – | Additional fuel storage(0x3525) |
