# Weryfikacja treści opisów w emulatorze

Plik generowany: `python3 tools/verify_dyn.py` (palnik, kocioł, pompy, CWU, CO, alarmy) i `python3 tools/verify_dyn2.py` (mieszacze, bufor, solar, kaskada, drewno), `python3 tools/verify_dyn3.py` (ramki CAN, kocioł podrzędny, rzadkie alarmy, harmonogramy, czyszczenie, magazyn), `python3 tools/verify_dyn4.py` (warianty modułów od startu, węzeł 0x57, Wi-Fi, bramka nadawania, korekta pokojowa, alarmy 1/36/201/250, cisza rusztu). Oczekiwane = wartość z `PSEUDOKOD_STEROWNIKA.md`, zmierzone = zachowanie oryginalnego firmware w emulatorze.
Tik = 100 ms. Metoda „licznik”: tempo i próg sprawdzone osobno (licznik ustawiony tuż przed limitem), pełny czas nie był odczekany. Temperatury w 0,1 °C. Emulacja nie zastępuje testu na sprzęcie.

**Zgodne: 507 z 507.**

| § | Teza | Oczekiwane | Zmierzone | Metoda | Wynik | Uwaga |
|---|---|---|---|---|---|---|
| 8.1 | przerwa czujnika zewn. -> alarm 36 | True | True | pomiar | OK | po 270 tikach |
| 14 drewno | drewno, alarm 140: stan 10 trzyma bez cykli | [10, 0] | [10, 0] | licznik | OK |  |
| 14 | stan 5, przerwa czujnika kotla: alarm 1 po ok. 25 s | 250 | 250 | pomiar | OK |  |
| 14 | alarm 1 ze stanu 5: od razu stan 0 bez wygaszania, mode 0, dmuchawa i oba podajniki 0, pompy 0x32 | [5, 3, 0, 0, 0, 0, 0, 50] | [5, 3, 0, 0, 0, 0, 0, 50] | pomiar | OK |  |
| 14 | bez czujnika stan 0 trzyma (150 s) | [0, True] | [0, True] | pomiar | OK |  |
| 14 | czujnik wrocil: alarm znika sam, mode 3, palnik w stanie 6 (wygaszanie przed nowym startem) | [False, 3, 6] | [False, 3, 6] | pomiar | OK |  |
| 14 | przerwa czujnika kotla w trakcie cyklu: alarm 1 zgloszony | True | True | pomiar | OK | po 240 tikach |
| 14 | alarm 1: mode 3 -> 0, palnik stan 0, pompy CO1 + CWU + kotla ON (0x256 B0 = 0x32) | [3, 0, 0, 50] | [3, 0, 0, 50] | pomiar | OK |  |
| 14 | czujnik wrocil: alarm 1 znika sam, bez potwierdzenia, palnik rusza od nowa (mode 3, stan 7) | [False, 3, 7] | [False, 3, 7] | pomiar | OK |  |
| 14 drewno | 0x299D = 1, drewno, brak obrotow -> alarm 201 trzyma, ale BEZ blokady: co 10 tikow cykl stanow 1 -> 10 -> 0 -> 1 (20 cykli w 200 tikach) | [True, 20] | [True, 20] | pomiar | OK | dmuchawa pulsuje 20 % / 0 |
| 14 drewno | obroty wrocily: alarm 201 trzyma do potwierdzenia | True | True | pomiar | OK |  |
| 14 drewno | po potwierdzeniu alarm znika, stan 1 bez przerw | [False, 1, 0] | [False, 1, 0] | pomiar | OK |  |
| 14 drewno | 0x299D = 0: brak obrotow bez alarmu, stan 5 trwa | [False, 5] | [False, 5] | pomiar | OK |  |
| 14 | bateria 2499 mV: licznik 10800 maleje o 1 co 10 tikow | 1 | 1 | pomiar | OK |  |
| 14 | licznik do zera -> alarm 250 | True | True | licznik | OK |  |
| 14 | bateria 2500 mV -> alarm 250 kasuje sie sam | False | False | pomiar | OK |  |
| 14 | przerwa czujnika zewn. (raw 4095), obieg pogodowy: alarm 36, ale krzywa liczy dalej z odczytu -34 C: zadana 45 -> 62, zima | [45, True, 62, 0] | [45, True, 62, 0] | pomiar | OK | 0x3721 = -341 |
| 14 | czujnik wrocil: alarm 36 znika sam, zadana 45 | [False, 45] | [False, 45] | pomiar | OK |  |
| 14 | zwarcie czujnika zewn. (raw 0): alarm 36, odczyt 150 C -> tryb lato, zadana CO 7 (ogrzewanie wylaczone) | [45, True, 7, 1] | [45, True, 7, 1] | pomiar | OK | 0x3721 = 1500 |
| 14 | czujnik wrocil: alarm 36 znika sam, zadana 45 | [False, 45] | [False, 45] | pomiar | OK |  |
| 14 drewno | drewno, alarm 4: brak blokady, co 10 tikow cykl 10 -> 0 -> 1 (20 w 200 tikach) | [True, 20] | [True, 20] | pomiar | OK |  |
| 14 drewno | drewno, alarm 51: brak blokady, co 10 tikow cykl 10 -> 0 -> 1 (20 w 200 tikach) | [True, 20] | [True, 20] | pomiar | OK |  |
| 14 drewno | drewno, alarm 6: brak blokady, co 10 tikow cykl 10 -> 0 -> 1 (20 w 200 tikach) | [True, 20] | [True, 20] | pomiar | OK |  |
| 9 | antylegionella: wtorek (1) 01:00:00 -> nie rusza | 45 | 45 | pomiar | OK |  |
| 9 | antylegionella: sroda (2) 01:00:00 -> zadana CWU 0x201C = 70 | 70 | 70 | pomiar | OK |  |
| CAN | 0x256 B2 = 20, 0x445 B6 = 01, 0x546 B0-1 = 21 42 stale: kociol wyl., 0x299E 0/1/2, test pompy, STB, przegrzanie, brak modulow | [[32, 1, '2142']] | [[32, 1, '2142']] | pomiar | OK | alarmy [5] |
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
| CAN | obca ramka 0x240 (drugi panel) -> przez 9 s zadnej ramki w kolejce nadawczej | [True, 0] | [True, 0] | pomiar | OK |  |
| CAN | nadawanie wraca po 10 s | 100 | 101 | pomiar | OK |  |
| CAN | praca normalna: nadawanie dozwolone | True | True | pomiar | OK |  |
| CAN | odebrana ramka 0x23F -> nadawanie dalej dozwolone | True | True | pomiar | OK |  |
| CAN | odebrana ramka 0x240 -> nadawanie WSTRZYMANE (poza 0x604) | False | False | pomiar | OK |  |
| CAN | powrot nadawania po ciszy na 0x240-0x257 | 101 | 100 | pomiar | OK |  |
| CAN | odebrana ramka 0x257 -> nadawanie WSTRZYMANE (poza 0x604) | False | False | pomiar | OK |  |
| CAN | powrot nadawania po ciszy na 0x240-0x257 | 101 | 100 | pomiar | OK |  |
| CAN | odebrana ramka 0x258 -> nadawanie dalej dozwolone | True | True | pomiar | OK |  |
| 0a | heartbeat 0x704 co 1 s: ramek w 10 s | 10 | 10 | pomiar | OK |  |
| 0a | heartbeat: dana 05, DLC 1 | [5, 1] | [5, 1] | pomiar | OK |  |
| 0a | brzeczyk: brak alarmu -> tryb 0 | 0 | 0 | pomiar | OK |  |
| 0a | brzeczyk: alarm czujnika kotla (1) -> tryb 4 lub 5 | True | True | pomiar | OK | tryb 4, poziomy [1] |
| 0a | brzeczyk: 0x3506 = 0 -> cisza po 10 przebiegach | 10 | 11 | pomiar | OK |  |
| 11 | 0x2282 = 1: wynikowa gora 0x2280 = zapotrzebowanie CO1 | 50 | 50 | pomiar | OK |  |
| 11 | wzrost zapotrzebowania ponad gore -> ladowanie | 1 | 1 | pomiar | OK | 0x2280 = 70, gora 555 |
| 11 | przed bledem: ladowanie i zadanie pompy | [1, 1] | [1, 1] | pomiar | OK |  |
| 11 | brak czujnika dolnego bufora: ladowanie, zadanie pompy | [0, 0] | [0, 0] | pomiar | OK | alarmy [32], zapotrzebowanie 7, pola A6/A7 1/0, moc 0 |
| 11 | przed bledem: ladowanie i zadanie pompy | [1, 1] | [1, 1] | pomiar | OK |  |
| 11 | brak czujnika gornego bufora: ladowanie, zadanie pompy | [0, 0] | [0, 0] | pomiar | OK | alarmy [31], zapotrzebowanie 7, pola A6/A7 0/1, moc 0 |
| 11 | dol 73.3 >= 65 NIE konczy ladowania, dopoki gora 40.3 < 45 | 1 | 1 | pomiar | OK |  |
| 11 | energia z 5 czujnikow = (srednia - 25)/(65 - 25) | 50 | 50 | pomiar | OK |  |
| 11 | energia z 3 waznych (T1, T2 uszkodzone) | 46 | 46 | pomiar | OK | alarmy [] |
| 11 | gora 40: ladowanie | 1 | 1 | pomiar | OK |  |
| 11 | gora 70, dol 40: ladowanie trwa (histereza) | 1 | 1 | pomiar | OK |  |
| 11 | koniec ladowania, gdy gora >= 0x2280 i dol > 0x2115 = 65,0 | 651 | 651 | pomiar | OK |  |
| 11 | gora 54 > 45, dol 40: bez ladowania | 0 | 0 | pomiar | OK |  |
| 11 | bez ladowania: zapotrzebowanie 7 | 7 | 7 | pomiar | OK |  |
| 11 | bez ladowania: zadanie mocy 0 | 0 | 0 | pomiar | OK |  |
| 11 | ladowanie, gdy gora < 0x2114 = 45,0 | 449 | 448 | pomiar | OK |  |
| 11 | ladowanie: zapotrzebowanie 0x2115 + 0x299B = 85 | 85 | 85 | pomiar | OK |  |
| 11 | ladowanie: moc 100 (0x3011 = 0) | 100 | 100 | pomiar | OK |  |
| 11 | energia < 30: moc 100 | 100 | 100 | pomiar | OK |  |
| 11 | 0x3011 = 1: moc 80 od energii 30 % | 30 | 30 | pomiar | OK |  |
| 11 | 0x3011 = 1: moc 60 od energii 50 % | 50 | 50 | pomiar | OK |  |
| 11 | 0x3011 = 1: moc 40 od energii 80 % | 80 | 80 | pomiar | OK |  |
| 11 | pobor CO z bufora konczy sie, gdy gora < 0x2281 - 1 = 24,0 | 239 | 238 | pomiar | OK |  |
| 11 | pobor wraca, gdy gora > 0x2281 = 25,0 | 251 | 251 | pomiar | OK |  |
| 11 | kociol chlodniejszy od dolu: brak zadania pompy | 0 | 0 | pomiar | OK |  |
| 11 | dol 29.6: zadanie pompy ladowania dopiero od kotla 0x2207 = 45, mimo ze dol + 5 jest nizej | 450 | 450 | pomiar | OK |  |
| 11 | zadanie pompy bufora nie ustawia bitu 0x10 | [1, 0] | [1, 0] | pomiar | OK |  |
| 11 | koniec zadania, gdy kociol < 44 | 439 | 438 | pomiar | OK |  |
| 11 | 0x299E = 0, palnik stoi, ladowanie, kociol 70, dol 30: pompa kotla ON [palnik, ladowanie, pompa] | [0, 1, 1] | [0, 1, 1] | pomiar | OK |  |
| 11 | 0x299E = 0: dol 73 > kociol -> pompa kotla OFF mimo ladowania | [0, 1, 0] | [0, 1, 0] | pomiar | OK |  |
| 11 | 0x299E = 0: dol znow 30 -> pompa ON | [0, 1, 1] | [0, 1, 1] | pomiar | OK |  |
| 11 | 0x299E = 0, palnik pracuje, kociol 50 < dol 55: pompa kotla ON niezaleznie od dolu | [1, 0, 1] | [1, 0, 1] | pomiar | OK |  |
| 11 | 0x299E = 2, kociol 50, dol 55: pompa kotla OFF | 0 | 0 | pomiar | OK |  |
| 11 | 0x299E = 2: pompa KOTLA (0x20) rusza przy dol + 5 = 60.5 | 605 | 605 | pomiar | OK |  |
| 11 | bit 0x10 bez zmian (to pompa CWU) | 0 | 0 | pomiar | OK |  |
| 11 | pompa kotla OFF przy dol + 4 | 595 | 595 | pomiar | OK |  |
| 11 | 0x299E = 2, dol 30: pompa kotla dopiero od 0x2207 = 45 | 450 | 450 | pomiar | OK |  |
| 11 | 0x299E = 2: pompa kotla OFF < 0x2207 - 1 = 44 | 439 | 438 | pomiar | OK |  |
| 11 | obieg CO1 pobiera z bufora | 1 | 1 | pomiar | OK |  |
| 8 | CO1 program 0: pompa stoi | 0 | 0 | pomiar | OK |  |
| 11 | gora > 90,0: obieg odbiera cieplo mimo programu 0 | 901 | 901 | pomiar | OK |  |
| 11 | gora > 90: pompa bufora OFF | 0 | 0 | pomiar | OK |  |
| 15 | z CWU (program 0): bit 0x10 = tylko pompa CWU, 0 mimo ladowania bufora | 0 | 0 | pomiar | OK | ladowanie 1, zadanie pompy 1, ramki {'0x240': '0000000000000000', '0x245': '0000000000000000', '0x345': '0000000000000000', '0x256': '2208200000000000', '0x445': '0000000000000100'} |
| 12 | cisnienie w pasmie: brak alarmu 53 | False | False | pomiar | OK | 1199 mbar |
| 12 | ponizej min -> alarm 53 po 300 przebiegach = 30 s | 300 | 299 | pomiar | OK |  |
| 12 | alarm 53 -> mode 0 | 0 | 0 | pomiar | OK |  |
| 12 | alarm 53 kasowany od min + 0,2 bar (300 mbar) | 300 | 307 | pomiar | OK |  |
| 12 | po skasowaniu 53 kociol sam wraca do grzania (mode 3) | 3 | 3 | pomiar | OK |  |
| 3 | 0x2258 = 3, 0x2151 = 1, godz. 12 (cisza 22-6): ruchow rusztu w stanie 7 = 4 | 4 | 4 | pomiar | OK |  |
| 3 | 0x2258 = 3, 0x2151 = 1, godz. 23 (cisza 22-6): ruchow rusztu w stanie 7 = 1 | 1 | 1 | pomiar | OK |  |
| 3 | 0x2258 = 3, 0x2151 = 0, godz. 23 (cisza 22-6): ruchow rusztu w stanie 7 = 4 | 4 | 4 | pomiar | OK |  |
| 8 | brak czujnika pokojowego (0x22A1 = 1) -> alarm 20 | True | True | pomiar | OK | alarmy [4, 20] |
| 8 | alarm 20: pompa CO1 OFF, mieszacz tryb 2 (domykanie) | [0, 2] | [0, 2] | pomiar | OK |  |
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
| 14 | czujnik powrotu sprawny: brak alarmu 3, mode 3 | [False, 3] | [False, 3] | pomiar | OK |  |
| 14 | czujnik powrotu 0 -> alarm 3 | True | True | pomiar | OK | mode 3, pompa kotla 1 |
| 14 | alarm 3 nie zatrzymuje kotla (nie jest w zbiorze blokujacych) | True | True | pomiar | OK |  |
| ALARMY | przerwa czujnika kotla -> alarm 1 | True | True | pomiar | OK | po 211 tikach |
| ALARMY | alarm 1 kasowany po powrocie czujnika | True | True | pomiar | OK | po 10 tikach |
| ALARMY | przerwa czujnika podajnika -> alarm 4 | True | True | pomiar | OK | po 210 tikach |
| ALARMY | alarm 4 kasowany po powrocie czujnika | True | True | pomiar | OK | po 10 tikach |
| 12 | kociol wylaczony (mode != 3): czyszczenie po starcie nie rusza | 0 | 0 | pomiar | OK |  |
| 12 | 0x216B = 1, godz. 23 (cisza 22-6): czyszczenie wstrzymane | 0 | 0 | pomiar | OK |  |
| 12 | koniec ciszy (6:00) -> zalegle czyszczenie rusza | 1 | 1 | pomiar | OK |  |
| 12 | 0x216B = 0: czyszczenie takze w godzinach ciszy | 1 | 1 | pomiar | OK |  |
| 12 | palnik pracuje: czyszczenie co 0x3122 = 10 min pracy palnika (6000 tikow) | 6000 | 6010 | pomiar | OK | poczatki [10479, 16489] |
| 12 | po starcie systemu, gdy kociol ma grzac: jedno czyszczenie | 1 | 1 | pomiar | OK |  |
| 12 | dlugosc czyszczenia 0x3121 = 20 s | 200 | 201 | pomiar | OK |  |
| 12 | 0x3121 = 0 (domyslnie w 180): wyjscie nie rusza | 0 | 0 | pomiar | OK |  |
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
| 3 drewno | stan 2: licznik +500 na 50 s | 500 | 500 | pomiar | OK |  |
| 3 drewno | detektor 0: alarm 140 po 18000 tikach (30 min) stanu 2 | 100 | 101 | licznik | OK |  |
| 3 drewno | alarm 140 -> stan 10 | 10 | 10 | licznik | OK |  |
| 3 drewno | po potwierdzeniu 140: stan 0, palnik nie rusza sam (BO+0x15A = 1) | [0, 1] | [0, 1] | licznik | OK | 0x300B 0, [(110, 'st', 0, 1), (116, 'st', 1, 2), (1318, 'st', 2, 10), (1339, 'st', 10, 0)] |
| 3 drewno | po alarmie 140: pierwsze 0x3001 -> dalej 0 (ustawia blokade), drugie -> stan 1 | [0, 1] | [0, 1] | licznik | OK | 0x300B 0, 15A 1, [(116, 'st', 1, 2), (1318, 'st', 2, 10), (1339, 'st', 10, 0), (1680, 'st', 0, 1)] |
| 3 drewno | detektor: < 50 C bez przyrostu > 30 min -> 0 | 0 | 0 | licznik | OK |  |
| 3 drewno | czujnik jasnosci nie wplywa na detektor drewna | 0 | 0 | pomiar | OK |  |
| 3 drewno | przyrost > 0,5 C na 60 s -> 1 | 1 | 1 | pomiar | OK | T 327 |
| 3 drewno | kociol 55.5 >= 50, bez przyrostu -> 2 (nieznany), licznik czasu 0 | [2, 0] | [2, 0] | pomiar | OK |  |
| 3 drewno | stala temperatura: 0 | 0 | 0 | pomiar | OK |  |
| 3 drewno | stygniecie tez daje 1 (blad oryginalu: porownanie najnowszej probki z najstarsza w buforze kolowym) | 1 | 1 | pomiar | OK | T 403, probki [403, 403, 450, 450, 450, 450, 450, 450, 450, 450] |
| 3 drewno | mode 2 przy T >= 65 | 650 | 651 | pomiar | OK |  |
| 3 drewno | mode 2 -> stan 8 | 8 | 8 | pomiar | OK |  |
| 3 drewno | stan 8: dmuchawa 0x3007 = 21 (0x3717 = 33 bez wplywu) | 21 | 21 | pomiar | OK |  |
| 3 drewno | mode 3 -> z powrotem stan 5 (bez rozpalania) | 5 | 5 | pomiar | OK |  |
| 3 drewno | kociol wylaczony (mode 0): -> 0 | 0 | 0 | pomiar | OK |  |
| 3 drewno | stan 2: dmuchawa 0x3006 = 30 | 30 | 30 | pomiar | OK |  |
| 3 drewno | stan 2 -> 5 po 180 s, gdy detektor = 1 | 1802 | 1802 | pomiar | OK |  |
| 3 drewno | stan 5: dmuchawa stala 0x3000 = 70 | 70 | 70 | pomiar | OK |  |
| 3 drewno | stan 5: dmuchawa bez zmian po 90 s (bez PID) | 70 | 70 | pomiar | OK |  |
| 3 drewno | stan 2, detektor 2: nie przechodzi po 180 s | [2, 2] | [2, 2] | pomiar | OK |  |
| 3 drewno | stan 2, detektor 2, po 30 min -> stan 5 bez alarmu | [5, False] | [5, False] | licznik | OK |  |
| 3 drewno | typ 1 + zadanie (mode 3), bez 0x3001: palnik czeka w stanie 0, 0x300B = 1 | [0, 3, 1] | [0, 3, 1] | pomiar | OK |  |
| 3 drewno | 0x3001 = 1 -> stan 1, 0x3001 wraca do 0, 0x300B = 0 | [1, 0, 0] | [1, 0, 0] | pomiar | OK |  |
| 3 drewno | stan 1: dmuchawa 0x3005 = 20 | 20 | 20 | pomiar | OK |  |
| 3 drewno | stan 1 trwa 600 s | 6001 | 5998 | pomiar | OK |  |
| 3 drewno | 0x3001 w stanie 1 przelacza: -> stan 0, 0x300B = 1 | [0, 1] | [0, 1] | pomiar | OK |  |
| 3 drewno | kolejne 0x3001 znow startuje | [1, 0] | [1, 0] | pomiar | OK |  |
| 3 drewno | 0x3001 w stanie 5 przerywa prace: -> 0, 0x300B = 1 | [0, 1] | [0, 1] | pomiar | OK | [(110, 'st', 0, 1), (116, 'st', 1, 2), (139, 'st', 2, 5), (160, 'st', 5, 0)] |
| 3 drewno | 0x300B = 1 w stanie 5 nie dziala | 5 | 5 | pomiar | OK | 0x300B 1 |
| 3 drewno | 0x300B = 1 w stanie 1 -> stan 0 | 0 | 0 | pomiar | OK |  |
| 3 drewno | dojscie do stanu 5 | 5 | 5 | pomiar | OK |  |
| 3 drewno | stan 5: licznik +60 na 60 s | 60 | 60 | pomiar | OK |  |
| 3 drewno | przed uplywem 2 h brak spalania nie przerywa stanu 5 | [5, 0] | [5, 0] | pomiar | OK |  |
| 3 drewno | stan 5: po 7200 s i detektorze 0 -> stan 0 | [110, 0] | [110, 0] | licznik | OK |  |
| 3 drewno | wypalenie: bez alarmu, BO+0x15A = 1 | [[], 1] | [[], 1] | licznik | OK |  |
| 3 drewno | po wypaleniu palnik nie rusza sam mimo zadania | [0, 3] | [0, 3] | licznik | OK |  |
| 3 drewno | po wypaleniu [stan, 0x300B]: pierwsze 0x3001 -> [0, 1], drugie -> [1, 0] | [[0, 1], [1, 0]] | [[0, 1], [1, 0]] | licznik | OK |  |
| 8 | ustawianie daty (0x08049324): do RTC trafia dzien 0 = poniedzialek .. 6 = niedziela (20 dat, takze luty 2028) | 20 | 20 | pomiar | OK |  |
| 8 | CO1: dzien 0 (0 = pon., 7 = znow pon.), 05:59 -> eco | 180 | 180 | pomiar | OK |  |
| 8 | CO1: dzien 0 (0 = pon., 7 = znow pon.), 06:00 -> komfort | 210 | 210 | pomiar | OK |  |
| 8 | CO1: dzien 0 (0 = pon., 7 = znow pon.), 21:59 -> komfort | 210 | 210 | pomiar | OK |  |
| 8 | CO1: dzien 0 (0 = pon., 7 = znow pon.), 22:00 -> eco | 180 | 180 | pomiar | OK |  |
| 8 | CO1: dzien 1 (0 = pon., 7 = znow pon.), 06:00 -> eco | 180 | 180 | pomiar | OK |  |
| 8 | CO1: dzien 1 (0 = pon., 7 = znow pon.), 23:59 -> komfort | 210 | 210 | pomiar | OK |  |
| 8 | CO1: dzien 2 (0 = pon., 7 = znow pon.), 00:00 -> komfort | 210 | 210 | pomiar | OK |  |
| 8 | CO1: dzien 2 (0 = pon., 7 = znow pon.), 01:00 -> eco | 180 | 180 | pomiar | OK |  |
| 8 | CO1: dzien 6 (0 = pon., 7 = znow pon.), 12:00 -> komfort | 210 | 210 | pomiar | OK |  |
| 8 | CO1: dzien 6 (0 = pon., 7 = znow pon.), 13:00 -> eco | 180 | 180 | pomiar | OK |  |
| 8 | CO1: dzien 7 (0 = pon., 7 = znow pon.), 12:00 -> komfort | 210 | 210 | pomiar | OK |  |
| 8 | CWU: dzien 0 (0 = pon., 7 = znow pon.), 05:59 -> eco | 30 | 30 | pomiar | OK |  |
| 8 | CWU: dzien 0 (0 = pon., 7 = znow pon.), 06:00 -> komfort | 45 | 45 | pomiar | OK |  |
| 8 | CWU: dzien 0 (0 = pon., 7 = znow pon.), 21:59 -> komfort | 45 | 45 | pomiar | OK |  |
| 8 | CWU: dzien 0 (0 = pon., 7 = znow pon.), 22:00 -> eco | 30 | 30 | pomiar | OK |  |
| 8 | CWU: dzien 1 (0 = pon., 7 = znow pon.), 06:00 -> eco | 30 | 30 | pomiar | OK |  |
| 8 | CWU: dzien 1 (0 = pon., 7 = znow pon.), 23:59 -> komfort | 45 | 45 | pomiar | OK |  |
| 8 | CWU: dzien 2 (0 = pon., 7 = znow pon.), 00:00 -> komfort | 45 | 45 | pomiar | OK |  |
| 8 | CWU: dzien 2 (0 = pon., 7 = znow pon.), 01:00 -> eco | 30 | 30 | pomiar | OK |  |
| 8 | CWU: dzien 6 (0 = pon., 7 = znow pon.), 12:00 -> komfort | 45 | 45 | pomiar | OK |  |
| 8 | CWU: dzien 6 (0 = pon., 7 = znow pon.), 13:00 -> eco | 30 | 30 | pomiar | OK |  |
| 8 | CWU: dzien 7 (0 = pon., 7 = znow pon.), 12:00 -> komfort | 45 | 45 | pomiar | OK |  |
| 8 | kociol, program 1: dzien 0 (0 = pon., 7 = znow pon.), 05:59 -> eco | 7 | 7 | pomiar | OK |  |
| 8 | kociol, program 1: dzien 0 (0 = pon., 7 = znow pon.), 06:00 -> komfort | 65 | 65 | pomiar | OK |  |
| 8 | kociol, program 1: dzien 0 (0 = pon., 7 = znow pon.), 21:59 -> komfort | 65 | 65 | pomiar | OK |  |
| 8 | kociol, program 1: dzien 0 (0 = pon., 7 = znow pon.), 22:00 -> eco | 7 | 7 | pomiar | OK |  |
| 8 | kociol, program 1: dzien 1 (0 = pon., 7 = znow pon.), 06:00 -> eco | 7 | 7 | pomiar | OK |  |
| 8 | kociol, program 1: dzien 1 (0 = pon., 7 = znow pon.), 23:59 -> komfort | 65 | 65 | pomiar | OK |  |
| 8 | kociol, program 1: dzien 2 (0 = pon., 7 = znow pon.), 00:00 -> komfort | 65 | 65 | pomiar | OK |  |
| 8 | kociol, program 1: dzien 2 (0 = pon., 7 = znow pon.), 01:00 -> eco | 7 | 7 | pomiar | OK |  |
| 8 | kociol, program 1: dzien 6 (0 = pon., 7 = znow pon.), 12:00 -> komfort | 65 | 65 | pomiar | OK |  |
| 8 | kociol, program 1: dzien 6 (0 = pon., 7 = znow pon.), 13:00 -> eco | 7 | 7 | pomiar | OK |  |
| 8 | kociol, program 1: dzien 7 (0 = pon., 7 = znow pon.), 12:00 -> komfort | 65 | 65 | pomiar | OK |  |
| 2.1 | program 0 (auto wg harmonogramu), godzina aktywna: zadana z odbiorow (60 + 10) | 70 | 70 | pomiar | OK |  |
| 2.1 | program 0, godzina nieaktywna: zadana 7 mimo zapotrzebowania CO | 7 | 7 | pomiar | OK |  |
| 2.1 | program 2 (auto): harmonogram kotla nie dziala | 70 | 70 | pomiar | OK |  |
| 8 | zadana pokojowa 21,0, 0x22E5 = 8, 0x22BD = 3: pokoj 20,0 / 20,9 / 21,0 (obnizenie wlacza sie) / 20,9 / 20,8 / 20,7 (wylacza) | [51, 45, 37, 37, 38, 46] | [51, 45, 37, 37, 38, 46] | pomiar | OK |  |
| 3 | utrata IO BIG w stanie 5 -> stan 0 razem z alarmem 110 (29-32 s) | 305 | 301 | pomiar | OK |  |
| 3 | po powrocie modulu, trwajace zadanie -> stan 7 | 7 | 7 | pomiar | OK |  |
| 3 | plomien wykryty w stanie 7 (proba 0) -> stan 6 | 6 | 6 | pomiar | OK |  |
| 12 | warunek w gore znika (energia 44, gora 51.9): licznik 0x351B stoi (nie jest kasowany) | 35 | 35 | pomiar | OK | licznik 35 -> 35 |
| 12 | oba poziomy 1: pracuja od stopnia 1 | [85, 85] | [85, 85] | pomiar | OK |  |
| 12 | maks. stopien = najwyzszy z ustawionych poziomow = 1 | 1 | 1 | licznik | OK |  |
| 12 | master poziom 2, slave1 poziom 1, stopien 1: master 7, slave1 85 | [7, 85] | [7, 85] | pomiar | OK |  |
| 12 | stopien 2: oba 85 | [85, 85] | [85, 85] | licznik | OK |  |
| 12 | maks. stopien = 2 (1 slave) | 2 | 2 | licznik | OK |  |
| 12 | zapis: liczniki 0x351B/0x351C przed wlaczeniem kaskady | – | [5678, 5678] | pomiar | zapis |  |
| 12 | kaskada wlaczona, bufor jeszcze bez pomiarow: liczniki skasowane | [0, 0, 0] | [0, 0, 0] | pomiar | OK |  |
| 12 | potem zimny bufor: start od poziomu 1, bez przeskoku | 1 | 1 | pomiar | OK |  |
| 12 | energia 100 > 80, gora 89.9: ladowanie trwa | 1 | 1 | pomiar | OK |  |
| 12 | w dol co > 60*0x3518 s (62 s) | 620 | 620 | pomiar | OK |  |
| 12 | w dol najwyzej do 1 | 1 | 1 | pomiar | OK |  |
| 12 | bez ladowania: poziom 0 | 0 | 0 | pomiar | OK |  |
| 12 | poziom 0: wszystkie kotly dostaja 7 | [7, 7, 7, 7] | [7, 7, 7, 7] | pomiar | OK |  |
| 12 | ladowanie: poziom od razu 1 | 1 | 1 | pomiar | OK |  |
| 12 | poziom 1: master 85, slave 7 | [85, 7, 7, 7] | [85, 7, 7, 7] | pomiar | OK |  |
| 12 | w gore co > 60*0x3517 s (62 s) | 620 | 620 | pomiar | OK |  |
| 12 | poziom rosnie do maks. 4 | 4 | 4 | pomiar | OK |  |
| 12 | poziom 4: wszystkie 85 | [85, 85, 85, 85] | [85, 85, 85, 85] | pomiar | OK |  |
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
| 8 | czujnik radiowy 0x49 wybrany od startu: temperatura w 0x2016 | 250 | 250 | pomiar | OK |  |
| 8 | krzywa 45 (0 C na zewn.), zadana pokojowa 21,0: pokoj 20 -> +6 (0x22D9 na 1 C); 21 -> -5 (0x22E5); 25 -> -5 - 4*6 | [51, 40, 16] | [51, 40, 16] | pomiar | OK | zadana pokojowa 210 |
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
| 13.1 | 0x352B = 5 cykli bez sygnalu pelnego -> alarm 150, silniki stop | [2600, 0, 0] | [2600, 0, 0] | pomiar | OK |  |
| 13.1 | alarm 150 trzyma i blokuje az do potwierdzenia, potem silnik rusza od razu | [True, 0, False, 1] | [True, 0, False, 1] | pomiar | OK |  |
| 13.1 | 70 % poza cisza -> nie rusza | 0 | 0 | pomiar | OK |  |
| 13.1 | poczatek ciszy (22:00), 70 % < 80 % -> doladowanie | 1 | 1 | pomiar | OK |  |
| 13.1 | zapas 40 %: silnik 1 pracuje 5 + 30 + 5 = 40 s | 400 | 399 | pomiar | OK |  |
| 13.1 | zapas 40 %: okres cyklu 55 s | 550 | 550 | pomiar | OK |  |
| 13.1 | zapas 40 %: silnik 2 startuje 5 s po silniku 1 | 50 | 49 | pomiar | OK |  |
| 13.1 | zapas 40 %: silnik 2: praca 10 s | 100 | 100 | pomiar | OK |  |
| 13.1 | zapas 40 %: silnik 2: okres 20 s | 200 | 200 | pomiar | OK |  |
| 13.1 | czujnik pelnego: 0x2FF w1 = 60000 -> 0x3524 = 0 (pelny ponizej 2000) | 0 | 0 | pomiar | OK |  |
| 13.1 | czujnik pelnego: 0x2FF w1 = 2100 -> 0x3524 = 0 (pelny ponizej 2000) | 0 | 0 | pomiar | OK |  |
| 13.1 | czujnik pelnego: 0x2FF w1 = 1900 -> 0x3524 = 1 (pelny ponizej 2000) | 1 | 1 | pomiar | OK |  |
| 13.1 | czujnik pelnego: 0x2FF w1 = 0 -> 0x3524 = 1 (pelny ponizej 2000) | 1 | 1 | pomiar | OK |  |
| 13.1 | 0x1FF w0 nie wplywa na czujnik pelnego | 0 | 0 | pomiar | OK |  |
| 13.1 | pelny w trakcie cyklu: po 10 s podajnik magazynu stoi na stale | 0 | 0 | pomiar | OK |  |
| 13.1 | po 60 s pelnosci zapas = pojemnosc | 600 | 613 | pomiar | OK |  |
| 13.1 | pelny: brak kolejnych cykli | 0 | 0 | pomiar | OK |  |
| 13.1 | zapas 51 % poza cisza -> nie rusza | 0 | 0 | pomiar | OK |  |
| 13.1 | zapas 49 % -> rusza | 1 | 1 | pomiar | OK |  |
| 13.1 | w trakcie ciszy spadek do 30 % -> brak nowego startu | 0 | 0 | pomiar | OK |  |
| 13.1 | po ciszy (6:00) 30 % -> rusza | 1 | 1 | pomiar | OK |  |
| 8 | pompa CO1 pracuje przed bledem | 1 | 1 | pomiar | OK |  |
| 8 | brak czujnika zasilania CO1 -> alarm 24 | True | True | pomiar | OK | alarmy [24] |
| 8 | alarm 24: pompa CO1 pracuje dalej | 1 | 1 | pomiar | OK |  |
| 8 | alarm 24: mieszacz stoi | [0, 0] | [0, 0] | pomiar | OK | T zasilania 0, tryb 0 |
| 7 | mieszacz CO1: impuls = |dT|*czas/1000 = 104*120/1000 = 12 s | 120 | 120 | pomiar | OK |  |
| 7 | mieszacz: okres impulsow 31 s | 310 | 310 | pomiar | OK |  |
| 7 | zasilanie za zimne -> bit cieplej, zimniej = 0 | [True, 0] | [True, 0] | pomiar | OK |  |
| 7 | zasilanie za gorace: impuls zimniej 24 s | 240 | 240 | pomiar | OK |  |
| 7 | impuls 37 s > 31 s: po zaniku odchylki ruch konczy sie przy najblizszym przeliczeniu (reszta 5 s przepada) | 0 | 0 | pomiar | OK | stan w trakcie 2 |
| 7 | zapis: dT 503 dC, czas 60 s -> reszta impulsu | – | 28 | pomiar | zapis |  |
| 7 | zmiana kierunku: przerwa miedzy wyjsciami (obie 0) 1 s | 10 | 9 | pomiar | OK |  |
| 7 | pompa CO1 OFF -> mieszacz zimniej przez pelny czas otwarcia (60 s), potem stop | [600, 0] | [600, 0] | pomiar | OK |  |
| 8 | pompa CO1 stoi | 0 | 0 | pomiar | OK |  |
| 7 | pompa kotla pracuje (odbior CO) | 1 | 1 | pomiar | OK |  |
| 7 | powrot 29.6 < 0x216C: impuls cieplej 12 s | 120 | 120 | pomiar | OK |  |
| 7 | pompa kotla OFF -> ruch w kierunku 2 (jak przy zimnym powrocie) przez pelny czas 0x216E = 60 s, potem stop | 600 | 608 | pomiar | OK | [(1920, 'st', 2, 0)] |
| 8 | zasilanie 55.5 > maks 40 + 10: licznik +60 na 60 s | 1 | 1 | pomiar | OK | pola ['0x94'] |
| 8 | alarm 80 po przekroczeniu 1200 s | 110 | 111 | licznik | OK |  |
| 8 | alarm 80: pompa CO1 OFF, mieszacz domykany (1) | [0, 1] | [0, 1] | licznik | OK |  |
| 7 | strefa martwa +-1 C: cel 28, zasilanie 29.6 | 1 | 1 | pomiar | OK |  |
| 7 | strefa martwa +-1 C: cel 29, zasilanie 29.6 | 0 | 0 | pomiar | OK |  |
| 7 | strefa martwa +-1 C: cel 30, zasilanie 29.6 | 0 | 0 | pomiar | OK |  |
| 7 | strefa martwa +-1 C: cel 31, zasilanie 29.6 | 2 | 2 | pomiar | OK |  |
| 15 | test mieszacza 0x214a = 2 -> bit 0/0x4 ramki 0x256 | [['0x256', 0, 4]] | [['0x256', 0, 4]] | pomiar | OK |  |
| 15 | test mieszacza 0x214a = 1 -> bit 0/0x8 ramki 0x256 | [['0x256', 0, 8]] | [['0x256', 0, 8]] | pomiar | OK |  |
| 15 | test mieszacza 0x214b = 2 -> bit 0/0x40 ramki 0x256 | [['0x256', 0, 64]] | [['0x256', 0, 64]] | pomiar | OK |  |
| 15 | test mieszacza 0x214b = 1 -> bit 1/0x2 ramki 0x256 | [['0x256', 1, 2]] | [['0x256', 1, 2]] | pomiar | OK |  |
| 15 | test mieszacza 0x214c = 2 -> bit 0/0x8 ramki 0x240 | [['0x240', 0, 8]] | [['0x240', 0, 8]] | pomiar | OK |  |
| 15 | test mieszacza 0x214c = 1 -> bit 0/0x10 ramki 0x240 | [['0x240', 0, 16]] | [['0x240', 0, 16]] | pomiar | OK |  |
| 15 | test mieszacza 0x214d = 2 -> bit 0/0x20 ramki 0x240 | [['0x240', 0, 32]] | [['0x240', 0, 32]] | pomiar | OK |  |
| 15 | test mieszacza 0x214d = 1 -> bit 0/0x40 ramki 0x240 | [['0x240', 0, 64]] | [['0x240', 0, 64]] | pomiar | OK |  |
| 15 | zapis: test mieszacza powrotu 0x216D = 2 -> bity | – | [['0x245', 0, 2], ['0x27d', 0, 2]] | pomiar | zapis |  |
| 15 | zapis: test mieszacza powrotu 0x216D = 1 -> bity | – | [['0x245', 0, 4], ['0x27d', 0, 4]] | pomiar | zapis |  |
| 14 | CO3: modul 0x40 potrzebny, a nieobecny -> alarm 100 | True | True | pomiar | OK |  |
| 14 | alarm 100 nie zatrzymuje kotla | True | True | pomiar | OK |  |
| 14 | alarm 100: kasowany po powrocie modulu (do 2 s) | True | True | pomiar | OK |  |
| 14 | zapis: alarm 100 po zaniku modulu [tiki] | – | 300 | zapis | zapis |  |
| 14 | solar: modul 0x45 potrzebny, a nieobecny -> alarm 105 | True | True | pomiar | OK |  |
| 14 | alarm 105 nie zatrzymuje kotla | True | True | pomiar | OK |  |
| 14 | alarm 105: kasowany po powrocie modulu (do 2 s) | True | True | pomiar | OK |  |
| 14 | zapis: alarm 105 po zaniku modulu [tiki] | – | 300 | zapis | zapis |  |
| 14 | lambda: modul 0x50 potrzebny, a nieobecny -> alarm 115 | True | True | pomiar | OK |  |
| 14 | alarm 115 nie zatrzymuje kotla | True | True | pomiar | OK |  |
| 14 | alarm 115: kasowany po powrocie modulu (do 2 s) | True | True | pomiar | OK |  |
| 14 | zapis: alarm 115 po zaniku modulu [tiki] | – | 100 | zapis | zapis |  |
| 14 | magazyn paliwa: modul 0x7F potrzebny, a nieobecny -> alarm 123 | True | True | pomiar | OK |  |
| 14 | alarm 123 nie zatrzymuje kotla | True | True | pomiar | OK |  |
| 14 | alarm 123: kasowany po powrocie modulu (do 2 s) | True | True | pomiar | OK |  |
| 14 | zapis: alarm 123 po zaniku modulu [tiki] | – | 100 | zapis | zapis |  |
| 1 | brak IO BIG -> alarm 110 po 29-32 s | 305 | 291 | pomiar | OK |  |
| 1 | alarm 110 kasowany do 1 s po powrocie (sprawdzenie co 10 przebiegow) | 10 | 10 | pomiar | OK |  |
| 14 | od startu 0x3500=0 0x3502=0 0x350B=2 CO1-4, bez modulow -> alarmy komunikacji | [100] | [100] | pomiar | OK | alarmy [100] |
| 14 | od startu 0x3500=1 0x3502=0 0x350B=2 CO1-1, bez modulow -> alarmy komunikacji | [106] | [106] | pomiar | OK | alarmy [106] |
| 14 | od startu 0x3500=0 0x3502=1 0x350B=2 CO1-4, bez modulow -> alarmy komunikacji | [119, 120] | [119, 120] | pomiar | OK | alarmy [119, 120] |
| 14 | od startu 0x3500=0 0x3502=1 0x350B=1 CO1-4, bez modulow -> alarmy komunikacji | [118, 119, 120] | [118, 119, 120] | pomiar | OK | alarmy [118, 119, 120] |
| 3 | proba bez plomienia trwa 6001 tikow | 6001 | 6000 | pomiar | OK |  |
| 3 | miedzy probami: stan 7 ok. 40 s | 400 | 402 | pomiar | OK |  |
| 3 | proba 2: dawka zasobnika 0x2256*10/2 | 75 | 74 | pomiar | OK |  |
| 3 | proba 3: dawka zasobnika 0x2256*10/3 | 50 | 49 | pomiar | OK |  |
| 3 | po 3 nieudanych: alarm 139 | True | True | licznik | OK |  |
| 3 | alarm 139 -> stan 10 | 10 | 10 | licznik | OK | po probach stany [7, 7, 10], licznik BO+0x1d8 |
| 8 | 0x22F9 = 1, palnik pracuje, powrot 30 < 0x216C - 10 C: zadana CO -1 C co 60 s | [-1, -1] | [-1, -1] | pomiar | OK |  |
| 8 | powrot 55: obnizenie cofane +1 C co 60 s | 1 | 1 | pomiar | OK |  |
| 13 | zapas 41 kg, prog 40: brak alarmu 50 | False | False | pomiar | OK |  |
| 13 | zapas 40 kg: brak alarmu 50 (warunek <) | False | False | pomiar | OK |  |
| 13 | zapas 39 kg: alarm 50 | True | True | pomiar | OK |  |
| 13 | zapas 20 = prog 0x3604: brak alarmu 51 | False | False | pomiar | OK |  |
| 13 | zapas 19 < 0x3604: alarm 51 | True | True | pomiar | OK |  |
| 3 | alarm 51 -> palnik w stanie 10 | 10 | 10 | pomiar | OK |  |
| 13 | po dosypaniu alarmy 50 i 51 skasowane | False | False | pomiar | OK |  |
| 13 | 0x3606 = 1, czujnik rezerwy 0 -> 1: zapas 150 kg -> 200 | 200 | 200 | pomiar | OK |  |
| 13 | 0x3606 = 0, czujnik rezerwy 0 -> 1: zapas 150 kg -> 150 | 150 | 150 | pomiar | OK |  |
| 13 | 0x3606 = 2, czujnik rezerwy 0 -> 1: zapas 150 kg -> 150 | 150 | 150 | pomiar | OK |  |
| 13 | 0x3606 = 1, czujnik 1 -> 0: zapas obciety do 0x3603 = 40 | 40 | 40 | pomiar | OK |  |
| 3/ALARMY | alarm 6 gdy T podajnika > 0 + 70 C | 701 | 704 | pomiar | OK |  |
| 3/ALARMY | alarm 6 kasowany < 0 + 68 C | 679 | 679 | pomiar | OK |  |
| 12 | bez zadan: 0x2004 = 7 | 7 | 7 | pomiar | OK |  |
| 12 | zapis 0x3004 = 85 co 1 s -> zadana 0x2004 obcieta do 80, mode 3 (grzej) | [80, 3] | [80, 3] | pomiar | OK |  |
| 12 | 0x3004 = 65 -> zadana 65 | 65 | 65 | pomiar | OK |  |
| 12 | 0x3004 = 30 -> zadana podniesiona do 60 | 60 | 60 | pomiar | OK |  |
| 12 | master zamilkl -> zadana 7 po 300 tikach od ostatniego zapisu >= 8 | 300 | 292 | pomiar | OK |  |
| 12 | komenda 7 (stop) nie wylacza od razu: tez dopiero po 300 tikach | 300 | 299 | pomiar | OK |  |
| 12 | podrzedny nadaje jako ten sam wezel 4 (0x704, 0x584) | [True, True] | [True, True] | pomiar | OK |  |
| 7 | palnik nie pracuje (BO+0x11E = 0) | 0 | 0 | pomiar | OK |  |
| 7/8 | pompa kotla przy stojacym palniku: ON od T >= 0x2207 = 45 C | 450 | 450 | pomiar | OK |  |
| 7/8 | pompa CO1 przy stojacym palniku: ON od T >= 0x2207 = 45 C | 450 | 450 | pomiar | OK |  |
| 7/8 | pompa kotla przy stojacym palniku: OFF gdy T < 0x2207 - 1 = 44 C (dobieg do 1 s) | 439 | 439 | pomiar | OK |  |
| 7/8 | pompa CO1 przy stojacym palniku: OFF gdy T < 0x2207 - 1 = 44 C (dobieg do 1 s) | 439 | 439 | pomiar | OK |  |
| 7 | BO+0x11E = 1 w stanie 5 | 1 | 1 | pomiar | OK |  |
| 7 | pompa kotla przy pracujacym palniku: OFF gdy T < 0x2207 - 12 = 33 C | 329 | 327 | pomiar | OK |  |
| 7 | pompa kotla przy pracujacym palniku: ON gdy T >= 0x2207 - 10 = 35 C | 350 | 350 | pomiar | OK |  |
| 14 | zegar panelu liczony z RTC (znacznik czasu unixowy) | True | True | pomiar | OK |  |
| 14 | termin minal, potwierdzenie 13 dni temu -> brak 52 | False | False | pomiar | OK |  |
| 14 | potwierdzenie 15 dni temu -> alarm 52 | True | True | pomiar | OK |  |
| 14 | alarm 52 nie zatrzymuje kotla | True | True | pomiar | OK |  |
| 14 | potwierdzenie kasuje 52 i zapisuje 0x3719 = teraz | [False, 1798027200] | [False, 1798027200] | pomiar | OK |  |
| 14 | termin 0 -> brak 52 | 0 | 0 | pomiar | OK |  |
| 14 | termin w przyszlosci -> brak 52 | False | False | pomiar | OK |  |
| 2 | alarm 2 -> mode 0 | 0 | 0 | pomiar | OK |  |
| 2.1 | alarm 2 -> pompa kotla i pompa CO1 ON | [1, 1] | [1, 1] | pomiar | OK |  |
| 3 | stan palnika 2 s po alarmie 2 | – | 0 | zapis | zapis |  |
| 6 | korekta 0x2273 = +10 dziala przy 0x362B = 0 i 1 | [10, 10] | [10, 10] | pomiar | OK |  |
| 6 | 0x362B = 2 poza zakresem 0..1: wartosc nieprzyjeta (warunek >= 2 w 0x08063F3A nieosiagalny) | True | True | pomiar | OK |  |
| 4 | program 2: moc zadana palnika = min(PID, max(suma mocy odbiornikow, 0x2270)); odbiornik 100 / 70 / 30 % -> 100 / 70 / 50 | [100, 70, 50] | [100, 70, 50] | pomiar | OK | PID [100, 100, 100, 100] |
| 4 | program 3 (reczny): pulap = 0x2271, moc odbiornika 30 % nie ogranicza | 100 | 100 | pomiar | OK |  |
| 14 | bateria pokojowego < 2000 mV: licznik 10800 maleje o 1/s | 60 | 60 | pomiar | OK |  |
| 14 | licznik 0 -> alarm 251 nie wczesniej | False | False | pomiar | OK |  |
| 14 | po 10800 s -> alarm 251 | True | True | licznik | OK |  |
| 14 | bateria 2000 mV -> 251 kasowany | False | False | pomiar | OK |  |
| 14 | limit ciszy czujnika radiowego = 108000 tikow (3 h) | 108000 | 108000 | pomiar | OK |  |
| 14 | przed limitem: brak 20 i 36 | [] | [] | pomiar | OK |  |
| 14 | po 3 h ciszy -> alarmy 20 i 36 | [20, 36] | [20, 36] | licznik | OK |  |
| CAN | czujnik radiowy TPDO1: bajty 1-2 = temperatura 0,1 C, bajty 3-4 = bateria mV | [215, 3000, 215, 3000] | [215, 3000, 215, 3000] | pomiar | OK |  |
| 14 | odczyt poprawny -> brak alarmow 20 i 36 | [] | [] | pomiar | OK |  |
| CAN | 0x201: zmiana danych -> ramka w nastepnym tiku, potem pelny okres | [1, 11] | [1, 11] | pomiar | OK |  |
| CAN | 0x256: zmiana danych -> ramka w nastepnym tiku, potem pelny okres | [1, 51] | [1, 51] | pomiar | OK |  |
| CAN | 0x27E: zmiana danych -> ramka w nastepnym tiku, potem pelny okres | [1, 51] | [1, 51] | pomiar | OK |  |
| CAN | 0x340: zmiana danych -> ramka w nastepnym tiku, potem pelny okres | [1, 52] | [1, 52] | pomiar | OK |  |
| CAN | 0x356: zmiana danych -> ramka w nastepnym tiku, potem pelny okres | [1, 52] | [1, 52] | pomiar | OK |  |
| CAN | 0x456: zmiana danych -> ramka w nastepnym tiku, potem pelny okres | [1, 53] | [1, 53] | pomiar | OK |  |
| CAN | 0x556: zmiana danych -> ramka w nastepnym tiku, potem pelny okres | [1, 54] | [1, 54] | pomiar | OK |  |
| CAN | bez zadnego modulu panel nadaje te same ID (tlem nie steruje obecnosc) | ['0x201', '0x240', '0x241', '0x242', '0x243', '0x244', '0x245', '0x246', '0x247', '0x250', '0x254', '0x255', '0x256', '0x26f', '0x270', '0x271', '0x278', '0x27a', '0x27b', '0x27c', '0x27d', '0x27e', '0x27f', '0x340', '0x341', '0x342', '0x343', '0x344', '0x345', '0x346', '0x347', '0x356', '0x378', '0x37a', '0x37b', '0x37c', '0x37d', '0x37e', '0x37f', '0x440', '0x441', '0x442', '0x443', '0x444', '0x445', '0x446', '0x447', '0x456', '0x540', '0x541', '0x542', '0x543', '0x544', '0x545', '0x546', '0x547', '0x556', '0x704'] | ['0x201', '0x240', '0x241', '0x242', '0x243', '0x244', '0x245', '0x246', '0x247', '0x250', '0x254', '0x255', '0x256', '0x26f', '0x270', '0x271', '0x278', '0x27a', '0x27b', '0x27c', '0x27d', '0x27e', '0x27f', '0x340', '0x341', '0x342', '0x343', '0x344', '0x345', '0x346', '0x347', '0x356', '0x378', '0x37a', '0x37b', '0x37c', '0x37d', '0x37e', '0x37f', '0x440', '0x441', '0x442', '0x443', '0x444', '0x445', '0x446', '0x447', '0x456', '0x540', '0x541', '0x542', '0x543', '0x544', '0x545', '0x546', '0x547', '0x556', '0x704'] | pomiar | OK |  |
| CAN | zestaw ID okresowych (bez 0x584 i 0x601-0x67F) = tabela | ['0x201', '0x240', '0x241', '0x242', '0x243', '0x244', '0x245', '0x246', '0x247', '0x250', '0x254', '0x255', '0x256', '0x26f', '0x270', '0x271', '0x278', '0x27a', '0x27b', '0x27c', '0x27d', '0x27e', '0x27f', '0x340', '0x341', '0x342', '0x343', '0x344', '0x345', '0x346', '0x347', '0x356', '0x378', '0x37a', '0x37b', '0x37c', '0x37d', '0x37e', '0x37f', '0x440', '0x441', '0x442', '0x443', '0x444', '0x445', '0x446', '0x447', '0x456', '0x540', '0x541', '0x542', '0x543', '0x544', '0x545', '0x546', '0x547', '0x556', '0x704'] | ['0x201', '0x240', '0x241', '0x242', '0x243', '0x244', '0x245', '0x246', '0x247', '0x250', '0x254', '0x255', '0x256', '0x26f', '0x270', '0x271', '0x278', '0x27a', '0x27b', '0x27c', '0x27d', '0x27e', '0x27f', '0x340', '0x341', '0x342', '0x343', '0x344', '0x345', '0x346', '0x347', '0x356', '0x378', '0x37a', '0x37b', '0x37c', '0x37d', '0x37e', '0x37f', '0x440', '0x441', '0x442', '0x443', '0x444', '0x445', '0x446', '0x447', '0x456', '0x540', '0x541', '0x542', '0x543', '0x544', '0x545', '0x546', '0x547', '0x556', '0x704'] | pomiar | OK |  |
| CAN | okresy [tiki] = tabela | True | True | pomiar | OK | {} |
| CAN | DLC 4 tylko w 0x24n i 0x256, DLC 1 w 0x704, reszta 8 | True | True | pomiar | OK |  |
| CAN | skaner wezlow 0x1018:02: 1 ramka na tik, obieg 128 tikow (127 wezlow + 1 pusty) | [1270, True] | [1270, True] | pomiar | OK |  |
| CAN | heartbeat: dana 05 | ['05'] | ['05'] | pomiar | OK |  |
| 4 | regulator mocy liczy co 60 s (odstepy zmian sa wielokrotnoscia 600 tikow) | True | [600, 599] | pomiar | OK |  |
| 14 | rezerwa: 0x2FF w2 = 2100 -> 0x352A = 0, alarm 151 jest (prog 2000) | [0, True] | [0, True] | pomiar | OK |  |
| 14 | rezerwa: 0x2FF w2 = 1900 -> 0x352A = 1, alarm 151 brak (prog 2000) | [1, False] | [1, False] | pomiar | OK |  |
| 14 | rezerwa: 0x2FF w2 = 2100 -> 0x352A = 0, alarm 151 jest (prog 2000) | [0, True] | [0, True] | pomiar | OK |  |
| 14 | alarm 151 nie zatrzymuje kotla | True | True | pomiar | OK |  |
| 14 | 0x3529 = 0 -> brak 151 | False | False | pomiar | OK |  |
| 13 | suma paliwa 299 kg -> alarmy serwisowe [] | [] | [] | licznik | OK |  |
| 13 | suma paliwa 300 kg -> alarmy serwisowe [161] | [161] | [161] | licznik | OK |  |
| 13 | suma paliwa 1499 kg -> alarmy serwisowe [161] | [161] | [161] | licznik | OK |  |
| 13 | suma paliwa 1500 kg -> alarmy serwisowe [160, 161] | [160, 161] | [160, 161] | licznik | OK |  |
| 13 | chwila zgloszenia zapisana jako nowa podstawa (0x3125 = 1500) | 1500 | 1500 | pomiar | OK |  |
| 14 | potwierdzenie kasuje 160 i 161 | [0, 0] | [0, 0] | pomiar | OK |  |
| 13 | palnik: nastepny alarm dopiero po kolejnych 300 kg | 0 | 0 | pomiar | OK |  |
| 13 | palnik: 1800 kg -> znow 161 | 1 | 1 | pomiar | OK |  |
| 13 | 0x3123 = 0x3124 = 0 (domyslnie): alarmow 160/161 nie ma | [] | [] | pomiar | OK |  |
| CAN | temperatura slave z odpowiedzi 0x585 na odczyt 0x2001; 0x605 zapis 0x3004 = zadana; 0x26F B0 = 1, gdy T < zadana - 5 | [700, 85, 1] | [700, 85, 1] | pomiar | OK |  |
| CAN | 0x26F B0 przy zadanej 85 i T = 82.0: histereza 80/85 | 1 | 1 | pomiar | OK |  |
| CAN | 0x26F B0 przy zadanej 85 i T = 86.0: histereza 80/85 | 0 | 0 | pomiar | OK |  |
| CAN | 0x26F B0 przy zadanej 85 i T = 82.0: histereza 80/85 | 0 | 0 | pomiar | OK |  |
| CAN | 0x26F B0 przy zadanej 85 i T = 79.0: histereza 80/85 | 1 | 1 | pomiar | OK |  |
| CAN | komenda 7 (stop): 0x26F B0 = 0 | 0 | 0 | pomiar | OK |  |
| CAN | slave zamilkl: po 10 s bez SDO panel bierze ostatni odczyt z 0x1EF, a gdy go nie bylo, 0x200A = 19990 (brak danych), bez alarmu | [19990, []] | [19990, []] | pomiar | OK |  |
| CAN | bez SDO: zapasowo 0x1EF w0 = surowy odczyt NTC (50,0 C) | 500 | 500 | pomiar | OK |  |
| 10 | brak czujnika T1 -> alarm 40 | True | True | pomiar | OK | alarmy [40], pompa 0, status 0, T [0, 403, 296] |
| 10 | brak czujnika T2 -> alarm 41 | True | True | pomiar | OK | alarmy [41], pompa 1, status 1, T [594, 0, 296] |
| 10 | brak czujnika T3 -> alarm 42 | True | True | pomiar | OK | alarmy [42], pompa 1, status 1, T [594, 403, 0] |
| 10 | zasobnik 73, kolektor 70: status 5, pompa 0 | [5, 0] | [5, 0] | pomiar | OK |  |
| 10 | T1 > 0x311A - 10 = 80,0: status 4 | 801 | 801 | pomiar | OK |  |
| 10 | status 4: pompa 1 mimo pelnego zasobnika | 1 | 1 | pomiar | OK |  |
| 10 | moc = (T1 - T3)*przeplyw*0x3118/60 = 237*10*25/60 | 987 | 987 | pomiar | OK |  |
| 10 | T3 > T1: moc 0 | 0 | 0 | pomiar | OK |  |
| 10 | T1 20, prog 5: pompa 0 | 0 | 0 | pomiar | OK |  |
| 10 | T1 < 0x311B + 5 = 5,0 (0x311B = 0): pompa 1, status 3 | 49 | 49 | pomiar | OK |  |
| 10 | mroz: pompa 1 | 1 | 1 | pomiar | OK |  |
| 10 | T1 < T2: pompa 0, status 0 | [0, 0] | [0, 0] | pomiar | OK |  |
| 10 | pompa ON: T1 > T2 + 3,0 (T2 = 40.3) | 434 | 435 | pomiar | OK |  |
| 10 | status 1 | 1 | 1 | pomiar | OK |  |
| 10 | pompa OFF: T1 < T2 + 2,0 | 422 | 422 | pomiar | OK |  |
| 10 | pompa pracuje | 1 | 1 | pomiar | OK |  |
| 10 | T2 > 0x3119 = 70,0: pompa 0, status 5 | [701, 0] | [701, 0] | pomiar | OK |  |
| 10 | T2 > 80,0 i T1 < T2: schladzanie, status 7 | 801 | 803 | pomiar | OK |  |
| 10 | schladzanie: pompa 1 | 1 | 1 | pomiar | OK |  |
| 3 | stan 1: zapalarka od tiku 5 | 5 | 5 | pomiar | OK |  |
| 3 | stan 1: dawka zasobnika 0x2256*10 = 150 tikow | 150 | 149 | pomiar | OK |  |
| 3 | stan 1: podajnik palnika od tiku 20 | 20 | 20 | pomiar | OK |  |
| 3 | stan 1: podajnik palnika przez 0x2256*10 + 200 = 350 tikow | 350 | 349 | pomiar | OK |  |
| 3 | stan 1: dmuchawa od 0x370D*10 = 300 tikow (proba 1) | 300 | 300 | pomiar | OK |  |
| 3 | stan 1 -> 2 dopiero po 0x370C*600 = 600 tikach mimo plomienia od 30 s | 600 | 602 | pomiar | OK |  |
| 3 | stan 2 -> 5 po 0x2290*600 = 600 tikach | 600 | 601 | pomiar | OK |  |
| 14 | przed: mode 3 | 3 | 3 | pomiar | OK |  |
| 14 | 0x1D6 B0 bity 1-7 bez wplywu na STB | False | False | pomiar | OK |  |
| 14 | STB = 0x1D6 B0 bit 0 = 1 -> alarm 5 do 6 s | True | True | pomiar | OK |  |
| 14 | alarm 5 -> mode 0 | 0 | 0 | pomiar | OK | po 51 tikach; pompa kotla 1, CO1 1 |
| 14 | STB ustapil: wpis nieaktywny, ale mode 0 do potwierdzenia | [False, 0] | [False, 0] | pomiar | OK |  |
| 14 | po potwierdzeniu mode 3 | 3 | 3 | pomiar | OK |  |
| 0a/15 | test zapalarki 2 -> 0x256 B1 0x20 = 1 | True | True | pomiar | OK |  |
| 0a | test wygasa sam po [+0xE] = 3000 przebiegach | 3000 | 3001 | pomiar | OK |  |
| 0a | po wygasnieciu wyjscie = 0 | 0 | 0 | pomiar | OK |  |
| 3 | tlen chwilowy < 5 % przez 9001 tikow (15 min) -> alarm 203 | 9001 | 9010 | pomiar | OK |  |
| 3 | alarm 203 nie zatrzymuje palnika | 5 | 5 | pomiar | OK |  |
| 3 drewno | typ 2: start jak drewno, aktywny typ 1 | [2, 1] | [2, 1] | pomiar | OK |  |
| 3 drewno | typ 2: brak spalania 30 min -> 0x299F = 0 | 0 | 0 | licznik | OK | stan 5, alarmy [140], [(110, 'st', 0, 1), (116, 'st', 1, 2), (439, 'st', 2, 5)] |
| 3 drewno | typ 2: wypalenie w stanie 5 (2 h, detektor 0) -> 0x299F = 0 (pellet), bez alarmu 140 | [0, False] | [0, False] | licznik | OK | [(110, 'st', 0, 1), (116, 'st', 1, 2), (139, 'st', 2, 5), (919, 'st', 5, 10), (920, 'st', 10, 0), (921, 'st', 0, 7)] |
| CAN | 0x1D7 w2 = czujnik rezerwy 0x3607: raw 100 -> 1, 4000 -> 0 | [1, 0] | [1, 0] | pomiar | OK |  |
| CAN | 0x2D7 w0 = obroty dmuchawy 0x299C | 1234 | 1234 | pomiar | OK |  |
| CAN | 0x1D7 w3 = cisnienie 0x3333 (inna wartosc raw -> inny odczyt) | True | True | pomiar | OK |  |
| CAN | 0x1DB/0x2DB -> 0x373C (7 b), 0x373D/3746/3744/3745 (po 2 b), 0x3742/3743 (po 4 b), 0x373F (32 b), 0x3740 (24 b) | [85, 0, 1, 2, 3, 7, 10, 67305985, 460293] | [85, 0, 1, 2, 3, 7, 10, 67305985, 460293] | pomiar | OK |  |
| CAN | 30 s ciszy modulu Wi-Fi: pola zerowane poza 0x3742/0x3743 | [0, 0, 0, 0, 0, 7, 10, 0, 0] | [0, 0, 0, 0, 0, 7, 10, 0, 0] | pomiar | OK |  |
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
