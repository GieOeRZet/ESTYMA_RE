# Specyfikacja algorytmów do zamiennika sterownika (FW2213TK, igneoTOUCH) – wersja zbiorcza

**Pseudokod całości w kolejności pętli: `PSEUDOKOD_STEROWNIKA.md` (runda 84).**
Zebrane z: LOGIKA_PALNIKA.md (rundy 1–89; dziennik – tezy obalone wymienione w `AUDYT_SPOJNOSCI.md` §B), REGULATORY_PID.md, ALARMY.md, ANALIZA_FUNKCJI.md, PRESETY_MODELI.md, PARAMETRY_KONFIGURACJE.md.
Znaczniki: [W] potwierdzone kodem/emulacją, [Ś] wnioskowane, [N] niepewne. Czas: „tik palnika” = 0,1 s; regulator mocy co 60 s.
Kocioł docelowy: zestaw **180 – Draco Bio Compact FBII 18 kW** (wartości z presetu; brak w presecie → wartość domyślna z `parametry.csv`).

## 1. Architektura
- Jeden algorytm, sterowany parametrami (nie ma wariantów kodu per model) [W]. Model = zestaw nastaw (0x0004 numer zestawu; 23 presety, `presety_modeli.csv`).
- Pętla kotła co 10 tików liczy **`mode`** dla palnika; palnik ma własną maszynę stanów; regulator mocy PID co 60 s; dozowanie w cyklu 20 s.
- Konfiguracja hydrauliczna: 0x2105 liczba obwodów CO (0–4), 0x2106 CWU, 0x2107 bufor, 0x2108 solar, kaskada 0x350C/0x351A, moduły CAN (autokonfiguracja). Parametry obwodów/bufora/solara działają tylko przy włączonej funkcji i obecnych modułach [W] (PARAMETRY_KONFIGURACJE.md).

## 2. Decyzja kotła: `mode` [W]
Zadana kotła Z = „Boiler set result temp” 0x2004 (z programu kotła 0x2002; ręcznie 0x2003, preset 180: 65 °C; podbijana przez odbiorniki CO/CWU – patrz §8).
| warunek | mode |
|---|---|
| alarm 5, 2, 53 lub brak zezwolenia | 0 (palnik wyłączony) |
| T_kotła < Z − 0x2208 (10 °C) lub wymuszenie | 3 (grzej) |
| T_kotła ≥ Z + 0x2291 (0 °C) lub T ≥ 85,1 °C | 2 (gaś) |
| zadana osiągnięta przy flagach odbiorników | 1 |
| pomiędzy progami | bez zmian (histereza) |
Pomiar: przejście 5→6 przy 65,1 °C dla Z=65; ponowny start przy 54,9 °C.

## 3. Maszyna stanów palnika [W]
Stany: 0 Postój, 1 Rozpalanie, 2 Rozżarzanie, 5 Modulacja, 6 Wygaszanie, 7 Czyszczenie, 8 Podtrzymanie, 10 Alarm (3, 4, 9 nieużywane).
Typ spalania 0x299F „Burning type” (nie w presecie; ustawiany osobno): 0 pellet, 1 drewno, 2 drewno→pellet.

### 3a. Pellet (typ 0)
| stan | wyjścia | wyjście ze stanu |
|---|---|---|
| 0 Postój | wszystko off | mode=3 → 7. **Start po zaniku zasilania:** stan z BKPSRAM; brak ważnego zapisu → 6 (wygaszanie) [W kod `0x08063FC2`] |
| 7 Czyszczenie | dmuchawa 100 % (1. próba) / 0x2289 (kolejne). **Ruszt czyści tylko gdy `0x3003` = 0** („ruch w modulacji” wyłączony) i `0x218A` = 1: ruch na wejściu (nie podlega 0x2151), potem do 0x2258 ruchów w pętli (0x228B = 120 s w obu kierunkach); ruchy z pętli pomijane w oknie ciszy 0x3508–0x3509 przy 0x2151 ≠ 0. **Przy `0x3003` ≠ 0 stan 7 trwa tylko ~10 s (101 tików), bez ruchów** [W kod `0x080633C6`, odczyt `0x3003` w `0x08062B0C`, `0x228B` w `0x0806426C`, `BO+0x285` = (0x3003 ≠ 0), runda 89] | `0x3003` ≠ 0: po 101 tikach → 1; `0x3003` = 0: po 30 s łącznego postoju rusztu po ruchach → 1 (~380 s w emulacji; ponowna próba bez ruchów ~40 s); **płomień przy 0 próbach → 6** |
| 1 Rozpalanie | zapalarka ON od tiku 5; podajnik zasobnika: dawka 0x2256 s w 1. próbie, ½ w 2., ⅓ w 3.; podajnik palnika od tiku 20 przez 0x2256 s + 20 s; dmuchawa 0x2289 po podgrzewie 0x370D s (1. próba) / od 1 s (kolejne); moc 30 % [W kod `0x080634FE`] | płomień (jasność > 0x226A, `0x08020924`, przez 51 próbek) sprawdzany dopiero po 0x370C min → 2; brak po 6001 tikach (600 s) → 7 i ponowna próba; **3 nieudane próby → alarm 139, stan 10** |
| 2 Rozżarzanie | dmuchawa 0x3704 (40 %); dozowanie: zasobnik ON1 = 0x2257·0x299A/100, palnik ON1·0x370B/100 w cyklu BO+0x270; wskaźnik mocy 30 % [W kod `0x08063C04`] | 0x2290 min (domyślnie 1, kocioł użytkownika 2) → 5 |
| 5 Modulacja | moc z PID (§4), dozowanie (§5), dmuchawa z charakterystyki (§6), ruch rusztu co 60 s przez 0x3003×0,1 s (180: 5 s) | mode=1 → 6; mode=2 → 8 (przy 0x3715 = 0 od razu dalej do 6); **limit pracy ciągłej: licznik minut w stanie 5 (zerowany w stanie 0) > 60·0x2999 h → przy mode ≠ 1 → 6** (wymuszone wygaszanie, restart przez 0 → 7 → 1; pozostały czas = 0x3711 [min], tylko do odczytu) [W kod `0x08062CA2`, `0x08063364`, runda 89] |
| 6 Wygaszanie | dmuchawa 0x300C (50 %), podajnik 0x370F (60 s), potem stop; po 120 s liczony czas bez płomienia: 60 s bez płomienia → dmuchawa 100 %, raz ruch rusztu | 0x226B min (3) bez płomienia → 0 (przy żądaniu → 7 → 1); limit 36001 tików → alarm 131 [W runda 87: 182 s / 362 s po zgaśnięciu dla 3 / 6 min] |
| 8 Podtrzymanie (pauza) | czas 0x3715 min (180: 0 = przejście od razu); podajnik zasobnika ON = 2·0x2257·0x3716/100 w cyklu BO+0x270, palnika ON·0x370B/100; dmuchawa 0x3717 | limit pracy ciągłej (j.w., flaga BO+0x140) przy mode ≠ 1 → 6 (także przy mode=3); mode=3 → 5 (bez rozpalania); mode=1 → 6; mode=2 po czasie → 6 [W: 0x3715=2 → 120 s] |
| 10 Alarm | wszystko off | kasowanie alarmu |
Watchdog płomienia w modulacji: 3001 tików bez płomienia → alarm 140, stan 10.

### 3b. Drewno (typ 1) [W emulacja, runda 97]
- **Start tylko ręczny:** zapis 0x3001 = 1. Bez niego palnik stoi w stanie 0 mimo żądania ciepła. 0x3001 jest przełącznikiem: w stanach 1/2/5 przerywa pracę (→ 0). Po alarmie 140 lub wypaleniu trzeba go użyć dwa razy (błąd oryginału; w zamienniku zrobić osobny start i stop).
- 1 Rozpalanie (dmuchawa 0x3005 = 20 %, 600 s) → 2 (dmuchawa 0x3006 = 30 %) → po 180 s, gdy spalanie wykryte → 5 (dmuchawa stała 0x3000 = 70 %, bez PID) → mode 2 → 8 Podtrzymanie (dmuchawa 0x3007 = 20 %) → mode 3 → 5. Mode 0/1 → 0 (ze stanu 5 przy mode 1 → 8).
- **Wykrywanie spalania:** nie czujnik jasności, tylko przyrost temperatury kotła > 0,5 °C między próbkami co 60 s; kocioł ≥ 50 °C = „nieznane”; < 50 °C bez przyrostu przez 30 min = brak (do tego czasu trzymany jest ostatni wynik). Oryginał myli stygnięcie z przyrostem, tego nie powielać.
- Stan 2 po 30 min: brak → alarm 140; „nieznane” → 5. Stan 5 po 2 h i braku spalania → 0 bez alarmu i bez samoczynnego ponowienia.
- Parametry 0x3715/0x3716/0x3717 dotyczą tylko pelletu. Brak czyszczenia i ponawiania prób. 0x300B „Stop burning wood” działa w stanie 1, w stanie 5 nie.

### 3c. Drewno→pellet (typ 2)
Jak drewno; po braku spalania (30 min w stanie 2 albo wypalenie w stanie 5) typ jest trwale zmieniany na 0 (zapis do 0x299F) i palnik przechodzi w cykl pellet.

## 4. Regulator mocy PID (pellet, stan 5) [W]
- Co 60 s. Rampa zadanej 1 °C/krok. Uchyb `e = 10·Z_rampa − T_kotła[dC]`, obcięty do ±100.
- Nastawy: e ≥ 100 → zestaw 1 ×5; 1 ≤ e < 100 → zestaw 1 (Kp 0x227B=60, Ki 0x227C=8, Kd 0x227D=400); e ≤ 0 → zestaw 2 (Kp2 0x228A=150, Ki2 0x227E=40, Kd2 0x227F=1400). Skalowanie `gain = param · speed / 10000` (speed 0x225A=10; nachylenie proporcjonalne do speed).
- Forma przyrostowa: `u += a0·e + a1·e₁ + a2·e₂`, a0=Kp+Ki+Kd, a1=−Kp−2Kd, a2=Kd; obcięcie do [Min 0x2270 (50), Max 0x2271 (100)] = anty-windup.
- Zachowanie: przy dużym uchybie +4 %/min; przy uchybie ujemnym −3…−4 %/min (z przejściowym skokiem pochodnej).
- Zadana mocy `= clamp(PID, Min, pułap)`; pułap w programie kotła 0 i 2 = max(suma mocy żądanych przez odbiorniki, Min), w ręcznym = Max [W emulacja r.99]; limiter przyrostu co 10 tików: moc ≤ zmierzona (0x4005) + 30; gdy zmierzona − zadana ≥ 21 → 0.
- Moc „zmierzona” 0x4005 = średnia ważona 20 próbek dozowania (w stanach 1/2 = 30 %).

## 5. Dozowanie paliwa (stan 5) [W]
Cykl 0x3700 = 20 s (200 tików). `ON1 = moc·MaxFeeding(0x2257)/100`, `ON2 = ON1 · 0x370B(400)/100` [tiki 0,1 s].
Zestaw 180 (MaxFeeding 45): przy mocy 57 % podajnik 10 s z 20 s; przy 100 % 18 s z 20 s. (Zestaw 10: 6,8 s / 12 s.)

## 6. Dmuchawa w modulacji [W]
Interpolacja liniowa charakterystyki 0x2261–0x2265 na poziomach mocy 20/40/60/80/100 %; **wynik + korekta 0x2273 (s16, −10…+40 pkt, domyślnie 0; kocioł użytkownika +18) + korekta chwilowa BO+0x156 (zerowana przy wejściu w stan), obcięty do 1…100 %** [W kod `0x08063F24`; korekta chwilowa = regulator lambda, PSEUDOKOD „Regulacja lambda”, r.90]. Zestaw 180: **50/55/60/67/75 %** (zestaw 10: 30/35/40/47/55). Pomiar 180: moc 30→93 % ⇒ dmuchawa 52→72 %.

## 7. Pompy [W]
- Pompa kotła: przy pracującym palniku ON gdy T ≥ Tmin(0x2207=45)−10, OFF < Tmin−12; przy stojącym palniku tylko gdy odbiornik pobiera, a odbiorniki wolno zasilać od T ≥ Tmin do T < Tmin−1 [W emulacja, r.96]; awaryjnie ON przy 85,1 °C; dobieg 0x3708 (180: 0); tryby 1=OFF, 2=ręczny ON, inne=auto; ćwiczenie po 12 h postoju przez 5,1 s [W emulacja, r.96].
- Zabezpieczenie przegrzania 98,3 °C (kasowanie 89,0 °C).
- CWU: ON gdy źródło ≥ zasobnik + **0x2218** (5 °C), OFF ≤ zasobnik + 0x2218 − 1; limit górny 0x201C (70); zrzut ciepła przy przegrzaniu kotła maks. 18000 tików (30 min) z dobiegiem 1800 tików (3 min). **Korekta (runda 84):** wcześniej wpisany 0x2216 to delta zapotrzebowania (wynikowa + 5, `0x08071E76`), nie próg pompy – kod `0x08071F04` czyta obj+0x62 = 0x2218 (runda 80).
- Obwód CO: histereza 1 °C, dobieg 10 tików; pompa ON gdy calc > „Min CH temp for pump” lub „Permanent pump”.

## 8. Obwody CO [W] (runda 75)
- Zadana pokojowa res: program 0 → 7,0 (wył.), 1 → eco 0x2048 (18,0), 2 → harmonogram komfort/eco, 3 → komfort 0x2032 (21,0); + korekta 0x2305.
- calc (0x22AD): tryb ręczny 0x2142=0 → 0x2146; pogodowy → krzywa liniowa przez (−20:55, −10:50, 0:45, +10:30) z ekstrapolacją, argument x = T_zewn (bez czujnika pokojowego) albo T_zewn − res + 20 (z czujnikiem); + korekta pokojowa (res − T_pok)·0x22D9/10 (6 °C/°C); − obniżenie 0x22E5 (5) gdy eco/poza harmonogramem/termostat osiągnięty; ograniczenie 0..0x22D5 (70).
- Termostat: osiągnięty przy T_pok ≥ res, grzanie przy T_pok ≤ res − 0x22BD/10 (0,5). Bez czujnika: eco = brak grzania, komfort = grzanie ciągłe.
- Zapotrzebowanie 0x22F5 = calc + 0x22B1 (10), gdy obieg grzeje i calc ≥ 0x22E9 (20; histereza 1); inaczej 7. Pompa obiegu: zapotrzebowanie ∧ zezwolenie źródła; dobieg 10 wywołań; przegrzanie źródła → pompa ON.
- Mieszacz CO (tylko przy 0x22A5 = 1): czujnik zasilania CO1 = IO BIG TPDO2 w1; co 31 s impuls |T_zas − calc|[dC]·0x22B5/1000 s, martwa strefa ±1 °C; za zimno → 0x256 B0 0x04, za ciepło → 0x08 (runda 76).
- CO2: czujnik zasilania IO BIG TPDO3 w3; mieszacz cieplej 0x256 B0 0x40, zimniej B1 0x02 (runda 77).
- Harmonogram: na każdy dzień 24-bitowa maska godzin (bit n = godzina n komfort); domyślnie CO 6–22.
- Lato (tylko przy 0x3505 ≥ 1 i 0x2315 = 1): T_zewn śr. ≥ 0x372A (18) → obieg wył.; powrót przy ≤ 16.

## 8a. Bufor i zadana kotła [W]
Ładowanie bufora startuje gdy góra < 0x2114 (45 °C), kończy gdy góra ≥ progu startu i dół > 0x2115 (65 °C); przy zimnej górze gorący dół nie kończy ładowania. W czasie ładowania zapotrzebowanie = 0x2115 + 0x299B (20) = 85 °C. Program kotła auto (0x2002=2): zadana 0x2004 = max(zapotrzebowań CO/CWU/bufor), obcięta do 80 °C, bez zapotrzebowania 60 °C; program ręczny (3): 0x2003. Energia bufora 0x3174 liniowo 0–100 % (≈33–72 °C odczytu góry). Czujniki: CAN IO 0x45 (PROTOKOL_CAN §9b).

Uzupełnienie (runda 64): pompa ładowania bufora = ładowanie ∧ T kotła ≥ dół + 0x3170 (5; histereza 1 °C) ∧ kocioł ≥ 0x2207 (45); **bez własnego wyjścia**, bufor ładuje pompa kotła (0x256 B0 0x20): przy 0x299E = 0 i stojącym palniku bufor działa jak zwykły odbiornik, przy pracującym palniku pompa idzie niezależnie od dołu bufora, przy 0x299E = 2 pompa = żądanie bufora (runda 97; bit 0x10 to wyłącznie pompa CWU); energia = (średnia T − 0x2281)/(0x2115 − 0x2281); przy 0x3011=1 żądanie mocy od bufora 100/80/60/40 % dla energii <30/30–49/50–79/≥80 %; obiegi mogą brać z bufora, gdy góra > 0x2281; góra > 90 °C = przegrzanie. Logika działa tylko przy obecnym module 0x45.

## 8b. CWU – progi [W]
Temperatura wynikowa 0x201A wg programu CWU (komfort 0x2010=45 / eco 0x2012=30 / harmonogram). Ładowanie startuje gdy CWU < wynikowa − 0x2212 (5), kończy przy CWU ≥ wynikowa. W czasie ładowania zapotrzebowanie dla kotła = wynikowa + 0x2216 (5), pompa CWU wg §7.

- **Pompa CWU** [W kod, runda 80]: ON przy ładowaniu, gdy T kotła ≥ CWU + 0x2218 (5 °C); OFF przy ≤ CWU + 0x2218 − 1. Zrzut ciepła do CWU przy przegrzaniu kotła (maks. 30 min). CWU > 0x201C (70 °C) → pompa OFF zawsze.
- **Cyrkulacja** [W]: tylko program 3 (albo 2 w godzinach komfortu) i CWU ≥ 40 °C; cykl 0x374C min przerwy (10) + 0x374B min pracy (2); wyjście 0x27E B0 0x04.
- **Antylegionella 0x2297** [W]: **środa** 01:00 (dzień 2, 0 = poniedziałek; w opisie do rundy 97 błędnie wtorek) → wynikowa = 0x201C (70 °C), zapotrzebowanie 75 °C; koniec przy CWU ≥ 70 °C albo po 3 h.

## 8c. Funkcje dodatkowe (rundy 65–68) [W]
- **Kaskada (master 0x350C=1):** sterowana buforem. Poziom 0→1 przy ładowaniu bufora; w górę co 0x3517 min, gdy energia < 0x3515 lub góra < 0x2280; w dół co 0x3518 min, gdy energia > 0x3516 i góra > 0x2280 (min. 1); bez ładowania poziom 0. Kocioł n pracuje (zadana = 0x2211), gdy poziom ≥ jego 0x3511..0x3514, inaczej zadana 7 (wył.).
- **Lato:** uśredniona T zewn. ≥ 0x372A → lato; ≤ 0x372A − 2 → zima.
- **Czyszczenie wymiennika:** co 0x3122 min pracy palnika (i raz po starcie) przez 0x3121 s, poza oknem ciszy 0x3508–0x3509, gdy 0x216B „Exchanger silence mode” = 1 (przy 0x216B = 0 okno ciszy nie blokuje); wyjście 0x27E B0 0x02.
- **Mieszacz powrotu (0x350A=1):** co 31 s impuls (ΔT[°C]·0x216E/100) s, martwa strefa ±1 °C wokół 0x216C; pompa kotła OFF → domknięcie.
- **Ciśnienie (0x350D=1):** poza [0x3129, 0x312A] (180: 0,1–2,0 bar) → licznik, po przekroczeniu progu licznika (300 wywołań = 30 s [W emulacja, r.96]) alarm 53 → palnik stop; kasowanie tylko w paśmie [min+0,2; maks−0,2] bar.
- **Przegrzanie:** > 90 °C alarm 2, kasowanie < 88 °C.
- **Kominiarz (0x3750):** zadana 80 °C, wszystkie pompy ON, rampa mocy +0,1 %/s, koniec po 2 h.

## 8e. Solar [W] (runda 81)
Czujniki: T1 kolektor, T2 zasobnik, T3 powrót (moduł 0x45). Pompa 0x445 B2 0x01. Reguły po kolei (ostatnia wygrywa): T1 > T2 + 3 °C → ON (status 1); T1 < T2 + 2 → OFF (0); T2 > 70 → OFF (5); T2 > 80 ∧ T1 < T2 → ON, schładzanie (7); T1 < −29 → ON, mróz (3); T1 > 80 → ON, przegrzanie kolektora (4). Moc [W] = ΔT(T1−T3)[dC]·przepływ[0,1 l/min]·c[0,1 kJ/kgK]/60. Alarmy czujników 40/41/42.

## 8d. Paliwo i utrata modułów [W] (rundy 78–79)
- Zapas 0x3601 [kg] pomniejszany o zużycie; alarm 50 gdy zapas < 0x3603 (40); alarm 51 gdy zapas < 0x3604 (0 = wył.) → palnik stan 10. Dosypywanie 0x2266 = 1 → podajnik zasobnika ciągle 0x2260 s (30).
- Utrata IO BIG (alarm 110 po ok. 30 s) → palnik natychmiast stan 0 (bez wygaszania), pompy CO/kotła ON; po powrocie → wygaszanie (stan 6).
- Czujnik = 0 (raw 0) traktować jak przegrzanie (alarm 2/6) od razu, po ok. 20–30 s jako awaria czujnika (1/4). Awaria czujnika podajnika → stan 10 (blokada); awaria czujnika kotła → mode 0 i wszystkie pompy ON.

## 8f. Dodatkowy magazyn paliwa (0x3525) [W] (runda 86)
Start napełniania: poziom zasobnika (0x3601/0x3600) < 50 %, albo < 80 % w chwili wejścia w godziny ciszy 0x3508–0x3509 (doładowanie przed nocą); nie w trakcie ciszy, nie przy aktywnym czujniku pełnego (węzeł 0x7F, 0x2FF w1 < 2000). Cykl 55 s: rozbieg 5 s silnik 1 → transport 0x3520 (30 s) silnik 1 + silnik 2 pulsujący 0x3527/0x3528 (10/10 s) → wybieg 0x3526 (5 s) silnik 1 → opróżnianie węża 0x3521 (15 s) oba OFF; powtarzany. Pełny przez 10 s → stop; przez 60 s → zapas = pojemność. 0x352B (15) cykli bez pełności → alarm 150 i blokada. Wyjścia 0x27F B0 0x02 (silnik 1), 0x04 (silnik 2).

## 9. Alarmy kluczowe [W]
139 nieudane rozpalanie (3 próby); 140 brak płomienia/opału (stan 5: 300 s; drewno stan 2: 30 min); 131 błąd wygaszania; 203 niski tlen (moduł lambda, stan 5, 15 min); 110 brak modułu CAN po ~32 s; 100–107 moduły; czujniki: kaskada alarmów 6, 2, 1, 4, 30; przegrzanie i STB; 160/161 serwisowe czyszczenie wymiennika/palnika (kg paliwa). Pełna lista: ALARMY.md.

Pełna tabela 72 kodów (warunek, czas, kasowanie, reakcja): **ALARMY.md, „Tabela zbiorcza” (runda 82)**. Blokada (stan 10, **tylko pellet**; na drewnie oryginał nie trzyma 4, 6, 51 i 201, lecz co 1 s próbuje startu – w zamienniku trzymać): 4, 6, 51, 201 (+200, niezgłaszany w FW2213) z pętli `0x08062C00`; 131, 139, 140 ustawia sam palnik. Stop (mode 0): 1, 2, 5, 53, 110. **Bez potwierdzenia przez użytkownika nie ruszają: 2, 4, 5, 6, 131, 139, 140, 201; same po ustąpieniu przyczyny: 51, 53, 110** (r.96, PSEUDOKOD §14). Obiegi: 20+n czujnik pokojowy, 24+n czujnik zasilania, 80+n T zasilania > maks. + 10 °C przez **20 min** (runda 85), 251+n bateria. 12 kodów z tabeli tekstów nie jest zgłaszanych przez ten firmware.

## 9a. Wyjścia fizyczne (CAN IO BIG, węzeł 0x56) [W]
**Pełna lista ramek do nadawania z okresami: PROTOKOL_CAN §4.** Wyjścia co ok. 5 s i natychmiast przy zmianie; oryginalny panel milknie na 10 s po każdej usłyszanej ramce 0x240–0x257. Wejście STB = 0x1D6 B0 bit 0.
Panel wysyła stany wyjść ramkami RPDO (moduł CAN IO BIG to „głupie” I/O): 0x256 B0: pompa CO1 0x02, mieszacz CO1 0x04/0x08, pompa CWU 0x10, pompa kotła 0x20, mieszacz CO2 cieplej 0x40; B1: mieszacz CO2 zimniej 0x02, pompa CO2 0x04, ruszt kierunek 2 0x08, ruszt kierunek 1 0x10, zapalarka 0x20; 0x356 B2 0x01 podajnik palnika; 0x456 B0 0x01 podajnik zasobnika, B2–3 wentylator spalin (u16); dmuchawa: 0x201 B2–3 = %·36, 0x556 B0–1 = %·1024/100 (PWM), 0x356 B0–1 = opóźnienie triaka z tabeli typu 0x3712 (`docs/dmuchawa_triak_tabele.csv`, typ 3: 30 %→744, 50 %→719, 100 %→1). Obiegi CO3/4: pompa CO3 0x340 B2 0x01, pompa CO4 0x440 B0 0x01, mieszacze CO3/CO4 0x240 B0 0x08/0x20; solar 0x445 B2 0x01; cyrkulacja 0x27E B0 0x04; czyszczenie wymiennika 0x27E B0 0x02; wentylator spalin 0x456 B2–3 = triak (tabela typ 1); bit 0x256 B0 0x10 = pompa CWU, a bez CWU pompa bufora (runda 71–72). Wejścia: TPDO2 0x2D6 w0 temp. kotła, w3 temp. zewn.; TPDO3 0x3D6 w0 CWU, w2 temp. podajnika; TPDO4 0x4D6 w3 jasność płomienia. Szczegóły: PROTOKOL_CAN.md §7c–§9. Zweryfikowane w normalnym cyklu pellet (§7d).
- Dozowanie: ON1 → podajnik zasobnika (0x456), ON2 = ON1·0x370B/100 → podajnik palnika (0x356) (preset 180: 4×, kocioł użytkownika 1,5×).
- Dmuchawa z czujnikiem obrotów (0x299D „HALL Activated” = 1; domyślnie 0): regulacja PID do obrotów zadanych = mapa mocy na 0x300E·100…0x3013 obr./min; alarm 201 po 60 s niezgodności (włączona i obroty ≤ 0x300E·100 albo wyłączona i obroty > 0x300E·100) → blokada (stan 10) [W runda 87], na pellecie; na drewnie bez blokady [W emulacja r.99].

## 10. Otwarte
- ~~Warunek testów wyjść~~ – zamknięte (runda 69: działają przy obecnym module IO BIG, 1 = OFF, 2 = ON).
- ~~Histerezy bufora i kaskady~~ – zamknięte (rundy 62, 64, 65).
- ~~Interwały rusztu i Grate silence mode~~ – 0x2151 czytany w stanie 7 (runda 87); 0x3010/0x3012 bez odczytu w kodzie.
- Miejsce w menu wyboru pellet/drewno (prawdopodobnie poziom serwisowy).
- ~~Parametry nieczytane~~ – runda 87 (analiza statyczna `tools/static_this.py`): **czytane** są 0x226B (stan 6), 0x2151 (stan 7), 0x3715/0x3716/0x3717 (stan 8), 0x300E/0x3013 (dmuchawa z czujnikiem HALL, 0x299D). Bez odczytu w kodzie (ani dynamicznie, ani statycznie): 0x3010/0x3012 (interwały rusztu), 0x3705, 0x3008/0x3009 (powietrze wtórne), 0x370E, 0x3748 – martwe w FW2213TK [Ś: analiza statyczna pokrywa 211 funkcji z ustalonym this; runda 88, tracker CFG v2, 214 funkcji – wynik bez zmian].
- (Źródło BO+0x156 zamknięte r.90 → PSEUDOKOD „Regulacja lambda”.) Warunek `[BO+0x1A4+0x22]` ∈ {0,1} w `0x08063F24` = `0x362B` „Airflow meter”; zakres parametru to 0..1, więc krzywa i korekta działają zawsze [W emulacja r.99]. Pełna lista: `AUDYT_SPOJNOSCI.md` §C.
- Które z trzech sterowań dmuchawy jest fizycznie użyte w kotle 180: 0x201 B2–3 (węzeł 1), 0x556 PWM, 0x356 triak (typ 0x3712 = 3) – wszystkie są wysyłane jednocześnie; do sprawdzenia na sprzęcie.

## 11. Wartości zestawu 180 dla funkcji dodatkowych

**Kocioł użytkownika (odczyt 2026-12-16, FW 2213 potwierdzony `0x3664`) [W]:** nastawy odbiegające od presetu 180 (pełna lista: `docs/kociol_real/POROWNANIE.md`; wartości raw):
- charakterystyka dmuchawy `0x2261–0x2265` = 35/43/50/57/65 (preset 50/55/60/67/75);
- Max Feeding `0x2257` = 53 (5,3 s; preset 45);
- `0x370B` = 150 % (preset 400);
- ruszt w modulacji `0x3003` = 200 [Ś] (preset 50);
- moc minimalna `0x2270` = 35 (preset 50);
- dmuchawa: rozpalanie `0x2289` = 46, rozżarzanie `0x3704` = 50, wygaszanie `0x300C` = 60;
- czas rozżarzania `0x2290` = 2 min; próg jasności `0x226A` = 30; predose `0x2256` = 20 s;
- histerezy kotła `0x2208`/`0x2291` = 15/5;
- ciśnienie `0x3129`/`0x312A` = 0,5/1,5 bar;
- `0x2207` = 30 °C;
- korekta dmuchawy `0x2273` = 18;
- 1 obieg CO pogodowy: `0x22C5`/`0x22C9` = 34/28, max `0x22D5` = 34 °C, mieszacz `0x22B5` = 120 s.

0x226B czas wygaszania = 3 min (wszystkie 23 presety); 0x3715 pauza = 0 min (stan 8 przejściowy), 0x2151 = 0, **0x299D HALL Activated = 0** (nie ma w żadnym presecie, czyli ustawienie użytkownika; bez czujnika obrotów nie ma regulacji obrotów ani alarmu 201) – runda 87.
0x3121 czas czyszczenia wymiennika = **0 s** (czyszczenie nieaktywne w 180), 0x3129/0x312A ciśnienie = 0,1/2,0 bar, 0x2003 zadana = 65 (granice 60–80; 80 = też zadana w trybie kominiarza i limit programu auto). Pozostałe (0x3122=180 min, 0x216B=0, 0x3011=0, 0x3515/3516=50/80, 0x372A, 0x2281=25, 0x3170=5, 0x2114=45, 0x2115=65, 0x299B=20, 0x2212=5, 0x2216=5) – wartości domyślne, nie ma ich w presecie.
