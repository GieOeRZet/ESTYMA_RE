# Weryfikacja treści opisów w emulatorze

Plik generowany: `python3 tools/verify_dyn.py`. Oczekiwane = wartość z `PSEUDOKOD_STEROWNIKA.md`, zmierzone = zachowanie oryginalnego firmware w emulatorze.
Tik = 100 ms. Metoda „licznik”: tempo i próg sprawdzone osobno (licznik ustawiony tuż przed limitem), pełny czas nie był odczekany. Temperatury w 0,1 °C. Emulacja nie zastępuje testu na sprzęcie.

**Zgodne: 150 z 150.**

| § | Teza | Oczekiwane | Zmierzone | Metoda | Wynik | Uwaga |
|---|---|---|---|---|---|---|
| 8.1 | przerwa czujnika zewn. -> alarm 36 | True | True | pomiar | OK | po 270 tikach |
| 3 | alarm 140 -> stan 10 | 10 | 10 | pomiar | OK |  |
| 14 | alarm 140 bez potwierdzenia trzyma stan 10 | True | True | pomiar | OK |  |
| 14 | potwierdzenie kasuje alarm 140 (tablica 0x08025230) | 0 | 0 | pomiar | OK |  |
| 14 | po potwierdzeniu 140 palnik wychodzi ze stanu 10 | True | True | pomiar | OK |  |
| 3 | alarm 4 -> stan 10 | 10 | 10 | pomiar | OK |  |
| 14 | alarm 4 skasowany, bez potwierdzenia: palnik nadal w stanie 10 | 10 | 10 | pomiar | OK |  |
| 14 | po potwierdzeniu alarmu 4 palnik wychodzi ze stanu 10 | True | True | pomiar | OK | stan 6 |
| 3 | alarm 51 w stanie 5 -> stan 10 (do 2 s) | True | True | pomiar | OK | po 19 tikach |
| 14 | alarm 51 skasowany: palnik wychodzi ze stanu 10 SAM, bez potwierdzenia | True | True | pomiar | OK |  |
| 3 | stan 5 bez plomienia: alarm 140 po 51 probkach + 3001 tikach | 3052 | 3051 | pomiar | OK |  |
| 3 | alarm 140 -> stan 10 | 10 | 10 | pomiar | OK |  |
| 3 | stan 10: podajniki i zapalarka OFF | [0, 0, 0] | [0, 0, 0] | pomiar | OK |  |
| 0a | heartbeat 0x704 co 1 s: ramek w 10 s | 10 | 10 | pomiar | OK |  |
| 0a | heartbeat: dana 05, DLC 1 | [5, 1] | [5, 1] | pomiar | OK |  |
| 0a | brzeczyk: brak alarmu -> tryb 0 | 0 | 0 | pomiar | OK |  |
| 0a | brzeczyk: alarm czujnika kotla (1) -> tryb 4 lub 5 | True | True | pomiar | OK | tryb 4, poziomy [1] |
| 0a | brzeczyk: 0x3506 = 0 -> cisza po 10 przebiegach | 10 | 11 | pomiar | OK |  |
| 12 | cisnienie w pasmie: brak alarmu 53 | False | False | pomiar | OK | 1199 mbar |
| 12 | ponizej min -> alarm 53 po 300 przebiegach = 30 s | 300 | 299 | pomiar | OK |  |
| 12 | alarm 53 -> mode 0 | 0 | 0 | pomiar | OK |  |
| 12 | alarm 53 kasowany od min + 0,2 bar (300 mbar) | 300 | 307 | pomiar | OK |  |
| 12 | po skasowaniu 53 kociol sam wraca do grzania (mode 3) | 3 | 3 | pomiar | OK |  |
| 8 | krzywa CO: T zewn -20 C -> ok. 55 C | 53.9 | 53 | pomiar | OK | odczyt -17.7 C |
| 8 | krzywa CO: T zewn -10 C -> ok. 50 C | 50.0 | 49 | pomiar | OK | odczyt -9.9 C |
| 8 | krzywa CO: T zewn 0 C -> ok. 45 C | 45.5 | 45 | pomiar | OK | odczyt -1.0 C |
| 8 | krzywa CO: T zewn 5 C -> ok. 37 C | 36.3 | 36 | pomiar | OK | odczyt 5.8 C |
| 8 | krzywa CO: T zewn 10 C -> ok. 30 C | 30.4 | 30 | pomiar | OK | odczyt 9.7 C |
| 8 | CO reczny, program komfort: 0x22AD = 0x2146 = 50 (kociol 60 C) | 50 | 50 | pomiar | OK |  |
| 8 | zapotrzebowanie = 50 + 0x22B1 (10) = 60 | 60 | 60 | pomiar | OK |  |
| 8 | pompa CO1 ON | 1 | 1 | pomiar | OK |  |
| 8 | program 0 -> zapotrzebowanie 7 | 7 | 7 | pomiar | OK |  |
| 8 | program 0 -> pompa CO1 OFF | 0 | 0 | pomiar | OK |  |
| 8 | calc obciete do 0x22D5 = 70 | 70 | 70 | pomiar | OK |  |
| 7 | licznik postoju pompy kotla: +600 na 60 s | 600 | 600 | licznik | OK |  |
| 7 | cwiczenie co 12 h = 432 000 tikow | 432000 | 432001 | stala w kodzie | OK |  |
| 7 | start cwiczenia po osiagnieciu limitu (50 tikow) | 50 | 51 | licznik | OK |  |
| 7 | cwiczenie trwa 51 przebiegow = 5,1 s | 51 | 50 | pomiar | OK |  |
| 9 | CWU 50 C przy zadanej 45: zapotrzebowanie 0x2111 = 7 | 7 | 7 | pomiar | OK |  |
| 9 | zadana wynikowa 0x201A = komfort 45 | 45 | 45 | pomiar | OK |  |
| 9 | ladowanie start gdy CWU < 45 - 5 = 40,0 C | 399 | 399 | pomiar | OK |  |
| 9 | zapotrzebowanie = 45 + 0x2216 (5) = 50 | 50 | 50 | pomiar | OK |  |
| 9 | pompa CWU (zasobnik 37 C): ON dopiero gdy T kotla >= 0x2207 = 45 C | 450 | 450 | pomiar | OK |  |
| 9 | pompa CWU (zasobnik 37 C): OFF gdy T kotla < 0x2207 - 1 = 44 C (dobieg do 1 s) | 439 | 439 | pomiar | OK |  |
| 9 | pompa CWU (zasobnik 50 C): ON gdy T kotla >= CWU + 0x2218 (5 C) | 550 | 550 | pomiar | OK |  |
| 9 | pompa CWU (zasobnik 50 C): OFF gdy T kotla <= CWU + 4 C (dobieg do 1 s) | 540 | 540 | pomiar | OK |  |
| 9 | ladowanie koniec gdy CWU >= 45,0 C | 450 | 450 | pomiar | OK |  |
| 9 | przerwa czujnika CWU -> alarm 30 | True | True | pomiar | OK |  |
| 9 | cyrkulacja: praca 0x374B = 2 min | 1200 | 1200 | pomiar | OK |  |
| 9 | cyrkulacja: pierwsza praca po pauzie 0x374C = 10 min | 6000 | 6001 | pomiar | OK |  |
| 9 | cyrkulacja rusza dopiero przy CWU >= 40,0 C | 400 | 402 | pomiar | OK |  |
| ALARMY | przerwa czujnika kotla -> alarm 1 | True | True | pomiar | OK | po 211 tikach |
| ALARMY | alarm 1 kasowany po powrocie czujnika | True | True | pomiar | OK | po 10 tikach |
| ALARMY | przerwa czujnika podajnika -> alarm 4 | True | True | pomiar | OK | po 210 tikach |
| ALARMY | alarm 4 kasowany po powrocie czujnika | True | True | pomiar | OK | po 10 tikach |
| 6 | stan 5: dmuchawa z krzywej [30, 35, 40, 47, 55] przy mocy sredniej 0x4005 = 29 % | 32 | 32 | pomiar | OK |  |
| 6 | korekta 0x2273 = +10 dodaje 10 pkt | 42 | 42 | pomiar | OK |  |
| 6/15 | 0x556 B0-1 = %*1024/100 | 430 | 430 | pomiar | OK |  |
| 6/15 | 0x201 B2-3 = %*36 | 1512 | 1512 | pomiar | OK |  |
| 6 | HALL = 1, 0 obr/min: alarm 201 po 600 tikach | 600 | 602 | pomiar | OK |  |
| 6 | alarm 201 -> stan 10 | 10 | 10 | pomiar | OK |  |
| 14 | alarm 201 bez potwierdzenia trzyma stan 10 (dmuchawa stoi, 0 obr/min) | 10 | 10 | pomiar | OK |  |
| 14 | po potwierdzeniu 201 palnik wychodzi ze stanu 10 | True | True | pomiar | OK |  |
| 5 | cykl dozowania 0x3700 = 200 tikow | 200 | 199 | pomiar | OK |  |
| 5 | ON1 = moc BO+0xEE (50 %) * 0x2257 (30) / 100 [tiki] | 15 | 15 | pomiar | OK | regulator 53 |
| 5 | ON2 = ON1 * 0x370B (400 %) | 60 | 59 | pomiar | OK |  |
| 3 | utrata IO BIG w stanie 5 -> stan 0 razem z alarmem 110 (29-32 s) | 305 | 301 | pomiar | OK |  |
| 3 | po powrocie modulu, trwajace zadanie -> stan 7 | 7 | 7 | pomiar | OK |  |
| 3 | plomien wykryty w stanie 7 (proba 0) -> stan 6 | 6 | 6 | pomiar | OK |  |
| 2.1 | alarm 2 gdy T kotla > 90,0 C (rampa 0,25 C/s, sprawdzenie co 1 s) | 901 | 905 | pomiar | OK |  |
| 2 | mode -> 2 (gas) gdy T >= Z + 0x2291 = 65,0 C | 650 | 651 | pomiar | OK |  |
| 2.1 | alarm 2 kasowany gdy T < 88,0 C | 879 | 877 | pomiar | OK |  |
| 2.1 | alarm 2 skasowany, ale NIEPOTWIERDZONY: kociol zostaje w mode 0 mimo T < 55 C | 0 | 0 | pomiar | OK |  |
| 2.1 | po potwierdzeniu alarmu (bit 18 wpisu): mode 3 | 3 | 3 | pomiar | OK |  |
| 2 | mode -> 3 (grzej) gdy T < Z - 0x2208 = 55,0 C | 549 | 549 | pomiar | OK |  |
| 7 | przebieg pompy kotla bez odbiorow (informacyjnie) | – | [] | zapis | zapis |  |
| 2.1 | kominiarz: zadana kotla 0x2004 = 80 | 80 | 80 | pomiar | OK |  |
| 2.1 | kominiarz: pompa CO1 ON | 1 | 1 | pomiar | OK |  |
| 2.1 | kominiarz: pompa CWU ON | 1 | 1 | pomiar | OK |  |
| 2.1 | kominiarz: pompa kotla ON | 1 | 1 | pomiar | OK |  |
| 6 lambda | za duzo tlenu: krok korekty -1 | [-1, -1, -1, -1] | [-1, -1, -1, -1] | pomiar | OK |  |
| 6 lambda | za duzo tlenu: odstep krokow 300 tikow = 30 s | 300 | 300 | pomiar | OK | O2 18.9 %, cel 10.5 % |
| 6 lambda | za duzo tlenu: kres korekty -15 | -15 | -15 | pomiar | OK |  |
| 6 lambda | za malo tlenu: krok korekty +1 | [1, 1, 1, 1] | [1, 1, 1, 1] | pomiar | OK |  |
| 6 lambda | za malo tlenu: odstep krokow 300 tikow = 30 s | 300 | 300 | pomiar | OK | O2 3.0 %, cel 10.5 % |
| 6 lambda | za malo tlenu: kres korekty +15 | 15 | 15 | pomiar | OK |  |
| 6 lambda | O2 = 21,0 % (powietrze): pomiar niewazny | 0 | 0 | pomiar | OK |  |
| 6 lambda | pomiar niewazny przed uplywem 60 s z O2 < 21,0 % | 0 | 0 | pomiar | OK |  |
| 6 lambda | pomiar wazny po 60 s | 1 | 1 | pomiar | OK |  |
| 6 lambda | 0x2D0 w1 = 600: waznosc 0 | 0 | 0 | pomiar | OK |  |
| 6 lambda | 0x2D0 w1 = 601: waznosc 1 | 1 | 1 | pomiar | OK |  |
| 6 lambda | 0x2D0 w1 = 899: waznosc 1 | 1 | 1 | pomiar | OK |  |
| 6 lambda | 0x2D0 w1 = 900: waznosc 0 | 0 | 0 | pomiar | OK |  |
| 6 lambda | 0x1D0 B0 bit 4 = 0: pomiar niewazny | 0 | 0 | pomiar | OK |  |
| 6 lambda | pomiar niewazny przy O2 19 %: korekta mimo to rosnie +1 co 30 s (blad oryginalu) | 3 | 3 | pomiar | OK |  |
| 8.1 | lato gdy srednia T zewn >= 0x372A = 18,0 C (0x3720 = 0) | 180 | 180 | pomiar | OK |  |
| 8.1 | zima gdy srednia <= 16,0 C | 160 | 160 | pomiar | OK |  |
| 3 | licznik pracy ciaglej: +2 na 120 s | 2 | 2 | licznik | OK |  |
| 3 | licznik 180 min (0x2999 = 3 h) nie konczy, 181 konczy: stan 6 | 6 | 6 | licznik | OK | licznik 181, wejscie w 6 po 7190 |
| 3 | licznik = 180 min: jeszcze stan 5 | 5 | 5 | licznik | OK |  |
| 1 | brak IO BIG -> alarm 110 po 29-32 s | 305 | 291 | pomiar | OK |  |
| 1 | alarm 110 kasowany do 1 s po powrocie (sprawdzenie co 10 przebiegow) | 10 | 10 | pomiar | OK |  |
| 3 | proba bez plomienia trwa 6001 tikow | 6001 | 6000 | pomiar | OK |  |
| 3 | miedzy probami: stan 7 ok. 40 s | 400 | 402 | pomiar | OK |  |
| 3 | proba 2: dawka zasobnika 0x2256*10/2 | 75 | 74 | pomiar | OK |  |
| 3 | proba 3: dawka zasobnika 0x2256*10/3 | 50 | 49 | pomiar | OK |  |
| 3 | po 3 nieudanych: alarm 139 | True | True | licznik | OK |  |
| 3 | alarm 139 -> stan 10 | 10 | 10 | licznik | OK | po probach stany [7, 7, 10], licznik BO+0x1d8 |
| 13 | zapas 41 kg, prog 40: brak alarmu 50 | False | False | pomiar | OK |  |
| 13 | zapas 40 kg: brak alarmu 50 (warunek <) | False | False | pomiar | OK |  |
| 13 | zapas 39 kg: alarm 50 | True | True | pomiar | OK |  |
| 13 | zapas 20 = prog 0x3604: brak alarmu 51 | False | False | pomiar | OK |  |
| 13 | zapas 19 < 0x3604: alarm 51 | True | True | pomiar | OK |  |
| 3 | alarm 51 -> palnik w stanie 10 | 10 | 10 | pomiar | OK |  |
| 13 | po dosypaniu alarmy 50 i 51 skasowane | False | False | pomiar | OK |  |
| 3/ALARMY | alarm 6 gdy T podajnika > 0 + 70 C | 701 | 704 | pomiar | OK |  |
| 3/ALARMY | alarm 6 kasowany < 0 + 68 C | 679 | 679 | pomiar | OK |  |
| 7 | palnik nie pracuje (BO+0x11E = 0) | 0 | 0 | pomiar | OK |  |
| 7/8 | pompa kotla przy stojacym palniku: ON od T >= 0x2207 = 45 C | 450 | 450 | pomiar | OK |  |
| 7/8 | pompa CO1 przy stojacym palniku: ON od T >= 0x2207 = 45 C | 450 | 450 | pomiar | OK |  |
| 7/8 | pompa kotla przy stojacym palniku: OFF gdy T < 0x2207 - 1 = 44 C (dobieg do 1 s) | 439 | 439 | pomiar | OK |  |
| 7/8 | pompa CO1 przy stojacym palniku: OFF gdy T < 0x2207 - 1 = 44 C (dobieg do 1 s) | 439 | 439 | pomiar | OK |  |
| 7 | BO+0x11E = 1 w stanie 5 | 1 | 1 | pomiar | OK |  |
| 7 | pompa kotla przy pracujacym palniku: OFF gdy T < 0x2207 - 12 = 33 C | 329 | 327 | pomiar | OK |  |
| 7 | pompa kotla przy pracujacym palniku: ON gdy T >= 0x2207 - 10 = 35 C | 350 | 350 | pomiar | OK |  |
| 2 | alarm 2 -> mode 0 | 0 | 0 | pomiar | OK |  |
| 2.1 | alarm 2 -> pompa kotla i pompa CO1 ON | [1, 1] | [1, 1] | pomiar | OK |  |
| 3 | stan palnika 2 s po alarmie 2 | – | 0 | zapis | zapis |  |
| 4 | regulator mocy liczy co 60 s (odstepy zmian sa wielokrotnoscia 600 tikow) | True | [600, 599] | pomiar | OK |  |
| 3 | stan 1: zapalarka od tiku 5 | 5 | 5 | pomiar | OK |  |
| 3 | stan 1: dawka zasobnika 0x2256*10 = 150 tikow | 150 | 149 | pomiar | OK |  |
| 3 | stan 1: podajnik palnika od tiku 20 | 20 | 20 | pomiar | OK |  |
| 3 | stan 1: podajnik palnika przez 0x2256*10 + 200 = 350 tikow | 350 | 349 | pomiar | OK |  |
| 3 | stan 1: dmuchawa od 0x370D*10 = 300 tikow (proba 1) | 300 | 300 | pomiar | OK |  |
| 3 | stan 1 -> 2 dopiero po 0x370C*600 = 600 tikach mimo plomienia od 30 s | 600 | 602 | pomiar | OK |  |
| 3 | stan 2 -> 5 po 0x2290*600 = 600 tikach | 600 | 601 | pomiar | OK |  |
| 0a/15 | test zapalarki 2 -> 0x256 B1 0x20 = 1 | True | True | pomiar | OK |  |
| 0a | test wygasa sam po [+0xE] = 3000 przebiegach | 3000 | 3001 | pomiar | OK |  |
| 0a | po wygasnieciu wyjscie = 0 | 0 | 0 | pomiar | OK |  |
| 3 | tlen chwilowy < 5 % przez 9001 tikow (15 min) -> alarm 203 | 9001 | 9010 | pomiar | OK |  |
| 3 | alarm 203 nie zatrzymuje palnika | 5 | 5 | pomiar | OK |  |
| 3 | T >= zadana, 0x3715 = 0: 5 -> 6 (stan 8 przejsciowy) | True | True | pomiar | OK |  |
| 3 | stan 6: dmuchawa 0x300C = 50 % | 50 | 50 | pomiar | OK |  |
| 3 | stan 6: podajnik palnika 0x370F = 60 s | 600 | 599 | pomiar | OK |  |
| 3 | stan 6 z plomieniem po 150 s: dmuchawa nadal 50 % | 50 | 50 | pomiar | OK |  |
| 3 | stan 6: dmuchawa 100 % po 600 tikach od zaniku plomienia | 600 | 602 | pomiar | OK |  |
| 3 | stan 6 -> 0 po 0x226B*600 = 1800 tikach od zaniku plomienia | 1800 | 1803 | pomiar | OK |  |
| 3 | po stanie 6 bez zadania: stan 0 | 0 | 0 | pomiar | OK |  |
| 3 | stan 6: licznik +100 na 10 s | True | True | licznik | OK | BO+0x1f4 |
| 3 | tuz przed 36001 tikow: brak alarmu 131 | False | False | licznik | OK |  |
| 3 | stan 6 z plomieniem: alarm 131 przy 36001 tikach (1 h) | 20 | 20 | licznik | OK |  |
| 3 | alarm 131 -> stan 10 | 10 | 10 | pomiar | OK |  |
