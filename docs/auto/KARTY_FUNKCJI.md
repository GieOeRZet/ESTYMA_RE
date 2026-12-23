# Karty funkcji (automat `tools/re_auto.py`)

Jedna karta na funkcję logiki. Pochodzenie: statyka z rozwiązanymi wskaźnikami + argumenty zmierzone w emulatorze. „Scenariusze” = funkcja faktycznie się wykonała. Pełne dane: `karty.json`. Pseudo-C: numer linii w `docs/dekompilacja/FW2213TK_ghidra.c`.

### 0x080101AC FUN_080101ac
3132 B; opis: LOGIKA_PALNIKA, OPIS_FUNKCJI; scenariusze: nie wykonana; C: 1

### 0x08010E34 FUN_08010e34
4 B; opis: OPIS_FUNKCJI; scenariusze: nie wykonana; C: 254

### 0x08010E38 FUN_08010e38
2942 B; opis: MAPA_SYSTEMU, OPIS_FUNKCJI, PSEUDOKOD_STEROWNIKA; scenariusze: nie wykonana; C: 1015

### 0x08011A64 FUN_08011a64
110 B; opis: OPIS_FUNKCJI; scenariusze: start_jalowy, pellet_stan_0, pellet_stan_6, pellet_stan_7, pellet_stan_1, pellet_stan_2, pellet_stan_5, CO1-4_mieszacze, bufor_solar_CWU, kaskada, wylaczenie, drewno, magazyn_cisnienie_przeglad, brak_modulow; C: 1776
- wołana przez: `0x080281EC`
- woła: `0x08020F4A`
- czyta: `0x2214` Hot water 1 source, `0x22A1` Room temp sensor type, `0x22A2` Room temp sensor type, `0x22A3` Room temp sensor type, `0x22A4` Room temp sensor type, `0x22D1` CH source, `0x22D2` CH source, `0x22D3` CH source, `0x22D4` CH source, `0x3500` Main module type, `0x3502` CH expansion module type, `0x3505` Outside temperature sensor configuration, `0x350B` Profile number, `0x350C` Is this device cascade master

### 0x08011AD2 LUKA_08011ad2
18 B; opis: OPIS_FUNKCJI; scenariusze: nie wykonana; C: brak

### 0x08011AE4 FUN_08011ae4
284 B; opis: OPIS_FUNKCJI; scenariusze: nie wykonana; C: 1816

### 0x08011C00 FUN_08011c00
40 B; opis: OPIS_FUNKCJI; scenariusze: nie wykonana; C: 1847

### 0x08011C28 LUKA_08011c28
192 B; opis: OPIS_FUNKCJI; scenariusze: nie wykonana; C: brak

### 0x08011CE8 LUKA_08011ce8
48196 B; opis: MAPA_SYSTEMU; scenariusze: nie wykonana; C: brak

### 0x0801D92C FUN_0801d92c
14 B; opis: OPIS_FUNKCJI; scenariusze: start_jalowy, pellet_stan_0, pellet_stan_6, pellet_stan_7, pellet_stan_1, pellet_stan_2, pellet_stan_5, CO1-4_mieszacze, bufor_solar_CWU, kaskada, wylaczenie, drewno, magazyn_cisnienie_przeglad, brak_modulow; C: 1868
- wołana przez: `0x08072C94`
- woła: `0x08024764`, `0x080247C8`

### 0x0801D93A FUN_0801d93a
114 B; opis: OPIS_FUNKCJI; scenariusze: nie wykonana; C: 1882

### 0x0801D9AC FUN_0801d9ac
34 B; opis: OPIS_FUNKCJI; scenariusze: nie wykonana; C: 1926

### 0x0801D9CE LUKA_0801d9ce
32 B; opis: OPIS_FUNKCJI; scenariusze: nie wykonana; C: brak

### 0x0801D9EE FUN_0801d9ee
204 B; opis: AUDYT_SPOJNOSCI, OPIS_FUNKCJI, PSEUDOKOD_STEROWNIKA; scenariusze: start_jalowy, pellet_stan_0, pellet_stan_6, pellet_stan_7, pellet_stan_1, pellet_stan_2, pellet_stan_5, CO1-4_mieszacze, bufor_solar_CWU, kaskada, wylaczenie, drewno, magazyn_cisnienie_przeglad, brak_modulow; C: 1942
- woła: `0x08024854`
- obiekty (r0): 0x20008D50

### 0x0801DABA FUN_0801daba
78 B; opis: AUDYT_SPOJNOSCI, LOGIKA_PALNIKA, OPIS_FUNKCJI, PSEUDOKOD_STEROWNIKA; scenariusze: start_jalowy, pellet_stan_0, pellet_stan_6, pellet_stan_7, pellet_stan_1, pellet_stan_2, pellet_stan_5, CO1-4_mieszacze, bufor_solar_CWU, kaskada, wylaczenie, drewno, magazyn_cisnienie_przeglad, brak_modulow; C: 2034
- woła: `0x0801F184`
- obiekty (r0): 0x20010C58, 0x20010C70, 0x20010C88, 0x20010CA0, 0x20010CB8, 0x20010CD0, 0x20010CE8, 0x20010D00 … (+32)
- czyta: `0x2284` Igniter test
- zapisuje: `0x2284` Igniter test

### 0x0801DB30 FUN_0801db30
70 B; opis: OPIS_FUNKCJI; scenariusze: start_jalowy, pellet_stan_0, pellet_stan_6, pellet_stan_7, pellet_stan_1, pellet_stan_2, pellet_stan_5, CO1-4_mieszacze, bufor_solar_CWU, kaskada, wylaczenie, drewno, magazyn_cisnienie_przeglad, brak_modulow; C: 2096
- woła: `0x08024BBA`

### 0x0801DB78 FUN_0801db78
20 B; opis: OPIS_FUNKCJI; scenariusze: start_jalowy, pellet_stan_0, pellet_stan_6, pellet_stan_7, pellet_stan_1, pellet_stan_2, pellet_stan_5, CO1-4_mieszacze, bufor_solar_CWU, kaskada, wylaczenie, drewno, magazyn_cisnienie_przeglad, brak_modulow; C: 2118
- woła: `0x08024C14`

### 0x0801DBD2 FUN_0801dbd2
62 B; opis: OPIS_FUNKCJI, PSEUDOKOD_STEROWNIKA; scenariusze: start_jalowy, pellet_stan_0, pellet_stan_6, pellet_stan_7, pellet_stan_1, pellet_stan_2, pellet_stan_5, CO1-4_mieszacze, bufor_solar_CWU, kaskada, wylaczenie, drewno, magazyn_cisnienie_przeglad, brak_modulow; C: 2155
- obiekty (r0): 0x20008CD0
- czyta: `0x3004` Virt. energy consumer requested temp [C]
- zapisuje: `0x3004` Virt. energy consumer requested temp [C], `0x400A` Virt. energy consumer set temp [C]

### 0x0801DC44 FUN_0801dc44
40 B; opis: OPIS_FUNKCJI; scenariusze: nie wykonana; C: 2215

### 0x0801DC6C FUN_0801dc6c
38 B; opis: AUDYT_SPOJNOSCI, OPIS_FUNKCJI, PSEUDOKOD_STEROWNIKA; scenariusze: start_jalowy, pellet_stan_0, pellet_stan_6, pellet_stan_7, pellet_stan_1, pellet_stan_2, pellet_stan_5, CO1-4_mieszacze, bufor_solar_CWU, kaskada, wylaczenie, drewno, magazyn_cisnienie_przeglad, brak_modulow; C: 2231
- woła: `0x0807E59C` CanSend
- obiekty (r0): 0x20008D68

### 0x0801DC9C FUN_0801dc9c
48 B; opis: OPIS_FUNKCJI; scenariusze: nie wykonana; C: 2248

### 0x0801DD22 FUN_0801dd22
10 B; opis: OPIS_FUNKCJI; scenariusze: nie wykonana; C: 2301
- wołana przez: `0x08024764`
- woła: `0x08024DD0`

### 0x0801DD2C FUN_0801dd2c
26 B; opis: OPIS_FUNKCJI; scenariusze: nie wykonana; C: 2331

### 0x0801DD4C FUN_0801dd4c
28 B; opis: OPIS_FUNKCJI; scenariusze: nie wykonana; C: 2343

### 0x0801DD6C FUN_0801dd6c
38 B; opis: OPIS_FUNKCJI; scenariusze: nie wykonana; C: 2357

### 0x0801DD98 FUN_0801dd98
36 B; opis: OPIS_FUNKCJI; scenariusze: nie wykonana; C: 2372

### 0x0801DDC0 FUN_0801ddc0
32 B; opis: OPIS_FUNKCJI; scenariusze: nie wykonana; C: 2386

### 0x0801DDE4 FUN_0801dde4
96 B; opis: OPIS_FUNKCJI; scenariusze: nie wykonana; C: 2399

### 0x0801DE44 FUN_0801de44
288 B; opis: ALARMY, OPIS_FUNKCJI, PSEUDOKOD_STEROWNIKA; scenariusze: start_jalowy, pellet_stan_0, pellet_stan_6, pellet_stan_7, pellet_stan_1, pellet_stan_2, pellet_stan_5, CO1-4_mieszacze, bufor_solar_CWU, kaskada, wylaczenie, drewno, magazyn_cisnienie_przeglad, brak_modulow; C: 2425
- woła: `0x0801DF64`, `0x08025104` alarm_deactivate, `0x08025198` alarm_raise
- obiekty (r0): 0x2000FF08, 0x2000FF80, 0x2000FFF8, 0x20010070, 0x200100E8, 0x20010160, 0x20024170

### 0x0801DF64 FUN_0801df64
30 B; opis: OPIS_FUNKCJI; scenariusze: pellet_stan_0, pellet_stan_6, pellet_stan_7, pellet_stan_1, pellet_stan_2, pellet_stan_5, CO1-4_mieszacze, bufor_solar_CWU, kaskada, wylaczenie, drewno, magazyn_cisnienie_przeglad, brak_modulow; C: 2552
- wołana przez: `0x0801DE44`, `0x0801DF82`
- woła: `0x08025260`, `0x0807E59C` CanSend
- obiekty (r0): 0x2000FF08, 0x2000FF80, 0x2000FFF8, 0x20010070, 0x200100E8, 0x20010160, 0x20024170

### 0x0801DF82 LUKA_0801df82
68 B; opis: OPIS_FUNKCJI; scenariusze: start_jalowy, pellet_stan_0, pellet_stan_6, pellet_stan_7, pellet_stan_1, pellet_stan_2, pellet_stan_5, CO1-4_mieszacze, bufor_solar_CWU, kaskada, wylaczenie, drewno, magazyn_cisnienie_przeglad, brak_modulow; C: brak
- wołana przez: `0x0801E152`, `0x0801E178`
- woła: `0x0801DF64`
- obiekty (r0): 0x2000FF08, 0x2000FF80, 0x2000FFF8, 0x20010070, 0x200100E8, 0x20010160, 0x20024170

### 0x0801DFC6 FUN_0801dfc6
124 B; opis: MAPA_SYSTEMU, PROTOKOL_CAN; scenariusze: pellet_stan_0, pellet_stan_6, pellet_stan_7, pellet_stan_1, pellet_stan_2, pellet_stan_5, CO1-4_mieszacze, bufor_solar_CWU, kaskada, wylaczenie, drewno, magazyn_cisnienie_przeglad, brak_modulow; C: 2564
- wołana przez: `0x08073B80` can_rx_dispatch
- obiekty (r0): 0x2000FF08, 0x2000FF80, 0x2000FFF8, 0x20010070, 0x200100E8, 0x20010160, 0x20024170
- zapisuje: `0x3640` Inside temp [C] CAN IO Mini 0, `0x3648` CAN IO Mini 0 sw. ver. before dot, `0x3650` CAN IO Mini 0 sw. ver. after dot

### 0x0801E042 FUN_0801e042
56 B; opis: OPIS_FUNKCJI; scenariusze: start_jalowy, pellet_stan_0, pellet_stan_6, pellet_stan_7, pellet_stan_1, pellet_stan_2, pellet_stan_5, CO1-4_mieszacze, bufor_solar_CWU, kaskada, wylaczenie, drewno, magazyn_cisnienie_przeglad, brak_modulow; C: 2598
- wołana przez: `0x0801EBC4`, `0x0801ECB8`, `0x0801ED10`
- woła: `0x0801E0CA`, `0x0801E108`
- obiekty (r0): 0x2000FF08, 0x2000FF80, 0x2000FFF8, 0x20010070, 0x20010160, 0x20024170

### 0x0801E07A FUN_0801e07a
86 B; opis: OPIS_FUNKCJI; scenariusze: nie wykonana; C: 2639
- wołana przez: `0x0801EBC4`
- woła: `0x0801E112`
- obiekty (r0): 0x2000FF08, 0x2000FF80, 0x2000FFF8, 0x20010070, 0x20024170

### 0x0801E0D0 FUN_0801e0d0
74 B; opis: OPIS_FUNKCJI; scenariusze: nie wykonana; C: 2681

### 0x0801E11A FUN_0801e11a
56 B; opis: OPIS_FUNKCJI; scenariusze: nie wykonana; C: 2722

### 0x0801E152 FUN_0801e152
38 B; opis: OPIS_FUNKCJI; scenariusze: start_jalowy, pellet_stan_0, pellet_stan_6, pellet_stan_7, pellet_stan_1, pellet_stan_2, pellet_stan_5, CO1-4_mieszacze, bufor_solar_CWU, kaskada, wylaczenie, drewno, magazyn_cisnienie_przeglad, brak_modulow; C: 2763
- wołana przez: `0x0801F184`
- woła: `0x0801DF82`
- obiekty (r0): 0x2000FF08, 0x2000FF80, 0x2000FFF8, 0x20010070, 0x200100E8, 0x20010160, 0x20024170

### 0x0801E178 FUN_0801e178
130 B; opis: OPIS_FUNKCJI; scenariusze: start_jalowy, pellet_stan_0, pellet_stan_6, pellet_stan_7, pellet_stan_1, pellet_stan_2, pellet_stan_5, CO1-4_mieszacze, bufor_solar_CWU, kaskada, wylaczenie, drewno, magazyn_cisnienie_przeglad, brak_modulow; C: 2829
- wołana przez: `0x0801F184`
- woła: `0x0801DF82`, `0x08025310`

### 0x0801E1B6 FUN_0801e1b6
14 B; opis: OPIS_FUNKCJI; scenariusze: nie wykonana; C: 2905

### 0x0801E1C4 FUN_0801e1c4
22 B; opis: OPIS_FUNKCJI; scenariusze: nie wykonana; C: 2920

### 0x0801E1E8 FUN_0801e1e8
234 B; opis: OPIS_FUNKCJI; scenariusze: nie wykonana; C: 2943

### 0x0801E2D2 FUN_0801e2d2
506 B; opis: OPIS_FUNKCJI, PROTOKOL_CAN; scenariusze: pellet_stan_0, pellet_stan_6, pellet_stan_7, pellet_stan_1, pellet_stan_2, pellet_stan_5, CO1-4_mieszacze, bufor_solar_CWU, kaskada, wylaczenie, drewno, magazyn_cisnienie_przeglad, brak_modulow; C: 3011
- wołana przez: `0x08073B80` can_rx_dispatch
- woła: `0x08025328`, `0x0802534C`
- obiekty (r0): regulator mocy+0x324, 0x20021480, 0x200215F0, 0x20021760, 0x200218D0, 0x20021A40, 0x20021BB0, 0x20021D20 … (+1)
- zapisuje: `0x3620` Inside temp [C] CAN IO 5, `0x3621` Inside temp [C] CAN IO 6, `0x3622` Inside temp [C] CAN IO 7, `0x3623` Inside temp [C] CAN IO 4, `0x3624` Inside temp [C] CAN IO 3, `0x3625` Inside temp [C] CAN IO 2, `0x3626` Inside temp [C] CAN IO 1, `0x3627` Inside temp [C] CAN IO 0, `0x3630` CAN IO 0 sw. ver. before dot, `0x3631` CAN IO 1 sw. ver. before dot, `0x3632` CAN IO 2 sw. ver. before dot, `0x3633` CAN IO 3 sw. ver. before dot, `0x3634` CAN IO 4 sw. ver. before dot, `0x3635` CAN IO 5 sw. ver. before dot … (+12)

### 0x0801E4CC FUN_0801e4cc
60 B; opis: OPIS_FUNKCJI; scenariusze: start_jalowy, pellet_stan_0, pellet_stan_6, pellet_stan_7, pellet_stan_1, pellet_stan_2, pellet_stan_5, CO1-4_mieszacze, bufor_solar_CWU, kaskada, wylaczenie, drewno, magazyn_cisnienie_przeglad, brak_modulow; C: 3122
- wołana przez: `0x0801EBC4`, `0x0801ECB8`, `0x0801ED10`, `0x0801EDE0`, `0x0801EE60`, `0x0801EF4E`
- woła: `0x0801E578`
- obiekty (r0): regulator mocy+0x324, 0x20021A40, 0x20021BB0, 0x20023F54

### 0x0801E508 FUN_0801e508
120 B; opis: OPIS_FUNKCJI; scenariusze: pellet_stan_0, pellet_stan_6, pellet_stan_7, pellet_stan_1, pellet_stan_2, pellet_stan_5, CO1-4_mieszacze, bufor_solar_CWU, kaskada, wylaczenie, drewno, magazyn_cisnienie_przeglad, brak_modulow; C: 3163
- wołana przez: `0x0801EBC4`
- woła: `0x0801E502`
- obiekty (r0): regulator mocy+0x324, 0x20021A40, 0x20021BB0, 0x20023F54

### 0x0801E58A FUN_0801e58a
66 B; opis: OPIS_FUNKCJI; scenariusze: start_jalowy, pellet_stan_0, pellet_stan_6, pellet_stan_7, pellet_stan_1, pellet_stan_2, pellet_stan_5, CO1-4_mieszacze, bufor_solar_CWU, kaskada, wylaczenie, drewno, magazyn_cisnienie_przeglad, brak_modulow; C: 3214
- wołana przez: `0x0801EEC8`
- woła: `0x0801E502`, `0x0801E578`
- obiekty (r0): 0x20021BB0, 0x20023F54

### 0x0801E5C2 FUN_0801e5c2
56 B; opis: OPIS_FUNKCJI; scenariusze: start_jalowy, pellet_stan_0, pellet_stan_6, pellet_stan_7, pellet_stan_1, pellet_stan_2, pellet_stan_5, CO1-4_mieszacze, bufor_solar_CWU, kaskada, wylaczenie, drewno, magazyn_cisnienie_przeglad, brak_modulow; C: 3255
- wołana przez: `0x08020BFC`
- woła: `0x0801E502`, `0x0801E578`
- obiekty (r0): 0x20023F54

### 0x0801E5FC FUN_0801e5fc
194 B; opis: OPIS_FUNKCJI; scenariusze: start_jalowy, pellet_stan_0, pellet_stan_6, pellet_stan_7, pellet_stan_1, pellet_stan_2, pellet_stan_5, CO1-4_mieszacze, bufor_solar_CWU, kaskada, wylaczenie, drewno, magazyn_cisnienie_przeglad, brak_modulow; C: 3296
- wołana przez: `0x0801E7B0`, `0x0801F184`
- woła: `0x0801E816`
- obiekty (r0): regulator mocy+0x324, 0x20021A40, 0x20021BB0, 0x20021D20, 0x20023F54

### 0x0801E7B0 FUN_0801e7b0
30 B; opis: OPIS_FUNKCJI; scenariusze: start_jalowy, pellet_stan_0, pellet_stan_6, pellet_stan_7, pellet_stan_1, pellet_stan_2, pellet_stan_5, CO1-4_mieszacze, bufor_solar_CWU, kaskada, wylaczenie, drewno, magazyn_cisnienie_przeglad, brak_modulow; C: 3554
- wołana przez: `0x0801F1A8`
- woła: `0x0801E5FC`
- obiekty (r0): 0x20021A40, 0x20023F54

### 0x0801E7D0 FUN_0801e7d0
58 B; opis: OPIS_FUNKCJI; scenariusze: start_jalowy, pellet_stan_0, pellet_stan_6, pellet_stan_7, pellet_stan_1, pellet_stan_2, pellet_stan_5, CO1-4_mieszacze, bufor_solar_CWU, kaskada, wylaczenie, drewno, magazyn_cisnienie_przeglad, brak_modulow; C: 3580
- wołana przez: `0x0801F1A8`
- woła: `0x0801E6D4`
- obiekty (r0): 0x20021A40, 0x20023F54

### 0x0801E85A FUN_0801e85a
30 B; opis: OPIS_FUNKCJI; scenariusze: start_jalowy, pellet_stan_0, pellet_stan_6, pellet_stan_7, pellet_stan_1, pellet_stan_2, pellet_stan_5, CO1-4_mieszacze, bufor_solar_CWU, kaskada, wylaczenie, drewno, magazyn_cisnienie_przeglad, brak_modulow; C: 3631
- wołana przez: `0x0801E816`, `0x0801E878`
- woła: `0x08025260`, `0x0807E59C` CanSend
- obiekty (r0): regulator mocy+0x324, 0x20021480, 0x200215F0, 0x20021760, 0x200218D0, 0x20021A40, 0x20021BB0, 0x20021D20 … (+1)

### 0x0801E878 FUN_0801e878
556 B; opis: ALARMY, PROTOKOL_CAN, PSEUDOKOD_STEROWNIKA; scenariusze: start_jalowy, pellet_stan_0, pellet_stan_6, pellet_stan_7, pellet_stan_1, pellet_stan_2, pellet_stan_5, CO1-4_mieszacze, bufor_solar_CWU, kaskada, wylaczenie, drewno, magazyn_cisnienie_przeglad, brak_modulow; C: 3643
- woła: `0x0801E816`, `0x0801E85A`, `0x08025104` alarm_deactivate, `0x08025198` alarm_raise, `0x08025260`, `0x0807E59C` CanSend
- obiekty (r0): regulator mocy+0x324, 0x20021480, 0x200215F0, 0x20021760, 0x200218D0, 0x20021A40, 0x20021BB0, 0x20021D20 … (+1)

### 0x0801EAB8 FUN_0801eab8
68 B; opis: OPIS_FUNKCJI; scenariusze: nie wykonana; C: 3864

### 0x0801EB04 FUN_0801eb04
58 B; opis: OPIS_FUNKCJI; scenariusze: nie wykonana; C: 3886

### 0x0801EB48 FUN_0801eb48
26 B; opis: OPIS_FUNKCJI; scenariusze: nie wykonana; C: 3906

### 0x0801EB68 FUN_0801eb68
48 B; opis: OPIS_FUNKCJI; scenariusze: nie wykonana; C: 3919

### 0x0801EBA0 FUN_0801eba0
18 B; opis: OPIS_FUNKCJI; scenariusze: start_jalowy, pellet_stan_0, pellet_stan_6, pellet_stan_7, pellet_stan_1, pellet_stan_2, pellet_stan_5, CO1-4_mieszacze, bufor_solar_CWU, kaskada, wylaczenie, drewno, magazyn_cisnienie_przeglad, brak_modulow; C: 3939
- wołana przez: `0x08020B10`, `0x080266B8` buffer_update_temps, `0x0802837C`, `0x080286AE`, `0x08062E76`, `0x08068FE4`, `0x0806E834` room_sensor_read, `0x0806EA96`, `0x08071DD4`, `0x08073898`
- obiekty (r0): 0x200103F8, 0x20010420, 0x20010448, 0x20010470, 0x20010498, 0x200104C0, 0x200104E8, 0x20010510 … (+15)
- zapisuje: `0x2001` Boiler temp[dC], `0x2102` Solar temperature 2 [C], `0x2103` Solar temperature 3 [C], `0x2104` Solar temperature 4 [C], `0x2109` Solar temperature 1 [C], `0x2110` Hot water 1 measured temperature, `0x2112` Buffer top measured temperature, `0x2113` Buffer bottom measured temperature, `0x215F` Outside temperature, `0x226C` Burner feeder temperature [dC], `0x3171` Buffer T1 measured temperature, `0x3172` Buffer T2 measured temperature, `0x3173` Buffer T3 measured temperature, `0x4000` Boiler return temp [dC] … (+4)

### 0x0801EBB2 FUN_0801ebb2
18 B; opis: OPIS_FUNKCJI; scenariusze: start_jalowy, pellet_stan_0, pellet_stan_6, pellet_stan_7, pellet_stan_1, pellet_stan_2, pellet_stan_5, CO1-4_mieszacze, bufor_solar_CWU, kaskada, wylaczenie, drewno, magazyn_cisnienie_przeglad, brak_modulow; C: 3957
- wołana przez: `0x0806EA96`
- obiekty (r0): 0x20010470
- zapisuje: `0x3721` Outside temperature averaged

### 0x0801EBC4 FUN_0801ebc4
170 B; opis: OPIS_FUNKCJI, PSEUDOKOD_STEROWNIKA; scenariusze: start_jalowy, pellet_stan_0, pellet_stan_6, pellet_stan_7, pellet_stan_1, pellet_stan_2, pellet_stan_5, CO1-4_mieszacze, bufor_solar_CWU, kaskada, wylaczenie, drewno, magazyn_cisnienie_przeglad, brak_modulow; C: 3975
- woła: `0x0801E042`, `0x0801E07A`, `0x0801E4CC`, `0x0801E508`, `0x0802534C`, `0x08025358`, `0x0802536A`, `0x08025704`
- obiekty (r0): 0x200101D8, 0x20010210, 0x20010238, 0x20010260, 0x20010298, 0x200102C0, 0x200102F8, 0x20010320 … (+32)

### 0x0801EC6E FUN_0801ec6e
34 B; opis: OPIS_FUNKCJI; scenariusze: nie wykonana; C: 4042

### 0x0801EC90 FUN_0801ec90
30 B; opis: OPIS_FUNKCJI; scenariusze: nie wykonana; C: 4064

### 0x0801ECB8 FUN_0801ecb8
44 B; opis: OPIS_FUNKCJI, PSEUDOKOD_STEROWNIKA; scenariusze: start_jalowy, pellet_stan_0, pellet_stan_6, pellet_stan_7, pellet_stan_1, pellet_stan_2, pellet_stan_5, CO1-4_mieszacze, bufor_solar_CWU, kaskada, wylaczenie, drewno, magazyn_cisnienie_przeglad, brak_modulow; C: 4078
- woła: `0x0801E042`, `0x0801E4CC`
- obiekty (r0): 0x20010200, 0x20010288, 0x200102E8, 0x20010348, 0x200105B0, 0x200105C0, 0x20010620, 0x20010644 … (+8)

### 0x0801ECE4 FUN_0801ece4
38 B; opis: OPIS_FUNKCJI; scenariusze: nie wykonana; C: 4095

### 0x0801ED10 FUN_0801ed10
110 B; opis: OPIS_FUNKCJI, PSEUDOKOD_STEROWNIKA; scenariusze: start_jalowy, pellet_stan_0, pellet_stan_6, pellet_stan_7, pellet_stan_1, pellet_stan_2, pellet_stan_5, CO1-4_mieszacze, bufor_solar_CWU, kaskada, wylaczenie, drewno, magazyn_cisnienie_przeglad, brak_modulow; C: 4113
- woła: `0x0801E042`, `0x0801E4CC`
- obiekty (r0): 0x200103D0, 0x200103E4, 0x20010664, 0x20010B34

### 0x0801ED86 FUN_0801ed86
34 B; opis: OPIS_FUNKCJI; scenariusze: nie wykonana; C: 4170

### 0x0801EDA8 FUN_0801eda8
30 B; opis: OPIS_FUNKCJI; scenariusze: nie wykonana; C: 4192

### 0x0801EDD0 FUN_0801edd0
16 B; opis: LOGIKA_PALNIKA; scenariusze: start_jalowy, pellet_stan_0, pellet_stan_6, pellet_stan_7, pellet_stan_1, pellet_stan_2, pellet_stan_5, CO1-4_mieszacze, bufor_solar_CWU, kaskada, wylaczenie, drewno, magazyn_cisnienie_przeglad, brak_modulow; C: 4206
- wołana przez: `0x08020924` flame_detector_update
- obiekty (r0): 0x200105F8
- zapisuje: `0x2250` Burner brightness

### 0x0801EDE0 FUN_0801ede0
50 B; opis: OPIS_FUNKCJI, PSEUDOKOD_STEROWNIKA; scenariusze: start_jalowy, pellet_stan_0, pellet_stan_6, pellet_stan_7, pellet_stan_1, pellet_stan_2, pellet_stan_5, CO1-4_mieszacze, bufor_solar_CWU, kaskada, wylaczenie, drewno, magazyn_cisnienie_przeglad, brak_modulow; C: 4221
- woła: `0x0801E4CC`, `0x080252D6` map_linear
- obiekty (r0): 0x200105F8, 0x20010B1C

### 0x0801EE12 FUN_0801ee12
34 B; opis: OPIS_FUNKCJI; scenariusze: nie wykonana; C: 4246

### 0x0801EE34 FUN_0801ee34
34 B; opis: OPIS_FUNKCJI; scenariusze: nie wykonana; C: 4268

### 0x0801EE60 FUN_0801ee60
30 B; opis: OPIS_FUNKCJI, PSEUDOKOD_STEROWNIKA; scenariusze: start_jalowy, pellet_stan_0, pellet_stan_6, pellet_stan_7, pellet_stan_1, pellet_stan_2, pellet_stan_5, CO1-4_mieszacze, bufor_solar_CWU, kaskada, wylaczenie, drewno, magazyn_cisnienie_przeglad, brak_modulow; C: 4284
- woła: `0x0801E4CC`
- obiekty (r0): 0x20010610, 0x20010AC4

### 0x0801EE7E FUN_0801ee7e
30 B; opis: OPIS_FUNKCJI; scenariusze: nie wykonana; C: 4299

### 0x0801EE9C FUN_0801ee9c
34 B; opis: OPIS_FUNKCJI; scenariusze: nie wykonana; C: 4316

### 0x0801EEC8 FUN_0801eec8
38 B; opis: OPIS_FUNKCJI, PSEUDOKOD_STEROWNIKA; scenariusze: start_jalowy, pellet_stan_0, pellet_stan_6, pellet_stan_7, pellet_stan_1, pellet_stan_2, pellet_stan_5, CO1-4_mieszacze, bufor_solar_CWU, kaskada, wylaczenie, drewno, magazyn_cisnienie_przeglad, brak_modulow; C: 4332
- woła: `0x0801E58A`
- obiekty (r0): 0x20010630, 0x20010A40

### 0x0801EEEE FUN_0801eeee
22 B; opis: OPIS_FUNKCJI; scenariusze: nie wykonana; C: 4349

### 0x0801EF04 FUN_0801ef04
58 B; opis: OPIS_FUNKCJI; scenariusze: nie wykonana; C: 4365

### 0x0801EF3E FUN_0801ef3e
16 B; opis: OPIS_FUNKCJI; scenariusze: start_jalowy, pellet_stan_0, pellet_stan_6, pellet_stan_7, pellet_stan_1, pellet_stan_2, pellet_stan_5, CO1-4_mieszacze, bufor_solar_CWU, kaskada, wylaczenie, drewno, magazyn_cisnienie_przeglad, brak_modulow; C: 4387
- wołana przez: `0x08068FE4`
- obiekty (r0): 0x20010678
- zapisuje: `0x3333` Boiler pressure[mbar]

### 0x0801EF4E FUN_0801ef4e
132 B; opis: OPIS_FUNKCJI, PSEUDOKOD_STEROWNIKA; scenariusze: start_jalowy, pellet_stan_0, pellet_stan_6, pellet_stan_7, pellet_stan_1, pellet_stan_2, pellet_stan_5, CO1-4_mieszacze, bufor_solar_CWU, kaskada, wylaczenie, drewno, magazyn_cisnienie_przeglad, brak_modulow; C: 4402
- woła: `0x0801E4CC`, `0x080252D6` map_linear
- obiekty (r0): 0x20010678

### 0x0801EFE0 FUN_0801efe0
98 B; opis: OPIS_FUNKCJI; scenariusze: nie wykonana; C: 4457

### 0x0801F042 FUN_0801f042
12 B; opis: OPIS_FUNKCJI; scenariusze: nie wykonana; C: 4492

### 0x0801F04E FUN_0801f04e
8 B; opis: OPIS_FUNKCJI; scenariusze: nie wykonana; C: 4510

### 0x0801F056 FUN_0801f056
20 B; opis: OPIS_FUNKCJI; scenariusze: nie wykonana; C: 4529

### 0x0801F06A FUN_0801f06a
84 B; opis: OPIS_FUNKCJI, PSEUDOKOD_STEROWNIKA; scenariusze: start_jalowy, pellet_stan_0, pellet_stan_6, pellet_stan_7, pellet_stan_1, pellet_stan_2, pellet_stan_5, CO1-4_mieszacze, bufor_solar_CWU, kaskada, wylaczenie, drewno, magazyn_cisnienie_przeglad, brak_modulow; C: 4547
- obiekty (r0): 0x20010B48, 0x20010B8C, 0x20010BD0, 0x20010C14, solar+0xA8
- czyta: `0x2311` Room temp. radio sensor time since lasr rec., `0x2312` Room temp. radio sensor time since lasr rec., `0x2313` Room temp. radio sensor time since lasr rec., `0x2314` Room temp. radio sensor time since lasr rec., `0x3726` Out temp. radio sensor time since lasr rec.
- zapisuje: `0x2311` Room temp. radio sensor time since lasr rec., `0x2312` Room temp. radio sensor time since lasr rec., `0x2313` Room temp. radio sensor time since lasr rec., `0x2314` Room temp. radio sensor time since lasr rec., `0x3726` Out temp. radio sensor time since lasr rec.

### 0x0801F0D0 FUN_0801f0d0
110 B; opis: OPIS_FUNKCJI; scenariusze: pellet_stan_0, pellet_stan_6, pellet_stan_7, pellet_stan_1, pellet_stan_2, pellet_stan_5, CO1-4_mieszacze, bufor_solar_CWU, kaskada, wylaczenie, drewno, magazyn_cisnienie_przeglad, brak_modulow; C: 4622
- wołana przez: `0x08073B80` can_rx_dispatch
- obiekty (r0): 0x20010B48, 0x20010B8C, 0x20010BD0, 0x20010C14, solar+0xA8
- zapisuje: `0x2309` Room temp. radio sensor batt. volt [mV], `0x230A` Room temp. radio sensor batt. volt [mV], `0x230B` Room temp. radio sensor batt. volt [mV], `0x230C` Room temp. radio sensor batt. volt [mV], `0x230D` Room temp. radio sensor signal [%], `0x230E` Room temp. radio sensor signal [%], `0x230F` Room temp. radio sensor signal [%], `0x2310` Room temp. radio sensor signal [%], `0x2311` Room temp. radio sensor time since lasr rec., `0x2312` Room temp. radio sensor time since lasr rec., `0x2313` Room temp. radio sensor time since lasr rec., `0x2314` Room temp. radio sensor time since lasr rec., `0x2319` Room temp. radio sensor soft. ver. before dot, `0x231A` Room temp. radio sensor soft. ver. before dot … (+11)

### 0x0801F150 FUN_0801f150
42 B; opis: OPIS_FUNKCJI; scenariusze: nie wykonana; C: 4679

### 0x0801F184 FUN_0801f184
34 B; opis: OPIS_FUNKCJI; scenariusze: start_jalowy, pellet_stan_0, pellet_stan_6, pellet_stan_7, pellet_stan_1, pellet_stan_2, pellet_stan_5, CO1-4_mieszacze, bufor_solar_CWU, kaskada, wylaczenie, drewno, magazyn_cisnienie_przeglad, brak_modulow; C: 4696
- wołana przez: `0x0801DABA`, `0x08028148`, `0x08028D68`, `0x08062E36`, `0x08064010`, `0x0806955E`, `0x0806967C`, `0x080756EE`, `0x08075D50`
- woła: `0x0801E152`, `0x0801E178`, `0x0801E5FC`, `0x0801E6D4`
- obiekty (r0): 0x20010C58, 0x20010C70, 0x20010C88, 0x20010CA0, 0x20010CB8, 0x20010CD0, 0x20010CE8, 0x20010D00 … (+40)

### 0x0801F1A6 FUN_0801f1a6
2 B; opis: OPIS_FUNKCJI; scenariusze: start_jalowy, pellet_stan_0, pellet_stan_6, pellet_stan_7, pellet_stan_1, pellet_stan_2, pellet_stan_5, CO1-4_mieszacze, bufor_solar_CWU, kaskada, wylaczenie, drewno, magazyn_cisnienie_przeglad, brak_modulow; C: 4709
- wołana przez: `0x080258D8` blower_output_ramp, `0x080696CE`

### 0x0801F1A8 FUN_0801f1a8
34 B; opis: OPIS_FUNKCJI; scenariusze: start_jalowy, pellet_stan_0, pellet_stan_6, pellet_stan_7, pellet_stan_1, pellet_stan_2, pellet_stan_5, CO1-4_mieszacze, bufor_solar_CWU, kaskada, wylaczenie, drewno, magazyn_cisnienie_przeglad, brak_modulow; C: 4722
- woła: `0x0801E7B0`, `0x0801E7D0`
- obiekty (r0): 0x20010EB0, 0x20010FA0, 0x200110A8

### 0x0801F1CA FUN_0801f1ca
18 B; opis: OPIS_FUNKCJI; scenariusze: nie wykonana; C: 4735

### 0x0801F1DC FUN_0801f1dc
64 B; opis: OPIS_FUNKCJI; scenariusze: nie wykonana; C: 4755

### 0x0801F224 FUN_0801f224
34 B; opis: OPIS_FUNKCJI, PROTOKOL_CAN, PSEUDOKOD_STEROWNIKA; scenariusze: start_jalowy, pellet_stan_0, pellet_stan_6, pellet_stan_7, pellet_stan_1, pellet_stan_2, pellet_stan_5, CO1-4_mieszacze, bufor_solar_CWU, kaskada, wylaczenie, drewno, magazyn_cisnienie_przeglad, brak_modulow; C: 4775
- woła: `0x0807E59C` CanSend
- obiekty (r0): 0x200111E0

### 0x0801F246 FUN_0801f246
54 B; opis: PROTOKOL_CAN; scenariusze: start_jalowy, pellet_stan_0, pellet_stan_6, pellet_stan_7, pellet_stan_1, pellet_stan_2, pellet_stan_5, CO1-4_mieszacze, bufor_solar_CWU, kaskada, wylaczenie, drewno, magazyn_cisnienie_przeglad, brak_modulow; C: 4792
- wołana przez: `0x08028D68`
- woła: `0x0807E59C` CanSend
- obiekty (r0): 0x200111E0

### 0x0801F27C FUN_0801f27c
2 B; opis: OPIS_FUNKCJI; scenariusze: nie wykonana; C: 4809

### 0x0801F288 FUN_0801f288
126 B; opis: OPIS_FUNKCJI; scenariusze: nie wykonana; C: 4827

### 0x0801F310 FUN_0801f310
70 B; opis: LOGIKA_PALNIKA; scenariusze: nie wykonana; C: 4852

### 0x0801F36C FUN_0801f36c
96 B; opis: OPIS_FUNKCJI; scenariusze: nie wykonana; C: 4869

### 0x0801F3DC FUN_0801f3dc
70 B; opis: OPIS_FUNKCJI, PSEUDOKOD_STEROWNIKA; scenariusze: start_jalowy, pellet_stan_0, pellet_stan_6, pellet_stan_7, pellet_stan_1, pellet_stan_2, pellet_stan_5, CO1-4_mieszacze, bufor_solar_CWU, kaskada, wylaczenie, drewno, magazyn_cisnienie_przeglad, brak_modulow; C: 4896
- woła: `0x0801F424`, `0x0801F7BE`, `0x0801F7DA`, `0x080263F8`
- obiekty (r0): regulator mocy+0x120

### 0x0801F424 FUN_0801f424
328 B; opis: OPIS_FUNKCJI; scenariusze: nie wykonana; C: 4918
- wołana przez: `0x0801F3DC`
- woła: `0x0801F556`, `0x0801F5E2`, `0x0801F648`, `0x0801F78E`, `0x0802516C` alarm_test
- obiekty (r0): regulator mocy+0x120
- alarmy: 140 Brak ognia/opału (sprawdza)

### 0x0801F556 FUN_0801f556
140 B; opis: OPIS_FUNKCJI; scenariusze: nie wykonana; C: 5137
- wołana przez: `0x0801F424`
- woła: `0x0802070A`, `0x08020A44`, `0x0802640A`
- obiekty (r0): regulator mocy+0x120

### 0x0801F5E2 FUN_0801f5e2
102 B; opis: OPIS_FUNKCJI; scenariusze: nie wykonana; C: 5173
- wołana przez: `0x0801F424`
- woła: `0x0802640A`
- obiekty (r0): regulator mocy+0x120

### 0x0801F648 FUN_0801f648
240 B; opis: OPIS_FUNKCJI; scenariusze: nie wykonana; C: 5204
- wołana przez: `0x0801F424`
- woła: `0x0801F738`, `0x0801F7F8`, `0x080252D6` map_linear, `0x0802640A`, `0x08026430`
- obiekty (r0): regulator mocy+0x120

### 0x0801F738 FUN_0801f738
86 B; opis: ALARMY, OPIS_FUNKCJI; scenariusze: nie wykonana; C: 5290
- wołana przez: `0x0801F648`
- woła: `0x08020A44`, `0x08025198` alarm_raise
- obiekty (r0): regulator mocy+0x120
- alarmy: 140 Brak ognia/opału (zgłasza)

### 0x0801F78E LUKA_0801f78e
34 B; opis: OPIS_FUNKCJI; scenariusze: nie wykonana; C: brak
- wołana przez: `0x0801F424`
- obiekty (r0): regulator mocy+0x120

### 0x0801F7B0 FUN_0801f7b0
14 B; opis: OPIS_FUNKCJI; scenariusze: nie wykonana; C: 5322

### 0x0801F7BE FUN_0801f7be
28 B; opis: OPIS_FUNKCJI; scenariusze: nie wykonana; C: 5361
- wołana przez: `0x0801F3DC`
- obiekty (r0): regulator mocy+0x120

### 0x0801F7DA FUN_0801f7da
30 B; opis: OPIS_FUNKCJI; scenariusze: nie wykonana; C: 5374
- wołana przez: `0x0801F3DC`
- obiekty (r0): regulator mocy+0x120

### 0x0801F7F8 FUN_0801f7f8
70 B; opis: OPIS_FUNKCJI; scenariusze: nie wykonana; C: 5400
- wołana przez: `0x0801F648`
- obiekty (r0): regulator mocy+0x120

### 0x0801F83E FUN_0801f83e
10 B; opis: OPIS_FUNKCJI; scenariusze: nie wykonana; C: 5443

### 0x0801F848 FUN_0801f848
28 B; opis: OPIS_FUNKCJI; scenariusze: nie wykonana; C: 5452

### 0x0801F868 FUN_0801f868
44 B; opis: OPIS_FUNKCJI; scenariusze: pellet_stan_0, pellet_stan_6, pellet_stan_7, pellet_stan_1, pellet_stan_2, pellet_stan_5, CO1-4_mieszacze, bufor_solar_CWU, kaskada, wylaczenie, drewno, magazyn_cisnienie_przeglad, brak_modulow; C: 5466
- woła: `0x0801F8CA`
- obiekty (r0): 0x2001120C

### 0x0801F894 FUN_0801f894
54 B; opis: OPIS_FUNKCJI; scenariusze: pellet_stan_0, pellet_stan_6, pellet_stan_7, pellet_stan_1, pellet_stan_2, pellet_stan_5, CO1-4_mieszacze, bufor_solar_CWU, kaskada, wylaczenie, drewno, magazyn_cisnienie_przeglad, brak_modulow; C: 5480
- wołana przez: `0x08073B80` can_rx_dispatch
- obiekty (r0): 0x2001120C

### 0x0801F8CA FUN_0801f8ca
80 B; opis: OPIS_FUNKCJI; scenariusze: pellet_stan_0, pellet_stan_6, pellet_stan_7, pellet_stan_1, pellet_stan_2, pellet_stan_5, CO1-4_mieszacze, bufor_solar_CWU, kaskada, wylaczenie, drewno, magazyn_cisnienie_przeglad, brak_modulow; C: 5501
- wołana przez: `0x0801F868`
- woła: `0x0807E59C` CanSend
- obiekty (r0): 0x2001120C

### 0x0801F958 FUN_0801f958
90 B; opis: OPIS_FUNKCJI; scenariusze: nie wykonana; C: 5565

### 0x0801F9B2 FUN_0801f9b2
408 B; opis: OPIS_FUNKCJI, PROTOKOL_CAN; scenariusze: nie wykonana; C: 5598

### 0x0801FD78 FUN_0801fd78
26 B; opis: OPIS_FUNKCJI; scenariusze: nie wykonana; C: 5732

### 0x0801FD98 FUN_0801fd98
42 B; opis: OPIS_FUNKCJI; scenariusze: nie wykonana; C: 5744

### 0x0801FDC8 FUN_0801fdc8
26 B; opis: OPIS_FUNKCJI; scenariusze: nie wykonana; C: 5758

### 0x0801FDE8 FUN_0801fde8
36 B; opis: OPIS_FUNKCJI; scenariusze: nie wykonana; C: 5770

### 0x0801FE10 FUN_0801fe10
22 B; opis: OPIS_FUNKCJI; scenariusze: nie wykonana; C: 5783

### 0x0801FE2C FUN_0801fe2c
26 B; opis: OPIS_FUNKCJI; scenariusze: nie wykonana; C: 5795

### 0x0801FE50 FUN_0801fe50
18 B; opis: OPIS_FUNKCJI; scenariusze: nie wykonana; C: 5808

### 0x0801FE68 FUN_0801fe68
60 B; opis: OPIS_FUNKCJI; scenariusze: nie wykonana; C: 5819

### 0x0801FEA4 FUN_0801fea4
16 B; opis: OPIS_FUNKCJI, PSEUDOKOD_STEROWNIKA; scenariusze: start_jalowy, pellet_stan_0, pellet_stan_6, pellet_stan_7, pellet_stan_1, pellet_stan_2, pellet_stan_5, CO1-4_mieszacze, bufor_solar_CWU, kaskada, wylaczenie, drewno, magazyn_cisnienie_przeglad, brak_modulow; C: 5841
- obiekty (r0): 0x200114CC, 0x200241E8, T zewn.+0x70, T zewn.+0x88

### 0x0801FEB4 FUN_0801feb4
102 B; opis: PROTOKOL_CAN; scenariusze: pellet_stan_0, pellet_stan_6, pellet_stan_7, pellet_stan_1, pellet_stan_2, pellet_stan_5, CO1-4_mieszacze, bufor_solar_CWU, kaskada, wylaczenie, drewno, magazyn_cisnienie_przeglad, brak_modulow; C: 5861
- wołana przez: `0x08073B80` can_rx_dispatch
- obiekty (r0): 0x200114CC, 0x200241E8, T zewn.+0x70, T zewn.+0x88
- zapisuje: `0x365C` Vide room 1 sw. ver. before dot, `0x365D` Vide room 2 sw. ver. before dot, `0x365E` Vide room 3 sw. ver. before dot, `0x365F` Vide room 4 sw. ver. before dot, `0x3660` Vide room 1 sw. ver. after dot, `0x3661` Vide room 2 sw. ver. after dot, `0x3662` Vide room 3 sw. ver. after dot, `0x3663` Vide room 4 sw. ver. after dot

### 0x0801FF24 FUN_0801ff24
22 B; opis: ANALIZA_FUNKCJI, PROTOKOL_CAN; scenariusze: nie wykonana; C: 5899
- wołana przez: `0x0806E834` room_sensor_read
- obiekty (r0): 0x200114CC, 0x200241E8, T zewn.+0x70, T zewn.+0x88

### 0x0801FF3A FUN_0801ff3a
10 B; opis: LOGIKA_PALNIKA; scenariusze: drewno; C: 5921
- wołana przez: `0x080631C6`, `0x08063F88` burner_state_save_load
- obiekty (r0): 0x20014448

### 0x0801FF44 FUN_0801ff44
12 B; opis: OPIS_FUNKCJI; scenariusze: nie wykonana; C: 5932

### 0x0801FF50 sdo_server_handler
30 B; opis: OPIS_FUNKCJI; scenariusze: pellet_stan_0, pellet_stan_6, pellet_stan_7, pellet_stan_1, pellet_stan_2, pellet_stan_5, CO1-4_mieszacze, bufor_solar_CWU, kaskada, wylaczenie, drewno, magazyn_cisnienie_przeglad, brak_modulow; C: 5944
- wołana przez: `0x08073B80` can_rx_dispatch
- woła: `0x0801FF70`, `0x080200D0`
- obiekty (r0): 0x200114C0

### 0x0801FF70 FUN_0801ff70
344 B; opis: MAPA_SYSTEMU, OPIS_FUNKCJI, PROTOKOL_CAN; scenariusze: CO1-4_mieszacze, bufor_solar_CWU, kaskada, wylaczenie, drewno, magazyn_cisnienie_przeglad; C: 6222
- wołana przez: `0x0801FF50` sdo_server_handler
- woła: `0x08020FC2`, `0x080215F6` param_lookup, `0x08021812` param_setter, `0x0807E59C` CanSend
- obiekty (r0): 0x200114C0

### 0x080200D0 FUN_080200d0
774 B; opis: OPIS_FUNKCJI; scenariusze: nie wykonana; C: 6328
- wołana przez: `0x0801FF50` sdo_server_handler
- woła: `0x08020FC2`, `0x080215F6` param_lookup, `0x0802167A`, `0x080216E6`, `0x08024728`, `0x0807E59C` CanSend
- obiekty (r0): 0x200114C0

### 0x080203EC FUN_080203ec
40 B; opis: OPIS_FUNKCJI; scenariusze: nie wykonana; C: 6520

### 0x08020418 FUN_08020418
48 B; opis: OPIS_FUNKCJI; scenariusze: nie wykonana; C: 6539

### 0x0802044C FUN_0802044c
22 B; opis: OPIS_FUNKCJI; scenariusze: nie wykonana; C: 6559

### 0x08020468 FUN_08020468
60 B; opis: OPIS_FUNKCJI; scenariusze: nie wykonana; C: 6571

### 0x080204A4 FUN_080204a4
128 B; opis: LOGIKA_PALNIKA, OPIS_FUNKCJI, PROTOKOL_CAN, PSEUDOKOD_STEROWNIKA; scenariusze: start_jalowy, pellet_stan_0, pellet_stan_6, pellet_stan_7, pellet_stan_1, pellet_stan_2, pellet_stan_5, CO1-4_mieszacze, bufor_solar_CWU, kaskada, wylaczenie, drewno, magazyn_cisnienie_przeglad, brak_modulow; C: 6593
- woła: `0x08020530`, `0x08073726`
- obiekty (r0): 0x2002435C
- czyta: `0x2211` Buffer needed temp. [°C], `0x350C` Is this device cascade master, `0x3511` Cascade master power level, `0x3512` Cascade slave 1 power level, `0x3513` Cascade slave 2 power level, `0x3514` Cascade slave 3 power level, `0x3519` Cascade current power lvel
- zapisuje: `0x3004` Virt. energy consumer requested temp [C]

### 0x08020530 FUN_08020530
212 B; opis: PSEUDOKOD_STEROWNIKA; scenariusze: kaskada; C: 6639
- wołana przez: `0x080204A4`
- woła: `0x08020604`, `0x08026836`
- obiekty (r0): 0x2002435C
- czyta: `0x2112` Buffer top measured temperature, `0x2280` Buffer top set temperature, `0x3515` Cascade minimal energy [%], `0x3516` Cascade maximal energy [%], `0x3517` Cascade time to inc power lvel [min], `0x3518` Cascade time to dec power lvel [min], `0x3519` Cascade current power lvel, `0x351B` Cascade timer to inc power lvel [s], `0x351C` Cascade timer to dec power lvel [s]
- zapisuje: `0x3519` Cascade current power lvel, `0x351B` Cascade timer to inc power lvel [s], `0x351C` Cascade timer to dec power lvel [s]

### 0x08020604 FUN_08020604
60 B; opis: OPIS_FUNKCJI; scenariusze: kaskada; C: 6719
- wołana przez: `0x08020530`
- obiekty (r0): 0x2002435C
- czyta: `0x3511` Cascade master power level, `0x3512` Cascade slave 1 power level, `0x3513` Cascade slave 2 power level, `0x3514` Cascade slave 3 power level, `0x351A` Cascade slaves number

### 0x08020640 FUN_08020640
8 B; opis: ANALIZA_FUNKCJI, LOGIKA_PALNIKA; scenariusze: nie wykonana; C: 6740
- wołana przez: `0x080634FE` burner_fireup

### 0x08020648 FUN_08020648
18 B; opis: OPIS_FUNKCJI; scenariusze: start_jalowy, pellet_stan_0, pellet_stan_6, pellet_stan_7, pellet_stan_1, pellet_stan_2, pellet_stan_5, CO1-4_mieszacze, bufor_solar_CWU, kaskada, wylaczenie, drewno, magazyn_cisnienie_przeglad, brak_modulow; C: 6750
- wołana przez: `0x08063D0E`, `0x08063D44`

### 0x0802065A LUKA_0802065a
18 B; opis: OPIS_FUNKCJI; scenariusze: start_jalowy, pellet_stan_0, pellet_stan_6, pellet_stan_7, pellet_stan_1, pellet_stan_2, pellet_stan_5, CO1-4_mieszacze, bufor_solar_CWU, kaskada, wylaczenie, drewno, magazyn_cisnienie_przeglad, brak_modulow; C: brak
- wołana przez: `0x08063D0E`

### 0x0802066C FUN_0802066c
36 B; opis: OPIS_FUNKCJI; scenariusze: nie wykonana; C: 6766

### 0x08020690 FUN_08020690
122 B; opis: OPIS_FUNKCJI; scenariusze: nie wykonana; C: 6780

### 0x0802070A FUN_0802070a
84 B; opis: LOGIKA_PALNIKA; scenariusze: nie wykonana; C: 6824
- wołana przez: `0x0801F556`, `0x080634FE` burner_fireup

### 0x0802075E FUN_0802075e
46 B; opis: OPIS_FUNKCJI; scenariusze: pellet_stan_5, CO1-4_mieszacze, bufor_solar_CWU, kaskada, magazyn_cisnienie_przeglad, brak_modulow; C: 6864
- wołana przez: `0x0806391C`
- woła: `0x0802078C`

### 0x0802078C FUN_0802078c
84 B; opis: OPIS_FUNKCJI; scenariusze: pellet_stan_5, CO1-4_mieszacze, bufor_solar_CWU, kaskada, magazyn_cisnienie_przeglad, brak_modulow; C: 6890
- wołana przez: `0x0802075E`

### 0x080207E0 LUKA_080207e0
6 B; opis: OPIS_FUNKCJI; scenariusze: nie wykonana; C: brak
- wołana przez: `0x0806391C`

### 0x0802089C FUN_0802089c
8 B; opis: OPIS_FUNKCJI; scenariusze: pellet_stan_7; C: 6928
- wołana przez: `0x080636D2`, `0x08064232`

### 0x080208A4 FUN_080208a4
8 B; opis: PSEUDOKOD_STEROWNIKA; scenariusze: nie wykonana; C: 6938
- wołana przez: `0x08075DD6`

### 0x080208AC FUN_080208ac
12 B; opis: LOGIKA_PALNIKA; scenariusze: brak_modulow; C: 6948
- wołana przez: `0x080691AA`

### 0x080208C4 FUN_080208c4
32 B; opis: OPIS_FUNKCJI; scenariusze: nie wykonana; C: 6958

### 0x080208E8 FUN_080208e8
50 B; opis: OPIS_FUNKCJI; scenariusze: nie wykonana; C: 6977

### 0x08020924 flame_detector_update
66 B; opis: LOGIKA_PALNIKA, OPIS_FUNKCJI, PSEUDOKOD_STEROWNIKA, SPECYFIKACJA_ZAMIENNIKA; scenariusze: start_jalowy, pellet_stan_0, pellet_stan_6, pellet_stan_7, pellet_stan_1, pellet_stan_2, pellet_stan_5, CO1-4_mieszacze, bufor_solar_CWU, kaskada, wylaczenie, drewno, magazyn_cisnienie_przeglad, brak_modulow; C: 6998
- woła: `0x0801EDD0`
- obiekty (r0): 0x20014428
- czyta: `0x2250` Burner brightness, `0x226A` Brightness threshold

### 0x08020966 FUN_08020966
4 B; opis: LOGIKA_PALNIKA; scenariusze: start_jalowy, pellet_stan_0, pellet_stan_6, pellet_stan_7, pellet_stan_1, pellet_stan_2, pellet_stan_5, CO1-4_mieszacze, bufor_solar_CWU, kaskada, wylaczenie, drewno, magazyn_cisnienie_przeglad, brak_modulow; C: 7029
- wołana przez: `0x080633C6`, `0x080634FE` burner_fireup, `0x080636D2`, `0x0806391C`, `0x080731AA`
- obiekty (r0): 0x20014428

### 0x08020974 FUN_08020974
74 B; opis: OPIS_FUNKCJI; scenariusze: nie wykonana; C: 7047

### 0x080209BE FUN_080209be
120 B; opis: AUDYT_SPOJNOSCI, LOGIKA_PALNIKA, OPIS_FUNKCJI, PSEUDOKOD_STEROWNIKA; scenariusze: start_jalowy, pellet_stan_0, pellet_stan_6, pellet_stan_7, pellet_stan_1, pellet_stan_2, pellet_stan_5, CO1-4_mieszacze, bufor_solar_CWU, kaskada, wylaczenie, drewno, magazyn_cisnienie_przeglad, brak_modulow; C: 7073
- woła: `0x08020A48`, `0x08020A9A`
- obiekty (r0): 0x20014448
- czyta: `0x2001` Boiler temp[dC]

### 0x08020A44 FUN_08020a44
4 B; opis: OPIS_FUNKCJI; scenariusze: nie wykonana; C: 7117
- wołana przez: `0x0801F556`, `0x0801F738`, `0x08063026`, `0x080630D4`
- obiekty (r0): 0x20014448

### 0x08020A48 FUN_08020a48
82 B; opis: OPIS_FUNKCJI; scenariusze: pellet_stan_1, wylaczenie, drewno, magazyn_cisnienie_przeglad, brak_modulow; C: 7126
- wołana przez: `0x080209BE`
- obiekty (r0): 0x20014448
- czyta: `0x2001` Boiler temp[dC]

### 0x08020A9A FUN_08020a9a
60 B; opis: OPIS_FUNKCJI; scenariusze: start_jalowy, pellet_stan_0, pellet_stan_6, pellet_stan_7, pellet_stan_1, pellet_stan_2, pellet_stan_5, CO1-4_mieszacze, bufor_solar_CWU, kaskada, wylaczenie, drewno, magazyn_cisnienie_przeglad, brak_modulow; C: 7166
- wołana przez: `0x080209BE`
- obiekty (r0): 0x20014448

### 0x08020AD6 FUN_08020ad6
6 B; opis: OPIS_FUNKCJI; scenariusze: nie wykonana; C: 7196

### 0x08020ADC FUN_08020adc
42 B; opis: OPIS_FUNKCJI; scenariusze: nie wykonana; C: 7205

### 0x08020B10 FUN_08020b10
90 B; opis: OPIS_FUNKCJI, PSEUDOKOD_STEROWNIKA; scenariusze: start_jalowy, pellet_stan_0, pellet_stan_6, pellet_stan_7, pellet_stan_1, pellet_stan_2, pellet_stan_5, CO1-4_mieszacze, bufor_solar_CWU, kaskada, wylaczenie, drewno, magazyn_cisnienie_przeglad, brak_modulow; C: 7222
- woła: `0x0801EBA0`
- obiekty (r0): 0x20014488
- czyta: `0x2001` Boiler temp[dC]
- zapisuje: `0x2119` Exhaust gas temperature (2) [C]

### 0x08020B6A FUN_08020b6a
4 B; opis: OPIS_FUNKCJI; scenariusze: nie wykonana; C: 7258
- wołana przez: `0x0806391C`
- obiekty (r0): 0x20014488

### 0x08020B6E FUN_08020b6e
6 B; opis: OPIS_FUNKCJI; scenariusze: nie wykonana; C: 7267

### 0x08020B74 FUN_08020b74
34 B; opis: OPIS_FUNKCJI; scenariusze: nie wykonana; C: 7277

### 0x08020B9C FUN_08020b9c
50 B; opis: OPIS_FUNKCJI; scenariusze: nie wykonana; C: 7292

### 0x08020BCE FUN_08020bce
6 B; opis: OPIS_FUNKCJI; scenariusze: nie wykonana; C: 7314

### 0x08020BD4 FUN_08020bd4
40 B; opis: OPIS_FUNKCJI; scenariusze: nie wykonana; C: 7323

### 0x08020BFC FUN_08020bfc
162 B; opis: OPIS_FUNKCJI, PSEUDOKOD_STEROWNIKA; scenariusze: start_jalowy, pellet_stan_0, pellet_stan_6, pellet_stan_7, pellet_stan_1, pellet_stan_2, pellet_stan_5, CO1-4_mieszacze, bufor_solar_CWU, kaskada, wylaczenie, drewno, magazyn_cisnienie_przeglad, brak_modulow; C: 7341
- woła: `0x0801E5C2`, `0x08027DB8`
- obiekty (r0): 0x200144A8
- czyta: `0x2001` Boiler temp[dC], `0x4000` Boiler return temp [dC]

### 0x08020CB4 FUN_08020cb4
30 B; opis: PSEUDOKOD_STEROWNIKA; scenariusze: nie wykonana; C: 7380

### 0x08020CD2 FUN_08020cd2
126 B; opis: LOGIKA_PALNIKA, PSEUDOKOD_STEROWNIKA, REGULATORY_PID; scenariusze: start_jalowy, pellet_stan_0, pellet_stan_6, pellet_stan_7, pellet_stan_1, pellet_stan_2, pellet_stan_5, CO1-4_mieszacze, bufor_solar_CWU, kaskada, wylaczenie, drewno, magazyn_cisnienie_przeglad, brak_modulow; C: 7394
- wołana przez: `0x080264F4` buffer_tick, `0x08068A68` boiler_main_tick, `0x080690BA`
- woła: `0x08025260`
- obiekty (r0): 0x20013EA0, 0x20013EB8

### 0x08020D50 FUN_08020d50
36 B; opis: OPIS_FUNKCJI; scenariusze: nie wykonana; C: 7433
- wołana przez: `0x080264F4` buffer_tick
- obiekty (r0): bufor+0x8

### 0x08020D74 FUN_08020d74
94 B; opis: LOGIKA_PALNIKA; scenariusze: start_jalowy, pellet_stan_0, pellet_stan_6, pellet_stan_7, pellet_stan_1, pellet_stan_2, pellet_stan_5, CO1-4_mieszacze, bufor_solar_CWU, kaskada, wylaczenie, drewno, magazyn_cisnienie_przeglad, brak_modulow; C: 7452
- wołana przez: `0x080264F4` buffer_tick, `0x08068A68` boiler_main_tick
- obiekty (r0): kocioł+0x8, bufor+0x8

### 0x08020DD2 FUN_08020dd2
26 B; opis: LOGIKA_PALNIKA, PSEUDOKOD_STEROWNIKA; scenariusze: start_jalowy, pellet_stan_0, pellet_stan_6, pellet_stan_7, pellet_stan_1, pellet_stan_2, pellet_stan_5, CO1-4_mieszacze, bufor_solar_CWU, kaskada, wylaczenie, drewno, magazyn_cisnienie_przeglad, brak_modulow; C: 7499
- wołana przez: `0x080264F4` buffer_tick, `0x08068A68` boiler_main_tick
- obiekty (r0): kocioł+0x8, bufor+0x8

### 0x08020DEC FUN_08020dec
26 B; opis: OPIS_FUNKCJI, PSEUDOKOD_STEROWNIKA; scenariusze: start_jalowy, pellet_stan_0, pellet_stan_6, pellet_stan_7, pellet_stan_1, pellet_stan_2, pellet_stan_5, CO1-4_mieszacze, bufor_solar_CWU, kaskada, wylaczenie, drewno, magazyn_cisnienie_przeglad, brak_modulow; C: 7513
- wołana przez: `0x08068A68` boiler_main_tick
- obiekty (r0): kocioł+0x8

### 0x08020E06 FUN_08020e06
26 B; opis: LOGIKA_PALNIKA; scenariusze: start_jalowy, pellet_stan_0, pellet_stan_6, pellet_stan_7, pellet_stan_1, pellet_stan_2, pellet_stan_5, CO1-4_mieszacze, bufor_solar_CWU, kaskada, wylaczenie, drewno, magazyn_cisnienie_przeglad, brak_modulow; C: 7527
- wołana przez: `0x080264F4` buffer_tick, `0x08068A68` boiler_main_tick
- obiekty (r0): kocioł+0x8, bufor+0x8

### 0x08020E20 FUN_08020e20
36 B; opis: ANALIZA_FUNKCJI, LOGIKA_PALNIKA, PSEUDOKOD_STEROWNIKA; scenariusze: pellet_stan_0, magazyn_cisnienie_przeglad, brak_modulow; C: 7541
- wołana przez: `0x08068A68` boiler_main_tick, `0x08069158`
- obiekty (r0): kocioł+0x8

### 0x08020E44 FUN_08020e44
16 B; opis: OPIS_FUNKCJI; scenariusze: start_jalowy, pellet_stan_0, pellet_stan_6, pellet_stan_7, pellet_stan_1, pellet_stan_2, pellet_stan_5, CO1-4_mieszacze, bufor_solar_CWU, kaskada, wylaczenie, drewno, magazyn_cisnienie_przeglad, brak_modulow; C: 7560
- wołana przez: `0x08068A68` boiler_main_tick
- woła: `0x08020E54`, `0x08020EAA`

### 0x08020E54 FUN_08020e54
40 B; opis: OPIS_FUNKCJI; scenariusze: start_jalowy, pellet_stan_0, pellet_stan_6, pellet_stan_7, pellet_stan_1, pellet_stan_2, pellet_stan_5, CO1-4_mieszacze, bufor_solar_CWU, kaskada, wylaczenie, drewno, magazyn_cisnienie_przeglad, brak_modulow; C: 7603
- wołana przez: `0x08020E44`
- obiekty (r0): kocioł+0x8

### 0x08020E7C FUN_08020e7c
46 B; opis: OPIS_FUNKCJI; scenariusze: start_jalowy, pellet_stan_0, pellet_stan_6, pellet_stan_7, pellet_stan_1, pellet_stan_2, pellet_stan_5, CO1-4_mieszacze, bufor_solar_CWU, kaskada, wylaczenie, drewno, magazyn_cisnienie_przeglad, brak_modulow; C: 7625
- wołana przez: `0x08020EAA`
- obiekty (r0): kocioł+0x8

### 0x08020EAA FUN_08020eaa
134 B; opis: OPIS_FUNKCJI; scenariusze: start_jalowy, pellet_stan_0, pellet_stan_6, pellet_stan_7, pellet_stan_1, pellet_stan_2, pellet_stan_5, CO1-4_mieszacze, bufor_solar_CWU, kaskada, wylaczenie, drewno, magazyn_cisnienie_przeglad, brak_modulow; C: 7647
- wołana przez: `0x08020E44`
- woła: `0x08020E7C`
- obiekty (r0): kocioł+0x8
- czyta: `0x3708` Boiler pump overrun [min]

### 0x08020F30 FUN_08020f30
26 B; opis: OPIS_FUNKCJI; scenariusze: start_jalowy, pellet_stan_0, pellet_stan_6, pellet_stan_7, pellet_stan_1, pellet_stan_2, pellet_stan_5, CO1-4_mieszacze, bufor_solar_CWU, kaskada, wylaczenie, drewno, magazyn_cisnienie_przeglad, brak_modulow; C: 7687
- wołana przez: `0x08068A68` boiler_main_tick
- obiekty (r0): kocioł+0x8

### 0x08020F4A FUN_08020f4a
120 B; opis: OPIS_FUNKCJI; scenariusze: start_jalowy, pellet_stan_0, pellet_stan_6, pellet_stan_7, pellet_stan_1, pellet_stan_2, pellet_stan_5, CO1-4_mieszacze, bufor_solar_CWU, kaskada, wylaczenie, drewno, magazyn_cisnienie_przeglad, brak_modulow; C: 7701
- wołana przez: `0x08011A64`
- obiekty (r0): T zewn.+0x174

### 0x08020FC2 FUN_08020fc2
10 B; opis: OPIS_FUNKCJI; scenariusze: pellet_stan_0, pellet_stan_6, pellet_stan_7, pellet_stan_1, pellet_stan_2, pellet_stan_5, CO1-4_mieszacze, bufor_solar_CWU, kaskada, wylaczenie, drewno, magazyn_cisnienie_przeglad, brak_modulow; C: 7779
- wołana przez: `0x0801FF70`, `0x080200D0`, `0x08021368`, `0x08072B22`

### 0x08020FCC FUN_08020fcc
2 B; opis: OPIS_FUNKCJI; scenariusze: nie wykonana; C: 7788

### 0x08020FCE FUN_08020fce
62 B; opis: OPIS_FUNKCJI, PSEUDOKOD_STEROWNIKA; scenariusze: start_jalowy, pellet_stan_0, pellet_stan_6, pellet_stan_7, pellet_stan_1, pellet_stan_2, pellet_stan_5, CO1-4_mieszacze, bufor_solar_CWU, kaskada, wylaczenie, drewno, magazyn_cisnienie_przeglad, brak_modulow; C: 7797
- woła: `0x0802117C` param_push_changed, `0x080212A6` param_resync, `0x08021368`
- obiekty (r0): 0x20008D84

### 0x0802100C FUN_0802100c
302 B; opis: OPIS_FUNKCJI; scenariusze: nie wykonana; C: 7878

### 0x0802113A FUN_0802113a
66 B; opis: OPIS_FUNKCJI; scenariusze: nie wykonana; C: 8010

### 0x0802117C param_push_changed
298 B; opis: LOGIKA_PALNIKA, PSEUDOKOD_STEROWNIKA; scenariusze: start_jalowy, pellet_stan_0, pellet_stan_6, pellet_stan_7, pellet_stan_1, pellet_stan_2, pellet_stan_5, CO1-4_mieszacze, bufor_solar_CWU, kaskada, wylaczenie, drewno, magazyn_cisnienie_przeglad, brak_modulow; C: 8032
- wołana przez: `0x08020FCE`
- woła: `0x080215F6` param_lookup, `0x08024728`
- obiekty (r0): 0x20008D84

### 0x080212A6 param_resync
194 B; opis: OPIS_FUNKCJI; scenariusze: pellet_stan_7, pellet_stan_1, pellet_stan_2, pellet_stan_5, CO1-4_mieszacze, bufor_solar_CWU, kaskada, wylaczenie, drewno, magazyn_cisnienie_przeglad, brak_modulow; C: 8142
- wołana przez: `0x08020FCE`
- woła: `0x080215F6` param_lookup, `0x08024728`, `0x08024734`
- obiekty (r0): 0x20008D84

### 0x08021368 FUN_08021368
204 B; opis: OPIS_FUNKCJI; scenariusze: start_jalowy, pellet_stan_0, pellet_stan_6, pellet_stan_7, pellet_stan_1, pellet_stan_2, pellet_stan_5, CO1-4_mieszacze, bufor_solar_CWU, kaskada, wylaczenie, drewno, magazyn_cisnienie_przeglad, brak_modulow; C: 8217
- wołana przez: `0x08020FCE`
- woła: `0x08020FC2`, `0x080215F0`, `0x080215F6` param_lookup, `0x08024728`
- obiekty (r0): 0x20008D84

### 0x0802143C param_register
286 B; opis: OPIS_FUNKCJI; scenariusze: nie wykonana; C: 8297

### 0x0802155A FUN_0802155a
98 B; opis: OPIS_FUNKCJI; scenariusze: nie wykonana; C: 8393

### 0x080215BC FUN_080215bc
58 B; opis: OPIS_FUNKCJI; scenariusze: nie wykonana; C: 8444

### 0x080215F6 param_lookup
132 B; opis: LOGIKA_PALNIKA, REGULATORY_PID; scenariusze: start_jalowy, pellet_stan_0, pellet_stan_6, pellet_stan_7, pellet_stan_1, pellet_stan_2, pellet_stan_5, CO1-4_mieszacze, bufor_solar_CWU, kaskada, wylaczenie, drewno, magazyn_cisnienie_przeglad, brak_modulow; C: 8468
- wołana przez: `0x0801FF70`, `0x080200D0`, `0x0802117C` param_push_changed, `0x080212A6` param_resync, `0x08021368`, `0x08072638`, `0x08072B22`, `0x080731AA`
- woła: `0x08024728`

### 0x08021748 FUN_08021748
108 B; opis: OPIS_FUNKCJI; scenariusze: nie wykonana; C: 8630

### 0x080217B4 FUN_080217b4
94 B; opis: OPIS_FUNKCJI; scenariusze: nie wykonana; C: 8690

### 0x08021812 param_setter
484 B; opis: MAPA_SYSTEMU; scenariusze: CO1-4_mieszacze, bufor_solar_CWU, kaskada, wylaczenie, drewno, magazyn_cisnienie_przeglad; C: 8748
- wołana przez: `0x0801FF70`, `0x08072B22`
- woła: `0x08024734`

### 0x08021A1A FUN_08021a1a
6 B; opis: OPIS_FUNKCJI; scenariusze: nie wykonana; C: 8920

### 0x08021A20 FUN_08021a20
10070 B; opis: MAPA_SYSTEMU; scenariusze: nie wykonana; C: 8930

### 0x0802417C FUN_0802417c
610 B; opis: OPIS_FUNKCJI; scenariusze: nie wykonana; C: 10167

### 0x080243DE FUN_080243de
56 B; opis: OPIS_FUNKCJI; scenariusze: nie wykonana; C: 10206

### 0x08024416 FUN_08024416
40 B; opis: OPIS_FUNKCJI; scenariusze: nie wykonana; C: 10230

### 0x0802443E FUN_0802443e
46 B; opis: OPIS_FUNKCJI; scenariusze: nie wykonana; C: 10253

### 0x0802446C FUN_0802446c
40 B; opis: OPIS_FUNKCJI; scenariusze: nie wykonana; C: 10282

### 0x08024494 FUN_08024494
32 B; opis: OPIS_FUNKCJI; scenariusze: nie wykonana; C: 10306

### 0x08024534 FUN_08024534
12 B; opis: OPIS_FUNKCJI; scenariusze: nie wykonana; C: 10388

### 0x08024700 FUN_08024700
8 B; opis: OPIS_FUNKCJI; scenariusze: nie wykonana; C: 10402
- wołana przez: `0x08072B22`

### 0x08024708 FUN_08024708
8 B; opis: OPIS_FUNKCJI; scenariusze: nie wykonana; C: 10413
- wołana przez: `0x08072B22`

### 0x08024710 FUN_08024710
8 B; opis: OPIS_FUNKCJI; scenariusze: nie wykonana; C: 10424
- wołana przez: `0x08072B22`

### 0x08024718 FUN_08024718
8 B; opis: OPIS_FUNKCJI; scenariusze: nie wykonana; C: 10435
- wołana przez: `0x08072B22`

### 0x08024720 FUN_08024720
8 B; opis: OPIS_FUNKCJI; scenariusze: nie wykonana; C: 10446
- wołana przez: `0x08072B22`

### 0x08024764 FUN_08024764
40 B; opis: OPIS_FUNKCJI; scenariusze: start_jalowy, pellet_stan_0, pellet_stan_6, pellet_stan_7, pellet_stan_1, pellet_stan_2, pellet_stan_5, CO1-4_mieszacze, bufor_solar_CWU, kaskada, wylaczenie, drewno, magazyn_cisnienie_przeglad, brak_modulow; C: 10501
- wołana przez: `0x0801D92C`
- woła: `0x0801DD22`, `0x08027DC4`

### 0x0802478C FUN_0802478c
60 B; opis: OPIS_FUNKCJI; scenariusze: nie wykonana; C: 10519

### 0x080247C8 FUN_080247c8
74 B; opis: LOGIKA_PALNIKA, PSEUDOKOD_STEROWNIKA; scenariusze: start_jalowy, pellet_stan_0, pellet_stan_6, pellet_stan_7, pellet_stan_1, pellet_stan_2, pellet_stan_5, CO1-4_mieszacze, bufor_solar_CWU, kaskada, wylaczenie, drewno, magazyn_cisnienie_przeglad, brak_modulow; C: 10543
- wołana przez: `0x0801D92C`
- obiekty (r0): T zewn.+0xC0

### 0x08024824 FUN_08024824
36 B; opis: OPIS_FUNKCJI; scenariusze: nie wykonana; C: 10568

### 0x08024850 thunk_FUN_08027e28
4 B; opis: OPIS_FUNKCJI; scenariusze: nie wykonana; C: 10589

### 0x08024A70 FUN_08024a70
330 B; opis: OPIS_FUNKCJI; scenariusze: nie wykonana; C: 10820

### 0x08024BBA FUN_08024bba
90 B; opis: OPIS_FUNKCJI; scenariusze: start_jalowy, pellet_stan_0, pellet_stan_6, pellet_stan_7, pellet_stan_1, pellet_stan_2, pellet_stan_5, CO1-4_mieszacze, bufor_solar_CWU, kaskada, wylaczenie, drewno, magazyn_cisnienie_przeglad, brak_modulow; C: 10934
- wołana przez: `0x0801DB30`, `0x08024CC0`

### 0x08024C14 FUN_08024c14
26 B; opis: OPIS_FUNKCJI; scenariusze: start_jalowy, pellet_stan_0, pellet_stan_6, pellet_stan_7, pellet_stan_1, pellet_stan_2, pellet_stan_5, CO1-4_mieszacze, bufor_solar_CWU, kaskada, wylaczenie, drewno, magazyn_cisnienie_przeglad, brak_modulow; C: 10972
- wołana przez: `0x0801DB78`
- woła: `0x08024C58`, `0x08024CC0`

### 0x08024C2E FUN_08024c2e
42 B; opis: OPIS_FUNKCJI; scenariusze: nie wykonana; C: 11023

### 0x08024C58 FUN_08024c58
104 B; opis: LOGIKA_PALNIKA, OPIS_FUNKCJI; scenariusze: start_jalowy, pellet_stan_0, pellet_stan_6, pellet_stan_7, pellet_stan_1, pellet_stan_2, pellet_stan_5, CO1-4_mieszacze, bufor_solar_CWU, kaskada, wylaczenie, drewno, magazyn_cisnienie_przeglad, brak_modulow; C: 11040
- wołana przez: `0x08024C14`, `0x08024CC0`
- woła: `0x080248F2`

### 0x08024CC0 FUN_08024cc0
176 B; opis: OPIS_FUNKCJI; scenariusze: nie wykonana; C: 11081
- wołana przez: `0x08024C14`
- woła: `0x08024888`, `0x080248F2`, `0x08024BBA`, `0x08024C58`

### 0x08024D9C FUN_08024d9c
22 B; opis: OPIS_FUNKCJI; scenariusze: nie wykonana; C: 11146

### 0x08024DB8 FUN_08024db8
24 B; opis: OPIS_FUNKCJI; scenariusze: nie wykonana; C: 11158

### 0x08024DD0 FUN_08024dd0
54 B; opis: OPIS_FUNKCJI; scenariusze: nie wykonana; C: 11173
- wołana przez: `0x0801DD22`

### 0x08024E4C FUN_08024e4c
26 B; opis: OPIS_FUNKCJI; scenariusze: nie wykonana; C: 11283

### 0x08024E6C FUN_08024e6c
326 B; opis: LOGIKA_PALNIKA, MAPA_SYSTEMU, OPIS_FUNKCJI, PSEUDOKOD_STEROWNIKA; scenariusze: start_jalowy, pellet_stan_0, pellet_stan_6, pellet_stan_7, pellet_stan_1, pellet_stan_2, pellet_stan_5, CO1-4_mieszacze, bufor_solar_CWU, kaskada, wylaczenie, drewno, magazyn_cisnienie_przeglad, brak_modulow; C: 11295
- woła: `0x0801D9D4`, `0x08024F98`, `0x08024FBE`, `0x0802503C`, `0x080250C8`
- obiekty (r0): alarmy
- czyta: `0x2165` Compatibility timestamp, `0x3506` Sound alarm activation, `0x404E` Request reset alarm memory
- zapisuje: `0x404D` Number of alarms, `0x404E` Request reset alarm memory

### 0x08024F98 FUN_08024f98
38 B; opis: PSEUDOKOD_STEROWNIKA; scenariusze: nie wykonana; C: 11391
- wołana przez: `0x08024E6C`
- obiekty (r0): alarmy
- zapisuje: `0x404C` Alarm next index, `0x404D` Number of alarms

### 0x08024FBE FUN_08024fbe
80 B; opis: PSEUDOKOD_STEROWNIKA; scenariusze: start_jalowy, pellet_stan_0, pellet_stan_6, pellet_stan_7, pellet_stan_1, pellet_stan_2, pellet_stan_5, CO1-4_mieszacze, bufor_solar_CWU, kaskada, wylaczenie, drewno, magazyn_cisnienie_przeglad, brak_modulow; C: 11417
- wołana przez: `0x08024E6C`
- woła: `0x08025160`, `0x08025166`
- obiekty (r0): alarmy
- czyta: `0x404C` Alarm next index, `0x404D` Number of alarms

### 0x0802503C FUN_0802503c
140 B; opis: ALARMY; scenariusze: start_jalowy, pellet_stan_0, pellet_stan_6, pellet_stan_7, pellet_stan_1, pellet_stan_2, pellet_stan_5, CO1-4_mieszacze, bufor_solar_CWU, kaskada, wylaczenie, drewno, magazyn_cisnienie_przeglad, brak_modulow; C: 11471
- wołana przez: `0x08024E6C`

### 0x08025104 alarm_deactivate
48 B; opis: ALARMY, ANALIZA_FUNKCJI, MAPA_SYSTEMU, PSEUDOKOD_STEROWNIKA; scenariusze: start_jalowy, pellet_stan_0, pellet_stan_6, pellet_stan_7, pellet_stan_1, pellet_stan_2, pellet_stan_5, CO1-4_mieszacze, bufor_solar_CWU, kaskada, wylaczenie, drewno, magazyn_cisnienie_przeglad, brak_modulow; C: 11560
- wołana przez: `0x0801DE44`, `0x0801E878`, `0x080266B8` buffer_update_temps, `0x080286AE`, `0x08028768`, `0x08062B0C` burner_tick, `0x08062DB2`, `0x08062E76`, `0x08064162`, `0x08068A68` boiler_main_tick, `0x08068FE4`, `0x0806E834` room_sensor_read, `0x08071DD4`, `0x08073898` … (+2)

### 0x08025134 FUN_08025134
56 B; opis: ALARMY, LOGIKA_PALNIKA, PSEUDOKOD_STEROWNIKA; scenariusze: start_jalowy, pellet_stan_0, pellet_stan_6, pellet_stan_7, pellet_stan_1, pellet_stan_2, pellet_stan_5, CO1-4_mieszacze, bufor_solar_CWU, kaskada, wylaczenie, drewno, magazyn_cisnienie_przeglad, brak_modulow; C: 11593
- wołana przez: `0x08028768`, `0x08062B0C` burner_tick, `0x08063840`, `0x08068A68` boiler_main_tick, `0x0807423C`

### 0x0802516C alarm_test
44 B; opis: ALARMY, ANALIZA_FUNKCJI, LOGIKA_PALNIKA, MAPA_SYSTEMU, PSEUDOKOD_STEROWNIKA; scenariusze: start_jalowy, pellet_stan_0, pellet_stan_6, pellet_stan_7, pellet_stan_1, pellet_stan_2, pellet_stan_5, CO1-4_mieszacze, bufor_solar_CWU, kaskada, wylaczenie, drewno, magazyn_cisnienie_przeglad, brak_modulow; C: 11615
- wołana przez: `0x0801F424`, `0x08062B0C` burner_tick, `0x08063804`, `0x08063840`, `0x08068A68` boiler_main_tick, `0x08069158`, `0x0806E3C4` ch_circuit_control, `0x0807423C`
- woła: `0x08025160`, `0x08025166`

### 0x08025198 alarm_raise
152 B; opis: ALARMY, ANALIZA_FUNKCJI, MAPA_SYSTEMU, PSEUDOKOD_STEROWNIKA; scenariusze: CO1-4_mieszacze, magazyn_cisnienie_przeglad, brak_modulow; C: 11639
- wołana przez: `0x0801DE44`, `0x0801E878`, `0x0801F738`, `0x080266B8` buffer_update_temps, `0x080286AE`, `0x08028768`, `0x08062B0C` burner_tick, `0x08062DB2`, `0x08062E76`, `0x08063026`, `0x08063240` burner_state_action, `0x080636D2`, `0x0806391C`, `0x08064162` … (+7)
- obiekty (r0): alarmy
- czyta: `0x2165` Compatibility timestamp, `0x404C` Alarm next index
- zapisuje: `0x404C` Alarm next index

### 0x080252D6 map_linear
58 B; opis: ANALIZA_FUNKCJI, MAPA_SYSTEMU, PSEUDOKOD_STEROWNIKA; scenariusze: pellet_stan_0, pellet_stan_6, pellet_stan_7, pellet_stan_1, pellet_stan_2, pellet_stan_5, CO1-4_mieszacze, bufor_solar_CWU, kaskada, wylaczenie, drewno, magazyn_cisnienie_przeglad, brak_modulow; C: 11828
- wołana przez: `0x0801EDE0`, `0x0801EF4E`, `0x0801F648`, `0x08025374`, `0x080258D8` blower_output_ramp, `0x0802647A`, `0x08063E5C`, `0x080691DE`, `0x0806E3C4` ch_circuit_control

### 0x08025328 FUN_08025328
36 B; opis: OPIS_FUNKCJI; scenariusze: pellet_stan_0, pellet_stan_6, pellet_stan_7, pellet_stan_1, pellet_stan_2, pellet_stan_5, CO1-4_mieszacze, bufor_solar_CWU, kaskada, wylaczenie, drewno, magazyn_cisnienie_przeglad, brak_modulow; C: 11876
- wołana przez: `0x0801E2D2`
- obiekty (r0): regulator mocy+0x340, regulator mocy+0x34C, regulator mocy+0x358, regulator mocy+0x364, regulator mocy+0x370, regulator mocy+0x37C, regulator mocy+0x388, regulator mocy+0x394 … (+127)

### 0x0802534C FUN_0802534c
12 B; opis: ANALIZA_FUNKCJI; scenariusze: pellet_stan_0, pellet_stan_6, pellet_stan_7, pellet_stan_1, pellet_stan_2, pellet_stan_5, CO1-4_mieszacze, bufor_solar_CWU, kaskada, wylaczenie, drewno, magazyn_cisnienie_przeglad, brak_modulow; C: 11896
- wołana przez: `0x0801E2D2`, `0x0801EBC4`, `0x0807369E`
- woła: `0x08025362`

### 0x08025358 FUN_08025358
18 B; opis: OPIS_FUNKCJI; scenariusze: nie wykonana; C: 11909
- wołana przez: `0x0801EBC4`
- woła: `0x08025374`

### 0x0802536A FUN_0802536a
10 B; opis: OPIS_FUNKCJI; scenariusze: nie wykonana; C: 11922
- wołana przez: `0x0801EBC4`
- woła: `0x08025362`

### 0x08025374 FUN_08025374
128 B; opis: OPIS_FUNKCJI; scenariusze: pellet_stan_0, pellet_stan_6, pellet_stan_7, pellet_stan_1, pellet_stan_2, pellet_stan_5, CO1-4_mieszacze, bufor_solar_CWU, kaskada, wylaczenie, drewno, magazyn_cisnienie_przeglad, brak_modulow; C: 11935
- wołana przez: `0x08025358`, `0x08025362`
- woła: `0x080252D6` map_linear

### 0x080253F4 LUKA_080253f4
784 B; opis: OPIS_FUNKCJI; scenariusze: nie wykonana; C: brak

### 0x08025704 FUN_08025704
124 B; opis: OPIS_FUNKCJI; scenariusze: start_jalowy, pellet_stan_0, pellet_stan_6, pellet_stan_7, pellet_stan_1, pellet_stan_2, pellet_stan_5, CO1-4_mieszacze, bufor_solar_CWU, kaskada, wylaczenie, drewno, magazyn_cisnienie_przeglad, brak_modulow; C: 11988
- wołana przez: `0x0801EBC4`
- obiekty (r0): 0x200101D8, 0x20010210, 0x20010238, 0x20010260, 0x20010298, 0x200102C0, 0x200102F8, 0x20010320 … (+37)

### 0x0802578A FUN_0802578a
22 B; opis: OPIS_FUNKCJI; scenariusze: nie wykonana; C: 12103

### 0x080257A0 FUN_080257a0
18 B; opis: OPIS_FUNKCJI; scenariusze: nie wykonana; C: 12114

### 0x080257B8 FUN_080257b8
28 B; opis: OPIS_FUNKCJI; scenariusze: nie wykonana; C: 12125

### 0x080257D8 FUN_080257d8
60 B; opis: OPIS_FUNKCJI; scenariusze: nie wykonana; C: 12140

### 0x08025820 FUN_08025820
64 B; opis: OPIS_FUNKCJI; scenariusze: nie wykonana; C: 12158

### 0x08025874 FUN_08025874
100 B; opis: LOGIKA_PALNIKA; scenariusze: start_jalowy, pellet_stan_0, pellet_stan_6, pellet_stan_7, pellet_stan_1, pellet_stan_2, pellet_stan_5, CO1-4_mieszacze, bufor_solar_CWU, kaskada, wylaczenie, drewno, magazyn_cisnienie_przeglad, brak_modulow; C: 12177
- wołana przez: `0x080282A4`
- obiekty (r0): palnik+0x48

### 0x080258D8 blower_output_ramp
306 B; opis: ANALIZA_FUNKCJI, LOGIKA_PALNIKA, OPIS_FUNKCJI, PROTOKOL_CAN, PSEUDOKOD_STEROWNIKA; scenariusze: start_jalowy, pellet_stan_0, pellet_stan_6, pellet_stan_7, pellet_stan_1, pellet_stan_2, pellet_stan_5, CO1-4_mieszacze, bufor_solar_CWU, kaskada, wylaczenie, drewno, magazyn_cisnienie_przeglad, brak_modulow; C: 12221
- woła: `0x0801F1A6`, `0x080252D6` map_linear, `0x08025A0A`, `0x08026310`, `0x080280AC`
- obiekty (r0): palnik+0x48, regulator mocy+0x5C, regulator mocy+0x168
- czyta: `0x2254` Burner blower, `0x2283` Blower test, `0x2288` Blower test power, `0x228C` Exhaust fan power, `0x2293` Exhaust fan test, `0x2298` Exhaust fan test power, `0x299C` Burner blower RPM, `0x299D` HALL Activated, `0x300E` Burner blower minimal RPM [*100], `0x3013` Burner blower max RPM, `0x4007` Blower power [%]
- zapisuje: `0x2254` Burner blower, `0x2283` Blower test, `0x2293` Exhaust fan test, `0x299C` Burner blower RPM

### 0x08025A0A FUN_08025a0a
60 B; opis: ALARMY, LOGIKA_PALNIKA, PSEUDOKOD_STEROWNIKA; scenariusze: start_jalowy, pellet_stan_0, pellet_stan_6, pellet_stan_7, pellet_stan_1, pellet_stan_2, pellet_stan_5, CO1-4_mieszacze, bufor_solar_CWU, kaskada, wylaczenie, drewno, magazyn_cisnienie_przeglad, brak_modulow; C: 12333
- wołana przez: `0x080258D8` blower_output_ramp
- obiekty (r0): palnik+0x48, regulator mocy+0x5C, regulator mocy+0x168
- czyta: `0x2254` Burner blower, `0x299C` Burner blower RPM, `0x299D` HALL Activated, `0x300E` Burner blower minimal RPM [*100]

### 0x08025A46 FUN_08025a46
8 B; opis: ALARMY; scenariusze: nie wykonana; C: 12366
- wołana przez: `0x08062B0C` burner_tick
- obiekty (r0): palnik+0x48

### 0x0802617C FUN_0802617c
206 B; opis: PSEUDOKOD_STEROWNIKA; scenariusze: nie wykonana; C: 12377

### 0x0802625C FUN_0802625c
90 B; opis: OPIS_FUNKCJI; scenariusze: nie wykonana; C: 12432

### 0x080262B6 FUN_080262b6
90 B; opis: REGULATORY_PID; scenariusze: pellet_stan_5, CO1-4_mieszacze, bufor_solar_CWU, kaskada, wylaczenie, drewno, magazyn_cisnienie_przeglad, brak_modulow; C: 12456
- wołana przez: `0x0806926C`
- obiekty (r0): regulator mocy+0x2C

### 0x08026310 FUN_08026310
102 B; opis: ANALIZA_FUNKCJI, LOGIKA_PALNIKA, PSEUDOKOD_STEROWNIKA, REGULATORY_PID; scenariusze: pellet_stan_5, CO1-4_mieszacze, bufor_solar_CWU, kaskada, wylaczenie, drewno, magazyn_cisnienie_przeglad, brak_modulow; C: 12476
- wołana przez: `0x080258D8` blower_output_ramp, `0x0806926C`
- obiekty (r0): palnik+0x78, regulator mocy+0x2C, regulator mocy+0x8C, regulator mocy+0x198

### 0x08026376 FUN_08026376
6 B; opis: OPIS_FUNKCJI; scenariusze: pellet_stan_5, CO1-4_mieszacze, bufor_solar_CWU, kaskada, wylaczenie, drewno, magazyn_cisnienie_przeglad, brak_modulow; C: 12506
- wołana przez: `0x0806926C`
- obiekty (r0): regulator mocy+0x2C

### 0x0802637C FUN_0802637c
2 B; opis: OPIS_FUNKCJI; scenariusze: nie wykonana; C: 12515

### 0x08026384 FUN_08026384
116 B; opis: OPIS_FUNKCJI, PSEUDOKOD_STEROWNIKA; scenariusze: start_jalowy, pellet_stan_0, pellet_stan_6, pellet_stan_7, pellet_stan_1, pellet_stan_2, pellet_stan_5, CO1-4_mieszacze, bufor_solar_CWU, kaskada, wylaczenie, drewno, magazyn_cisnienie_przeglad, brak_modulow; C: 12536
- woła: `0x080280FC`, `0x08028130`, `0x0802813C`, `0x08028140`, `0x080281E0`
- obiekty (r0): regulator mocy+0x300

### 0x080263F8 FUN_080263f8
18 B; opis: OPIS_FUNKCJI; scenariusze: nie wykonana; C: 12581
- wołana przez: `0x0801F3DC`
- obiekty (r0): regulator mocy+0x300

### 0x0802640A FUN_0802640a
34 B; opis: OPIS_FUNKCJI; scenariusze: nie wykonana; C: 12590
- wołana przez: `0x0801F556`, `0x0801F5E2`, `0x0801F648`
- obiekty (r0): regulator mocy+0x300

### 0x08026430 FUN_08026430
74 B; opis: AUDYT_SPOJNOSCI, PSEUDOKOD_STEROWNIKA; scenariusze: nie wykonana; C: 12611
- wołana przez: `0x0801F648`, `0x0806391C`
- obiekty (r0): palnik, regulator mocy+0x120
- czyta: `0x371D` Oxygen target [0.1%]

### 0x0802647A FUN_0802647a
34 B; opis: PSEUDOKOD_STEROWNIKA; scenariusze: pellet_stan_5, CO1-4_mieszacze, bufor_solar_CWU, kaskada, magazyn_cisnienie_przeglad; C: 12653
- wołana przez: `0x0806391C`
- woła: `0x080252D6` map_linear
- obiekty (r0): palnik
- czyta: `0x214E` Oxygen for 30% of power [%], `0x2152` Oxygen for 100% of power [%]
- zapisuje: `0x371D` Oxygen target [0.1%]

### 0x0802649C FUN_0802649c
68 B; opis: OPIS_FUNKCJI, PROTOKOL_CAN; scenariusze: start_jalowy, pellet_stan_0, pellet_stan_6, pellet_stan_7, pellet_stan_1, pellet_stan_2, pellet_stan_5, CO1-4_mieszacze, bufor_solar_CWU, kaskada, wylaczenie, drewno, magazyn_cisnienie_przeglad, brak_modulow; C: 12668
- wołana przez: `0x08062B0C` burner_tick
- obiekty (r0): palnik

### 0x080264E0 FUN_080264e0
20 B; opis: OPIS_FUNKCJI; scenariusze: nie wykonana; C: 12694

### 0x080264F4 buffer_tick
452 B; opis: ANALIZA_FUNKCJI, LOGIKA_PALNIKA, MAPA_SYSTEMU, OPIS_FUNKCJI, PSEUDOKOD_STEROWNIKA; scenariusze: start_jalowy, pellet_stan_0, pellet_stan_6, pellet_stan_7, pellet_stan_1, pellet_stan_2, pellet_stan_5, CO1-4_mieszacze, bufor_solar_CWU, kaskada, wylaczenie, drewno, magazyn_cisnienie_przeglad, brak_modulow; C: 12708
- woła: `0x08020CD2`, `0x08020D50`, `0x08020D74`, `0x08020DD2`, `0x08020E06`, `0x080266B8` buffer_update_temps, `0x080267C6`, `0x080281E4`
- obiekty (r0): bufor
- czyta: `0x2112` Buffer top measured temperature, `0x2113` Buffer bottom measured temperature, `0x2114` Buffer top set temperature, `0x2115` Buffer bottom set temperature, `0x2280` Buffer top set temperature, `0x2281` Buffer minimal pump temperature, `0x2282` Buffer is automatic top temperature, `0x299B` Increase source temperature [°C], `0x3011` Burner pwr. depend of buf. energy level, `0x3170` Buffer pump delta min temperature, `0x3174` Buffer internal energy [%]
- zapisuje: `0x2211` Buffer needed temp. [°C], `0x2280` Buffer top set temperature, `0x3174` Buffer internal energy [%]

### 0x080266B8 buffer_update_temps
270 B; opis: ANALIZA_FUNKCJI, MAPA_SYSTEMU; scenariusze: start_jalowy, pellet_stan_0, pellet_stan_6, pellet_stan_7, pellet_stan_1, pellet_stan_2, pellet_stan_5, CO1-4_mieszacze, bufor_solar_CWU, kaskada, wylaczenie, drewno, magazyn_cisnienie_przeglad, brak_modulow; C: 12860
- wołana przez: `0x080264F4` buffer_tick
- woła: `0x0801EBA0`, `0x08025104` alarm_deactivate, `0x08025198` alarm_raise, `0x080281E4`
- obiekty (r0): bufor
- zapisuje: `0x2112` Buffer top measured temperature, `0x2113` Buffer bottom measured temperature, `0x3171` Buffer T1 measured temperature, `0x3172` Buffer T2 measured temperature, `0x3173` Buffer T3 measured temperature
- alarmy: 31 Uszkodzenie czujnika buffora góra (kasuje), 31 Uszkodzenie czujnika buffora góra (zgłasza), 32 Uszkodzenie czujnika buffora dół (kasuje), 32 Uszkodzenie czujnika buffora dół (zgłasza)

### 0x080267C6 FUN_080267c6
112 B; opis: LOGIKA_PALNIKA; scenariusze: start_jalowy, pellet_stan_0, pellet_stan_6, pellet_stan_7, pellet_stan_1, pellet_stan_2, pellet_stan_5, CO1-4_mieszacze, bufor_solar_CWU, kaskada, wylaczenie, drewno, magazyn_cisnienie_przeglad, brak_modulow; C: 12967
- wołana przez: `0x080264F4` buffer_tick
- obiekty (r0): bufor
- czyta: `0x2112` Buffer top measured temperature, `0x2113` Buffer bottom measured temperature, `0x2115` Buffer bottom set temperature, `0x2281` Buffer minimal pump temperature, `0x3171` Buffer T1 measured temperature, `0x3172` Buffer T2 measured temperature, `0x3173` Buffer T3 measured temperature

### 0x08026836 FUN_08026836
6 B; opis: OPIS_FUNKCJI; scenariusze: kaskada; C: 13009
- wołana przez: `0x08020530`
- obiekty (r0): bufor
- czyta: `0x3174` Buffer internal energy [%]

### 0x0802683C FUN_0802683c
6 B; opis: LOGIKA_PALNIKA, PSEUDOKOD_STEROWNIKA; scenariusze: nie wykonana; C: 13018
- wołana przez: `0x08068A68` boiler_main_tick
- obiekty (r0): bufor

### 0x08026842 FUN_08026842
6 B; opis: OPIS_FUNKCJI; scenariusze: nie wykonana; C: 13027

### 0x080268B4 FUN_080268b4
6 B; opis: OPIS_FUNKCJI; scenariusze: start_jalowy, pellet_stan_0, magazyn_cisnienie_przeglad, brak_modulow; C: 13124
- wołana przez: `0x080633C6`, `0x08063690`, `0x080636D2`, `0x08063840`
- woła: `0x080287DC`

### 0x080268BA thunk_FUN_0802880e
4 B; opis: OPIS_FUNKCJI; scenariusze: nie wykonana; C: 13168

### 0x080268E0 FUN_080268e0
50 B; opis: OPIS_FUNKCJI; scenariusze: nie wykonana; C: 13205
- wołana przez: `0x08026CB8`

### 0x08026912 FUN_08026912
52 B; opis: OPIS_FUNKCJI; scenariusze: nie wykonana; C: 13228
- wołana przez: `0x08026CB8`
- obiekty (r0): 0x20023D7C

### 0x08026CB8 FUN_08026cb8
904 B; opis: OPIS_FUNKCJI; scenariusze: nie wykonana; C: 13515
- wołana przez: `0x080275E0`
- woła: `0x080268C4`, `0x080268E0`, `0x08026912`, `0x08026946`, `0x0802880E`, `0x08028814`
- obiekty (r0): 0x20023D7C

### 0x080275E0 FUN_080275e0
694 B; opis: OPIS_FUNKCJI; scenariusze: nie wykonana; C: 14250
- wołana przez: `0x0805B9BE`
- woła: `0x08026CB8`, `0x0802704C`, `0x080273CC`, `0x0802880E`

### 0x0802789A FUN_0802789a
1302 B; opis: OPIS_FUNKCJI; scenariusze: nie wykonana; C: 14875

### 0x08027DB8 FUN_08027db8
24 B; opis: OPIS_FUNKCJI; scenariusze: nie wykonana; C: 15305
- wołana przez: `0x08020BFC`
- obiekty (r0): 0x200144B0

### 0x08027DC4 FUN_08027dc4
10 B; opis: OPIS_FUNKCJI; scenariusze: nie wykonana; C: 15321
- wołana przez: `0x08024764`
- obiekty (r0): T zewn.+0xC0

### 0x08027DCE FUN_08027dce
10 B; opis: OPIS_FUNKCJI; scenariusze: nie wykonana; C: 15333

### 0x08027DD8 FUN_08027dd8
16 B; opis: OPIS_FUNKCJI; scenariusze: nie wykonana; C: 15342

### 0x08027DE8 FUN_08027de8
14 B; opis: OPIS_FUNKCJI; scenariusze: nie wykonana; C: 15359

### 0x08027DF6 FUN_08027df6
44 B; opis: OPIS_FUNKCJI; scenariusze: nie wykonana; C: 15375

### 0x08027E28 FUN_08027e28
102 B; opis: OPIS_FUNKCJI; scenariusze: nie wykonana; C: 15405

### 0x08027E94 FUN_08027e94
86 B; opis: OPIS_FUNKCJI; scenariusze: nie wykonana; C: 15435

### 0x08027EEA FUN_08027eea
38 B; opis: OPIS_FUNKCJI; scenariusze: start_jalowy; C: 15467
- wołana przez: `0x08070A5C`
- woła: `0x08028C44`, `0x08028D32`

### 0x08027FDC FUN_08027fdc
102 B; opis: MAPA_SYSTEMU; scenariusze: nie wykonana; C: 15570

### 0x08028042 FUN_08028042
48 B; opis: OPIS_FUNKCJI; scenariusze: start_jalowy, pellet_stan_0, pellet_stan_6, pellet_stan_7, pellet_stan_1, pellet_stan_2, pellet_stan_5, CO1-4_mieszacze, bufor_solar_CWU, kaskada, wylaczenie, drewno, magazyn_cisnienie_przeglad, brak_modulow; C: 15603
- wołana przez: `0x08070AC4`
- woła: `0x08028C44`, `0x08028D32`

### 0x08028094 FUN_08028094
18 B; opis: OPIS_FUNKCJI; scenariusze: nie wykonana; C: 15626

### 0x080280C4 FUN_080280c4
46 B; opis: OPIS_FUNKCJI; scenariusze: nie wykonana; C: 15657

### 0x080280FC FUN_080280fc
52 B; opis: OPIS_FUNKCJI, PSEUDOKOD_STEROWNIKA; scenariusze: start_jalowy, pellet_stan_0, pellet_stan_6, pellet_stan_7, pellet_stan_1, pellet_stan_2, pellet_stan_5, CO1-4_mieszacze, bufor_solar_CWU, kaskada, wylaczenie, drewno, magazyn_cisnienie_przeglad, brak_modulow; C: 15673
- wołana przez: `0x08026384`
- woła: `0x08028148`
- obiekty (r0): palnik+0xC4, regulator mocy+0x1E4, regulator mocy+0x300
- czyta: `0x360A` State on closing actuator out in stop

### 0x08028130 FUN_08028130
8 B; opis: LOGIKA_PALNIKA; scenariusze: start_jalowy, pellet_stan_7, pellet_stan_1, pellet_stan_2, pellet_stan_5, CO1-4_mieszacze, bufor_solar_CWU, kaskada, wylaczenie, drewno, magazyn_cisnienie_przeglad, brak_modulow; C: 15699
- wołana przez: `0x08026384`, `0x0806426C`
- obiekty (r0): palnik+0xC4, regulator mocy+0x1E4, regulator mocy+0x300

### 0x08028138 FUN_08028138
4 B; opis: OPIS_FUNKCJI; scenariusze: start_jalowy, pellet_stan_0, pellet_stan_6, pellet_stan_7, pellet_stan_1, pellet_stan_2, pellet_stan_5, CO1-4_mieszacze, bufor_solar_CWU, kaskada, wylaczenie, drewno, magazyn_cisnienie_przeglad, brak_modulow; C: 15710
- wołana przez: `0x0806426C`
- obiekty (r0): palnik+0xC4, regulator mocy+0x1E4

### 0x0802813C FUN_0802813c
4 B; opis: OPIS_FUNKCJI; scenariusze: pellet_stan_7; C: 15719
- wołana przez: `0x08026384`, `0x0806426C`
- woła: `0x08028142`

### 0x08028140 FUN_08028140
8 B; opis: OPIS_FUNKCJI; scenariusze: start_jalowy, pellet_stan_0, pellet_stan_6; C: 15730
- wołana przez: `0x08026384`, `0x0806426C`
- obiekty (r0): palnik+0xC4, regulator mocy+0x1E4, regulator mocy+0x300

### 0x08028148 FUN_08028148
152 B; opis: OPIS_FUNKCJI; scenariusze: start_jalowy, pellet_stan_0, pellet_stan_6, pellet_stan_7, pellet_stan_1, pellet_stan_2, pellet_stan_5, CO1-4_mieszacze, bufor_solar_CWU, kaskada, wylaczenie, drewno, magazyn_cisnienie_przeglad, brak_modulow; C: 15741
- wołana przez: `0x080280FC`
- woła: `0x0801F184`, `0x080280AC`
- obiekty (r0): palnik+0xC4, regulator mocy+0x1E4, regulator mocy+0x300
- czyta: `0x2279` Burner grate test

### 0x080281E0 FUN_080281e0
4 B; opis: OPIS_FUNKCJI; scenariusze: start_jalowy, pellet_stan_0, pellet_stan_6, pellet_stan_7, pellet_stan_1, pellet_stan_2, pellet_stan_5, CO1-4_mieszacze, bufor_solar_CWU, kaskada, wylaczenie, drewno, magazyn_cisnienie_przeglad, brak_modulow; C: 15806
- wołana przez: `0x08026384`
- obiekty (r0): regulator mocy+0x300

### 0x080281E4 FUN_080281e4
4 B; opis: OPIS_FUNKCJI; scenariusze: start_jalowy, pellet_stan_0, pellet_stan_6, pellet_stan_7, pellet_stan_1, pellet_stan_2, pellet_stan_5, CO1-4_mieszacze, bufor_solar_CWU, kaskada, wylaczenie, drewno, magazyn_cisnienie_przeglad, brak_modulow; C: 15815
- wołana przez: `0x080264F4` buffer_tick, `0x080266B8` buffer_update_temps
- obiekty (r0): konfiguracja
- czyta: `0x2107` Buffer configuration

### 0x080281E8 FUN_080281e8
4 B; opis: OPIS_FUNKCJI; scenariusze: start_jalowy, pellet_stan_0, pellet_stan_6, pellet_stan_7, pellet_stan_1, pellet_stan_2, pellet_stan_5, CO1-4_mieszacze, bufor_solar_CWU, kaskada, wylaczenie, drewno, magazyn_cisnienie_przeglad, brak_modulow; C: 15824
- wołana przez: `0x0806E3C4` ch_circuit_control
- obiekty (r0): konfiguracja
- czyta: `0x3505` Outside temperature sensor configuration

### 0x080281EC FUN_080281ec
184 B; opis: LOGIKA_PALNIKA, OPIS_FUNKCJI, PSEUDOKOD_STEROWNIKA; scenariusze: start_jalowy, pellet_stan_0, pellet_stan_6, pellet_stan_7, pellet_stan_1, pellet_stan_2, pellet_stan_5, CO1-4_mieszacze, bufor_solar_CWU, kaskada, wylaczenie, drewno, magazyn_cisnienie_przeglad, brak_modulow; C: 15833
- woła: `0x08011A64`, `0x080282A4`, `0x0802847C`, `0x08028684`, `0x080286AE`, `0x08028768`
- obiekty (r0): konfiguracja
- czyta: `0x3501` Autoconfig activation
- zapisuje: `0x3501` Autoconfig activation, `0x3728` Is reset required

### 0x080282A4 FUN_080282a4
216 B; opis: PSEUDOKOD_STEROWNIKA; scenariusze: start_jalowy, pellet_stan_0, pellet_stan_6, pellet_stan_7, pellet_stan_1, pellet_stan_2, pellet_stan_5, CO1-4_mieszacze, bufor_solar_CWU, kaskada, wylaczenie, drewno, magazyn_cisnienie_przeglad, brak_modulow; C: 15895
- wołana przez: `0x080281EC`
- woła: `0x08025874`, `0x08063F88` burner_state_save_load
- obiekty (r0): konfiguracja
- czyta: `0x2005` Boiler on/off, `0x2270` Min power, `0x2271` Max power, `0x22A1` Room temp sensor type, `0x22A2` Room temp sensor type, `0x22A3` Room temp sensor type, `0x22A4` Room temp sensor type, `0x3001` Start burning wood, `0x3606` Input IN17 config, `0x3712` Blower type, `0x3720` Outside temp. averaging period [h]
- zapisuje: `0x2260` Burner storage feeder work time during refuling [s], `0x2270` Min power, `0x3001` Start burning wood

### 0x0802837C FUN_0802837c
256 B; opis: ANALIZA_FUNKCJI, LOGIKA_PALNIKA, MAPA_SYSTEMU; scenariusze: pellet_stan_0, pellet_stan_6, pellet_stan_7, pellet_stan_1, pellet_stan_2, pellet_stan_5, CO1-4_mieszacze, bufor_solar_CWU, kaskada, wylaczenie, drewno, magazyn_cisnienie_przeglad, brak_modulow; C: 15975
- woła: `0x0801EBA0`
- obiekty (r0): konfiguracja
- czyta: `0x2105` Heating configuration
- zapisuje: `0x2105` Heating configuration, `0x2106` Hot water configuration, `0x2107` Buffer configuration, `0x2108` Solar configuration, `0x2123` Lambda module presence, `0x350A` Return to boiler temperature sensor

### 0x0802847C FUN_0802847c
304 B; opis: PSEUDOKOD_STEROWNIKA; scenariusze: start_jalowy, pellet_stan_0, pellet_stan_6, pellet_stan_7, pellet_stan_1, pellet_stan_2, pellet_stan_5, CO1-4_mieszacze, bufor_solar_CWU, kaskada, wylaczenie, drewno, magazyn_cisnienie_przeglad, brak_modulow; C: 16069
- wołana przez: `0x080281EC`
- obiekty (r0): konfiguracja
- czyta: `0x2105` Heating configuration, `0x2108` Solar configuration, `0x3500` Main module type, `0x3502` CH expansion module type, `0x350B` Profile number, `0x3525` Additional fuel storage

### 0x080285AC FUN_080285ac
136 B; opis: LOGIKA_PALNIKA; scenariusze: pellet_stan_7, magazyn_cisnienie_przeglad; C: 16212
- wołana przez: `0x080633C6`, `0x08068A68` boiler_main_tick, `0x0807DE58`
- woła: `0x08028F18`
- obiekty (r0): konfiguracja
- czyta: `0x3508` Silence hours from, `0x3509` Silence hours to

### 0x08028634 FUN_08028634
80 B; opis: LOGIKA_PALNIKA; scenariusze: nie wykonana; C: 16263

### 0x08028684 FUN_08028684
42 B; opis: PSEUDOKOD_STEROWNIKA; scenariusze: start_jalowy, pellet_stan_0, pellet_stan_6, pellet_stan_7, pellet_stan_1, pellet_stan_2, pellet_stan_5, CO1-4_mieszacze, bufor_solar_CWU, kaskada, wylaczenie, drewno, magazyn_cisnienie_przeglad, brak_modulow; C: 16296
- wołana przez: `0x080281EC`
- obiekty (r0): konfiguracja
- czyta: `0x0005` Default settings request
- zapisuje: `0x0004` Parameters set Number, `0x0005` Default settings request

### 0x080286AE FUN_080286ae
160 B; opis: ALARMY; scenariusze: start_jalowy, pellet_stan_0, pellet_stan_6, pellet_stan_7, pellet_stan_1, pellet_stan_2, pellet_stan_5, CO1-4_mieszacze, bufor_solar_CWU, kaskada, wylaczenie, drewno, magazyn_cisnienie_przeglad, brak_modulow; C: 16319
- wołana przez: `0x080281EC`
- woła: `0x0801EBA0`, `0x08025104` alarm_deactivate, `0x08025198` alarm_raise
- obiekty (r0): konfiguracja
- czyta: `0x3505` Outside temperature sensor configuration
- alarmy: 36 Uszkodzenie czujnika temp. zewnętrznej (kasuje), 36 Uszkodzenie czujnika temp. zewnętrznej (zgłasza), 250 Słaba bateria w czujniku zewnętrznym (kasuje)

### 0x08028768 FUN_08028768
108 B; opis: PSEUDOKOD_STEROWNIKA; scenariusze: start_jalowy, pellet_stan_0, pellet_stan_6, pellet_stan_7, pellet_stan_1, pellet_stan_2, pellet_stan_5, CO1-4_mieszacze, bufor_solar_CWU, kaskada, wylaczenie, drewno, magazyn_cisnienie_przeglad, brak_modulow; C: 16385
- wołana przez: `0x080281EC`
- woła: `0x08025104` alarm_deactivate, `0x08025134`, `0x08025198` alarm_raise
- obiekty (r0): konfiguracja
- czyta: `0x2165` Compatibility timestamp, `0x3718` Next service date timestamp, `0x3719` Confirm. service date timestamp
- zapisuje: `0x3719` Confirm. service date timestamp
- alarmy: 52 Zalecany coroczny przegląd (kasuje), 52 Zalecany coroczny przegląd (zgłasza)

### 0x080287D4 FUN_080287d4
8 B; opis: OPIS_FUNKCJI; scenariusze: nie wykonana; C: 16430

### 0x080287DC FUN_080287dc
50 B; opis: OPIS_FUNKCJI; scenariusze: start_jalowy, pellet_stan_0, magazyn_cisnienie_przeglad, brak_modulow; C: 16479
- wołana przez: `0x080268B4`
- obiekty (r0): palnik+0x238

### 0x08028814 FUN_08028814
30 B; opis: OPIS_FUNKCJI; scenariusze: nie wykonana; C: 16533
- wołana przez: `0x08026CB8`

### 0x08028840 FUN_08028840
318 B; opis: OPIS_FUNKCJI; scenariusze: nie wykonana; C: 16550

### 0x08028D24 FUN_08028d24
14 B; opis: OPIS_FUNKCJI; scenariusze: nie wykonana; C: 17059

### 0x08028D32 FUN_08028d32
16 B; opis: OPIS_FUNKCJI; scenariusze: start_jalowy, pellet_stan_0, pellet_stan_6, pellet_stan_7, pellet_stan_1, pellet_stan_2, pellet_stan_5, CO1-4_mieszacze, bufor_solar_CWU, kaskada, wylaczenie, drewno, magazyn_cisnienie_przeglad, brak_modulow; C: 17069
- wołana przez: `0x08027EEA`, `0x08027F94`, `0x08028042`

### 0x08028D42 FUN_08028d42
16 B; opis: OPIS_FUNKCJI; scenariusze: start_jalowy, pellet_stan_0, pellet_stan_6, pellet_stan_7, pellet_stan_1, pellet_stan_2, pellet_stan_5, CO1-4_mieszacze, bufor_solar_CWU, kaskada, wylaczenie, drewno, magazyn_cisnienie_przeglad, brak_modulow; C: 17079
- wołana przez: `0x08027F94`

### 0x08028D52 FUN_08028d52
22 B; opis: OPIS_FUNKCJI; scenariusze: nie wykonana; C: 17089

### 0x08028D94 FUN_08028d94
26 B; opis: OPIS_FUNKCJI; scenariusze: nie wykonana; C: 17126

### 0x0802906E FUN_0802906e
34 B; opis: OPIS_FUNKCJI; scenariusze: nie wykonana; C: 17350
- wołana przez: `0x08028E94`, `0x08028F78`

### 0x080290C4 FUN_080290c4
32 B; opis: OPIS_FUNKCJI; scenariusze: nie wykonana; C: 17379

### 0x080290E4 FUN_080290e4
24 B; opis: OPIS_FUNKCJI; scenariusze: nie wykonana; C: 17399

### 0x080290FC FUN_080290fc
10 B; opis: OPIS_FUNKCJI; scenariusze: nie wykonana; C: 17412

### 0x08029106 FUN_08029106
2 B; opis: OPIS_FUNKCJI; scenariusze: nie wykonana; C: 17848

### 0x08029120 FUN_08029120
116 B; opis: OPIS_FUNKCJI; scenariusze: nie wykonana; C: 17873

### 0x08029194 FUN_08029194
30 B; opis: OPIS_FUNKCJI; scenariusze: nie wykonana; C: 17911

### 0x080291BC thunk_FUN_0802880e
4 B; opis: OPIS_FUNKCJI; scenariusze: nie wykonana; C: 17925

### 0x080291C0 FUN_080291c0
118 B; opis: OPIS_FUNKCJI; scenariusze: nie wykonana; C: 17935

### 0x0802926E FUN_0802926e
12 B; opis: OPIS_FUNKCJI; scenariusze: nie wykonana; C: 18122

### 0x0802927A FUN_0802927a
114 B; opis: OPIS_FUNKCJI; scenariusze: nie wykonana; C: 18137

### 0x080292EC FUN_080292ec
194 B; opis: OPIS_FUNKCJI; scenariusze: nie wykonana; C: 18179

### 0x080293B4 thunk_FUN_080293b6
2 B; opis: OPIS_FUNKCJI; scenariusze: nie wykonana; C: 18239

### 0x080293B6 FUN_080293b6
6 B; opis: OPIS_FUNKCJI; scenariusze: nie wykonana; C: 18249

### 0x080293C4 FUN_080293c4
32 B; opis: OPIS_FUNKCJI; scenariusze: nie wykonana; C: 18259

### 0x080293EC FUN_080293ec
86 B; opis: OPIS_FUNKCJI; scenariusze: nie wykonana; C: 18290

### 0x08029442 FUN_08029442
12 B; opis: OPIS_FUNKCJI; scenariusze: nie wykonana; C: 18325

### 0x0802944E FUN_0802944e
20 B; opis: OPIS_FUNKCJI; scenariusze: nie wykonana; C: 18340

### 0x08029462 FUN_08029462
46 B; opis: OPIS_FUNKCJI; scenariusze: nie wykonana; C: 18359

### 0x08061518 FUN_08061518
130 B; opis: OPIS_FUNKCJI; scenariusze: nie wykonana; C: 58273

### 0x080617FE FUN_080617fe
38 B; opis: OPIS_FUNKCJI; scenariusze: nie wykonana; C: 58522

### 0x08061C68 FUN_08061c68
38 B; opis: OPIS_FUNKCJI; scenariusze: nie wykonana; C: 58870

### 0x08061C98 FUN_08061c98
38 B; opis: OPIS_FUNKCJI; scenariusze: nie wykonana; C: 58911

### 0x08061D58 FUN_08061d58
38 B; opis: OPIS_FUNKCJI; scenariusze: nie wykonana; C: 59075

### 0x08061D88 FUN_08061d88
38 B; opis: OPIS_FUNKCJI; scenariusze: nie wykonana; C: 59116

### 0x08061DB8 FUN_08061db8
38 B; opis: OPIS_FUNKCJI; scenariusze: nie wykonana; C: 59157

### 0x08061E18 FUN_08061e18
38 B; opis: OPIS_FUNKCJI; scenariusze: nie wykonana; C: 59239

### 0x08061E48 FUN_08061e48
38 B; opis: OPIS_FUNKCJI; scenariusze: nie wykonana; C: 59280

### 0x08061E78 FUN_08061e78
10 B; opis: OPIS_FUNKCJI; scenariusze: nie wykonana; C: 59321

### 0x08061F24 FUN_08061f24
522 B; opis: LOGIKA_PALNIKA; scenariusze: nie wykonana; C: 59393

### 0x0806212E FUN_0806212e
60 B; opis: OPIS_FUNKCJI; scenariusze: nie wykonana; C: 59524

### 0x0806216A FUN_0806216a
106 B; opis: OPIS_FUNKCJI; scenariusze: nie wykonana; C: 59544

### 0x080621D4 FUN_080621d4
512 B; opis: OPIS_FUNKCJI; scenariusze: nie wykonana; C: 59591

### 0x080623D4 FUN_080623d4
70 B; opis: OPIS_FUNKCJI; scenariusze: nie wykonana; C: 59691

### 0x08062674 FUN_08062674
2 B; opis: OPIS_FUNKCJI; scenariusze: nie wykonana; C: 59946

### 0x080628A2 FUN_080628a2
48 B; opis: OPIS_FUNKCJI; scenariusze: nie wykonana; C: 60156

### 0x080628D2 FUN_080628d2
72 B; opis: OPIS_FUNKCJI; scenariusze: nie wykonana; C: 60173

### 0x0806291A FUN_0806291a
364 B; opis: OPIS_FUNKCJI; scenariusze: nie wykonana; C: 60193

### 0x08062A86 FUN_08062a86
134 B; opis: OPIS_FUNKCJI; scenariusze: nie wykonana; C: 60284

### 0x08062B0C burner_tick
678 B; opis: ALARMY, ANALIZA_FUNKCJI, AUDYT_SPOJNOSCI, LOGIKA_PALNIKA, PSEUDOKOD_STEROWNIKA, SPECYFIKACJA_ZAMIENNIKA; scenariusze: start_jalowy, pellet_stan_0, pellet_stan_6, pellet_stan_7, pellet_stan_1, pellet_stan_2, pellet_stan_5, CO1-4_mieszacze, bufor_solar_CWU, kaskada, wylaczenie, drewno, magazyn_cisnienie_przeglad, brak_modulow; C: 60340
- woła: `0x08025104` alarm_deactivate, `0x08025134`, `0x0802516C` alarm_test, `0x08025198` alarm_raise, `0x08025A46`, `0x0802649C`, `0x08062DB2`, `0x08062E36`, `0x08062E76`, `0x08062F20` burner_state_transition, `0x08063240` burner_state_action, `0x08063840`, `0x08063D0E`, `0x08063D44` … (+4)
- obiekty (r0): palnik
- czyta: `0x2153` Burner inertia [min], `0x2260` Burner storage feeder work time during refuling [s], `0x2266` Refueling need request, `0x2272` Feeder rate [dkg/h], `0x2295` Burner feeder test, `0x2999` Burner max continuous work time [h], `0x299F` Burning type, `0x3003` Grate move in modulation [0.1s], `0x3700` Storage feeder period [s], `0x4008` Burning type active
- zapisuje: `0x2259` Burner storage feeder test, `0x2266` Refueling need request, `0x2267` Burner storage feeder left time during refuling [s], `0x299F` Burning type, `0x3710` Fuel consumption [Dkg/h], `0x3711` Time to grate cleaning [min], `0x4005` Burner power [%], `0x4008` Burning type active
- alarmy: 4 Uszkodzenie czujnika palnika/podajnika (sprawdza), 6 Przegrzanie palnika/podajnika (sprawdza), 51 Brak paliwa (sprawdza), 200 Błąd czyszczenia rusztu (sprawdza), 201 Uszkodzenie dmuchawy palnika (kasuje), 201 Uszkodzenie dmuchawy palnika (zgłasza), 201 Uszkodzenie dmuchawy palnika (sprawdza)

### 0x08062DB2 FUN_08062db2
132 B; opis: ALARMY; scenariusze: start_jalowy, pellet_stan_0, pellet_stan_6, pellet_stan_7, pellet_stan_1, pellet_stan_2, pellet_stan_5, CO1-4_mieszacze, bufor_solar_CWU, kaskada, wylaczenie, drewno, magazyn_cisnienie_przeglad, brak_modulow; C: 60530
- wołana przez: `0x08062B0C` burner_tick
- woła: `0x08025104` alarm_deactivate, `0x08025198` alarm_raise
- obiekty (r0): palnik
- czyta: `0x371D` Oxygen target [0.1%]
- alarmy: 203 Poziom tlenu bardzo niski (kasuje), 203 Poziom tlenu bardzo niski (zgłasza)

### 0x08062E36 FUN_08062e36
64 B; opis: LOGIKA_PALNIKA, PSEUDOKOD_STEROWNIKA; scenariusze: start_jalowy, pellet_stan_0, pellet_stan_6, pellet_stan_7, pellet_stan_1, pellet_stan_2, pellet_stan_5, CO1-4_mieszacze, bufor_solar_CWU, kaskada, wylaczenie, drewno, magazyn_cisnienie_przeglad, brak_modulow; C: 60584
- wołana przez: `0x08062B0C` burner_tick
- woła: `0x0801F184`
- obiekty (r0): palnik
- czyta: `0x2253` Burner igniter, `0x2284` Igniter test, `0x299F` Burning type, `0x374D` Burner plug disc. possible

### 0x08062E76 FUN_08062e76
168 B; opis: ALARMY, PSEUDOKOD_STEROWNIKA; scenariusze: start_jalowy, pellet_stan_0, pellet_stan_6, pellet_stan_7, pellet_stan_1, pellet_stan_2, pellet_stan_5, CO1-4_mieszacze, bufor_solar_CWU, kaskada, wylaczenie, drewno, magazyn_cisnienie_przeglad, brak_modulow; C: 60620
- wołana przez: `0x08062B0C` burner_tick
- woła: `0x0801EBA0`, `0x08025104` alarm_deactivate, `0x08025198` alarm_raise
- obiekty (r0): palnik
- czyta: `0x226C` Burner feeder temperature [dC], `0x299F` Burning type, `0x374D` Burner plug disc. possible
- zapisuje: `0x226C` Burner feeder temperature [dC]
- alarmy: 4 Uszkodzenie czujnika palnika/podajnika (kasuje), 4 Uszkodzenie czujnika palnika/podajnika (zgłasza), 6 Przegrzanie palnika/podajnika (kasuje), 6 Przegrzanie palnika/podajnika (zgłasza)

### 0x08062F20 burner_state_transition
250 B; opis: AUDYT_SPOJNOSCI, LOGIKA_PALNIKA, PSEUDOKOD_STEROWNIKA; scenariusze: nie wykonana; C: 60659
- wołana przez: `0x08062B0C` burner_tick
- woła: `0x08063026`, `0x080630D4`, `0x08063174`, `0x080631C6`, `0x08063690`, `0x08063804`
- obiekty (r0): palnik
- czyta: `0x300B` Stop burning wood

### 0x08063026 FUN_08063026
174 B; opis: AUDYT_SPOJNOSCI, LOGIKA_PALNIKA, REGULATORY_PID; scenariusze: nie wykonana; C: 60792
- wołana przez: `0x08062F20` burner_state_transition
- woła: `0x08020A44`, `0x08025198` alarm_raise, `0x08063CCA` burner_outputs_reset
- obiekty (r0): palnik
- czyta: `0x3006` Incandescing blower power on wood [%]
- zapisuje: `0x228C` Exhaust fan power, `0x4007` Blower power [%]
- alarmy: 140 Brak ognia/opału (zgłasza)

### 0x080630D4 FUN_080630d4
160 B; opis: LOGIKA_PALNIKA; scenariusze: nie wykonana; C: 60841
- wołana przez: `0x08062F20` burner_state_transition
- woła: `0x08020A44`, `0x08063CCA` burner_outputs_reset
- obiekty (r0): palnik
- czyta: `0x3000` Modulation blower power on wood [%]
- zapisuje: `0x228C` Exhaust fan power, `0x4007` Blower power [%]

### 0x08063174 FUN_08063174
82 B; opis: AUDYT_SPOJNOSCI, LOGIKA_PALNIKA, PSEUDOKOD_STEROWNIKA; scenariusze: nie wykonana; C: 60887
- wołana przez: `0x08062F20` burner_state_transition
- woła: `0x08063CCA` burner_outputs_reset
- obiekty (r0): palnik
- czyta: `0x3007` Pause blower power on wood [%]
- zapisuje: `0x228C` Exhaust fan power, `0x4007` Blower power [%]

### 0x080631C6 FUN_080631c6
122 B; opis: LOGIKA_PALNIKA, REGULATORY_PID; scenariusze: drewno; C: 60917
- wołana przez: `0x08062F20` burner_state_transition, `0x08063F88` burner_state_save_load
- woła: `0x0801FF3A`, `0x08063CCA` burner_outputs_reset
- obiekty (r0): palnik
- czyta: `0x3005` Fireup blower power on wood [%]
- zapisuje: `0x228C` Exhaust fan power, `0x4007` Blower power [%]

### 0x08063240 burner_state_action
550 B; opis: LOGIKA_PALNIKA, PSEUDOKOD_STEROWNIKA, SPECYFIKACJA_ZAMIENNIKA; scenariusze: start_jalowy, pellet_stan_0, pellet_stan_6, pellet_stan_7, pellet_stan_1, pellet_stan_2, pellet_stan_5, CO1-4_mieszacze, bufor_solar_CWU, kaskada, wylaczenie, drewno, magazyn_cisnienie_przeglad, brak_modulow; C: 60963
- wołana przez: `0x08062B0C` burner_tick
- woła: `0x08025198` alarm_raise, `0x080633C6`, `0x080634FE` burner_fireup, `0x08063690`, `0x080636D2`, `0x08063840`, `0x0806391C`, `0x08063B42`, `0x08063C04` burner_work_cycle
- obiekty (r0): palnik
- alarmy: 139 Nieudane rozpalanie (zgłasza)

### 0x080633C6 FUN_080633c6
312 B; opis: AUDYT_SPOJNOSCI, LOGIKA_PALNIKA, PSEUDOKOD_STEROWNIKA, SPECYFIKACJA_ZAMIENNIKA; scenariusze: pellet_stan_0, pellet_stan_7; C: 61528
- wołana przez: `0x08063240` burner_state_action
- woła: `0x08020966`, `0x080268B4`, `0x080285AC`, `0x08063CCA` burner_outputs_reset, `0x08064232`, `0x0806441E`
- obiekty (r0): palnik
- czyta: `0x2151` Grate silence mode, `0x218A` Is grate cleaning on, `0x2258` Grate cleaning number, `0x2289` Blower power during fire up
- zapisuje: `0x4007` Blower power [%]

### 0x080634FE burner_fireup
380 B; opis: AUDYT_SPOJNOSCI, LOGIKA_PALNIKA, PSEUDOKOD_STEROWNIKA, SPECYFIKACJA_ZAMIENNIKA; scenariusze: pellet_stan_1; C: 61628
- wołana przez: `0x08063240` burner_state_action
- woła: `0x08020640`, `0x0802070A`, `0x08020966`, `0x08063CCA` burner_outputs_reset
- obiekty (r0): palnik
- czyta: `0x2256` Pellet predose [s], `0x2289` Blower power during fire up, `0x370C` Min fire up time [min], `0x370D` Igniter preheat time [s]
- zapisuje: `0x2253` Burner igniter, `0x226D` Burner storage feeding time [dS], `0x3706` Current burner power [dkW], `0x4007` Blower power [%]

### 0x0806367A LUKA_0806367a
22 B; opis: OPIS_FUNKCJI; scenariusze: nie wykonana; C: brak

### 0x08063690 FUN_08063690
66 B; opis: AUDYT_SPOJNOSCI, LOGIKA_PALNIKA; scenariusze: start_jalowy, magazyn_cisnienie_przeglad, brak_modulow; C: 61725
- wołana przez: `0x08062F20` burner_state_transition, `0x08063240` burner_state_action
- woła: `0x080268B4`, `0x08063CCA` burner_outputs_reset
- obiekty (r0): palnik
- zapisuje: `0x3706` Current burner power [dkW]

### 0x080636D2 FUN_080636d2
306 B; opis: ALARMY, LOGIKA_PALNIKA, REGULATORY_PID; scenariusze: start_jalowy, pellet_stan_0, pellet_stan_6, wylaczenie, drewno, brak_modulow; C: 61745
- wołana przez: `0x08063240` burner_state_action
- woła: `0x0802089C`, `0x08020966`, `0x08025198` alarm_raise, `0x080268B4`, `0x08063CCA` burner_outputs_reset, `0x08064232`, `0x0806441E`
- obiekty (r0): palnik
- czyta: `0x218A` Is grate cleaning on, `0x226B` Burning off time [min], `0x300C` Blower power in burning off [%], `0x370F` Burning off burner feeder work time [s]
- zapisuje: `0x3706` Current burner power [dkW], `0x4007` Blower power [%]
- alarmy: 131 Błąd wygaszania (zgłasza)

### 0x08063804 FUN_08063804
60 B; opis: ALARMY, LOGIKA_PALNIKA; scenariusze: nie wykonana; C: 61831
- wołana przez: `0x08062F20` burner_state_transition
- woła: `0x0802516C` alarm_test, `0x08063CCA` burner_outputs_reset
- obiekty (r0): palnik
- zapisuje: `0x3706` Current burner power [dkW]
- alarmy: 140 Brak ognia/opału (sprawdza)

### 0x08063840 FUN_08063840
220 B; opis: ALARMY, AUDYT_SPOJNOSCI, LOGIKA_PALNIKA; scenariusze: brak_modulow; C: 61850
- wołana przez: `0x08062B0C` burner_tick, `0x08063240` burner_state_action
- woła: `0x08025134`, `0x0802516C` alarm_test, `0x080268B4`, `0x08063CCA` burner_outputs_reset
- obiekty (r0): palnik
- zapisuje: `0x3706` Current burner power [dkW]
- alarmy: 4 Uszkodzenie czujnika palnika/podajnika (sprawdza), 6 Przegrzanie palnika/podajnika (sprawdza), 51 Brak paliwa (sprawdza), 130 Błąd czyszczenia (sprawdza), 131 Błąd wygaszania (sprawdza), 139 Nieudane rozpalanie (sprawdza), 140 Brak ognia/opału (sprawdza), 200 Błąd czyszczenia rusztu (sprawdza), 201 Uszkodzenie dmuchawy palnika (sprawdza)

### 0x0806391C FUN_0806391c
550 B; opis: AUDYT_SPOJNOSCI, LOGIKA_PALNIKA, PSEUDOKOD_STEROWNIKA, REGULATORY_PID; scenariusze: pellet_stan_5, CO1-4_mieszacze, bufor_solar_CWU, kaskada, wylaczenie, magazyn_cisnienie_przeglad, brak_modulow; C: 61889
- wołana przez: `0x08063240` burner_state_action
- woła: `0x0802075E`, `0x080207E0`, `0x08020966`, `0x08020B6A`, `0x08025198` alarm_raise, `0x08026430`, `0x0802647A`, `0x08063CCA` burner_outputs_reset, `0x08063ED4`, `0x08063F24`, `0x0806424C`
- obiekty (r0): palnik
- czyta: `0x2123` Lambda module presence, `0x2257` Max Feeding [s], `0x3003` Grate move in modulation [0.1s], `0x3605` Lambda oxygen control, `0x370B` Burner feeder % of stor. feeder, `0x4005` Burner power [%]
- zapisuje: `0x226D` Burner storage feeding time [dS], `0x3706` Current burner power [dkW], `0x372E` [m%]
- alarmy: 140 Brak ognia/opału (zgłasza)

### 0x08063B42 FUN_08063b42
194 B; opis: AUDYT_SPOJNOSCI, LOGIKA_PALNIKA, PSEUDOKOD_STEROWNIKA; scenariusze: brak_modulow; C: 62095
- wołana przez: `0x08063240` burner_state_action
- woła: `0x08063CC4`, `0x08063CCA` burner_outputs_reset
- obiekty (r0): palnik
- czyta: `0x2257` Max Feeding [s], `0x370B` Burner feeder % of stor. feeder, `0x3715` Burner pause time [min], `0x3716` Burner pause power [%], `0x3717` Burner pause blower power [%]
- zapisuje: `0x226D` Burner storage feeding time [dS], `0x4007` Blower power [%]

### 0x08063C04 burner_work_cycle
198 B; opis: AUDYT_SPOJNOSCI, LOGIKA_PALNIKA, PSEUDOKOD_STEROWNIKA, SPECYFIKACJA_ZAMIENNIKA; scenariusze: pellet_stan_2; C: 62164
- wołana przez: `0x08063240` burner_state_action
- woła: `0x08063CCA` burner_outputs_reset
- obiekty (r0): palnik
- czyta: `0x2257` Max Feeding [s], `0x2290` Incandescing time [min], `0x299A` Incandenscing fuel [%], `0x3704` Blower power in incandescing [%], `0x370B` Burner feeder % of stor. feeder
- zapisuje: `0x226D` Burner storage feeding time [dS], `0x4007` Blower power [%]

### 0x08063CCA burner_outputs_reset
68 B; opis: LOGIKA_PALNIKA, PSEUDOKOD_STEROWNIKA, REGULATORY_PID; scenariusze: start_jalowy, pellet_stan_0, wylaczenie, drewno, magazyn_cisnienie_przeglad, brak_modulow; C: 62232
- wołana przez: `0x08063026`, `0x080630D4`, `0x08063174`, `0x080631C6`, `0x080633C6`, `0x080634FE` burner_fireup, `0x08063690`, `0x080636D2`, `0x08063804`, `0x08063840`, `0x0806391C`, `0x08063B42`, `0x08063C04` burner_work_cycle
- obiekty (r0): palnik
- zapisuje: `0x2253` Burner igniter, `0x226D` Burner storage feeding time [dS], `0x228C` Exhaust fan power, `0x4007` Blower power [%]

### 0x08063D0E FUN_08063d0e
72 B; opis: OPIS_FUNKCJI; scenariusze: start_jalowy, pellet_stan_0, pellet_stan_6, pellet_stan_7, pellet_stan_1, pellet_stan_2, pellet_stan_5, CO1-4_mieszacze, bufor_solar_CWU, kaskada, wylaczenie, drewno, magazyn_cisnienie_przeglad, brak_modulow; C: 62264
- wołana przez: `0x08062B0C` burner_tick
- woła: `0x08020648`, `0x0802065A`
- obiekty (r0): palnik

### 0x08063D44 FUN_08063d44
146 B; opis: LOGIKA_PALNIKA, PSEUDOKOD_STEROWNIKA; scenariusze: pellet_stan_0, pellet_stan_6, pellet_stan_7, pellet_stan_1, pellet_stan_2, pellet_stan_5, CO1-4_mieszacze, bufor_solar_CWU, kaskada, wylaczenie, drewno, magazyn_cisnienie_przeglad, brak_modulow; C: 62289
- wołana przez: `0x08062B0C` burner_tick
- woła: `0x08020648`, `0x08063DD8`
- obiekty (r0): palnik
- czyta: `0x2257` Max Feeding [s]

### 0x08063DD8 FUN_08063dd8
112 B; opis: LOGIKA_PALNIKA, PSEUDOKOD_STEROWNIKA; scenariusze: pellet_stan_0, pellet_stan_6, pellet_stan_7, pellet_stan_1, pellet_stan_2, pellet_stan_5, CO1-4_mieszacze, bufor_solar_CWU, kaskada, wylaczenie, drewno, magazyn_cisnienie_przeglad, brak_modulow; C: 62337
- wołana przez: `0x08062B0C` burner_tick, `0x08063D44`
- obiekty (r0): palnik

### 0x08063E48 FUN_08063e48
20 B; opis: PSEUDOKOD_STEROWNIKA, REGULATORY_PID; scenariusze: pellet_stan_0, pellet_stan_6, pellet_stan_7, pellet_stan_1, pellet_stan_2, pellet_stan_5, CO1-4_mieszacze, bufor_solar_CWU, kaskada, wylaczenie, drewno, magazyn_cisnienie_przeglad, brak_modulow; C: 62372
- obiekty (r0): palnik

### 0x08063E5C FUN_08063e5c
120 B; opis: OPIS_FUNKCJI; scenariusze: pellet_stan_5, CO1-4_mieszacze, bufor_solar_CWU, kaskada, magazyn_cisnienie_przeglad, brak_modulow; C: 62385
- wołana przez: `0x08063F24`
- woła: `0x080252D6` map_linear
- obiekty (r0): palnik
- czyta: `0x2261` blower char. 1, `0x2262` blower char. 2, `0x2263` blower char. 3, `0x2264` blower char. 4, `0x2265` blower char. 5

### 0x08063ED4 FUN_08063ed4
80 B; opis: PSEUDOKOD_STEROWNIKA; scenariusze: pellet_stan_5, CO1-4_mieszacze, bufor_solar_CWU, kaskada, wylaczenie, magazyn_cisnienie_przeglad, brak_modulow; C: 62432
- wołana przez: `0x0806391C`
- woła: `0x08051ACC`
- obiekty (r0): palnik
- czyta: `0x2257` Max Feeding [s], `0x2272` Feeder rate [dkg/h], `0x2292` Fuel calorific [kWh/kg], `0x4005` Burner power [%]

### 0x08063F24 FUN_08063f24
72 B; opis: AUDYT_SPOJNOSCI, PSEUDOKOD_STEROWNIKA, SPECYFIKACJA_ZAMIENNIKA; scenariusze: pellet_stan_5, CO1-4_mieszacze, bufor_solar_CWU, kaskada, magazyn_cisnienie_przeglad, brak_modulow; C: 62457
- wołana przez: `0x0806391C`
- woła: `0x08063E5C`
- obiekty (r0): palnik
- czyta: `0x2273` Burner blower corretion, `0x362B` Airflow meter, `0x4005` Burner power [%]
- zapisuje: `0x4007` Blower power [%]

### 0x08063F6C LUKA_08063f6c
28 B; opis: OPIS_FUNKCJI; scenariusze: nie wykonana; C: brak

### 0x08063F88 burner_state_save_load
58 B; opis: LOGIKA_PALNIKA, MAPA_SYSTEMU, PROTOKOL_CAN, PSEUDOKOD_STEROWNIKA; scenariusze: drewno; C: 62487
- wołana przez: `0x080282A4`
- woła: `0x0801FF3A`, `0x080631C6`
- obiekty (r0): palnik
- czyta: `0x299F` Burning type, `0x300B` Stop burning wood
- zapisuje: `0x300B` Stop burning wood

### 0x08063FC2 FUN_08063fc2
58 B; opis: AUDYT_SPOJNOSCI, LOGIKA_PALNIKA, PSEUDOKOD_STEROWNIKA, SPECYFIKACJA_ZAMIENNIKA; scenariusze: start_jalowy; C: 62515
- wołana przez: `0x08062B0C` burner_tick
- obiekty (r0): palnik
- czyta: `0x4008` Burning type active
- zapisuje: `0x300B` Stop burning wood, `0x4008` Burning type active

### 0x08063FFC LUKA_08063ffc
20 B; opis: MAPA_SYSTEMU; scenariusze: nie wykonana; C: brak

### 0x080640DE FUN_080640de
38 B; opis: PSEUDOKOD_STEROWNIKA; scenariusze: start_jalowy, pellet_stan_0, pellet_stan_6, pellet_stan_7, pellet_stan_1, pellet_stan_2, pellet_stan_5, CO1-4_mieszacze, bufor_solar_CWU, kaskada, wylaczenie, drewno, magazyn_cisnienie_przeglad, brak_modulow; C: 62654
- wołana przez: `0x08062B0C` burner_tick
- obiekty (r0): palnik+0x8
- czyta: `0x226D` Burner storage feeding time [dS]

### 0x08064104 FUN_08064104
66 B; opis: ALARMY, OPIS_FUNKCJI, PSEUDOKOD_STEROWNIKA; scenariusze: start_jalowy, pellet_stan_0, pellet_stan_6, pellet_stan_7, pellet_stan_1, pellet_stan_2, pellet_stan_5, CO1-4_mieszacze, bufor_solar_CWU, kaskada, wylaczenie, drewno, magazyn_cisnienie_przeglad, brak_modulow; C: 62679
- woła: `0x0801ED7E`, `0x08064162`
- obiekty (r0): paliwo
- czyta: `0x3507` Total fuel counter[kg], `0x3606` Input IN17 config
- zapisuje: `0x2124` Total fuel counter[hg]

### 0x08064146 FUN_08064146
28 B; opis: ALARMY, LOGIKA_PALNIKA, PSEUDOKOD_STEROWNIKA; scenariusze: nie wykonana; C: 62703
- wołana przez: `0x08062B0C` burner_tick
- obiekty (r0): paliwo
- czyta: `0x2294` User fuel counter[kg], `0x3507` Total fuel counter[kg], `0x3601` How much fuel left in tank [kg]
- zapisuje: `0x2294` User fuel counter[kg], `0x3507` Total fuel counter[kg], `0x3601` How much fuel left in tank [kg]

### 0x08064162 FUN_08064162
74 B; opis: ALARMY, PSEUDOKOD_STEROWNIKA; scenariusze: start_jalowy, pellet_stan_0, pellet_stan_6, pellet_stan_7, pellet_stan_1, pellet_stan_2, pellet_stan_5, CO1-4_mieszacze, bufor_solar_CWU, kaskada, wylaczenie, drewno, magazyn_cisnienie_przeglad, brak_modulow; C: 62723
- wołana przez: `0x08064104`
- woła: `0x08025104` alarm_deactivate, `0x08025198` alarm_raise
- obiekty (r0): paliwo
- czyta: `0x3601` How much fuel left in tank [kg], `0x3602` Is fuel reserve, `0x3603` Fuel reserve [kg], `0x3604` Fuel reserve [kg]
- zapisuje: `0x3602` Is fuel reserve
- alarmy: 50 Rezerwa paliwa (kasuje), 50 Rezerwa paliwa (zgłasza), 51 Brak paliwa (kasuje), 51 Brak paliwa (zgłasza)

### 0x080641AC FUN_080641ac
106 B; opis: PSEUDOKOD_STEROWNIKA; scenariusze: nie wykonana; C: 62751

### 0x08064216 LUKA_08064216
28 B; opis: LOGIKA_PALNIKA; scenariusze: magazyn_cisnienie_przeglad; C: brak
- wołana przez: `0x0807DE58`
- obiekty (r0): paliwo
- czyta: `0x3600` Tank capacity [kg], `0x3601` How much fuel left in tank [kg]

### 0x08064232 FUN_08064232
26 B; opis: LOGIKA_PALNIKA, PSEUDOKOD_STEROWNIKA; scenariusze: pellet_stan_7; C: 62797
- wołana przez: `0x080633C6`, `0x080636D2`
- woła: `0x0802089C`
- obiekty (r0): palnik+0xB4
- czyta: `0x218A` Is grate cleaning on

### 0x0806424C FUN_0806424c
32 B; opis: LOGIKA_PALNIKA; scenariusze: nie wykonana; C: 62811
- wołana przez: `0x0806391C`
- obiekty (r0): palnik+0xB4
- czyta: `0x218A` Is grate cleaning on

### 0x0806426C FUN_0806426c
434 B; opis: LOGIKA_PALNIKA, OPIS_FUNKCJI, PSEUDOKOD_STEROWNIKA, SPECYFIKACJA_ZAMIENNIKA; scenariusze: start_jalowy, pellet_stan_0, pellet_stan_6, pellet_stan_7, pellet_stan_1, pellet_stan_2, pellet_stan_5, CO1-4_mieszacze, bufor_solar_CWU, kaskada, wylaczenie, drewno, magazyn_cisnienie_przeglad, brak_modulow; C: 62832
- woła: `0x08028130`, `0x08028138`, `0x0802813C`, `0x08028140`
- obiekty (r0): palnik+0xB4, regulator mocy+0x1D4
- czyta: `0x228B` Grate full move time [s]
- zapisuje: `0x2276` Grate move indicator

### 0x0806441E FUN_0806441e
38 B; opis: AUDYT_SPOJNOSCI, LOGIKA_PALNIKA, PSEUDOKOD_STEROWNIKA; scenariusze: pellet_stan_0; C: 62997
- wołana przez: `0x080633C6`, `0x080636D2`
- obiekty (r0): palnik+0xB4
- czyta: `0x218A` Is grate cleaning on

### 0x08064444 FUN_08064444
6 B; opis: OPIS_FUNKCJI; scenariusze: nie wykonana; C: 63017

### 0x0806444A FUN_0806444a
4 B; opis: OPIS_FUNKCJI; scenariusze: nie wykonana; C: 63026

### 0x080666EE FUN_080666ee
12 B; opis: OPIS_FUNKCJI; scenariusze: nie wykonana; C: 64472

### 0x08066896 FUN_08066896
44 B; opis: OPIS_FUNKCJI; scenariusze: nie wykonana; C: 64639

### 0x08066A04 FUN_08066a04
42 B; opis: OPIS_FUNKCJI; scenariusze: nie wykonana; C: 64670

### 0x08066A3A FUN_08066a3a
14 B; opis: OPIS_FUNKCJI; scenariusze: nie wykonana; C: 64690

### 0x08066A48 FUN_08066a48
14 B; opis: OPIS_FUNKCJI; scenariusze: nie wykonana; C: 64785

### 0x08066ACE FUN_08066ace
2 B; opis: OPIS_FUNKCJI; scenariusze: nie wykonana; C: 64856

### 0x08066EA2 FUN_08066ea2
62 B; opis: OPIS_FUNKCJI; scenariusze: nie wykonana; C: 65236

### 0x08066EEC FUN_08066eec
14 B; opis: OPIS_FUNKCJI; scenariusze: nie wykonana; C: 65259

### 0x08066F8C FUN_08066f8c
62 B; opis: OPIS_FUNKCJI; scenariusze: nie wykonana; C: 65399

### 0x08066FD2 FUN_08066fd2
2 B; opis: OPIS_FUNKCJI; scenariusze: nie wykonana; C: 65427

### 0x08066FD4 FUN_08066fd4
2 B; opis: OPIS_FUNKCJI; scenariusze: nie wykonana; C: 65436

### 0x08066FD6 LUKA_08066fd6
206 B; opis: OPIS_FUNKCJI; scenariusze: nie wykonana; C: brak

### 0x080670A4 FUN_080670a4
94 B; opis: OPIS_FUNKCJI; scenariusze: nie wykonana; C: 65445

### 0x080671A4 xQueueGenericCreate
128 B; opis: OPIS_FUNKCJI; scenariusze: nie wykonana; C: 65511

### 0x08067224 xQueueGenericSend
262 B; opis: OPIS_FUNKCJI; scenariusze: nie wykonana; C: 65553
- wołana przez: `0x0807E59C` CanSend
- woła: `0x080674E4`, `0x08067574`, `0x080678A4`, `0x080678B0`, `0x08067B10`, `0x08067B4E`, `0x08067BA6`, `0x08067BBC`, `0x08067FB6`, `0x08067FC8`, `0x08067FE0`, `0x08068160`

### 0x0806732A xQueueSendFromISR
138 B; opis: OPIS_FUNKCJI; scenariusze: nie wykonana; C: 65650

### 0x080673B4 xQueueGenericReceive
276 B; opis: OPIS_FUNKCJI; scenariusze: nie wykonana; C: 65702

### 0x08067630 xTaskCreate
408 B; opis: OPIS_FUNKCJI; scenariusze: nie wykonana; C: 65974

### 0x080677C2 vTaskDelayUntil
92 B; opis: OPIS_FUNKCJI; scenariusze: start_jalowy, pellet_stan_0, pellet_stan_6, pellet_stan_7, pellet_stan_1, pellet_stan_2, pellet_stan_5, CO1-4_mieszacze, bufor_solar_CWU, kaskada, wylaczenie, drewno, magazyn_cisnienie_przeglad, brak_modulow; C: 66084
- wołana przez: `0x08072C94`
- woła: `0x080678B0`, `0x08067C78`, `0x080680F4`, `0x08068160`
- obiekty (r0): 0x20013EF8

### 0x0806781E FUN_0806781e
8 B; opis: OPIS_FUNKCJI; scenariusze: nie wykonana; C: 66138

### 0x0806785A FUN_0806785a
74 B; opis: OPIS_FUNKCJI; scenariusze: nie wykonana; C: 66192

### 0x080678A4 FUN_080678a4
12 B; opis: OPIS_FUNKCJI; scenariusze: nie wykonana; C: 66253
- wołana przez: `0x08067224` xQueueGenericSend

### 0x080678B0 FUN_080678b0
162 B; opis: OPIS_FUNKCJI; scenariusze: nie wykonana; C: 66263
- wołana przez: `0x08067224` xQueueGenericSend, `0x080677C2` vTaskDelayUntil
- woła: `0x0806796C`, `0x08067FC8`, `0x08067FE0`, `0x080680A8`, `0x080680F4`, `0x08068160`

### 0x08067952 FUN_08067952
20 B; opis: OPIS_FUNKCJI; scenariusze: start_jalowy; C: 66323
- wołana przez: `0x08072C94`
- woła: `0x08067FC8`, `0x08067FE0`
- obiekty (r0): T zewn.+0x100

### 0x0806796C FUN_0806796c
214 B; opis: OPIS_FUNKCJI; scenariusze: nie wykonana; C: 66339
- wołana przez: `0x080678B0`
- woła: `0x080680A8`, `0x080680F4`, `0x08068160`

### 0x08067B10 FUN_08067b10
62 B; opis: OPIS_FUNKCJI; scenariusze: nie wykonana; C: 66499
- wołana przez: `0x08067224` xQueueGenericSend
- woła: `0x08067C78`, `0x080680A8`, `0x080680C0`, `0x080680F4`, `0x08068160`

### 0x08067B4E FUN_08067b4e
88 B; opis: OPIS_FUNKCJI; scenariusze: nie wykonana; C: 66526
- wołana przez: `0x08067224` xQueueGenericSend, `0x08067574`
- woła: `0x080680A8`, `0x080680F4`, `0x08068160`

### 0x08067BA6 FUN_08067ba6
22 B; opis: OPIS_FUNKCJI; scenariusze: nie wykonana; C: 66577
- wołana przez: `0x08067224` xQueueGenericSend
- woła: `0x08068160`

### 0x08067BBC FUN_08067bbc
86 B; opis: OPIS_FUNKCJI; scenariusze: nie wykonana; C: 66600
- wołana przez: `0x08067224` xQueueGenericSend
- woła: `0x08067FC8`, `0x08067FE0`, `0x08068160`

### 0x08067C12 FUN_08067c12
10 B; opis: OPIS_FUNKCJI; scenariusze: nie wykonana; C: 66647
- wołana przez: `0x08067574`

### 0x08067C78 FUN_08067c78
50 B; opis: OPIS_FUNKCJI; scenariusze: nie wykonana; C: 66693
- wołana przez: `0x080677C2` vTaskDelayUntil, `0x08067B10`
- woła: `0x080680C0`

### 0x08067CAA FUN_08067caa
6 B; opis: OPIS_FUNKCJI; scenariusze: nie wykonana; C: 66719

### 0x08067CB0 FUN_08067cb0
90 B; opis: OPIS_FUNKCJI; scenariusze: nie wykonana; C: 66728

### 0x08067D0A FUN_08067d0a
62 B; opis: OPIS_FUNKCJI; scenariusze: nie wykonana; C: 66757
- wołana przez: `0x080674E4`
- woła: `0x080680A8`, `0x080680F4`

### 0x08067D48 LUKA_08067d48
40 B; opis: OPIS_FUNKCJI; scenariusze: nie wykonana; C: brak

### 0x08067D70 GPIO_Init
114 B; opis: OPIS_FUNKCJI; scenariusze: nie wykonana; C: 66786

### 0x08067DE2 FUN_08067de2
4 B; opis: OPIS_FUNKCJI; scenariusze: nie wykonana; C: 66822

### 0x08067DE6 FUN_08067de6
4 B; opis: OPIS_FUNKCJI; scenariusze: nie wykonana; C: 66832

### 0x08067DEA FUN_08067dea
10 B; opis: OPIS_FUNKCJI; scenariusze: nie wykonana; C: 66842

### 0x08067DF4 GPIO_PinAFConfig
40 B; opis: OPIS_FUNKCJI; scenariusze: nie wykonana; C: 66857

### 0x08067E1C FUN_08067e1c
176 B; opis: OPIS_FUNKCJI; scenariusze: nie wykonana; C: 66874

### 0x08067ECC FUN_08067ecc
54 B; opis: OPIS_FUNKCJI; scenariusze: nie wykonana; C: 66942

### 0x08067F08 FUN_08067f08
34 B; opis: OPIS_FUNKCJI; scenariusze: nie wykonana; C: 66970

### 0x08068088 FUN_08068088
26 B; opis: OPIS_FUNKCJI; scenariusze: nie wykonana; C: 67160

### 0x080680A2 FUN_080680a2
6 B; opis: OPIS_FUNKCJI; scenariusze: nie wykonana; C: 67174

### 0x08068A68 boiler_main_tick
1396 B; opis: ALARMY, ANALIZA_FUNKCJI, AUDYT_SPOJNOSCI, LOGIKA_PALNIKA, MAPA_SYSTEMU, OPIS_FUNKCJI, PROTOKOL_CAN, PSEUDOKOD_STEROWNIKA, REGULATORY_PID; scenariusze: start_jalowy, pellet_stan_0, pellet_stan_6, pellet_stan_7, pellet_stan_1, pellet_stan_2, pellet_stan_5, CO1-4_mieszacze, bufor_solar_CWU, kaskada, wylaczenie, drewno, magazyn_cisnienie_przeglad, brak_modulow; C: 67515
- woła: `0x08020CD2`, `0x08020D74`, `0x08020DD2`, `0x08020DEC`, `0x08020E06`, `0x08020E20`, `0x08020E44`, `0x08020F30`, `0x08025104` alarm_deactivate, `0x08025134`, `0x0802516C` alarm_test, `0x08025198` alarm_raise, `0x0802683C`, `0x080285AC` … (+12)
- obiekty (r0): kocioł
- czyta: `0x2001` Boiler temp[dC], `0x2002` Boiler program, `0x2004` Boiler set result temp[C], `0x2005` Boiler on/off, `0x2006` Burner external permission, `0x216B` Exchanger silence mode, `0x216C` Boiler minimal return temperature, `0x2207` Boiler minimal pump temperature, `0x2208` Boiler on histeresis, `0x226F` exh. fan char. 3, `0x2270` Min power, `0x2271` Max power, `0x2291` Boiler off histeresis, `0x299E` Boiler pump work mode … (+18)
- zapisuje: `0x2004` Boiler set result temp[C], `0x2007` Burner state, `0x228C` Exhaust fan power, `0x3125` , `0x3126` , `0x3750` Sweep mode
- alarmy: 2 Przegrzanie kotła (kasuje), 2 Przegrzanie kotła (zgłasza), 2 Przegrzanie kotła (sprawdza), 5 STB (sprawdza), 53 Ciśnienie kotła (kasuje), 53 Ciśnienie kotła (zgłasza), 53 Ciśnienie kotła (sprawdza), 160 Wyczyść wymiennik (zgłasza), 161 Wyczyść palnik (zgłasza)

### 0x08068FE4 FUN_08068fe4
214 B; opis: PSEUDOKOD_STEROWNIKA; scenariusze: start_jalowy, pellet_stan_0, pellet_stan_6, pellet_stan_7, pellet_stan_1, pellet_stan_2, pellet_stan_5, CO1-4_mieszacze, bufor_solar_CWU, kaskada, wylaczenie, drewno, magazyn_cisnienie_przeglad, brak_modulow; C: 67901
- wołana przez: `0x08068A68` boiler_main_tick
- woła: `0x0801EBA0`, `0x0801EF3E`, `0x08025104` alarm_deactivate, `0x08025198` alarm_raise
- obiekty (r0): kocioł
- czyta: `0x350A` Return to boiler temperature sensor, `0x4008` Burning type active
- zapisuje: `0x2001` Boiler temp[dC], `0x2006` Burner external permission, `0x4000` Boiler return temp [dC]
- alarmy: 1 Uszkodzenie czujnika kotła (kasuje), 1 Uszkodzenie czujnika kotła (zgłasza), 3 Uszkodzenie czujnika powrotu (kasuje), 3 Uszkodzenie czujnika powrotu (zgłasza), 5 STB (kasuje), 5 STB (zgłasza)

### 0x080690BA FUN_080690ba
158 B; opis: LOGIKA_PALNIKA; scenariusze: start_jalowy, pellet_stan_0, pellet_stan_6, pellet_stan_7, pellet_stan_1, pellet_stan_2, pellet_stan_5, CO1-4_mieszacze, bufor_solar_CWU, kaskada, wylaczenie, drewno, magazyn_cisnienie_przeglad, brak_modulow; C: 67971
- woła: `0x08020CD2`, `0x08069710` get_time_struct, `0x08069714` schedule_active
- obiekty (r0): kocioł
- czyta: `0x2002` Boiler program, `0x2003` Boiler set manual temp[C], `0x2005` Boiler on/off, `0x2006` Burner external permission

### 0x08069158 FUN_08069158
82 B; opis: ALARMY, LOGIKA_PALNIKA, PSEUDOKOD_STEROWNIKA; scenariusze: start_jalowy, pellet_stan_0, pellet_stan_6, pellet_stan_7, pellet_stan_1, pellet_stan_2, pellet_stan_5, CO1-4_mieszacze, bufor_solar_CWU, kaskada, wylaczenie, drewno, magazyn_cisnienie_przeglad, brak_modulow; C: 68036
- wołana przez: `0x08068A68` boiler_main_tick
- woła: `0x08020E20`, `0x0802516C` alarm_test
- obiekty (r0): kocioł
- czyta: `0x216C` Boiler minimal return temperature, `0x350A` Return to boiler temperature sensor, `0x4000` Boiler return temp [dC]
- alarmy: 3 Uszkodzenie czujnika powrotu (sprawdza)

### 0x080691AA FUN_080691aa
52 B; opis: LOGIKA_PALNIKA; scenariusze: start_jalowy, pellet_stan_0, pellet_stan_6, pellet_stan_7, pellet_stan_1, pellet_stan_2, pellet_stan_5, CO1-4_mieszacze, bufor_solar_CWU, kaskada, wylaczenie, drewno, magazyn_cisnienie_przeglad, brak_modulow; C: 68055
- wołana przez: `0x08068A68` boiler_main_tick
- woła: `0x080208AC`
- obiekty (r0): kocioł
- czyta: `0x2001` Boiler temp[dC]

### 0x080691DE FUN_080691de
120 B; opis: PSEUDOKOD_STEROWNIKA; scenariusze: pellet_stan_5, CO1-4_mieszacze, bufor_solar_CWU, kaskada, magazyn_cisnienie_przeglad, brak_modulow; C: 68080
- wołana przez: `0x08068A68` boiler_main_tick
- woła: `0x080252D6` map_linear
- obiekty (r0): kocioł
- czyta: `0x2268` exh. fan char. 1, `0x226E` exh. fan char. 2, `0x226F` exh. fan char. 3, `0x2275` exh. fan char. 4, `0x227A` exh. fan char. 5

### 0x08069256 FUN_08069256
2 B; opis: OPIS_FUNKCJI; scenariusze: nie wykonana; C: 68127

### 0x08069258 FUN_08069258
12 B; opis: LOGIKA_PALNIKA; scenariusze: start_jalowy, pellet_stan_0, pellet_stan_6, pellet_stan_7, pellet_stan_1, pellet_stan_2, wylaczenie, drewno, magazyn_cisnienie_przeglad, brak_modulow; C: 68136
- wołana przez: `0x08068A68` boiler_main_tick
- woła: `0x080262CC`
- obiekty (r0): regulator mocy

### 0x08069264 FUN_08069264
6 B; opis: LOGIKA_PALNIKA, REGULATORY_PID; scenariusze: pellet_stan_5, CO1-4_mieszacze, bufor_solar_CWU, kaskada, wylaczenie, drewno, magazyn_cisnienie_przeglad, brak_modulow; C: 68154
- wołana przez: `0x08068A68` boiler_main_tick
- obiekty (r0): regulator mocy

### 0x0806926C FUN_0806926c
434 B; opis: OPIS_FUNKCJI, PSEUDOKOD_STEROWNIKA, REGULATORY_PID; scenariusze: start_jalowy, pellet_stan_0, pellet_stan_6, pellet_stan_7, pellet_stan_1, pellet_stan_2, pellet_stan_5, CO1-4_mieszacze, bufor_solar_CWU, kaskada, wylaczenie, drewno, magazyn_cisnienie_przeglad, brak_modulow; C: 68164
- woła: `0x080262B6`, `0x08026310`, `0x08026376`
- obiekty (r0): regulator mocy
- czyta: `0x2001` Boiler temp[dC], `0x2004` Boiler set result temp[C], `0x225A` Pwr reg. speed, `0x2270` Min power, `0x2271` Max power, `0x227B` Pwr reg. Kp, `0x227C` Pwr reg. Ki, `0x227D` Pwr reg. Kd, `0x227E` Pwr reg. Ki 2, `0x227F` Pwr reg. Kd 2, `0x228A` Pwr reg. Kp 2
- zapisuje: `0x4006` Power regulator [%]

### 0x08069428 FUN_08069428
56 B; opis: ANALIZA_FUNKCJI, LOGIKA_PALNIKA, MAPA_SYSTEMU, OPIS_FUNKCJI, PROTOKOL_CAN, PSEUDOKOD_STEROWNIKA; scenariusze: start_jalowy, pellet_stan_0, pellet_stan_6, pellet_stan_7, pellet_stan_1, pellet_stan_2, pellet_stan_5, CO1-4_mieszacze, bufor_solar_CWU, kaskada, wylaczenie, drewno, magazyn_cisnienie_przeglad, brak_modulow; C: 68267
- woła: `0x08069460`, `0x0806955E`
- obiekty (r0): CO1+0x48, CO2+0x48, CO3+0x48, CO4+0x48, kocioł+0xE8

### 0x08069554 FUN_08069554
6 B; opis: ANALIZA_FUNKCJI; scenariusze: start_jalowy, pellet_stan_0, pellet_stan_6, pellet_stan_7, pellet_stan_1, pellet_stan_2, pellet_stan_5, CO1-4_mieszacze, bufor_solar_CWU, kaskada, wylaczenie, drewno, magazyn_cisnienie_przeglad, brak_modulow; C: 68487
- wołana przez: `0x08068A68` boiler_main_tick, `0x0806E3C4` ch_circuit_control
- obiekty (r0): CO1+0x48, CO2+0x48, CO3+0x48, CO4+0x48, kocioł+0xE8

### 0x0806955A FUN_0806955a
4 B; opis: ANALIZA_FUNKCJI; scenariusze: start_jalowy, pellet_stan_0, pellet_stan_6, pellet_stan_7, pellet_stan_1, pellet_stan_2, pellet_stan_5, CO1-4_mieszacze, bufor_solar_CWU, kaskada, wylaczenie, drewno, magazyn_cisnienie_przeglad, brak_modulow; C: 68497
- wołana przez: `0x08068A68` boiler_main_tick, `0x0806E3C4` ch_circuit_control
- obiekty (r0): CO1+0x48, CO2+0x48, CO3+0x48, CO4+0x48, kocioł+0xE8

### 0x0806955E FUN_0806955e
286 B; opis: PSEUDOKOD_STEROWNIKA; scenariusze: start_jalowy, pellet_stan_0, pellet_stan_6, pellet_stan_7, pellet_stan_1, pellet_stan_2, pellet_stan_5, CO1-4_mieszacze, bufor_solar_CWU, kaskada, wylaczenie, drewno, magazyn_cisnienie_przeglad, brak_modulow; C: 68507
- wołana przez: `0x08069428`
- woła: `0x0801F184`, `0x080280AC`
- obiekty (r0): CO1+0x48, CO2+0x48, CO3+0x48, CO4+0x48, kocioł+0xE8
- czyta: `0x216F` CH mixer state, `0x22B9` CH mixer state, `0x22BA` CH mixer state, `0x22BB` CH mixer state, `0x22BC` CH mixer state

### 0x0806967C FUN_0806967c
126 B; opis: ANALIZA_FUNKCJI, LOGIKA_PALNIKA, MAPA_SYSTEMU, OPIS_FUNKCJI, PROTOKOL_CAN, PSEUDOKOD_STEROWNIKA; scenariusze: start_jalowy, pellet_stan_0, pellet_stan_6, pellet_stan_7, pellet_stan_1, pellet_stan_2, pellet_stan_5, CO1-4_mieszacze, bufor_solar_CWU, kaskada, wylaczenie, drewno, magazyn_cisnienie_przeglad, brak_modulow; C: 68618
- woła: `0x0801F184`, `0x080696D6`
- obiekty (r0): CO1+0x30, CO2+0x30, CO3+0x30, CO4+0x30, kocioł+0xD0, CWU+0x24, CWU+0x3C, solar+0x24
- czyta: `0x2277` Boiler pump state, `0x2278` Hot water pump state, `0x2286` Boiler pump test, `0x2296` HW1 pump test, `0x2299` CH pump state, `0x229A` CH pump state, `0x229B` CH pump state, `0x229C` CH pump state, `0x229D` CH pump test, `0x229E` CH pump test, `0x229F` CH pump test, `0x22A0` CH pump test, `0x311C` Solar pump state, `0x311F` Solar pump test … (+2)
- zapisuje: `0x2277` Boiler pump state, `0x2278` Hot water pump state, `0x2299` CH pump state, `0x229A` CH pump state, `0x229B` CH pump state, `0x229C` CH pump state, `0x311C` Solar pump state, `0x3749` Hot water circular pump state

### 0x080696CA FUN_080696ca
4 B; opis: OPIS_FUNKCJI; scenariusze: nie wykonana; C: 68701
- wołana przez: `0x08068A68` boiler_main_tick
- obiekty (r0): kocioł+0xD0
- czyta: `0x2277` Boiler pump state

### 0x080696CE FUN_080696ce
8 B; opis: OPIS_FUNKCJI; scenariusze: start_jalowy, pellet_stan_0, pellet_stan_6, pellet_stan_7, pellet_stan_1, pellet_stan_2, pellet_stan_5, CO1-4_mieszacze, bufor_solar_CWU, kaskada, wylaczenie, drewno, magazyn_cisnienie_przeglad, brak_modulow; C: 68710
- wołana przez: `0x08068A68` boiler_main_tick, `0x08073998`
- woła: `0x0801F1A6`
- obiekty (r0): kocioł+0xD0, solar+0x24

### 0x08069710 get_time_struct
4 B; opis: ANALIZA_FUNKCJI; scenariusze: nie wykonana; C: 68722
- wołana przez: `0x080690BA`, `0x0806E3C4` ch_circuit_control, `0x08071E30`, `0x08072004`

### 0x08069714 schedule_active
140 B; opis: ANALIZA_FUNKCJI, LOGIKA_PALNIKA, MAPA_SYSTEMU, PSEUDOKOD_STEROWNIKA; scenariusze: nie wykonana; C: 68733
- wołana przez: `0x080690BA`, `0x0806E3C4` ch_circuit_control, `0x08071E30`, `0x08072004`
- woła: `0x08028F18`, `0x08028FF8`, `0x08049250`, `0x0804925E`

### 0x080697A0 LUKA_080697a0
24 B; opis: OPIS_FUNKCJI; scenariusze: nie wykonana; C: brak

### 0x0806E3C4 ch_circuit_control
1132 B; opis: ANALIZA_FUNKCJI, LOGIKA_PALNIKA, MAPA_SYSTEMU, PROTOKOL_CAN, PSEUDOKOD_STEROWNIKA; scenariusze: start_jalowy, pellet_stan_0, pellet_stan_6, pellet_stan_7, pellet_stan_1, pellet_stan_2, pellet_stan_5, CO1-4_mieszacze, bufor_solar_CWU, kaskada, wylaczenie, drewno, magazyn_cisnienie_przeglad, brak_modulow; C: 69074
- woła: `0x0802516C` alarm_test, `0x080252D6` map_linear, `0x080281E8`, `0x08069554`, `0x0806955A`, `0x080696C6`, `0x08069710` get_time_struct, `0x08069714` schedule_active, `0x0806E834` room_sensor_read, `0x0806EA24`, `0x0806EAF0`
- obiekty (r0): CO1, CO2, CO3, CO4
- czyta: `0x2016` Room measured temp, `0x2017` Room measured temp, `0x2018` Room measured temp, `0x2019` Room measured temp, `0x2032` CH comf temp set [dC], `0x2033` CH comf temp set [dC], `0x2034` CH comf temp set [dC], `0x2035` CH comf temp set [dC], `0x2048` CH eco temp set [dC], `0x2049` CH eco temp set [dC], `0x204A` CH eco temp set [dC], `0x204B` CH eco temp set [dC], `0x2064` CH program, `0x2065` CH program … (+87)
- zapisuje: `0x2166` CH res [dC], `0x2167` CH res [dC], `0x2168` CH res [dC], `0x2169` CH res [dC], `0x22AD` CH temp calc, `0x22AE` CH temp calc, `0x22AF` CH temp calc, `0x22B0` CH temp calc, `0x22F5` CH needed temp. [C], `0x22F6` CH needed temp. [C], `0x22F7` CH needed temp. [C], `0x22F8` CH needed temp. [C]

### 0x0806E834 room_sensor_read
496 B; opis: ALARMY, ANALIZA_FUNKCJI, LOGIKA_PALNIKA, MAPA_SYSTEMU, PSEUDOKOD_STEROWNIKA; scenariusze: start_jalowy, pellet_stan_0, pellet_stan_6, pellet_stan_7, pellet_stan_1, pellet_stan_2, pellet_stan_5, CO1-4_mieszacze, bufor_solar_CWU, kaskada, wylaczenie, drewno, magazyn_cisnienie_przeglad, brak_modulow; C: 69452
- wołana przez: `0x0806E3C4` ch_circuit_control
- woła: `0x0801EBA0`, `0x0801FF24`, `0x08025104` alarm_deactivate, `0x08025198` alarm_raise, `0x0806EA8E`
- obiekty (r0): CO1, CO2, CO3, CO4
- czyta: `0x2105` Heating configuration, `0x22A1` Room temp sensor type, `0x22A2` Room temp sensor type, `0x22A3` Room temp sensor type, `0x22A4` Room temp sensor type, `0x22A5` CH sensor use, `0x22A6` CH sensor use, `0x22A7` CH sensor use, `0x22A8` CH sensor use, `0x22C1` Room sensor cal [C], `0x22C2` Room sensor cal [C], `0x22C3` Room sensor cal [C], `0x22C4` Room sensor cal [C], `0x22D5` CH max temp [C] … (+7)
- zapisuje: `0x2016` Room measured temp, `0x2017` Room measured temp, `0x2018` Room measured temp, `0x2019` Room measured temp, `0x2301` CH thermostat state, `0x2302` CH thermostat state, `0x2303` CH thermostat state, `0x2304` CH thermostat state, `0x2305` CH room set temp. adjustment [dC], `0x2306` CH room set temp. adjustment [dC], `0x2307` CH room set temp. adjustment [dC], `0x2308` CH room set temp. adjustment [dC], `0x4001` CH temp measured, `0x4002` CH temp measured … (+2)

### 0x0806EA24 FUN_0806ea24
62 B; opis: OPIS_FUNKCJI; scenariusze: start_jalowy, pellet_stan_0, pellet_stan_6, pellet_stan_7, pellet_stan_1, pellet_stan_2, pellet_stan_5, CO1-4_mieszacze, bufor_solar_CWU, kaskada, wylaczenie, drewno, magazyn_cisnienie_przeglad, brak_modulow; C: 69571
- wołana przez: `0x0806E3C4` ch_circuit_control
- obiekty (r0): CO1, CO2, CO3, CO4
- zapisuje: `0x22FD` CH status, `0x22FE` CH status, `0x22FF` CH status, `0x2300` CH status

### 0x0806EA62 FUN_0806ea62
84 B; opis: LOGIKA_PALNIKA, OPIS_FUNKCJI, PSEUDOKOD_STEROWNIKA; scenariusze: start_jalowy, pellet_stan_0, pellet_stan_6, pellet_stan_7, pellet_stan_1, pellet_stan_2, pellet_stan_5, CO1-4_mieszacze, bufor_solar_CWU, kaskada, wylaczenie, drewno, magazyn_cisnienie_przeglad, brak_modulow; C: 69606
- woła: `0x0806EA96`, `0x0806EAC8`
- obiekty (r0): T zewn.
- czyta: `0x2164` Weather validity left time [min]
- zapisuje: `0x2164` Weather validity left time [min]

### 0x0806EA96 FUN_0806ea96
50 B; opis: LOGIKA_PALNIKA, PSEUDOKOD_STEROWNIKA; scenariusze: start_jalowy, pellet_stan_0, pellet_stan_6, pellet_stan_7, pellet_stan_1, pellet_stan_2, pellet_stan_5, CO1-4_mieszacze, bufor_solar_CWU, kaskada, wylaczenie, drewno, magazyn_cisnienie_przeglad, brak_modulow; C: 69648
- wołana przez: `0x0806EA62`
- woła: `0x0801EBA0`, `0x0801EBB2`
- obiekty (r0): T zewn.
- czyta: `0x215F` Outside temperature, `0x3721` Outside temperature averaged, `0x3747` Outside calibration [dC]
- zapisuje: `0x215F` Outside temperature, `0x3721` Outside temperature averaged

### 0x0806EAC8 LUKA_0806eac8
40 B; opis: OPIS_FUNKCJI; scenariusze: start_jalowy, pellet_stan_0, pellet_stan_6, pellet_stan_7, pellet_stan_1, pellet_stan_2, pellet_stan_5, CO1-4_mieszacze, bufor_solar_CWU, kaskada, wylaczenie, drewno, magazyn_cisnienie_przeglad, brak_modulow; C: brak
- wołana przez: `0x0806EA62`
- obiekty (r0): T zewn.
- czyta: `0x3721` Outside temperature averaged, `0x372A` Summer time threshold temp. [C]
- zapisuje: `0x3729` Is summer time

### 0x0806FB68 FUN_0806fb68
74 B; opis: OPIS_FUNKCJI; scenariusze: nie wykonana; C: 70046

### 0x0806FD2A FUN_0806fd2a
78 B; opis: OPIS_FUNKCJI; scenariusze: nie wykonana; C: 70254

### 0x0806FD78 FUN_0806fd78
198 B; opis: OPIS_FUNKCJI; scenariusze: nie wykonana; C: 70270

### 0x0806FF78 FUN_0806ff78
68 B; opis: OPIS_FUNKCJI; scenariusze: nie wykonana; C: 70317

### 0x0806FFBC FUN_0806ffbc
2 B; opis: OPIS_FUNKCJI; scenariusze: nie wykonana; C: 70334

### 0x0806FFBE FUN_0806ffbe
10 B; opis: OPIS_FUNKCJI; scenariusze: nie wykonana; C: 70343

### 0x0806FFC8 FUN_0806ffc8
16 B; opis: OPIS_FUNKCJI; scenariusze: nie wykonana; C: 70353

### 0x0806FFD8 FUN_0806ffd8
412 B; opis: MAPA_SYSTEMU; scenariusze: nie wykonana; C: 70370

### 0x08070174 FUN_08070174
180 B; opis: OPIS_FUNKCJI; scenariusze: nie wykonana; C: 70513

### 0x08070228 LUKA_08070228
36 B; opis: OPIS_FUNKCJI; scenariusze: nie wykonana; C: brak

### 0x0807024C FUN_0807024c
104 B; opis: OPIS_FUNKCJI; scenariusze: nie wykonana; C: 70579

### 0x080702B4 LUKA_080702b4
24 B; opis: OPIS_FUNKCJI; scenariusze: nie wykonana; C: brak

### 0x080702CC FUN_080702cc
102 B; opis: OPIS_FUNKCJI; scenariusze: nie wykonana; C: 70612

### 0x08070518 FUN_08070518
212 B; opis: OPIS_FUNKCJI; scenariusze: pellet_stan_1, wylaczenie, drewno, magazyn_cisnienie_przeglad, brak_modulow; C: 70738
- wołana przez: `0x08072C94`
- woła: `0x0807115C`, `0x08071176`, `0x08071182`

### 0x08070960 FUN_08070960
160 B; opis: OPIS_FUNKCJI; scenariusze: nie wykonana; C: 71071

### 0x08070A5C thunk_FUN_08027eea
4 B; opis: OPIS_FUNKCJI; scenariusze: start_jalowy; C: 71152
- wołana przez: `0x080730D4`
- woła: `0x08027EEA`

### 0x08070A60 FUN_08070a60
100 B; opis: OPIS_FUNKCJI; scenariusze: nie wykonana; C: 71172

### 0x08070AC4 FUN_08070ac4
46 B; opis: OPIS_FUNKCJI; scenariusze: start_jalowy, pellet_stan_0, pellet_stan_6, pellet_stan_7, pellet_stan_1, pellet_stan_2, pellet_stan_5, CO1-4_mieszacze, bufor_solar_CWU, kaskada, wylaczenie, drewno, magazyn_cisnienie_przeglad, brak_modulow; C: 71216
- wołana przez: `0x08072F18`, `0x0807307C`
- woła: `0x08027F94`, `0x08028042`

### 0x08070AFC FUN_08070afc
134 B; opis: OPIS_FUNKCJI; scenariusze: nie wykonana; C: 71273

### 0x08070CB0 FUN_08070cb0
26 B; opis: OPIS_FUNKCJI; scenariusze: nie wykonana; C: 71394

### 0x08070CCA FUN_08070cca
64 B; opis: OPIS_FUNKCJI; scenariusze: nie wykonana; C: 71407

### 0x08070D26 FUN_08070d26
18 B; opis: OPIS_FUNKCJI; scenariusze: nie wykonana; C: 71433

### 0x08070FD4 FUN_08070fd4
50 B; opis: OPIS_FUNKCJI; scenariusze: nie wykonana; C: 71723

### 0x08071014 FUN_08071014
6 B; opis: OPIS_FUNKCJI; scenariusze: nie wykonana; C: 71742

### 0x08071020 FUN_08071020
116 B; opis: OPIS_FUNKCJI; scenariusze: nie wykonana; C: 71752

### 0x080712BC FUN_080712bc
20 B; opis: OPIS_FUNKCJI; scenariusze: nie wykonana; C: 71926

### 0x080712D0 FUN_080712d0
16 B; opis: OPIS_FUNKCJI; scenariusze: nie wykonana; C: 71944

### 0x0807144A FUN_0807144a
10 B; opis: OPIS_FUNKCJI; scenariusze: nie wykonana; C: 72104

### 0x08071454 FUN_08071454
12 B; opis: OPIS_FUNKCJI; scenariusze: nie wykonana; C: 72119

### 0x08071584 CAN_Init
222 B; opis: OPIS_FUNKCJI; scenariusze: nie wykonana; C: 72207

### 0x08071662 CAN_FilterInit
178 B; opis: OPIS_FUNKCJI; scenariusze: nie wykonana; C: 72279

### 0x08071714 FUN_08071714
32 B; opis: OPIS_FUNKCJI; scenariusze: nie wykonana; C: 72332

### 0x08071734 CAN_Transmit
168 B; opis: OPIS_FUNKCJI; scenariusze: nie wykonana; C: 72352

### 0x080717DC CAN_Receive
124 B; opis: OPIS_FUNKCJI; scenariusze: nie wykonana; C: 72401

### 0x08071874 FUN_08071874
26 B; opis: OPIS_FUNKCJI; scenariusze: nie wykonana; C: 72463

### 0x08071896 thunk_FUN_08071898
2 B; opis: OPIS_FUNKCJI; scenariusze: nie wykonana; C: 72485

### 0x08071898 FUN_08071898
6 B; opis: OPIS_FUNKCJI; scenariusze: nie wykonana; C: 72495

### 0x080718A0 FUN_080718a0
120 B; opis: OPIS_FUNKCJI; scenariusze: nie wykonana; C: 72514

### 0x08071930 FUN_08071930
18 B; opis: OPIS_FUNKCJI; scenariusze: nie wykonana; C: 72562

### 0x08071942 FUN_08071942
20 B; opis: OPIS_FUNKCJI; scenariusze: nie wykonana; C: 72574

### 0x08071D38 FUN_08071d38
156 B; opis: ALARMY, ANALIZA_FUNKCJI, LOGIKA_PALNIKA, OPIS_FUNKCJI, PSEUDOKOD_STEROWNIKA; scenariusze: start_jalowy, pellet_stan_0, pellet_stan_6, pellet_stan_7, pellet_stan_1, pellet_stan_2, pellet_stan_5, CO1-4_mieszacze, bufor_solar_CWU, kaskada, wylaczenie, drewno, magazyn_cisnienie_przeglad, brak_modulow; C: 72600
- woła: `0x080696C6`, `0x08071DD4`, `0x08071E30`, `0x08071E76`, `0x08071EEC`, `0x08072004`, `0x08072066`
- obiekty (r0): CWU
- czyta: `0x2106` Hot water configuration, `0x2297` HW1 anti legionella, `0x300D` Hot water priority
- zapisuje: `0x2111` Hot water 1 needed temp. [C]

### 0x08071DD4 FUN_08071dd4
90 B; opis: OPIS_FUNKCJI; scenariusze: start_jalowy, pellet_stan_0, pellet_stan_6, pellet_stan_7, pellet_stan_1, pellet_stan_2, pellet_stan_5, CO1-4_mieszacze, bufor_solar_CWU, kaskada, wylaczenie, drewno, magazyn_cisnienie_przeglad, brak_modulow; C: 72648
- wołana przez: `0x08071D38`
- woła: `0x0801EBA0`, `0x08025104` alarm_deactivate, `0x08025198` alarm_raise
- obiekty (r0): CWU
- czyta: `0x2106` Hot water configuration
- zapisuje: `0x2110` Hot water 1 measured temperature
- alarmy: 30 Uszkodzenie czujnika CWU (kasuje), 30 Uszkodzenie czujnika CWU (zgłasza)

### 0x08071EEC FUN_08071eec
280 B; opis: ANALIZA_FUNKCJI, LOGIKA_PALNIKA, PSEUDOKOD_STEROWNIKA, SPECYFIKACJA_ZAMIENNIKA; scenariusze: pellet_stan_0, pellet_stan_6, pellet_stan_7, pellet_stan_1, pellet_stan_2, pellet_stan_5, CO1-4_mieszacze, bufor_solar_CWU, kaskada, wylaczenie, drewno, magazyn_cisnienie_przeglad, brak_modulow; C: 72763
- wołana przez: `0x08071D38`
- woła: `0x0806EAF0`
- obiekty (r0): CWU
- czyta: `0x2014` Hot water 1 program, `0x201C` Hot water 1 temperature max, `0x2110` Hot water 1 measured temperature, `0x2214` Hot water 1 source, `0x2218` Hot water 1 delta min temperature

### 0x08072004 FUN_08072004
98 B; opis: ANALIZA_FUNKCJI, LOGIKA_PALNIKA; scenariusze: pellet_stan_0, pellet_stan_6, pellet_stan_7, pellet_stan_1, pellet_stan_2, pellet_stan_5, CO1-4_mieszacze, bufor_solar_CWU, kaskada, wylaczenie, drewno, magazyn_cisnienie_przeglad, brak_modulow; C: 72883
- wołana przez: `0x08071D38`
- woła: `0x08069710` get_time_struct, `0x08069714` schedule_active
- obiekty (r0): CWU
- czyta: `0x2014` Hot water 1 program, `0x2110` Hot water 1 measured temperature, `0x374B` Hot water 1 circular pump fork time, `0x374C` Hot water 1 circular pump pause time

### 0x08072066 FUN_08072066
144 B; opis: ANALIZA_FUNKCJI, LOGIKA_PALNIKA; scenariusze: nie wykonana; C: 72935
- wołana przez: `0x08071D38`
- woła: `0x08028F18`, `0x08028FF8`
- obiekty (r0): CWU

### 0x08072638 FUN_08072638
718 B; opis: OPIS_FUNKCJI, PSEUDOKOD_STEROWNIKA; scenariusze: start_jalowy, pellet_stan_0, pellet_stan_6, pellet_stan_7, pellet_stan_1, pellet_stan_2, pellet_stan_5, CO1-4_mieszacze, bufor_solar_CWU, kaskada, wylaczenie, drewno, magazyn_cisnienie_przeglad, brak_modulow; C: 73335
- woła: `0x080215F6` param_lookup, `0x08024728`, `0x08024734`, `0x08025260`, `0x08028E94`, `0x08028F18`, `0x08028FF8`, `0x08049250`, `0x0804925E`, `0x08049324`, `0x08049370`, `0x08072920`
- obiekty (r0): 0x20008D1C
- czyta: `0x2122` Compatibility igneo solar pump state, `0x2165` Compatibility timestamp
- zapisuje: `0x2122` Compatibility igneo solar pump state, `0x2165` Compatibility timestamp

### 0x08072920 FUN_08072920
212 B; opis: OPIS_FUNKCJI; scenariusze: start_jalowy, pellet_stan_0, pellet_stan_6, pellet_stan_7, pellet_stan_1, pellet_stan_2, pellet_stan_5, CO1-4_mieszacze, bufor_solar_CWU, kaskada, wylaczenie, drewno, magazyn_cisnienie_przeglad, brak_modulow; C: 73503
- wołana przez: `0x08072638`
- woła: `0x0804BB58`, `0x0804BBF4`, `0x0804BC3C`
- obiekty (r0): 0x20013E2C

### 0x080729FC FUN_080729fc
142 B; opis: OPIS_FUNKCJI, PROTOKOL_CAN, PSEUDOKOD_STEROWNIKA; scenariusze: start_jalowy, pellet_stan_0, pellet_stan_6, pellet_stan_7, pellet_stan_1, pellet_stan_2, pellet_stan_5, CO1-4_mieszacze, bufor_solar_CWU, kaskada, wylaczenie, drewno, magazyn_cisnienie_przeglad, brak_modulow; C: 73554
- woła: `0x08021A10`, `0x08072AE4`, `0x08072C78`
- obiekty (r0): T zewn.+0x3C
- czyta: `0x3722` Start settings recovery
- zapisuje: `0x3722` Start settings recovery, `0x3723` Settings recovered count

### 0x08072A90 sdo_client_handler
84 B; opis: OPIS_FUNKCJI; scenariusze: pellet_stan_0, pellet_stan_6, pellet_stan_7, pellet_stan_1, pellet_stan_2, pellet_stan_5, CO1-4_mieszacze, bufor_solar_CWU, kaskada, wylaczenie, drewno, magazyn_cisnienie_przeglad, brak_modulow; C: 73602
- wołana przez: `0x08073B80` can_rx_dispatch
- woła: `0x08072B22`, `0x08072C78`
- obiekty (r0): T zewn.+0x3C
- czyta: `0x3723` Settings recovered count
- zapisuje: `0x3723` Settings recovered count

### 0x08072AE4 FUN_08072ae4
62 B; opis: OPIS_FUNKCJI; scenariusze: nie wykonana; C: 73625
- wołana przez: `0x080729FC`
- woła: `0x0807E59C` CanSend
- obiekty (r0): T zewn.+0x3C

### 0x08072B22 FUN_08072b22
342 B; opis: OPIS_FUNKCJI; scenariusze: nie wykonana; C: 73656
- wołana przez: `0x08072A90` sdo_client_handler
- woła: `0x08020FC2`, `0x080215F6` param_lookup, `0x08021812` param_setter, `0x08024700`, `0x08024708`, `0x08024710`, `0x08024718`, `0x08024720`
- obiekty (r0): T zewn.+0x3C

### 0x08072C78 FUN_08072c78
8 B; opis: OPIS_FUNKCJI; scenariusze: start_jalowy, pellet_stan_0, pellet_stan_6, pellet_stan_7, pellet_stan_1, pellet_stan_2, pellet_stan_5, CO1-4_mieszacze, bufor_solar_CWU, kaskada, wylaczenie, drewno, magazyn_cisnienie_przeglad, brak_modulow; C: 73731
- wołana przez: `0x080729FC`, `0x08072A90` sdo_client_handler
- obiekty (r0): T zewn.+0x3C

### 0x08072C8A GUITask
10 B; opis: MAPA_SYSTEMU, PSEUDOKOD_STEROWNIKA; scenariusze: nie wykonana; C: 73740

### 0x08072C94 EstymaTask
238 B; opis: MAPA_SYSTEMU, OPIS_FUNKCJI, PSEUDOKOD_STEROWNIKA; scenariusze: start_jalowy; C: 73754
- woła: `0x0801D92C`, `0x0804921C`, `0x080677C2` vTaskDelayUntil, `0x08067952`, `0x08070518`, `0x08072F18`, `0x08073096`, `0x080730D4`, `0x0807316E`, `0x080731A8`, `0x080731AA`
- obiekty (r0): 0x20013F28

### 0x08072D82 main
238 B; opis: MAPA_SYSTEMU, PSEUDOKOD_STEROWNIKA; scenariusze: nie wykonana; C: 73823

### 0x08072EE8 FUN_08072ee8
46 B; opis: OPIS_FUNKCJI; scenariusze: nie wykonana; C: 73878

### 0x08072F18 FUN_08072f18
324 B; opis: OPIS_FUNKCJI; scenariusze: start_jalowy, pellet_stan_0, pellet_stan_6, pellet_stan_7, pellet_stan_1, pellet_stan_2, pellet_stan_5, CO1-4_mieszacze, bufor_solar_CWU, kaskada, wylaczenie, drewno, magazyn_cisnienie_przeglad, brak_modulow; C: 73896
- wołana przez: `0x08072C94`
- woła: `0x0805EC28`, `0x08070AC4`, `0x0807307C`

### 0x0807306C FUN_0807306c
16 B; opis: OPIS_FUNKCJI; scenariusze: start_jalowy, pellet_stan_0, pellet_stan_6, pellet_stan_7, pellet_stan_1, pellet_stan_2, pellet_stan_5, CO1-4_mieszacze, bufor_solar_CWU, kaskada, wylaczenie, drewno, magazyn_cisnienie_przeglad, brak_modulow; C: 74014
- wołana przez: `0x080731AA`

### 0x0807307C FUN_0807307c
26 B; opis: OPIS_FUNKCJI; scenariusze: start_jalowy, pellet_stan_0, pellet_stan_6, pellet_stan_7, pellet_stan_1, wylaczenie; C: 74026
- wołana przez: `0x08072F18`
- woła: `0x08070AC4`

### 0x08073096 FUN_08073096
62 B; opis: OPIS_FUNKCJI; scenariusze: nie wykonana; C: 74040
- wołana przez: `0x08072C94`
- obiekty (r0): T zewn.+0x100

### 0x080730D4 FUN_080730d4
154 B; opis: OPIS_FUNKCJI; scenariusze: start_jalowy, pellet_stan_0, pellet_stan_6, pellet_stan_7, pellet_stan_1, pellet_stan_2, pellet_stan_5, CO1-4_mieszacze, bufor_solar_CWU, kaskada, wylaczenie, drewno, magazyn_cisnienie_przeglad, brak_modulow; C: 74074
- wołana przez: `0x08072C94`
- woła: `0x0805ED12`, `0x0805ED72`, `0x08070A5C`
- obiekty (r0): T zewn.+0x100

### 0x0807318A FUN_0807318a
28 B; opis: OPIS_FUNKCJI; scenariusze: nie wykonana; C: 74153

### 0x080731A8 FUN_080731a8
2 B; opis: OPIS_FUNKCJI; scenariusze: start_jalowy; C: 74179
- wołana przez: `0x08072C94`

### 0x080731AA FUN_080731aa
268 B; opis: OPIS_FUNKCJI; scenariusze: start_jalowy, pellet_stan_0, pellet_stan_6, pellet_stan_7, pellet_stan_1, pellet_stan_2, pellet_stan_5, CO1-4_mieszacze, bufor_solar_CWU, kaskada, wylaczenie, drewno, magazyn_cisnienie_przeglad, brak_modulow; C: 74188
- wołana przez: `0x08072C94`
- woła: `0x08020966`, `0x080215F6` param_lookup, `0x08024728`, `0x08024734`, `0x08025018`, `0x080250C8`, `0x0807306C`
- obiekty (r0): T zewn.+0x1F0

### 0x080732D4 FUN_080732d4
80 B; opis: OPIS_FUNKCJI; scenariusze: nie wykonana; C: 74277

### 0x08073590 FUN_08073590
2 B; opis: PSEUDOKOD_STEROWNIKA; scenariusze: start_jalowy, pellet_stan_0, pellet_stan_6, pellet_stan_7, pellet_stan_1, pellet_stan_2, pellet_stan_5, CO1-4_mieszacze, bufor_solar_CWU, kaskada, wylaczenie, drewno, magazyn_cisnienie_przeglad, brak_modulow; C: 74465

### 0x08073592 slave_poll
318 B; opis: ANALIZA_FUNKCJI, MAPA_SYSTEMU; scenariusze: start_jalowy, pellet_stan_0, pellet_stan_6, pellet_stan_7, pellet_stan_1, pellet_stan_2, pellet_stan_5, CO1-4_mieszacze, bufor_solar_CWU, kaskada, wylaczenie, drewno, magazyn_cisnienie_przeglad, brak_modulow; C: 74546
- woła: `0x08073738`, `0x08073766`, `0x0807E59C` CanSend
- obiekty (r0): 0x20024410, 0x2002443C, 0x20024468
- czyta: `0x200D` Remote boiler 1 requested temp[C], `0x200E` Remote boiler 2 requested temp[C], `0x200F` Remote boiler 3 requested temp[C]
- zapisuje: `0x200A` Remote boiler 1 temp[dC], `0x200B` Remote boiler 2 temp[dC], `0x200C` Remote boiler 3 temp[dC]

### 0x0807369E FUN_0807369e
136 B; opis: OPIS_FUNKCJI; scenariusze: pellet_stan_0, pellet_stan_6, pellet_stan_7, pellet_stan_1, pellet_stan_2, pellet_stan_5, CO1-4_mieszacze, bufor_solar_CWU, kaskada, wylaczenie, drewno, magazyn_cisnienie_przeglad, brak_modulow; C: 74628
- wołana przez: `0x08073B80` can_rx_dispatch
- woła: `0x0802534C`
- obiekty (r0): 0x20024410, 0x2002443C, 0x20024468
- zapisuje: `0x200A` Remote boiler 1 temp[dC], `0x200B` Remote boiler 2 temp[dC], `0x200C` Remote boiler 3 temp[dC]

### 0x08073726 FUN_08073726
6 B; opis: OPIS_FUNKCJI; scenariusze: kaskada; C: 74674
- wołana przez: `0x080204A4`
- obiekty (r0): 0x20024410, 0x2002443C, 0x20024468
- zapisuje: `0x200D` Remote boiler 1 requested temp[C], `0x200E` Remote boiler 2 requested temp[C], `0x200F` Remote boiler 3 requested temp[C]

### 0x0807372C LUKA_0807372c
12 B; opis: OPIS_FUNKCJI; scenariusze: nie wykonana; C: brak

### 0x08073798 FUN_08073798
258 B; opis: ANALIZA_FUNKCJI, LOGIKA_PALNIKA, OPIS_FUNKCJI, PSEUDOKOD_STEROWNIKA; scenariusze: start_jalowy, pellet_stan_0, pellet_stan_6, pellet_stan_7, pellet_stan_1, pellet_stan_2, pellet_stan_5, CO1-4_mieszacze, bufor_solar_CWU, kaskada, wylaczenie, drewno, magazyn_cisnienie_przeglad, brak_modulow; C: 74684
- woła: `0x080696C6`, `0x08073898`, `0x08073998`
- obiekty (r0): solar
- czyta: `0x2102` Solar temperature 2 [C], `0x2103` Solar temperature 3 [C], `0x2109` Solar temperature 1 [C], `0x2116` Solar flow [l/min], `0x3116` Solar delta on [C], `0x3117` Solar delta off [C], `0x3118` Solar liquid specific heat [kJ/(kg * C)], `0x3119` Solar temperature water max [C], `0x311A` Solar temperature alarm max[C], `0x311B` Solar temperature alarm min[C], `0x3120` Solar status
- zapisuje: `0x2101` Solar power [W], `0x3120` Solar status

### 0x08073898 FUN_08073898
256 B; opis: ALARMY, LOGIKA_PALNIKA; scenariusze: start_jalowy, pellet_stan_0, pellet_stan_6, pellet_stan_7, pellet_stan_1, pellet_stan_2, pellet_stan_5, CO1-4_mieszacze, bufor_solar_CWU, kaskada, wylaczenie, drewno, magazyn_cisnienie_przeglad, brak_modulow; C: 74768
- wołana przez: `0x08073798`
- woła: `0x0801EBA0`, `0x08025104` alarm_deactivate, `0x08025198` alarm_raise
- obiekty (r0): solar
- czyta: `0x2108` Solar configuration
- zapisuje: `0x2102` Solar temperature 2 [C], `0x2103` Solar temperature 3 [C], `0x2109` Solar temperature 1 [C]
- alarmy: 40 Uszkodzenie czujnika kolektora solarnego (kasuje), 40 Uszkodzenie czujnika kolektora solarnego (zgłasza), 41 Uszkodzenie czujnika zbiornika solarnego (kasuje), 41 Uszkodzenie czujnika zbiornika solarnego (zgłasza), 42 Uszkodzenie czujnika powrotu solarów (kasuje), 42 Uszkodzenie czujnika powrotu solarów (zgłasza), 43 Uszkodzenie czujnika solar T4 (kasuje)

### 0x0807399E FUN_0807399e
2 B; opis: OPIS_FUNKCJI; scenariusze: nie wykonana; C: 74886

### 0x08073B80 can_rx_dispatch
294 B; opis: PROTOKOL_CAN, PSEUDOKOD_STEROWNIKA; scenariusze: pellet_stan_0, pellet_stan_6, pellet_stan_7, pellet_stan_1, pellet_stan_2, pellet_stan_5, CO1-4_mieszacze, bufor_solar_CWU, kaskada, wylaczenie, drewno, magazyn_cisnienie_przeglad, brak_modulow; C: 74895
- woła: `0x0801DFC6`, `0x0801E2D2`, `0x0801F0D0`, `0x0801F894`, `0x0801FEB4`, `0x0801FF50` sdo_server_handler, `0x08072A90` sdo_client_handler, `0x0807369E`, `0x08073E10`, `0x08073F30`, `0x08073FBA`, `0x08074008`

### 0x08073CA6 LUKA_08073ca6
146 B; opis: OPIS_FUNKCJI; scenariusze: nie wykonana; C: brak

### 0x08073D38 FUN_08073d38
212 B; opis: ALARMY, OPIS_FUNKCJI, PSEUDOKOD_STEROWNIKA; scenariusze: start_jalowy, pellet_stan_0, pellet_stan_6, pellet_stan_7, pellet_stan_1, pellet_stan_2, pellet_stan_5, CO1-4_mieszacze, bufor_solar_CWU, kaskada, wylaczenie, drewno, magazyn_cisnienie_przeglad, brak_modulow; C: 74949
- woła: `0x08025104` alarm_deactivate, `0x08025198` alarm_raise, `0x08025260`, `0x08025310`, `0x08073EAA`, `0x0807E59C` CanSend
- obiekty (r0): 0x200242C0
- czyta: `0x2123` Lambda module presence, `0x371F` Lambda oxygen averaged [%]
- zapisuje: `0x371F` Lambda oxygen averaged [%]
- alarmy: 115 Komunikacja z modułem Lambda (kasuje), 115 Komunikacja z modułem Lambda (zgłasza)

### 0x08073E10 FUN_08073e10
154 B; opis: ANALIZA_FUNKCJI; scenariusze: pellet_stan_0, pellet_stan_6, pellet_stan_7, pellet_stan_1, pellet_stan_2, pellet_stan_5, CO1-4_mieszacze, bufor_solar_CWU, kaskada, wylaczenie, drewno, magazyn_cisnienie_przeglad, brak_modulow; C: 75012
- wołana przez: `0x08073B80` can_rx_dispatch
- obiekty (r0): 0x200242C0
- zapisuje: `0x2120` Lambda oxygen [%], `0x365A` Lambda module sw. ver. before dot, `0x365B` Lambda module sw. ver. after dot

### 0x08073ECC FUN_08073ecc
94 B; opis: OPIS_FUNKCJI, PSEUDOKOD_STEROWNIKA; scenariusze: start_jalowy, pellet_stan_0, pellet_stan_6, pellet_stan_7, pellet_stan_1, pellet_stan_2, pellet_stan_5, CO1-4_mieszacze, bufor_solar_CWU, kaskada, wylaczenie, drewno, magazyn_cisnienie_przeglad, brak_modulow; C: 75063
- woła: `0x08073F9E`
- obiekty (r0): 0x20008CE8, solar+0xEC
- czyta: `0x371A` Airflowmeter 1 flow, `0x371E` Airflowmeter 2 flow
- zapisuje: `0x371A` Airflowmeter 1 flow, `0x371E` Airflowmeter 2 flow

### 0x08073F30 FUN_08073f30
110 B; opis: OPIS_FUNKCJI; scenariusze: pellet_stan_0, pellet_stan_6, pellet_stan_7, pellet_stan_1, pellet_stan_2, pellet_stan_5, CO1-4_mieszacze, bufor_solar_CWU, kaskada, wylaczenie, drewno, magazyn_cisnienie_przeglad, brak_modulow; C: 75109
- wołana przez: `0x08073B80` can_rx_dispatch
- obiekty (r0): 0x20008CE8, solar+0xEC
- zapisuje: `0x3666` Airflowmeter 1 sw. ver. before dot, `0x3667` Airflowmeter 1 sw. ver. after dot

### 0x08073F9E FUN_08073f9e
28 B; opis: OPIS_FUNKCJI; scenariusze: start_jalowy, pellet_stan_0, pellet_stan_6, pellet_stan_7, pellet_stan_1, pellet_stan_2, pellet_stan_5, CO1-4_mieszacze, bufor_solar_CWU, kaskada, wylaczenie, drewno, magazyn_cisnienie_przeglad, brak_modulow; C: 75144
- wołana przez: `0x08073ECC`
- woła: `0x0807E59C` CanSend
- obiekty (r0): 0x20008CE8, solar+0xEC

### 0x08073FBA FUN_08073fba
22 B; opis: OPIS_FUNKCJI; scenariusze: pellet_stan_0, pellet_stan_6, pellet_stan_7, pellet_stan_1, pellet_stan_2, pellet_stan_5, CO1-4_mieszacze, bufor_solar_CWU, kaskada, wylaczenie, drewno, magazyn_cisnienie_przeglad, brak_modulow; C: 75164
- wołana przez: `0x08073B80` can_rx_dispatch
- obiekty (r0): 0x200114E4
- zapisuje: `0x366A` RadioGateway sw. ver. before dot, `0x366B` RadioGateway sw. ver. after dot

### 0x08073FD0 FUN_08073fd0
52 B; opis: MAPA_SYSTEMU, OPIS_FUNKCJI, PSEUDOKOD_STEROWNIKA; scenariusze: start_jalowy, pellet_stan_0, pellet_stan_6, pellet_stan_7, pellet_stan_1, pellet_stan_2, pellet_stan_5, CO1-4_mieszacze, bufor_solar_CWU, kaskada, wylaczenie, drewno, magazyn_cisnienie_przeglad, brak_modulow; C: 75177
- woła: `0x0807407C`
- obiekty (r0): 0x20024528
- zapisuje: `0x373C` , `0x373D` , `0x373F` , `0x3740` , `0x3744` , `0x3745` , `0x3746` 

### 0x08074008 FUN_08074008
122 B; opis: OPIS_FUNKCJI; scenariusze: pellet_stan_0, pellet_stan_6, pellet_stan_7, pellet_stan_1, pellet_stan_2, pellet_stan_5, CO1-4_mieszacze, bufor_solar_CWU, kaskada, wylaczenie, drewno, magazyn_cisnienie_przeglad, brak_modulow; C: 75201
- wołana przez: `0x08073B80` can_rx_dispatch
- obiekty (r0): 0x20024528
- zapisuje: `0x373C` , `0x373D` , `0x373F` , `0x3740` , `0x3742` , `0x3743` , `0x3744` , `0x3745` , `0x3746` 

### 0x0807423C FUN_0807423c
310 B; opis: ALARMY, LOGIKA_PALNIKA, OPIS_FUNKCJI, PSEUDOKOD_STEROWNIKA; scenariusze: start_jalowy, pellet_stan_0, pellet_stan_6, pellet_stan_7, pellet_stan_1, pellet_stan_2, pellet_stan_5, CO1-4_mieszacze, bufor_solar_CWU, kaskada, wylaczenie, drewno, magazyn_cisnienie_przeglad, brak_modulow; C: 75537
- woła: `0x0801ED7E`, `0x08025104` alarm_deactivate, `0x08025134`, `0x0802516C` alarm_test, `0x08025198` alarm_raise, `0x08074386`, `0x0807439C`, `0x080756C0`, `0x080756D4`
- obiekty (r0): solar+0x58
- czyta: `0x3524` External fuel storage level sens. state, `0x3529` Ext. fuel storage reserve sensor, `0x352A` Ext. fuel stor. reserve sens. state, `0x352B` Ext. fuel storage max cycles no.
- alarmy: 150 Magazyn paliwa: brak paliwa / czujnik maks. (kasuje), 150 Magazyn paliwa: brak paliwa / czujnik maks. (zgłasza), 150 Magazyn paliwa: brak paliwa / czujnik maks. (sprawdza), 151 Rezerwa paliwa (magazyn) (kasuje), 151 Rezerwa paliwa (magazyn) (zgłasza), 151 Rezerwa paliwa (magazyn) (sprawdza)

### 0x08074372 LUKA_08074372
20 B; opis: OPIS_FUNKCJI; scenariusze: nie wykonana; C: brak

### 0x08074386 FUN_08074386
22 B; opis: OPIS_FUNKCJI; scenariusze: nie wykonana; C: 75629
- wołana przez: `0x0807423C`, `0x08074378`
- obiekty (r0): solar+0x64

### 0x0807439C FUN_0807439c
38 B; opis: OPIS_FUNKCJI; scenariusze: nie wykonana; C: 75646
- wołana przez: `0x0807423C`
- woła: `0x080743C2`
- obiekty (r0): solar+0x64
- czyta: `0x3527` Ext. fuel storage feeder work time [s], `0x3528` Ext. fuel storage feeder pause time [s]

### 0x080743C2 FUN_080743c2
36 B; opis: OPIS_FUNKCJI; scenariusze: nie wykonana; C: 75658
- wołana przez: `0x0807439C`
- obiekty (r0): solar+0x6C

### 0x08074518 SystemInit
232 B; opis: OPIS_FUNKCJI; scenariusze: nie wykonana; C: 75743

### 0x0807499A FUN_0807499a
80 B; opis: OPIS_FUNKCJI; scenariusze: nie wykonana; C: 75950

### 0x080749EA FUN_080749ea
26 B; opis: OPIS_FUNKCJI; scenariusze: nie wykonana; C: 75989

### 0x08075630 FUN_08075630
144 B; opis: LOGIKA_PALNIKA, OPIS_FUNKCJI, PSEUDOKOD_STEROWNIKA; scenariusze: start_jalowy, pellet_stan_0, pellet_stan_6, pellet_stan_7, pellet_stan_1, pellet_stan_2, pellet_stan_5, CO1-4_mieszacze, bufor_solar_CWU, kaskada, wylaczenie, drewno, magazyn_cisnienie_przeglad, brak_modulow; C: 76063
- woła: `0x0807572C`
- obiekty (r0): 0x20024504
- czyta: `0x3520` Ext. fuel storage motor 1 transport. time [s], `0x3521` Ext. fuel storage time [s] to empty transport. hose, `0x3526` Ext. fuel storage motor 1 overrun time [s]

### 0x080756C0 FUN_080756c0
20 B; opis: OPIS_FUNKCJI; scenariusze: nie wykonana; C: 76116
- wołana przez: `0x0807423C`
- obiekty (r0): 0x20024504

### 0x080756D4 FUN_080756d4
26 B; opis: ANALIZA_FUNKCJI, OPIS_FUNKCJI; scenariusze: nie wykonana; C: 76137
- wołana przez: `0x0807423C`
- woła: `0x0807572C`
- obiekty (r0): 0x20024504

### 0x080756EE FUN_080756ee
62 B; opis: ANALIZA_FUNKCJI, LOGIKA_PALNIKA, OPIS_FUNKCJI, PSEUDOKOD_STEROWNIKA; scenariusze: start_jalowy, pellet_stan_0, pellet_stan_6, pellet_stan_7, pellet_stan_1, pellet_stan_2, pellet_stan_5, CO1-4_mieszacze, bufor_solar_CWU, kaskada, wylaczenie, drewno, magazyn_cisnienie_przeglad, brak_modulow; C: 76150
- woła: `0x0801F184`
- obiekty (r0): 0x2002450C
- czyta: `0x351E` External fuel storage motor 1 test, `0x3522` External fuel storage motor 1 state
- zapisuje: `0x3522` External fuel storage motor 1 state

### 0x0807572C FUN_0807572c
4 B; opis: OPIS_FUNKCJI; scenariusze: nie wykonana; C: 76190
- wołana przez: `0x08075630`, `0x080756D4`
- obiekty (r0): 0x2002450C

### 0x08075D50 FUN_08075d50
134 B; opis: LOGIKA_PALNIKA, OPIS_FUNKCJI, PSEUDOKOD_STEROWNIKA; scenariusze: start_jalowy, pellet_stan_0, pellet_stan_6, pellet_stan_7, pellet_stan_1, pellet_stan_2, pellet_stan_5, CO1-4_mieszacze, bufor_solar_CWU, kaskada, wylaczenie, drewno, magazyn_cisnienie_przeglad, brak_modulow; C: 76596
- woła: `0x0801F184`
- obiekty (r0): T zewn.+0x20
- czyta: `0x216A` Exchanger cleaning request, `0x2285` Exchanger cleaner test
- zapisuje: `0x216A` Exchanger cleaning request, `0x2285` Exchanger cleaner test

### 0x08075DD6 FUN_08075dd6
32 B; opis: LOGIKA_PALNIKA, PSEUDOKOD_STEROWNIKA; scenariusze: nie wykonana; C: 76677
- wołana przez: `0x08068A68` boiler_main_tick
- woła: `0x080208A4`
- obiekty (r0): T zewn.+0x20
- czyta: `0x216A` Exchanger cleaning request, `0x3121` Exchanger cleaning duration [s]
- zapisuje: `0x216A` Exchanger cleaning request

### 0x0807DE58 FUN_0807de58
144 B; opis: LOGIKA_PALNIKA, OPIS_FUNKCJI, PSEUDOKOD_STEROWNIKA; scenariusze: start_jalowy, pellet_stan_0, pellet_stan_6, pellet_stan_7, pellet_stan_1, pellet_stan_2, pellet_stan_5, CO1-4_mieszacze, bufor_solar_CWU, kaskada, wylaczenie, drewno, magazyn_cisnienie_przeglad, brak_modulow; C: 77105
- woła: `0x080285AC`, `0x08064216`, `0x0806422C`, `0x08074378`
- obiekty (r0): 0x20024230
- czyta: `0x3525` Additional fuel storage

### 0x0807E59C CanSend
112 B; opis: PROTOKOL_CAN; scenariusze: start_jalowy, pellet_stan_0, pellet_stan_6, pellet_stan_7, pellet_stan_1, pellet_stan_2, pellet_stan_5, CO1-4_mieszacze, bufor_solar_CWU, kaskada, wylaczenie, drewno, magazyn_cisnienie_przeglad, brak_modulow; C: 77269
- wołana przez: `0x0801DC6C`, `0x0801DF64`, `0x0801E85A`, `0x0801E878`, `0x0801F224`, `0x0801F246`, `0x0801F8CA`, `0x0801FF70`, `0x080200D0`, `0x08072AE4`, `0x08073592` slave_poll, `0x08073766`, `0x08073D38`, `0x08073F9E`
- woła: `0x08067224` xQueueGenericSend
- obiekty (r0): 0x20008D60

### 0x080A58D6 FUN_080a58d6
2 B; opis: OPIS_FUNKCJI; scenariusze: start_jalowy, pellet_stan_0, pellet_stan_6, pellet_stan_7, pellet_stan_1, pellet_stan_2, pellet_stan_5, CO1-4_mieszacze, bufor_solar_CWU, kaskada, wylaczenie, drewno, magazyn_cisnienie_przeglad, brak_modulow; C: 84145
