# Pseudokod całego sterownika (FW2213TK) – opis spójny (runda 84, audyt runda 89: `AUDYT_SPOJNOSCI.md`)

Cel: jeden dokument, z którego da się napisać zamiennik. Zebrane z `SPECYFIKACJA_ZAMIENNIKA.md` (wartości i progi), `LOGIKA_PALNIKA.md` (dowody, rundy 1–83), `ALARMY.md`, `PROTOKOL_CAN.md`. Znaczniki: [W] potwierdzone kodem lub emulacją, [Ś] wnioskowane, [N] niepewne. Parametry oznaczone numerem SDO (np. `0x2003`); wartości domyślne/zestawu 180 w nawiasie.
Jednostki: temperatury wewnętrznie w **dC** (0,1 °C), parametry temperatur w °C (porównania `10·param`). Tik logiki = **0,1 s**.

---

## 0. Architektura czasowa [W]

```
main (0x08072D82): init HAL, zegary, CAN2 125 kbit/s, RTC, BKPSRAM, odczyt EEPROM (emulacja ST: strony 0x08008000/0x0800C000)
  zadania FreeRTOS:
    EstymaTask  0x08072C94   – logika (ten dokument), vTaskDelayUntil co 1 ms; pętla obiektów co 100 tików
    GUITask     0x08072C8A   – TouchGFX (ekran dotykowy) – poza zakresem zamiennika
    CanRxTask / CanTxTask    – kolejki ramek; RX → dekodery PDO/SDO (0x08073B80), TX ← obiekty wyjść
```

**Planista obiektów** `0x080247C8`: lista ok. 227 obiektów (wszystkie z okresem 1; pole +4 = okres, +5 = licznik do wywołania), każdy z metodą `tick()` (vtable slot 0). **Jeden przebieg co 100 ms = 10 Hz** [W: 10 przebiegów na 1000 tików; kaskada „co 10 wywołań ≈ 1 s”]. Wiele obiektów dzieli czas wewnętrznie licznikami („co 10” = 1 s, „co 600” = 1 min).

### 0a. Kolejność jednego przebiegu [W, emulacja: hak na 0x080247EC, konfiguracja CO2+CWU+bufor+solar]
Kolejność ma znaczenie tylko w tym sensie, że odbiorniki (CO/CWU/bufor) liczone są **po** kotle i palniku: kocioł widzi zapotrzebowanie z poprzedniego przebiegu (opóźnienie 100 ms, bez znaczenia praktycznego).

| # | obiekty (funkcja tick) | rola |
|---|---|---|
| 1 | 0x0801D9EE, 0x0801DC6C | **brzęczyk** (PWM z TIM2; menedżer alarmów `0x08024E6C` włącza przy `0x3506` ≠ 0 tryb 4 = krótkie sygnały bez przerwy albo 5 = sygnał co ok. 10 s); **heartbeat panelu** 0x704, bajt 05, co 10 przebiegów = 1 s [W kod, r.95; wcześniej błędnie „test zapalarki”] |
| 2 | 0x08075630, 0x080756EE, 0x0807423C, 0x08064010 (×1) | **magazyn paliwa zewnętrzny** (silniki, czujniki, alarmy 150/151) |
| 3 | 0x0807DE58 | dodatkowy magazyn paliwa 0x3525 |
| 4 | 0x080281EC (obj 0x20021FA0) | **konfiguracja / autokonfiguracja** modułów (0x3501), resolver obecności podsystemów |
| 5 | 0x08024E6C (obj 0x20021E90) | **menedżer alarmów** (liczniki, rejestr 0x4010…, dźwięk 0x3506) |
| 6 | 0x08020FCE | rozsyłanie zmienionych parametrów po CAN (`param_push_changed` 0x0802117C, cmd 0x42 na 0x584) |
| 7 | 0x0801DE44 ×7, 0x0801E878 ×9 | **nadzór węzłów CAN** (heartbeat, licznik nieodpowiedzi > 50 → alarmy 100–107, 110) |
| 8 | 0x08073D38, 0x08073ECC ×2, 0x08073FD0 | moduł **lambda** (O2 0x371F, obecność 0x2123), przepływomierze 0x371A/0x371E |
| 9 | 0x0801EBC4/0x0801ECB8/0x0801ED10/0x0801EDE0/0x0801EE60/0x0801EEC8/0x0801EF4E (ok. 60 obiektów) | **kanały wejść/wyjść modułów**: analogowe (filtr, przeliczenie NTC), cyfrowe, czujnik rezerwy 0x3607 (0x0801ED7E) |
| 10 | 0x0801F06A ×5 | 5 czujników radiowych (bateria, sygnał, licznik ważności) [W kod] |
| 11 | 0x0801DABA ×61 | **wyjścia dwustanowe z trybem testu**: [+8] = 1 wymusza wyłączenie, 2 włączenie, 0 = wartość z logiki [+6]; test sam wygasa po [+0xE] przebiegach (0xFFFF = bez limitu); m.in. test zapalarki `0x2284` [W kod, r.95; wcześniej błędnie „timery programowe”] |
| 12 | 0x0801F224 | dosyłanie wartości co 10 cykli |
| 13 | **0x08068A68 kocioł** (`boiler_main_tick`, obj 0x20020ED4) + pompa kotła 0x0806967C + mieszacz powrotu 0x08069428 + **regulator mocy** 0x0806926C (obj 0x20020FEC) | §2, §4, §7 |
| 14 | 0x080258D8 | wyjście dmuchawy z rampą |
| 15 | **0x08062B0C palnik** (BO 0x20020C4C) | §3 |
| 16 | 0x08064010 ×2, 0x080258D8, 0x0806426C, 0x080280FC (zestaw 1: podajniki, dmuchawa, ruszt, wyjście z trybem testu) | wykonawcze palnika 1 |
| 17 | 0x0801F3DC | drugi automat palnika (obiekt 0x2002110C), nieczynny: flaga +0xEC = 0 w każdej próbowanej konfiguracji, brak kodu, który ją ustawia [Ś] |
| 18 | 0x08064010 ×2, 0x080258D8, 0x0806426C, 0x080280FC | elementy wykonawcze nieczynnego drugiego automatu (obiekt 0x2002110C) [W kod] |
| 19 | 0x08026384 | wyjście dwustanowe z trybem testu, też od nieczynnego drugiego automatu [W kod] |
| 20 | **0x08073798 solar** + pompa | §10 |
| 21 | **0x08071D38 CWU** + pompa CWU + pompa cyrkulacji | §9 |
| 22 | **0x0806E3C4 obieg CO1..CO4** (każdy: obieg, pompa 0x0806967C, mieszacz 0x08069428) | §8 |
| 23 | 0x0801DBD2 | rozkaz mastera kaskady 0x3004: zadana ≥ 8 °C, ważna 30 s, 7 = stop (też po 30 s) [W emulacja r.98] |
| 24 | **0x080264F4 bufor** | §11 |
| 25 | 0x0806EA62 | temperatura zewnętrzna (uśrednianie, lato/zima) §8.1 |
| 26 | 0x08075D50 | czyszczenie wymiennika §12 |
| 27 | 0x08064104 | **paliwo** (księgowanie, alarmy 50/51) §13 |
| 28 | 0x0801FEA4 ×4 | 4 moduły VideRoom: licznik czasu od ostatniej ramki [W kod] |
| 29 | 0x080729FC | odtwarzanie ustawień 0x3722/0x3723 |
| 30 | 0x08073590 ×3 | kotły podrzędne 1–3: SDO 0x605–0x607 i 0x26F–0x271, PROTOKOL_CAN §4 [W] |
| 31 | 0x08072638 | zgodność igneo (0x2122, 0x2165), czas RTC |
| 32 | **0x080204A4 kaskada** | §12 |
| 33 | 0x08020924, 0x080209BE, 0x08020B10, 0x08020BFC | **detektor płomienia pelletu** (jasność, 51 próbek), **detektor spalania drewna** (przyrost temperatury kotła, §3), detektor z temperatury spalin 0x4009 (> 60 C i > kocioł + 10 C) [W kod] |

**Start [W, runda 85]:** obiekty wejść/wyjść i komunikacji mają licznik początkowy +5 = 1 (działają od pierwszego przebiegu), a obiekty logiki (kocioł, palnik, obiegi, CWU, solar, bufor, paliwo, kaskada) = 30, czyli **ruszają dopiero po 3 s**, gdy wejścia już się ustaliły. Zamiennik powinien zrobić tak samo: najpierw wejścia, logika po ok. 3 s.

Dla zamiennika wystarczy: (a) warstwa wejść (CAN TPDO → temperatury z filtrem), (b) logika w kolejności: nadzór modułów → kocioł → palnik → odbiorniki → bufor/kaskada → paliwo/alarmy, (c) warstwa wyjść (RPDO).

---

## 1. Wejścia [W]

```
na ramce CAN RX:
  0x700+n (heartbeat)  -> modul[n].online_cnt = 0
  TPDO 0x180/0x280/0x380/0x480 + n -> kanaly modulu n (slowa u16 LE)
  0x604 SDO -> odczyt/zapis parametru (odpowiedz 0x584)
co przebieg, dla kazdego kanalu analogowego:
  status = 1 (zwarcie) / 2 (przerwa) / 0 (brak) / inny (OK)        # raw 0 -> zwarcie; raw >= ~4032 -> przerwa
  T = krzywa_NTC(raw)  # JEDNA krzywa dla wszystkich czujnikow: ntc2_cal.json (-30..150 C) [W emulacja, r.96: 18 punktow, kociol = podajnik = CWU = zewn.]
                       # do r.95 bledna druga krzywa kotla (ntc_cal.json, mierzona przed ustaleniem filtra, zawyzala nawet o 18 C)
  T_filtr += (T - T_filtr) * k    # filtr 1. rzedu, stala czasowa ~8 s (ustalenie ~40 s) [W runda 83]
```

Mapa (PROTOKOL_CAN §9b): **IO BIG 0x56**: 0x2D6 w0 kocioł, w1 zasilanie CO1, w3 temp. zewn.; 0x3D6 w0 CWU, w2 podajnik, w3 zasilanie CO2; 0x4D6 w3 jasność płomienia. **0x57**: ciśnienie 0x3333, obroty dmuchawy, czujnik rezerwy. **Moduł 0x45 (bufor/solar)**: 0x2C5 w0..w2 bufor T1/góra/dół; 0x3C5 w0 bufor T2, w1..w3 solar T1..T3; 0x4C5 w0 solar T4, w1 bufor T3. **Lambda 0x50**: O2·10.

Nadzór modułów:
```
co przebieg: modul.cnt++ (zerowany heartbeatem)
co 10 przebiegow: jesli cnt > 50 -> alarm(100+idx | 110 dla 0x56 | 123 Mini7) ; jesli modul znow nadaje -> kasuj
  (zmierzone: alarm 110 po 29-32 s, kasowanie do 1 s po powrocie [r.96; wczesniej blednie ~10 s])
logika podsystemu czyta swoje parametry TYLKO gdy jego modul jest online [W runda 64]
```

---

## 2. Kocioł – decyzja `mode` dla palnika [W] (`0x08068A68`, co przebieg = 100 ms [W emulacja, r.96]; czujniki temperatury odświeżają się co 1 s)

```
Z = zadana_kotla()                         # 0x2004, §2.1
T = T_kotla                                 # 0x2001
if alarm(2) or alarm(5) aktywny LUB NIEPOTWIERDZONY: mode = 0      # 0x08025134 w 0x08068F24/F2E: po ostygnieciu kociol NIE rusza sam, czeka na potwierdzenie [alarm 2: W emulacja r.96; 5: W kod]
if alarm(53) aktywny or not zezwolenie: mode = 0                   # 53: po powrocie cisnienia rusza sam [W emulacja r.96]
# awaria czujnika kotla (alarm 1): kociol NIE testuje alarmu 1; mode 0 obserwowane w rundzie 78 wynika z odczytu czujnika [S]
elif T < 10*(Z - P[0x2208] (10)) or wymuszenie: mode = 3        # grzej
elif T >= 10*(Z + P[0x2291] (0)) or T >= 851: mode = 2           # gas
elif zadana osiagnieta przy flagach odbiornikow: mode = 1
# pomiedzy progami: mode bez zmian (histereza)
# zmierzone dla Z=65: wygaszanie przy 65,1 C, ponowny start przy 54,9 C
```

### 2.1 Zadana kotła
```
program 0x2002: 3 (reczny) -> Z = P[0x2003] (65; granice 0x200210B4..0x200210B2 = 60..80)
                2 (auto)   -> Z = max(zapotrzebowanie CO1..4, CWU, bufor, kaskada) ; obciete do 80 ; brak zapotrzebowan -> 60
kominiarz 0x3750: Z = 80, wszystkie pompy ON, moc +0,1 %/s, koniec po 2 h
przegrzanie: T > 90 C -> alarm 2 (kasowanie < 88 C), mode 0 do potwierdzenia przez uzytkownika, pompy ON (odbior ciepla); T >= 98,3 C zabezpieczenie (kasowanie 89 C)
```

---

## 3. Palnik – maszyna stanów [W] (`0x08062B0C`, BO = 0x20020C4C)

Stany: 0 Postój, 1 Rozpalanie, 2 Rozżarzanie, 5 Modulacja, 6 Wygaszanie, 7 Czyszczenie, 8 Podtrzymanie, 10 Alarm. Typ 0x299F: 0 pellet, 1 drewno, 2 drewno→pellet.

```
co przebieg:
  start (zimny): stan = BKPSRAM[BO+0x1A8] ; brak waznego zapisu -> stan = 6   # 0x08063FC2 [W kod]
  if alarm in {4, 6, 51, 200, 201}: stan = 10                     # pellet: blokada; DREWNO: nie trzyma, co 10 tikow 10 -> 0 -> 1 i dmuchawa pulsuje [W emulacja r.99] - w zamienniku trzymac (petla 0x08062C00..0x08062C2A); 200 niezglaszany; 131/139/140 ustawia sam palnik
  if modul IO BIG offline (alarm 110): stan = 0 natychmiast        # bez wygaszania; po powrocie: przy zadaniu 0 -> 7, a gdy plomien jeszcze jest -> 6 [W emulacja r.96]
  switch stan (pellet):
   0: wyjscia off;            if mode == 3: stan = 7
   7: (0x080633C6, runda 88 [W kod]) wejscie: zeruj liczniki BO+0x1CE (ruchy), 0x1D0 (bezczynnosc), 0x1D2 (tiki), flagi 0x1D4..0x1D6
      dmuchawa = 100 % gdy proby BO+0x268 == 0 i BO+0x269 == 0, inaczej 0x2289 (ponowna proba: lagodny nadmuch)
      plomien (detektor slot1) przy probach == 0 -> flaga 0x1D6 -> selektor: stan = 6  [W emulacja: plomien w 200 s czyszczenia -> 6]
      BO+0x285 = (0x3003 != 0)   # 0x08062C56 [W]: ruch rusztu w modulacji wlaczony -> stan 7 bez czyszczenia rusztu
      wejscie: if BO+0x285 == 0 and 0x218A == 1 and BO+0xBA != 0: ruch rusztu (0x0806441E)   # nie podlega 0x2151
      od tiku 101 (BO+0x285 == 0): ruch rusztu (0x08064232) gdy ruchy < 0x2258, ruszt nie pracuje (0x218A/BO+0xBA),
         proby == 0 i nie (okno ciszy 0x3508..0x3509 and 0x2151 != 0); inaczej, gdy ruszt stoi: bezczynnosc++
      koniec (flaga 0x1D4 -> stan 1): BO+0x285 == 0: bezczynnosc > 300 tikow (30 s postoju rusztu lacznie);
                                      BO+0x285 != 0: tik >= 101 (~10 s)   # kocioł użytkownika: 0x3003 = 200 -> 10 s
      => czas ~ 10 s + ruchy rusztu + 30 s; przy ponownej probie (proby > 0) brak ruchow rusztu: ~40 s  [Ś: czas z kodu]
      (wczesniejszy opis: ruch 0x228B (120 s, 0x0806426C; liczba ruchow 0x2258: 0x080633C6) x 0x2258, ~380 s w emulacji - zgodny z powyzszym dla 0x2258 = 3)
      0x2151 "Grate silence mode" = 1 w oknie ciszy 0x3508..0x3509: tylko ruch wejsciowy, bez kolejnych (0x2258 = 3: 1 ruch zamiast 4,
      stan 7 krotszy o 61 s); poza oknem albo przy 0x2151 = 0 bez zmian [W emulacja r.99]
   1: (0x080634FE [W kod]) wejscie: proby BO+0x268++ ; t = tiki w stanie
      t == 0: podajnik zasobnika ON przez 0x2256*10 tikow (proba 1), /2 (proba 2), /3 (proba 3)
      t == 5: zapalarka ON ;  t == 20: podajnik palnika ON przez 0x2256*10 + 200 tikow
      dmuchawa 0x2289: proba 1 od t >= 0x370D*10 (podgrzew), kolejne od t >= 10 ; moc (wskaznik) 30 %
      t > 0x370C*600 (0x080634FE) and plomien (jasnosc > 0x226A (0x08020924) przez 51 probek) -> proby = 0, stan = 2
      t >= 6001 (600 s) -> nieudane: stan = 7 (ponowna proba: bez rusztu, ~40 s) ; 3 nieudane -> alarm 139, stan = 10
   2: (0x08063C04 [W kod]) dmuchawa 0x3704 ; dozowanie ON1 = 0x2257*0x299A/100 (zasobnik), ON2 = ON1*0x370B/100 (palnik), cykl BO+0x270
      moc (wskaznik) 30 % ;  po 0x2290*600 tikach (domyslnie 1 min) -> stan = 5
   5: moc = regulator (sec. 4); dozowanie (sec. 5); dmuchawa = charakterystyka (sec. 6); ruch rusztu co 60 s przez 0x3003*0,1 s
      brak plomienia >= 3001 tikow (5 min) -> alarm 140, stan = 10
      tlen < 5 % (modul lambda) przez 15 min -> alarm 203 (informacyjny)
      licznik_min (BO+0x13E) += 1 co 600 tikow w stanie 5 ; = 0 w stanie 0/9 ; limit = 60*0x2999 (3 h) ; 0x3711 = limit - licznik [min]   # 0x08062C5A..CBA, tylko pellet
      if mode == 1: stan = 6 ;  if mode == 2: stan = 8      # selektor 0x08063314 [W kod]; mode 2 -> 8 [W runda 87]
      if licznik_min > limit and mode != 1: stan = 6        # BO+0x140, 0x08063364 [W kod, r.89]: wymuszone wygaszanie -> 0 -> 7 -> 1
   8 (pellet): pauza 0x3715 min (szczegoly ponizej, przy drewnie); if licznik_min > limit and mode != 1: stan 6 (rowniez przy mode 3);
      mode 3 -> stan 5 (wznowienie bez rozpalania);
      mode 1 -> 6 ; mode 2 i czas minal (BO+0x1F2 = 1) -> 6     [W: 0x3715 = 2 -> 5->8 w 967 s, 8->6 w 1087 s]
      0x3715 = 0 (zestaw 180): 5 -> 8 -> 6 w jednym przebiegu (obserwowane jako 5 -> 6, runda 40)
   6: wejscie: dmuchawa 0x300C (50 %), podajnik 0x370F (60 s) raz, potem stop        [W runda 87]
      pierwsze 120 s (1200 tikow): tylko licznik ;  potem co tik: plomien -> licznik_bez_plomienia = 0
      bez plomienia: (raz) ruch rusztu ; licznik_bez_plomienia++ ;
         > 600 tikow (60 s bez plomienia) -> dmuchawa 100 %
         > 0x226B*600 (3 min bez plomienia) i ruszt nie pracuje -> koniec (flaga BO+0x1F6 = 1) -> stan 0
           (przy aktywnym zadaniu: 6 -> 7 czyszczenie -> 1)
      licznik >= 36001 tikow (1 h) -> alarm 131, stan 10
  10: wszystkie wyjscia palnika off; wyjscie po skasowaniu/potwierdzeniu alarmu
drewno (typ 1) [W emulacja r.97]:
   start TYLKO recznie: 0x3001 = 1 (0x08028310 -> metoda 0x08063F88). Bez tego palnik czeka w stanie 0 mimo zadania (blokada 0x300B = BO+0x1CB = 1 po starcie systemu; wyjatek [W kod 0x08063FC2]: gdy zapamietany stan sprzed zaniku zasilania to 1/2/5/8, blokada = 0).
   0x3001 (czyta 0x08028310) PRZELACZA: przy blokadzie 1 -> stan 1 i blokada 0 ; przy blokadzie 0 (trwa praca w stanie 1/2/5 albo stan 0 po alarmie/wypaleniu) -> blokada 1 i stan 0
      (dlatego po alarmie 140 lub wypaleniu pierwszy zapis tylko ustawia blokade, startuje dopiero drugie). 0x300B = 1 dziala w stanie 1 (-> 0), w stanie 5 nie.
   detektor spalania drewna 0x080209BE (NIE czujnik jasnosci): probka T kotla co 60 s, 10 probek w buforze kolowym
      1 = ktoras probka wyzsza od poprzedniej w buforze o > 0,5 C ; 2 = nieznany (kociol >= 50 C lub poczatek) ; 0 = kociol < 50 C bez przyrostu > 18000 tikow (30 min)
      wynik jest PODTRZYMYWANY: ponizej 50 C bez przyrostu zostaje ostatnia wartosc (1 lub 2) az do uplywu 30 min
      blad oryginalu: na styku bufora najnowsza probka sasiaduje z najstarsza, wiec stygniecie tez daje 1
   1 (dmuchawa 0x3005 = 20 %, 600 s) -> 2 (0x3006 = 30 %; po 180 s i detektorze 1 -> 5 ; po 30 min: detektor 1 lub 2 -> 5, detektor 0 -> alarm 140, stan 10)
   5 (dmuchawa stala 0x3000 = 70 %, bez PID): po 7200 s (2 h) od wejscia i detektorze 0 -> flaga BO+0x15A = 1, stan 0 BEZ ALARMU, sam nie ruszy
   mode 2 -> 8 podtrzymanie (dmuchawa 0x3007 = 20 %; 0x3715/0x3716/0x3717 dotycza tylko pelletu)
   8 (podtrzymanie/pauza, 0x08063B42) [W kod, runda 87]: trwa 0x3715 min (600 tikow/min; 0 = stan przejsciowy);
      drewno: stan 8 = 0x08063174 (bez timera): mode 2 -> zostaje (dmuchawa BO+0x1CA), mode 3 -> 5, mode 0/1 -> reset 0 ; stan 5 drewno: mode 0 -> 0, mode 1/2 -> 8   # 0x08062F20 [W r.89]
      (ponizej: opis pellet 0x08063B42) podajnik zasobnika ON = 2*(0x2257*0x3716/100), OFF = 2*cykl[BO+0x270] - ON (0 gdy ON >= cykl);
      podajnik palnika ON2 = ON*0x370B/100 ; dmuchawa = 0x3717 (<= 100 %)
drewno->pellet (typ 2): jak drewno; po braku spalania 30 min w stanie 2 ALBO po cichym wypaleniu w stanie 5 (flaga BO+0x15A) zapis 0x299F = 0 i cykl pellet (przez stan 7) [W emulacja r.97]
```

---

## 4. Regulator mocy [W] (`0x0806926C`, co 60 s w stanie 5)

```
Zr = rampa(Z, 1 C na krok)
e  = clamp(10*Zr - T_kotla, -100, 100)
(Kp,Ki,Kd) = e >= 100 ? 5*(0x227B,0x227C,0x227D) : e >= 1 ? (0x227B=60, 0x227C=8, 0x227D=400) : (0x228A=150, 0x227E=40, 0x227F=1400)
gain = param * speed(0x225A = 10) / 10000
u += (Kp+Ki+Kd)*e + (-Kp-2Kd)*e1 + Kd*e2 ;  e2 = e1 ; e1 = e
u  = clamp(u, 0x2270 (50), 0x2271 (100))           # anty-windup
P_odb = min(100, suma mocy zadanych przez aktywne odbiorniki)     # 0x08020CD2: CO 100, bufor 0/100, wirtualny 0x300F
pulap = (0x2002 in {0, 2}) ? max(P_odb, 0x2270) : 0x2271 ;  kominiarz/test: pulap = 0x2271   # 0x08068BD8..C3A
u_palnika (BO+0x276) = clamp(u, moc_min, pulap)                    # 0x08063E48 [W emulacja r.99: odbiornik 100/70/30 % -> 100/70/50 ; program 3 bez ograniczenia]
co 10 tikow: moc (BO+0xEE) = min(u_palnika, moc_zmierzona + 30) ; jesli moc_zmierzona - u >= 21: moc = 0      # odniesieniem jest 0x4005 (BO+0xF0) [W kod 0x0806391C]
moc_zmierzona 0x4005 (0x08062B0C) = srednia wazona 20 ostatnich cykli dozowania (stany 1/2: 30 %)
```

## 5. Dozowanie paliwa [W] (stan 5)
```
cykl = 0x3700 (200 tikow = 20 s)
ON1 = moc * 0x2257 (MaxFeeding, 180: 45) / 100      [tiki]  -> podajnik zasobnika 0x456 B0 0x01
ON2 = ON1 * 0x370B (400) / 100                        [tiki]  -> podajnik palnika   0x356 B2 0x01
zuzycie [0,1 kg/h] 0x3710 -> ksiegowanie paliwa (sec. 13)
```

## 6. Dmuchawa [W]
```
stan 5: dmuchawa = clamp(interpolacja liniowa (moc_zmierzona 0x4005 [nie zadana z regulatora; W emulacja r.96] 20/40/60/80/100 %) -> (0x2261..0x2265) + 0x2273 (s16, -10..40, domysl. 0) + BO+0x156 (korekta chwilowa, 0 po wejsciu w stan), 1, 100) ; 180: 50/55/60/67/75 %   # 0x08063F24 [W]
wyjscia (wszystkie wysylane naraz): 0x201 B2-3 = %*36 ; 0x556 B0-1 = %*1024/100 (PWM) ; 0x356 B0-1 = opoznienie triaka z tabeli typu 0x3712
rampa wyjscia 0x080258D8 (start "kopniakiem" 100 %)
czujnik obrotow (0x299D "HALL Activated" = 1, ustawienie; domyslnie 0) [W kod, runda 87]:
   0 < moc < 100: zadane obr. = mapa liniowa moc 0..100 -> 0x300E*100 .. 0x3013 obr/min ; PID (0x08026310) od uchybu
                  wzgledem zmierzonych 0x299C -> wysterowanie ; moc 0 / 100 lub HALL = 0 -> tabela triaka bez sprzezenia
   alarm 201 (0x08025A0A): dmuchawa ON i obroty <= 0x300E*100, albo dmuchawa OFF i obroty > 0x300E*100,
                  przez 600 tikow (60 s) -> flaga BO+0x60 -> alarm 201 -> stan 10   [W pellet: HALL=1, 0 obr/min -> alarm po 63 s, stan 10 trwale]
wentylator spalin: 0x456 B2-3 = triak, tabela typu 1
```

---


### Regulacja lambda (korekta dmuchawy, `0x3605`) [W kod, runda 90]
Tylko w stanie 5 (pellet, `0x0806391C`), **co 300 tików (30 s)** [W emulacja, r.96; wcześniej błędnie 3 s]:
1. `0x0802647A`: cel O2 = interpolacja liniowa po mocy palnika (`BO+0xEE`, 30…100 %) między `0x214E` (O2 przy 30 % mocy, 0,1 %, domyślnie 120 = 12,0 %) a `0x2152` (przy 100 %, domyślnie 80 = 8,0 %); poza zakresem obcięte do końców. Wynik w `BO+0x158` = parametr `0x371D` „Oxygen target [0.1%]” (tylko odczyt, widoczny po SDO).
2. Gdy `0x3605` = 1: `0x08026430`: pomiar = s16 `[[BO+0x194]+6]` (tlen **chwilowy**, 0,1 %, z ramki `0x2D0` w3 w 0,01 %; średnią z pola +8 pokazuje parametr „Lambda oxygen averaged”) ważny tylko gdy `[+0xA]` i `[+0xB]` ≠ 0. `[+0xB]` = moduł skonfigurowany (`0x2123`) [Ś]. `[+0xA]` = 1 wymaga naraz: `0x2D0` w1 w zakresie 601…899 (temperatura sondy [Ś]), `0x1D0` bajt 0 bit 4 = 1 przez ponad 10 s, O2 < 21,0 % przez 60 s [W kod + emulacja, r.96]. Błąd = cel − pomiar. Błąd < −1 (za dużo tlenu) → korekta `BO+0x156` −1 (dolny limit −15, `BO+0x162`); błąd ≥ 2 (za mało tlenu) → +1 (górny limit +15, `BO+0x163`); martwa strefa −1…+1. Korekta to s16 punktów % dmuchawy dodawanych w `0x08063F24` do krzywej i `0x2273` (→ ±15 pkt, krok 1 pkt/3 s).
3. Gdy `0x3605` = 0: korekta `BO+0x156` zerowana co 30 s — brak regulacji.
Zerowanie `BO+0x156` przy wejściu w stany: inicjalizacja palnika `0x080261BC..` (limity −15/+15 ustawiane w konstruktorze). Przy braku ważnego pomiaru oryginał liczy z przypadkowej wartości rejestru: w emulacji korekta **rosła o 1 co 30 s aż do +15**, czyli dmuchawa szła w górę bez pomiaru [W emulacja, r.96]. W zamienniku: **zamrozić korektę**.


### Uzupełnienia palnika/kotła (runda 91) [W kod, o ile nie zaznaczono]
Luki z `MACIERZ_POKRYCIA.md` §3a domknięte czytaniem kodu:
| PID | znaczenie | dowód |
|---|---|---|
| `0x2153` Burner inertia [min] | okres próbkowania i uśredniania mocy: co `0x2153·30` tików palnika (`BO+0x70` mod okres = 0) wywoływane `0x08063D44` (próbka dozowania) i `0x08063DD8` (średnia ważona) → moc %; `0x2153` = 0 wyłącza okres (nic nie liczy) [Ś jednostka: 30 tików/min wynika z 600/20] | `0x08062CBC..D10` |
| `0x2272`, `0x2292` (+`0x2257`) | moc cieplna szacowana z dozowania (`0x08063ED4`, wynik → `0x3706` Current burner power [dkW]): `P = 0x2292·0x2272·0x2257·moc% ·900 / (BO+0x270·10000·BO+0x134)`; `BO+0x270` = 10·`0x3700` (okres dozownika zasobnika, domyślnie 200), `BO+0x134` = 100 (stała). Domyślnie przy 100 %: 87 dkW. Liczone w stanie 5 co tik. Jednostka dkW = 0,1 kW, czyli 8,7 kW przy mocy nominalnej 10 kW [W kod]; `0x2272` czytany też w `0x08062C3C`/`0x08062D86` (przeliczenia dozowania) | `0x08063ED4`, `0x08063ADA` |
| `0x2253` Burner igniter | **stan wyjściowy zapalarki (0…100 %)**, nie parametr wejściowy: stany 1/2 go piszą (`0x080635AC`, `0x08063CE6`), `0x08062E36` wystawia go na obiekt wyjścia `[BO+0x190]` w trybie 3-stanowym (`[obj+8]`: 1 → 0, 2 → 1, inaczej wartość) | `0x08062E36` |
| `0x374D` Burner plug disc. possible | (drewno) gdy = 1 i `0x299F` ≠ 0: alarmy 4, 6, 7 (czujnik/przegrzanie podajnika) są **kasowane i nie liczone** — czujnik palnika może być odłączony; `BO+0x74` = (`0x374D` = 1 ∧ typ = drewno) | `0x08062E36`, `0x08062E76` |
| `0x3123`/`0x3124` + `0x3125`/`0x3126` (bez nazw w CSV) | **monitor czyszczenia**: `0x3124` = włącz (palnik), `0x3123` = włącz (wymiennik); `0x3126`/`0x3125` = suma paliwa [kg] przy ostatnim czyszczeniu (u32, zapamiętywana); zgłoszenie alarmu 161 / 160, gdy suma spalonego paliwa ≥ zapamiętana + `0x3127` (300 kg) / `0x3128` (1500 kg); suma nigdy nie spada poniżej zapamiętanej (min) | `0x08068B0C..B76` |
| `0x3602` Is fuel reserve | flaga = (poziom zasobnika `<` próg rezerwy): ustawia/zdejmuje alarm 50 (`0x08064162`); druga flaga (`+0x17`) analogicznie dla progu pustego (alarm 51) | `0x08064162` |
| `0x3606` Input IN17 config | `= 1` włącza `0x080641AC` (czujnik rezerwy `0x3607`: 1 → zapas = pojemność zasobnika, powrót na 0 → najwyżej `0x3603`; 0 i 2 bez wpływu) [W emulacja r.99] | `0x08064104` |
| `0x4008` Burning type active | typ faktycznie pracujący: 0 = pellet; 1 = drewno gdy `[r4+0xC]` = 0 (palnik nie ma płomienia/stanu pracy) po wyborze typu 1/2; przy typie 2 (drewno→pellet) i warunku `[r7+0x1A]` = 1 wraca do 0 (pellet) | `0x08062B84..BC6` |
| `0x299E` Boiler pump work mode | 0 = pompa po `0x?`·600 tików opóźnienia (`[sl]`·600) po `[obj+0x11E]` = 0 i `0x08020E20` (zezwolenie); 1 = ochrona powrotu `0x08069158` (T powrotu `BO`… `0x4000` < `0x204`−10 °C i brak alarmu 3); 2 = według żądania pompy ładowania bufora (`0x0802683C`), od T kotła ≥ `0x2207` [W emulacja r.97, `0x08068A68`] | `0x08068CCC..D6A`, `0x08069158` |
| `0x2268` / `0x226E` / `0x226F` / `0x2275` / `0x227A` | krzywa wentylatora spalin: punkty przy mocy 20/40/60/80/100 %, poniżej 20 % = `0x2268`, interpolacja liniowa (`0x080252D6`) → `0x228C` Exhaust fan power; test `0x2293`=2 wymusza `0x2298` | `0x080691DE` |
Domknięte w drugiej części rundy 91:
| PID | znaczenie | dowód |
|---|---|---|
| `0x2006` Burner external permission | wynik czytania wejścia zewnętrznego zezwolenia (`0x08068FE4`: `= 1`, gdy obiekt wejścia nie istnieje albo `[obj+6]` = 0; zapis `0x08069084`). W decyzji `mode` (`0x08068F88..9C`) **mode := 1 (wygaszanie)**, gdy `0x2006` = 0 (blokada zewnętrzna), albo flaga odbioru `[fp+1]` = 0, albo zadana Z = 7 (brak zapotrzebowania). Przy `0x2006` = 1 reszta logiki §2 pozostaje bez zmian [Ś dla `[fp+1]`] | `0x08068F88`, `0x08068FE4` |
| `0x4006` Power regulator [%] | wyjście regulatora mocy `[+0x16]` (PID, `0x0806926C`, co 600 tików) — pełny opis w `REGULATORY_PID.md`; kocioł obcina je do [Min power, Max power] (`0x08068BEA/BFE/C24/C32`) | `REGULATORY_PID.md` §struktura |
| `0x226D` Burner storage feeding time [dS] | piszą go stany 1/2/5/8 (czas dawki zasobnika); `0x080640DE` liczy wypełnienie ‰ = 1000·on/(on+off) z liczników `[obj+0xA]`, `[obj+0xE]`, zero gdy `[obj+0x1A]` = 0 i `[obj+7]` = 0 | `0x080640DE` |
| `0x216A` Exchanger cleaning request | `0x08075DD6`: jeśli `+7` ≠ 1 → `+7` = 1 (żądanie), wywołanie `0x080208A4` (start), timer `+0x16` = 10·`0x3121` (czas czyszczenia [s], tiki 0,1 s); koniec zdejmuje żądanie (`LOGIKA_PALNIKA.md` §obiekt 0x20024650) | `0x08075DD6` |
| `0x299E` tryby pompy kotła (`0x08068CC4..D6A`) [Ś] | tryb 0: pompa ON, gdy palnik pracuje (`[obj+0x11E]` ≠ 0); po wygaszeniu dobieg `600·[sl]` tików, potem pompa = zezwolenie odbioru `0x08020E20`. Tryb 1: ochrona powrotu `0x08069158` (palnik pracuje, brak alarmu 3, `T_powrotu/10 < [obj+0x204]−10` i `0x08020E20`) → ON. Tryb 2: przy T kotła ≥ `0x2207` pompa = żądanie pompy ładowania bufora (getter `0x0802683C`), OFF < próg − 1; działa tylko z buforem | `0x08068CC4..D6A`, `0x08069158` |

## 7. Pompy i mieszacze – sterowniki generyczne [W]

```
pompa (0x0806967C), co przebieg:
  tryb +0x0C: 1 = wymus OFF, 2 = wymus ON (test), inaczej zadanie automatyki (+0x0D, ustawiane przez 0x080696C6)
  dobieg / minimalne czasy wg licznikow obiektu; cwiczenie pompy po 12 h postoju (432 000 tikow) przez 5,1 s (51 tikow) [W emulacja r.96; wczesniej blednie 5 dni / 51 s]
pompa kotla (tryb 0) [W emulacja r.96]: palnik pracuje (BO+0x11E = 1): ON gdy T >= 0x2207 (45) - 10, OFF < 0x2207 - 12 ;
             palnik stoi: ON tylko gdy ktorys odbiornik pobiera, a odbiorniki maja zezwolenie od T >= 0x2207 do T < 0x2207 - 1 (45 / 44 C) ;
             ON awaryjnie przy T >= 85,1 C ; dobieg 0x3708 (180: 0)
mieszacz 3-drogowy (0x08069428): co 31 s impuls = |dT[dC]| * czas_otwarcia / 1000 [s], martwa strefa +-1 C,
  impuls <= pelny czas otwarcia; co 31 s liczony OD NOWA (reszta poprzedniego przepada: przy duzej odchylce ruch jest ciagly, po jej zaniku konczy sie przy najblizszym przeliczeniu) [W emulacja r.97]
  zmiana kierunku: ok. 1 s przerwy, oba wyjscia 0 ; pompa CO stoi -> kierunek zimniej przez pelny czas otwarcia, potem stop ; kierunek: cieplej / zimniej (bity wg sec. 15)
mieszacz powrotu (0x350A = 1): cel 0x216C, czas 0x216E; pompa kotla OFF -> kierunek 2 (ten sam, co przy zbyt zimnym powrocie; 0x245 i 0x27D B0 0x02) przez pelny czas 0x216E, potem stop [W emulacja r.97]
```

---

## 8. Obieg CO n (n = 0..3) [W] (`0x0806E3C4`, obj 0x200208EC + 0xD8·n)

```
res = program(0x2064+n) : 0 -> 7,0 | 1 -> eco 0x2048 (18) | 2 -> harmonogram(komfort 0x2032 / eco) | 3 -> komfort (21) ; + korekta 0x2305
lato (0x3505 >= 1 i 0x2315 = 1, sec. 8.1) -> calc = 7 (wyl.)
if 0x2142 == 0: calc = 0x2146                                  # reczny
else:                                                          # pogodowy
   x = T_zewn (bez czujnika pokojowego)  albo  T_zewn - res + 20 (z czujnikiem)
   calc = krzywa liniowa przez (-20:55, -10:50, 0:45, +10:30), ekstrapolacja
   + (res - T_pok) * 0x22D9 / 10      # 6 C na 1 C
termostat: osiagniety gdy T_pok >= res ; grzanie gdy T_pok <= res - 0x22BD/10 (0,5)
if eco/poza harmonogramem/termostat osiagniety: calc -= 0x22E5 (5)
bez czujnika pokojowego: eco = obieg nie grzeje (wyjatek: Permanent pump 0x22F1)
calc = clamp(calc, 0, 0x22D5 (70))
zapotrzebowanie 0x22F5 = (obieg grzeje and calc >= 0x22E9 (20), histereza 1) ? calc + 0x22B1 (10) : 7
pompa = zapotrzebowanie and zezwolenie zrodla (kociol/bufor > prog) ; dobieg 10 wywolan
przegrzanie zrodla (kociol/bufor > 90 C, flaga 0x08020DD2) -> pompa ON, calc = min(0x2146, 0x22D5) w 0x0806E3C4
kominiarz -> pompa ON, calc = 0x22D5
mieszacz (tylko 0x22A5+n = 1, czujnik zasilania): regulacja do calc (sec. 7)
alarmy: 20+n czujnik pokojowy (pompa OFF, mieszacz domykany) ; 24+n czujnik zasilania (pompa PRACUJE dalej, mieszacz stoi) ; [W emulacja r.97]
        80+n T_zas > maks + 10 C przez 20 min (1200 s; zmierzone 1201 s) -> pompa OFF, mieszacz domykany ; 251+n bateria czujnika (< 2000 przez 3 h)
korekta pokojowa: pokoj < zadana -> calc += (zadana - pokoj) * 0x22D9 / 10 ; pokoj > zadana -> calc -= (pokoj - zadana) * 0x22D9 / 10 ;
        dodatkowo calc -= 0x22E5 od chwili pokoj >= zadana az do pokoj <= zadana - 0x22BD (0,1 C) [W emulacja r.99: 0x22BD = 3, wlacza 21,0, wylacza 20,7]
oszczednosc energii 0x22F9 = 1: co 60 s obnizenie o 1 C (do 20 C, nie ponizej 0x22E9), gdy spelniony warunek odbioru [W emulacja r.99]:
        (0x08069158) naraz: czujnik powrotu wlaczony (0x350A), palnik pracuje (BO+0x11E), brak alarmu 3,
        T powrotu < 0x216C - 10 C i jest odbior (0x08020DEC); bez warunku +1 C co 60 s do pelnej wartosci [W emulacja r.99]
```
Harmonogram (`0x08069714`): 24-bitowa maska na dzień (bit h = godzina h w komforcie), dzień z RTC (0 = poniedziałek, tak zapisuje go panel `0x08049324`; indeks = dzień mod 7) [W emulacja r.98].

### 8.1 Temperatura zewnętrzna i lato (`0x0806EA62`)
```
T_zewn_sr = srednia ; lato gdy T_zewn_sr >= 0x372A (18) ; zima gdy <= 0x372A - 2
alarm 36 po 10 kolejnych blednych odczytach ; alarm 250 (bateria czujnika radiowego) po 3 h
```

---

## 9. CWU [W] (`0x08071D38`, obj 0x20022148)

```
if not (CWU skonfigurowane 0x2106 and modul zrodla gotowy): return
alarm 30 przy statusie czujnika 1/2
wynikowa 0x201A = { program 0x2014: 0 -> 7 | 1 -> eco 0x2012 | 2 -> harmonogram komfort/eco | 3 -> komfort 0x2010 }
                  ; "grzej teraz" 0x2210 -> komfort ; antylegionella trwa -> 0x201C (70)
ladowanie: start gdy CWU < 10*(wynikowa - 0x2212 (5)) ; koniec gdy CWU >= 10*wynikowa
zapotrzebowanie 0x2111 = ladowanie ? wynikowa + 0x2216 (5) : 7
pompa CWU: ladowanie and T_kotla >= T_min_pompy (45; OFF < 44; zezwolenie nadaje kociol, §7) and T_kotla >= CWU + 10*0x2218 (5) ;   # warunek T_min_pompy dopisany w r.96 [W emulacja]
            OFF przy <= CWU + 10*0x2218 - 10 ; dobieg 1 s
           zrzut ciepla: przegrzanie kotla and T_kotla >= CWU + delta -> ON (maks. 30 min, dobieg 3 min)
           CWU > 10*0x201C -> OFF zawsze
cyrkulacja: aktywna gdy (program 3 or (program 2 and godzina komfortu)) and CWU >= 40,0 C
            licznik 0..600*(0x374C + 0x374B): przez 0x374C min (10) OFF, potem 0x374B min (2) ON ; nieaktywna -> licznik 0
antylegionella (0x2297 = 1, co 1 s): RTC SRODA 01:00:00 -> start (dzien w RTC: 0 = pon., 2 = sr.) [W emulacja r.98] ; koniec gdy CWU >= 0x201C albo po 3 h
```

## 10. Solar [W] (`0x08073798`, wymaga 0x2108 i modułu 0x45)
```
[wszystkie statusy 0, 1, 3, 4, 5, 7 i moc: W emulacja r.97]
(T1 kolektor, T2 zasobnik, T3 powrot)   # reguly po kolei, ostatnia pasujaca wygrywa
if T1 > T2 + 10*0x3116 (3): pompa 1, status 1
if T1 < T2 + 10*0x3117 (2): pompa 0, status 0
if T2 > 10*0x3119 (70):     pompa 0, status 5
if T2 > 10*(0x3119+10) and T1 < T2: pompa 1, status 7      # schladzanie zasobnika
elif status not in {0,1,5,7}: status 0
if T1 < 10*(0x311B + 5) (-29 C): pompa 1, status 3        # mroz
if T1 > 10*(0x311A - 10) (80 C): pompa 1, status 4        # przegrzanie kolektora
moc 0x2101 [W] = (pompa and T1 >= T3) ? (T1 - T3)[dC] * 0x2116 * 0x3118 / 60 : 0
alarmy 40/41/42 przy statusie czujnika 1/2
```

## 11. Bufor [W] (`0x080264F4`, obj 0x20022090, wymaga modułu 0x45)
```
energia 0x3174 = clamp((sr(T1..T5 waznych) - 10*0x2281) * 100 / (10*(0x2115 - 0x2281)), 0, 100)   # >= 2 czujniki
gorny lub dolny czujnik uszkodzony (alarm 31 / 32): ladowanie 0, zapotrzebowanie 7, zadanie pompy 0, moc 0
wynikowa_gora 0x2280 = 0x2282 ? max(zapotrzebowan obiegow z bufora, czyli ze zrodlem ustawionym na bufor, §17; brak -> 7) : 0x2114 (45)
if gora < 0x2280: ladowanie = 1 ; zapotrzebowanie 0x2211 = 0x2115 (65) + 0x299B (20)
elif dol > 0x2115: ladowanie = 0 ; zapotrzebowanie = 7      # przy zimnej gorze goracy dol NIE konczy ladowania
zadanie mocy = ladowanie ? 100 : 0 ; w ladowaniu jesli 0x3011 = 1 i energia >= 30: 30-49 -> 80, 50-79 -> 60, >= 80 -> 40
zadanie pompy ladowania = ladowanie and T_kotla >= dol + 10*0x3170 (5) ; OFF <= dol + 10*0x3170 - 10 ; dodatkowo kociol >= T_min_pompy (45), OFF < 44 (zezwolenie nadaje kociol, §7)
   BUFOR NIE MA WLASNEGO WYJSCIA, laduje go pompa KOTLA (0x256 B0 0x20) [W emulacja r.97]:
     0x299E = 0 (domyslnie; 0x08068A68), palnik stoi: bufor jest zwyklym odbiornikiem kotla -> pompa ON, gdy bufor laduje i kociol >= dol + 5 ; dol cieplejszy od kotla -> OFF
     0x299E = 0 (0x08068A68), palnik pracuje: pompa ON wg §7 (35/33 C), niezaleznie od dolu bufora
     0x299E = 2: pompa = zadanie pompy ladowania (0x08068D58), takze przy pracujacym palniku
   (bit 0x10 to wylacznie pompa CWU; wczesniejszy zapis byl pomylka z rundy 64)
zezwolenie poboru dla obiegow: gora > 0x2281 -> ON ; < 0x2281 - 1 -> OFF
gora > 90 C -> przegrzanie (obiegi odbieraja cieplo), pompa bufora OFF
T zrodla dla obiegow = max(T_kotla, gora)
agregator odbiornikow (0x08020CD2): aktywny = OR, temperatura = max, moc = suma zadan (max 100)
```

## 12. Kaskada, czyszczenie, ciśnienie [W]
```
[W emulacja r.97]
kaskada (0x350C = 1, co 1 s): poziom 0 -> 1 od razu przy ladowaniu bufora i warunku "w gore";
   maks. poziom = najwyzszy z ustawionych 0x3511..0x3511+0x351A (nie liczba kotlow)
   w gore: ladowanie and (energia < 0x3515 or gora < 0x2280) -> licznik 0x351B++, po > 60*0x3517 s poziom++ (do maks.) ; gdy warunek znika, licznik STOI (nie kasuje sie)
   w dol:  energia > 0x3516 and gora > 0x2280 nieprzerwanie przez > 60*0x3518 s -> poziom-- (min 1) ; temperatury porownywane w pelnych C
   bez ladowania: poziom 0 ; kociol k pracuje (zadana 0x2211) gdy poziom >= 0x3511+k, inaczej komenda 7 (stop)
czyszczenie wymiennika (0x08075D50): co 0x3122 min pracy palnika [0x08068A68] (i raz po starcie) przez 0x3121 s [0x08075DD6] (180: 0 = wyl.),
   start gdy kociol ma grzac (mode 3) i flaga (1 po starcie systemu) i (0x216B == 0 lub poza oknem ciszy 0x3508..0x3509 (22-6)) ; wyjscie 0x27E B0 0x02
cisnienie (0x350D = 1): poza [0x3129, 0x312A] (0,1-2,0 bar) przez 300 tikow = 30 s -> alarm 53 (mode 0, po ustapieniu rusza sam) [W emulacja r.96] ;
   kasowanie w pasmie [min + 0,2 ; maks - 0,2]
```

## 13. Paliwo [W] (`0x08064104`, obj 0x20022300)
```
zuzycie: zapas 0x3601 -= kg (min 0) ; licznik calkowity 0x3507 += kg ; licznik uzytkownika 0x2294 += kg [0x08064146]
co 1 s: zapas < 0x3603 (40) -> alarm 50 (info) ; zapas < 0x3604 (0 = wyl.) -> alarm 51 -> palnik stan 10
dosypywanie 0x2266 = 1: podajnik zasobnika ciagle 0x2260 s (30), licznik 0x2267, potem 0x2266 = 0 [0x08062B0C]
serwis: suma paliwa >= ostatnie + 0x3128 (1500 kg) -> alarm 160 ; >= ostatnie + 0x3127 (300 kg) -> alarm 161 [0x08068A68]
magazyn zewnetrzny: czujnik rezerwy (0x2FF w2 >= 2000) -> 151, gdy wlaczony ; nieudane napelnienia >= limit -> 150
```

### 13.1 Dodatkowy magazyn paliwa (0x3525 = 1) [W, runda 86]
```
poziom = 0x3601*100/0x3600
cisza = godzina_RTC in [0x3508, 0x3509)          # przez polnoc; od == do -> nigdy
if not pelny and not alarm(150):
    if cisza and not cisza_poprz and poziom < 80: start_napelniania()
    elif not cisza and poziom < 50:              start_napelniania()
cisza_poprz = cisza
while napelnianie:                                  # cykl 55 s, powtarzany
    silnik1 ON 5 s (rozbieg) ; silnik1 ON + silnik2 (0x3527 ON / 0x3528 OFF) przez 0x3520 ; silnik1 ON 0x3526 ; oba OFF 0x3521
    cykle += 1 ; if cykle >= 0x352B: stop ; alarm 150
pelny (wezel 0x7F TPDO2 0x2FF w1 < 2000): po 10 s stop napelniania ; po 60 s 0x3601 = 0x3600
wyjscia: 0x27F B0 0x02 silnik 1 (transporter), B0 0x04 silnik 2 (podajnik magazynu)
```

## 14. Alarmy [W] (`0x08025198` zgłoś, `0x08025104` kasuj, `0x0802516C` test)
```
tablica 20 wpisow (pierscien): {kod, aktywny, niepotwierdzony, czas RTC} ; zgloszenie tylko gdy brak aktywnego wpisu o tym kodzie
blokada palnika (stan 10): 4, 6, 51, 131, 139, 140, 201 (na drewnie 4, 6, 51, 201 NIE blokuja: cykl 10 -> 0 -> 1 co 1 s; trzyma tylko 140) ; mode 0: 1 (wraca sam), 2, 5, 53
alarm 36: krzywa CO liczy dalej z blednego odczytu (przerwa -34 C -> grzanie, zwarcie 150 C -> lato) - w zamienniku przyjac wartosc zastepcza [W emulacja r.99]
potwierdzenie [W emulacja r.96: 2, 4, 51, 53, 140, 201; reszta W kod]:
  GUI ustawia bit 18 wpisu ; menedzer 0x08024E6C zeruje bity 17 (niepotwierdzony) i 18 i zapisuje czas ;
  dla kodow z tablicy 0x08025230 (130, 200, 139, 140, 131, 161, 160, 52, 204, 80..83) kasuje tez sam alarm
  rusza dopiero PO POTWIERDZENIU: 2, 4, 5, 6, 131, 139, 140, 201 ; rusza SAM po ustapieniu przyczyny: 51, 53, 110
  1 -> mode 0 obserwowane, mechanizm przez odczyt czujnika [S] ; 110 -> stan 0
informacyjne: 50, 52, 160, 161, 203, 250-254
czujnik w zwarciu (raw 0) najpierw daje alarm "przegrzania" (2/6), po 20-30 s alarm czujnika (1/4/30)
```
Pełna tabela: `ALARMY.md` „Tabela zbiorcza”.

## 15. Wyjścia [W] (RPDO do modułów; moduł IO BIG to „głupie” I/O)
| ramka | bajt/bit | wyjście |
|---|---|---|
| 0x256 | B0 0x02 / 0x04 / 0x08 / 0x10 / 0x20 / 0x40 | pompa CO1 / mieszacz CO1 cieplej / zimniej / pompa CWU (bufor nie ma wyjscia, §11) / pompa kotła / mieszacz CO2 cieplej |
| 0x256 | B1 0x02 / 0x04 / 0x08 / 0x10 / 0x20 | mieszacz CO2 zimniej / pompa CO2 / ruszt kier. 2 / ruszt kier. 1 / zapalarka |
| 0x356 | B0–1, B2 0x01 | triak dmuchawy (opóźnienie), podajnik palnika |
| 0x456 | B0 0x01, B2–3 | podajnik zasobnika, wentylator spalin (triak) |
| 0x556 | B0–1 | PWM dmuchawy (%·1024/100) |
| 0x201 | B2–3 | dmuchawa %·36 (węzeł 1) |
| 0x240 | B0 0x08 / 0x20 | mieszacz CO3 / CO4 |
| 0x340 B2 0x01, 0x440 B0 0x01 | | pompa CO3, pompa CO4 |
| 0x445 | B2 0x01 | pompa solarna |
| 0x27E | B0 0x02 / 0x04 | czyszczenie wymiennika / cyrkulacja CWU |
| 0x27F | B0 0x02 / 0x04 | magazyn zewnętrzny, silnik 1 / 2 |
Okresy, ramki stałe i zasada „przy zmianie natychmiast”: PROTOKOL_CAN §4.
Testy serwisowe (parametry „… test”): 1 = wymuś OFF, 2 = wymuś ON; działają tylko przy obecnym module wykonawczym.

---

## 16. Szkielet zamiennika (kolejność wywołań co 100 ms)
```
loop co 100 ms:
    can_rx_dispatch()                    # sec. 1
    modules_supervise()                  # alarmy 100-110
    inputs_update()                      # NTC + filtr, status czujnikow
    alarms_sensors()                     # 1,3,4,30,31,32,36,40-42,20+n,24+n
    boiler_mode()                        # sec. 2 (co przebieg)
    power_regulator()                    # sec. 4 (co 60 s)
    burner_fsm()                         # sec. 3, 5, 6
    solar(); dhw(); for n: ch_circuit(n) # sec. 10, 9, 8
    buffer(); outdoor(); exchanger_clean(); fuel(); cascade()   # sec. 11-13
    pumps_mixers_update()                # sec. 7
    outputs_send()                       # sec. 15 (RPDO), param_push
```
Otwarte punkty: `SPECYFIKACJA_ZAMIENNIKA.md` §10 (m.in. które z trzech sterowań dmuchawy jest fizycznie użyte w 180).

---

## 17. Uzupełnienia luk parametrów (runda 92)

Parametry czytane przez logikę, których nie było w SPEC/PSEUDO. Większość to **instancje** już opisanych obiegów (indeks n = 0..3). Pewność: [W] kod, [Ś] wniosek, [N] niepewne. Wpisy sprawdzone ponownie z kodem w rundzie 93.

| PID | Rola | Opis |
|---|---|---|
| `0x2016–2019`, `0x22A1–22A4`, `0x22C1–22C4`, `0x2301–2304`, `0x2166–2169`, `0x4001–4004`, `0x400C–400F` | wejścia/stany obiegu CO n (`0x0806E3C4`/`0x0806E834`) [W] | `0x2016+n` temperatura pokojowa (czujnik), `0x22A1+n` typ czujnika pokojowego, `0x22C1+n` kalibracja czujnika [°C], `0x2301+n` stan termostatu (§8), `0x2166+n` wynik temperatury obiegu (res), `0x4001+n` zmierzona temperatura zasilania obiegu, `0x400C+n` temperatura zasilania przy −10 °C (punkt krzywej §8). Logika identyczna dla n=0..3 (§8). |
| `0x22B9–22BC`, `0x216F` | stan mieszacza: CO1..CO4 / **powrotu kotła** (`0x08069460` zapis, `0x0806955E` odczyt) [W: adresy RAM] | `0x22B9+n` leży w obiekcie obiegu n (+0x76), `0x216F` w obiekcie kotła, czyli mieszacz powrotu (`0x216C..0x216E`; `0x216C` czyta `0x08068A68`, `0x08069158`). 0 = stoi, 1 = zimniej, 2 = cieplej (LOGIKA, testy mieszacza CO1). |
| `0x2278`, `0x311C`, `0x3749` | stany pomp CWU / solar / cyrkulacja (`0x0806967C`) [W] | te same sterowniki pomp co §7 (tryb wymuszenia +0x0C, dobieg, ćwiczenie po 12 h postoju); `0x2278` pompa CWU, `0x311C` pompa solarna, `0x3749` pompa cyrkulacji CWU. |
| `0x22D1–22D4`, `0x2214` | źródło ciepła obiegu n / CWU (konstruktor `0x08010E38`) [W] | **0 = kocioł, 1 = bufor**: obieg jest dopisywany (`0x08020CB4`) do listy odbiorników kotła (0x20020EDC) albo bufora (0x20022098). Czytane w konstruktorze, więc zmiana listy odbiorników działa **dopiero po restarcie**; `0x2214` czyta też na bieżąco `0x08071EEC`. |
| `0x350B` | numer profilu [W emulacja r.99: mapa `WARIANTY_MODULOW.md`] | konstruktor wybiera nim zestaw obiektów wejść/wyjść (wartości 1 i 2 mają osobne gałęzie, `0x08011034`), a `0x0802847C` włącza nim jeden z modułów, gdy `0x3500`=0 i `0x3501`=1. |
| `0x3500`, `0x3502` | typ modułu głównego / rozszerzenia CO (`0x0802847C`, konstruktor `0x08010E38`) [W]; pełna mapa wariantów: `WARIANTY_MODULOW.md` | wybór, które moduły CAN są włączone (pole +6 obiektów modułów) i do których modułów konstruktor podpina wejścia/wyjścia (`0x3500`: 0 i 1 mają osobne gałęzie). |
| `0x3519`, `0x351B`, `0x351C` | kaskada – stopień mocy (`0x08020530`, co 1 s) [W kod + emulacja, `docs/flow/cascade.json`] | tylko gdy bufor w ładowaniu ([bufor+0x68] = 1); inaczej stopień i liczniki = 0. **W górę:** energia < `0x3515` **lub** góra bufora < `0x2280` → `0x351B`++; gdy > 60·`0x3517` → stopień +1 (maks. = najwyższy z ustawionych poziomów `0x3511`…), oba liczniki 0. Gdy warunek ustaje, `0x351B` **zatrzymuje się, nie zeruje**. **W dół:** energia > `0x3516` **i** góra > `0x2280` → `0x351C`++; gdy > 60·`0x3518` → stopień −1 (min 1), liczniki 0; gdy warunek ustaje, `0x351C` = 0. Zmierzone co 62 s przy 1 min. |
| `0x2254`, `0x2288` | sterownik dmuchawy (`0x080258D8`/`0x08025A0A`) [Ś] | rozruch: przy starcie z 0 wyjście 100 % przez 20 tików, potem żądana moc; tryb testu (stan 1/2, licznik 3000 tików = 5 min) → wyjście = `0x2288` (Blower test power); flaga blokady (alarm dmuchawy) → 0; wynik mapowany tablicą charakterystyki (`0x2261–2265`, §6) lub liniowo; `0x2254` = wartość wyjściowa kanału. |
| `0x3522`, `0x3529`, `0x352A` | dodatkowy magazyn paliwa (`0x080756EE`/`0x0807423C`) [W, §13.1] | `0x3522` stan silnika podajnika magazynu (sterownik jak §7), `0x3529` czujnik rezerwy, `0x352A` jego stan; alarm 150 po 5 cyklach bez paliwa. |
| `0x3718`, `0x3719` | termin przeglądu (`0x08028768`) [W] | `0x3718` = następna data przeglądu (znacznik czasu), `0x3719` = potwierdzenie przeglądu. Alarm **52** (przegląd) zgłaszany, gdy termin minął **i** od potwierdzenia minęło > 14 dni (1 209 600 s); termin = 0 kasuje alarm. Potwierdzenie zapisuje bieżący czas. |
| `0x404C`, `0x404D`, `0x404E` | pamięć alarmów (`0x08024E6C`, `0x08024FBE`, `0x08024F98`) [W] | 20 rekordów po 12 B; `0x404D` = liczba rekordów z niezerowym polem +4 (czas zgłoszenia), `0x404C` = indeks następnego wpisu. `0x404E` = 1 albo wykryta niespójność pierścienia (`0x08024FBE`, sprawdzane co 10 tików) → wyzerowanie całości, `0x404C` = 1, `0x404D` = 0. |
| `0x3720` | uśrednianie temperatury zewnętrznej [h] (`0x080282A4`, §8.1) [Ś] | okres średniej dla lata/zimy (domyślnie 12 h). |
| `0x3747` | kalibracja czujnika zewnętrznego [dC] (`0x0806EA96`) [W] | dodawana do odczytu T_zewn przed uśrednianiem (§8.1). |
| `0x2164` | ważność prognozy pogody [min] (`0x0806EA62`) [W] | licznik zmniejszany o 1 co 600 wywołań (60 s) aż do 0; ustawiany zapisem z zewnątrz (parametr RW). Nie dotyczy czujnika radiowego. |
| `0x300D` | priorytet CWU (`0x08071DAA..DBA`) [W kod + emulacja] | flaga CWU+0xA = (ładowanie CWU ∧ `0x300D` = 1). Efekt zmierzony: gasną pompy CO1–CO4 (0x256 B0 0x02, B1 0x04, 0x340 B2, 0x440 B0; `tx_taint2_sdo/co4_all.json`). |
| `0x3120` | status solara (`0x08073798`) [Ś] | stan automatu solar (§10). |
| `0x3629` | typ licznika energii (konstruktor `0x08010F76`/`0x08010FAC`) [W: wybór obiektu; N: znaczenie] | 1 → inny obiekt wejścia (24 B) niż dla pozostałych wartości (44 B); działa po restarcie. |
| `0x3001` | start spalania drewna (`0x08028310`) [W] | gdy 1: jednorazowe wywołanie metody +8 obiektu palnika spod [kocioł+0x8C], potem flaga = 0. Metoda `0x08063F88` = przełącznik start/stop drewna: §3 „drewno” [W emulacja r.97]. |
| `0x0005` | żądanie ustawień domyślnych (`0x08028684`) [W] | gdy 1 przez 61 wywołań: flaga = 0 i `0x0004` (numer zestawu) wraca do kopii z obiektu konfiguracji (+0x1A ← +0x1C), czyli **niepotwierdzone żądanie wygasa**. Samo wgranie ustawień wykonuje inny kod (GUI). |
