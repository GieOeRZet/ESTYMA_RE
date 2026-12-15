# Regulatory (PID) i charakterystyki wentylatora – wykaz parametrów

Wyciąg z `parametry.csv` (RAM = adres w urządzeniu). Wszystkie pozycje są parametrami użytkownika/serwisowymi (zapisywalnymi SDO).

## Regulator mocy palnika („Pwr reg.”)
| PID | Nazwa | Zakres | Domyślnie | RAM |
|---|---|---|---|---|
| 0x2270 | Min power [%] | dynamiczny–100 | 50 | 0x20020FF2 |
| 0x2271 | Max power [%] | dynamiczny–100 | 100 | 0x20020FF3 |
| 0x227B | Pwr reg. Kp | –2000 | 60 | 0x20020FF4 |
| 0x227C | Pwr reg. Ki | –2000 | 8 | 0x20020FF6 |
| 0x227D | Pwr reg. Kd | –10000 | 400 | 0x20020FF8 |
| 0x228A | Pwr reg. Kp 2 | –2000 | 150 | 0x20020FFA |
| 0x227E | Pwr reg. Ki 2 | –2000 | 40 | 0x20020FFC |
| 0x227F | Pwr reg. Kd 2 | –10000 | 1400 | 0x20020FFE |
| 0x225A | Pwr reg. speed | –30 | 10 | 0x20021000 |
| 0x4006 | Power regulator [%] (wyjście, RO) | | | 0x20021002 |

Dwa zestawy nastaw (Kp/Ki/Kd oraz Kp2/Ki2/Kd2) – prawdopodobnie jeden dla pracy w stanie ustalonym, drugi dla szybkiej zmiany/rozruchu [N]. „Pwr reg. speed” – prędkość zmiany wyjścia (ogranicznik tempa) [N].

## Charakterystyki dmuchawy i wentylatora spalin (moc % → obroty %)
| Parametry | Wartości domyślne |
|---|---|
| 0x2261–0x2265 „blower char. 1–5” | 30, 35, 40, 47, 55 |
| 0x2268, 0x226E, 0x226F, 0x2275, 0x227A „exh. fan char. 1–5” | 20, 30, 40, 50, 60 |
| 0x2254 Burner blower; 0x4007 Blower power [%]; 0x2273 Burner blower correction (−10…40) | |
| 0x2289 Blower power during fire up | 30 % |
| 0x3000 Modulation blower power on wood | 70 % |
| 0x3005 Fireup blower power on wood | 20 % |
| 0x3006 Incandescing blower power on wood | 30 % |
| 0x3007 Pause blower power on wood | 20 % |
| 0x300C Blower power in burning off | 50 % |
| 0x3704 Blower power in incandescing | 40 % |
| 0x3705 Blower power in hold/pause | 20 % |
| 0x3717 Burner pause blower power | 20 % |
| 0x300E / 0x3013 Burner blower min/max RPM | 5 (×100) / 2750 |
| 0x215A / 0x215B Airflow speed for 30 % / 100 % of power [m/s] | 50 / 150 (dm/s) |
| 0x371B Min airflow (blower 100 %) | 20 dm/s |
| 0x362B Airflow meter (czy jest przepływomierz) | 0 |

Interpretacja: moc palnika (0–100 %) jest przeliczana tabelą 5-punktową „char. 1–5” na wypełnienie dmuchawy (punkty 30/35/40/47/55 % przy kolejnych poziomach mocy [Ś]); przy czujniku przepływu (0x362B=1) dodatkowo regulacja po prędkości powietrza (30 % mocy ↔ 5,0 m/s, 100 % ↔ 15,0 m/s [Ś]).

## Dozowanie paliwa
0x2272 Feeder rate [dkg/h] = 130 (kalibracja wydajności podajnika, zob. `BO+0x270..274`); 0x2256 Pellet predose [s] = 15; 0x2257 Max feeding [s] = 30; 0x299B „Increase source temperature” = 20 °C (podbicie zadanej źródła, zob. odbiorniki).
