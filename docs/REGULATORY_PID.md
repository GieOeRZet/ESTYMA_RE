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

Dwa zestawy nastaw (Kp/Ki/Kd oraz Kp2/Ki2/Kd2) – zestaw 1 poniżej zadanej (×5 przy uchybie ≥ 10 °C), zestaw 2 na zadanej i powyżej; „Pwr reg. speed” mnoży wszystkie nastawy [W kod `0x0806926C`, wzór niżej].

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

---

## Regulator PID mocy – odczyt z kodu i emulacji (runda 28, `tools/pid_probe.py`)
Struktura z kodu [W] niezależna od paliwa; liczby z emulacji tej rundy: **[Korekta rundy 87: harness pisał 10655 = 0x299F Burning type = 1 → pomiar na ścieżce DREWNA; pellet: runda 39–41 / 87.]** Pomiary pelletu: rundy 31+ (`pid_neg`, `pid_cap`, `pid_step` zapisują 10655 = 0 przed pomiarem).

**Struktura regulatora** (baza `r4 = 0x20020FEC`, funkcja kroku `0x0806926C..0x0806941C`) [W]:
| Offset | Znaczenie | PID |
|---|---|---|
| +6 / +7 | Min power / Max power | 0x2270 / 0x2271 |
| +8 / +0xA / +0xC | Kp / Ki / Kd (zestaw 1) | 0x227B / 0x227C / 0x227D |
| +0xE / +0x10 / +0x12 | Kp2 / Ki2 / Kd2 (zestaw 2) | 0x228A / 0x227E / 0x227F |
| +0x14 | Pwr reg. speed (mnożnik/okres) | 0x225A |
| +0x16 | wyjście: Power regulator [%] | 0x4006 |
| +0x18 | flaga włączenia regulatora | – |
| +0x1C / +0x20 | wskaźniki: wartość zadana / wartość mierzona (temperatura kotła, dC) | – |
| +0x24 | zadana po rampie | – |
| +0x2C | obiekt PID (biblioteka `0x080262B6` – ustaw nastawy, `0x08026310` – oblicz) | – |

**Algorytm** (wykonywany co 600 wywołań licznika globalnego; w emulacji przy tiku 100 ms ≈ co 60 s – `licznik mod 600 == 0`; nie wykonuje się, gdy flaga `+0x18 == 0`) [W/Ś]:
1. **Rampa zadanej:** `[+0x24]` zbliża się do zadanej `[+0x1C]` o 1 °C na krok (±1) – ogranicznik tempa zmian zadanej. 
2. **Uchyb** `e = 10·[+0x24] − PV` (dC), obcięty do ±100 (±10 °C). 
3. **Wybór nastaw:** 
   - `e ≥ 100` (kocioł ≥ 10 °C poniżej zadanej): zestaw 1 ze **wzmocnieniem ×5** (Kp, Ki, Kd mnożone przez 5,0) – agresywne dogrzewanie; 
   - `1 ≤ e < 100`: zestaw 1 bez mnożnika; 
   - `e ≤ 0` (powyżej zadanej, w tym ≤ −100): zestaw 2 (Kp2, Ki2, Kd2) – łagodzenie/zbijanie mocy. 
   Każde wzmocnienie jest skalowane przez „Pwr reg. speed” i stałe z puli literałów (dzielniki float). 
4. Wyjście regulatora `[+0x16]` (Power regulator %, PID 0x4006) = wynik `0x08026310(e)`, zapis `0x0806941A`. Kolejny użytkownik wyjścia: `boiler_main_tick` (PC `0x08068BEA/BFE/C24/C32`) – obcina je do `[Min power, Max power]` co tik. 
5. Poza tym wszystkie parametry regulatora są kopiowane przez ogólną funkcję synchronizacji parametrów (`0x08021664`, odczyt co tik – nie jest logiką sterowania).

**Obserwacja w emulacji** (pełny cykl, stan 5 „Modulacja”): `Power regulator` = **53 %** przy domyślnych nastawach i kotle powyżej zadanej (zestaw 2 aktywny), 16 zapisów wyjścia w ciągu symulowanych ~1000 s (≈ co 60 s). [W]

**Znaczenie dla sterownika zastępczego:** sterowanie mocą palnika = PID względem temperatury kotła (nie palnika), krok co 60 s, rampa zadanej 1 °C/min, dwa zestawy nastaw zależne od znaku uchybu, ×5 gdy kocioł ≥ 10 °C pod zadaną, obcięcie do Min/Max power; wynik mocy % trafia do dmuchawy (tabela 5 punktów „blower char.”) i do dawki paliwa (feeder rate). Uwaga: wcześniej opisana „średnia ważona 20 próbek (BO+0xF0)” to *wskaźnik mocy mierzonej z dozowania* (runda 7), a nie wyjście PID.

## Odpowiedź regulatora PID na uchyb (`tools/pid_step.py`, zadana 65 °C, stan 5, domyślne nastawy)

Temperatura kotła w emulatorze (odczyt PV) trzymana na stałych poziomach przez 240 s, wyjście 0x4006 odczytane co 60 s. Skala NTC emulatora jest niedokładna (wejście 80 °C daje odczyt 63,6 °C), więc interesuje nas charakter odpowiedzi. [W]

| Wejście → PV (°C) | Uchyb do 65 °C | Wyjście PID % co 60 s |
|---|---|---|
| 55 → 41,9 | +23,1 | 100 → 50 → 53 → 57 |
| 62 → 48,4 | +16,6 | 61 → 65 → 69 → 73 |
| 65 → 50,0 | +15,0 | 77 → 81 → 85 → 89 |
| 68 → 53,7 | +11,3 | 93 → 97 → 100 → 100 |
| 72 → 57,5 | +7,5 | 89 → 99 → 100 → 100 |
| 80 → 63,6 | +1,4 | 72 → 96 → 96 → 96 |
| 60 → 46,8 (po zejściu z góry) | +18,2 | 100 → 50 → 53 → 57 |
| 50 → 37,3 | +27,7 | 61 → 65 → 69 → 73 |

Wnioski [W co do obserwacji, Ś co do składowych]:
1. Przy stałym dodatnim uchybie wyjście **narasta liniowo o ≈ +4 % na krok (60 s)** – działa człon całkujący; wyjście jest obcinane do 100 %.
2. Skok uchybu (zmiana PV) daje **natychmiastowy impuls do 100 %** w pierwszym kroku (człon proporcjonalny ×5 przy uchybie ≥ 10 °C), który po następnym kroku **wraca do 50 % (Min power)** i ponownie narasta od 50 % – po wyjściu z nasycenia integrator jest przywracany do Min power (anty-windup do dolnej granicy).
3. Przy małym uchybie (+1,4 °C) wyjście stabilizuje się na **96 %** – prawdopodobnie przez to, że w emulacji PV pozostaje poniżej zadanej, a człon całkujący jest ograniczony; w prawdziwym kotle PV rośnie, więc regulator schodzi z mocy (zestaw 2).
4. Regulator ma stałą pracę w stanie 5; **brak odpowiedzi poniżej Min power**: wyjście nigdy nie spada poniżej 50 % w tym teście (nie badano uchybu ujemnego – PV w emulacji nie przekracza ≈ 79 °C przy zadanej 65 °C wymagałby wejścia ≈ 100 °C); gałąź ujemna odczytana z kodu, wzór niżej.

Pytania z tego miejsca zamknął „Dokładny wzór regulatora” (runda 29): zestaw 2, mnożnik speed i dzielnik 10000.

## Dokładny wzór regulatora (runda 29: biblioteka PID `0x080262B6` / `0x08026310`, stała `0x08069420 = 10000.0f`) [W]

**Postać prędkościowa (przyrostowa) PID:**
- `0x080262B6` (ustaw nastawy) przyjmuje (s0,s1,s2,s3,s4) = (Kp, Ki, Kd, wyjście_min, wyjście_max) i wylicza współczynniki: `a0 = Kp + Ki + Kd`, `a1 = −Kp − 2·Kd`, `a2 = Kd`; zeruje stan (`e₁`, `e₂`, wyjście) gdy ustawiono flagę resetu.
- `0x08026310` (krok): `u[k] = u[k−1] + a0·e[k] + a1·e[k−1] + a2·e[k−2]`, następnie **obcięcie `u` do `[min, max]`** (gdy flaga `+0x2C == 1`); obcięta wartość jest zapamiętana jako `u[k−1]` – tym samym anty‑windup: po nasyceniu integrator startuje od granicy (dlatego po skoku obserwowano powrót do Min power = 50 %).
- Równoważnie: `Δu = Kp·(e−e₁) + Ki·e + Kd·(e − 2e₁ + e₂)`.

**Skalowanie nastaw (funkcja `0x0806926C`):**
`Kp_eff = Kp_param · speed / 10000`, `Ki_eff = Ki_param · speed / 10000`, `Kd_eff = Kd_param · speed / 10000`, gdzie `speed` = „Pwr reg. speed” (0x225A, domyślnie 10). Dla uchybu ≥ 10 °C (zestaw 1, gałąź `0x08069362`) wszystkie trzy wzmocnienia ×5.

Wartości efektywne dla ustawień domyślnych (`speed=10`), uchyb `e` w dC (0,1 °C), krok co ≈ 60 s:
| Gałąź | Kp | Ki | Kd |
|---|---|---|---|
| e ≥ 100 (≥ 10 °C poniżej zadanej) – zestaw 1 ×5 | 0,30 | 0,040 | 2,0 |
| 1 ≤ e < 100 – zestaw 1 | 0,06 | 0,008 | 0,4 |
| e ≤ 0 (na zadanej/powyżej) – zestaw 2 | 0,15 | 0,040 | 1,4 |

Weryfikacja z pomiarem (`pid_step.py`): dla e obciętego do 100 człon całkujący daje `Ki·e = 0,04·100 = +4 %` na krok – dokładnie obserwowane „+4 % co 60 s”. Skok uchybu daje impuls `Kp·Δe + Kd·Δ²e` (kilkadziesiąt %), który wypycha wyjście do 100 %, a po powrocie `e` do stałej wartości wyjście zsuwa się do dolnej granicy (50 %) i znów narasta. [W]

Wymagania dla implementacji: regulator PID w postaci przyrostowej, okres 60 s, wyjście w % obcinane do [Min power, Max power], wejście = uchyb (10·zadana_po_rampie − PV[dC]) obcięty do ±100.

## Jak wyjście PID trafia do palnika (`boiler_main_tick`, `0x08068BD8..0x08068C3A`) [W co do przepływu, Ś co do nazw]

Obiekt kotła `0x20020ED4`: `+0x11E` = Min power, `+0x11F` = Max power, `+0x130` = Power regulator % (0x20021002 – wyjście PID, s16). Przepływ co tik:
1. Kolektor odbiorników (`0x08020CD2`) zwraca sumę zapotrzebowania mocy `P_odb` (bajt `sp+5`, suma żądań odbiorników ≤ 100 %). Gdy `P_odb < Max power`, kolektor jest wołany ponownie z listą odbiorników (odświeżenie).
2. **Pułap mocy** `cap = max(P_odb, Min power)` (nie schodzi poniżej Min power).
3. Wybór trybu: 
   - gdy flaga trybu testowego/ręcznego `[r7]==1`: pułap = Max power, moc = wartość ręczna `[r7+4]/10`; 
   - gdy tryb wyboru źródła zadanej `[sb+8]` jest różny od 0 i 2: pułap = Max power; 
   - w trybach 0 i 2 (normalna praca) pułap = `max(P_odb, Min power)`.
4. Wołana jest metoda palnika (vtable `+4`) z argumentami: **moc = wyjście PID (`+0x130`)**, **pułap = cap**. Palnik przycina moc do pułapu.

Wniosek: regulator PID mocy wylicza moc od uchybu temperatury kotła (50–100 % w pracy), ale **faktyczna moc palnika nie przekracza sumy mocy żądanych przez odbiorniki** (z dolnym ograniczeniem Min power); stąd w emulacji bez odbiorników moc zostaje na Min power. Parametr „Virt. consumer maximal power” (0x300F, 100 %) ustala moc odbiornika wirtualnego (podstawowe zapotrzebowanie), które pozwala PID osiągać pełny zakres.

## Dmuchawa w fazach palnika (runda 30, `tools/blower_probe.py`) [W – drewno]
 **[Korekta rundy 87: harness pisał 10655 = 0x299F Burning type = 1 → pomiar na ścieżce DREWNA; pellet: runda 39–41 / 87.]** Pellet: stan 1 = 0x2289 (30 %), stan 2 = 0x3704 (40 %), stan 6 = 0x300C (50 %).

Zapisy „Blower power [%]” (0x4007, RAM `0x20020C9A`) w pełnym cyklu zimnego startu:
| Stan | Moc dmuchawy | Miejsce zapisu | Źródło wartości |
|---|---|---|---|
| 1 Rozpalanie (≈ 600 s) | **20 %** | `0x0806323A` | 0x3005 „Fireup blower power on wood” (20) – ten sam zapis co dla pelletu; 0x2289 „Blower power during fire up” = 30 nie zadziałał w stanie 1 |
| 2 Rozżarzanie | **30 %** | `0x0806308A` | 0x3006 „Incandescing blower power on wood” (30) / 0x2289 (30) – rozdzielone później: drewno `0x3006`, pellet `0x2289` (PSEUDOKOD §3) |
| wygaszanie (przejście 5→8→0, 45 zapisów) | **50 %** | `0x0806373A` | 0x300C „Blower power in burning off” (50) |
| reset do 0 | 0 % | `0x08063CD0` | zatrzymanie |

- Tabele „blower char. 1–5” (0x2261–0x2265) i „exh. fan char.” **nie są czytane w stanach 1–2** (jedynym czytnikiem poza ogólną synchronizacją parametrów `0x08021664` nie było żadnego kodu sterującego) – charakterystyka mocy→dmuchawa dotyczy wyłącznie modulacji (stan 5). [W]
- Obroty dmuchawy (0x299C) = 0 w całym cyklu – dmuchawa sterowana jest z modułu CAN, panel nie widzi obrotów (brak tachometru w emulacji). [W]
- Wyjście PID i moc mierzona: w stanach 1–2 `PID%` = 0 (regulator wyłączony, flaga `+0x18` = 0, włącza się w stanie 5 – `0x08069264`), `moc` (16389) = 30 stała (bufor ustawiony na 30 w stanach 1–2, runda 7). [W]

## Runda 31 – weryfikacja modelu PID, moc → dmuchawa, korekta „pułapu” (`pid_neg.py`, `pid_cap.py`)

**1. Model PID potwierdzony liczbowo [W].** W teście `pid_neg` (nastawa zadanej 45 °C została odrzucona – zakres 0x2003 to 60–80, zadana pozostała 65 °C) skok z PV = 55,5 na 63,6 °C (e: 95 → 14 dC, zestaw 1 bez ×5): 
- krok 1: `Δu = Kp·(14−95) + Ki·14 + Kd·(14−2·95+95) = 0,06·(−81) + 0,008·14 + 0,4·(−81) ≈ −37` → wyjście obcięte do dołu: **50 %** (obserwowane 50); 
- krok 2: `e=14, e₁=14, e₂=95`: `Kd·(14−28+95) = +32,4` → **82 %** (obserwowane 82); 
- dalej stałe 82 (`Ki·14 = 0,11 %`/krok – poniżej rozdzielczości). 
Skoki 100 → 50 → +4/krok przy e ≥ 100 zgadzają się z tym samym wzorem (runda 29). Wniosek: wzór `u += a0·e + a1·e₁ + a2·e₂`, gałęzie nastaw i obcięcie do [Min, Max] są odtworzone dokładnie. Zerwanie członu różniczkującego daje charakterystyczny „impuls i odbicie” po zmianie uchybu.

**2. Moc palnika dąży do wyjścia PID z ograniczeniem tempa [W].** W teście `pid_cap` (odbiornik wirtualny 0x300F = 30) wyjście PID skakało 50…100 %, natomiast „moc” (16389) rosła płynnie: 29 → 34 → 43 → 50 → 52 → 56 → 64 % (≈ +5…9 % na 60 s) – to rampa mocy (parametr „Pwr reg. speed”/ogranicznik), nie skok. 

**3. Przeliczenie mocy na dmuchawę (stan 5) [W – dopasowanie do 7 punktów].** Obserwowane pary (moc %, dmuchawa %): (29, 32), (34, 33), (43, 35), (50, 37), (56, 39), (64, 41). Dopasowuje się **interpolacja liniowa tabeli „blower char. 1–5” (30, 35, 40, 47, 55 %) rozpiętej na poziomach mocy 20 / 40 / 60 / 80 / 100 %**: np. 29 % → 30 + 5·(9/20) = 32,2; 43 % → 35,8; 50 % → 37,5; 64 % → 41,4. Pasuje do wszystkich punktów (±1 %). Poniżej 20 % – wartość pierwszego punktu (30 %) [Ś]. 

**4. KOREKTA wcześniejszego „pułapu mocy z odbiorników”.** Przy odbiorniku wirtualnym 30 % moc rosła do 64 %, więc **pułap = suma żądań odbiorników NIE obowiązuje w tej postaci** – w teście moc nie była ograniczona do 30 %. Argumenty `0x0806C3A` (PID, cap) przekazywane do palnika mają inne znaczenie niż opisano w rundzie 30; **[Zamknięte r.99]** `cap` ogranicza moc w `0x08063E48`, ale tylko w programie kotła 0 i 2; tamten test szedł w programie 3, gdzie pułapem jest Max power, stąd 64 % (PSEUDOKOD §4). Wcześniejsze zdanie „faktyczna moc palnika nie przekracza sumy mocy żądanych przez odbiorniki” należy uznać za **niepotwierdzone**.

## Runda 32 – funkcja ustawienia mocy palnika (`0x08063E48`, vtable palnika +4; `tools/cap_probe.py`) [W]

`SetPower(BO, r1 = wyjście PID, r2 = Min power, r3 = pułap)`: `p = r1; jeśli p < Min → p = Min; w przeciwnym razie jeśli p > pułap → p = pułap; BO+0x276 = p` (u16). Czyli **zadana moc palnika `BO+0x276` = clamp(PID, Min power, pułap)**.

Pomiar (stan 5, uchyb dodatni, odbiornik wirtualny 0x300F = 0 / 30 / 100 – wyniki identyczne): wywołania (PID, Min, pułap) = (50, 50, **100**) ×1200, (51, 50, 100) ×674, (0, 50, 100) ×526; `BO+0x276 = 51`, „moc” (16389) = 46. 
- **Pułap = 100 (Max power) niezależnie od odbiornika wirtualnego** – ostatecznie koryguje wcześniejsze podejrzenie: w tej konfiguracji (tryb wyboru źródła różny od 0/2 lub zapotrzebowanie odbiorników ≥ Min) pułap nie ogranicza mocy. Sumowanie mocy odbiorników jako pułapu **nie wystąpiło** [W]. 
- Gdy regulator PID nie jest aktywny, wywołanie ma `PID = 0` → wynik = Min power (50). 
- „Moc” (16389, średnia z dozowania) dąży do `BO+0x276` z opóźnieniem (rampa), nie jest wartością zadaną.

**Wniosek końcowy dla sterownika zastępczego:** `zadana_moc = clamp(PID, Min, Max)` (pułap odbiorników = Max power w typowej konfiguracji); PID liczony co 60 s w stanie 5; dmuchawa = interpolacja tabeli po faktycznej mocy (rampa), nie po wyjściu PID.

## Runda 33 – od mocy zadanej do dozowania paliwa (modulacja, `0x0806391C..0x08063B3A`) [W co do przepływu, Ś co do nazw]

Funkcja modulacji (`enter5` / pętla stanu 5; `r8 = BO`, `sb = BO+0x270`, `r4 = BO+0xEE`):
1. **Zadana moc** `BO+0x276` (z `SetPower`, runda 32).
2. **Limiter przyrostu** (co 10 tików palnika ≈ 1 s, `0x080639A0..0x080639C0`): niech `m = BO+0xF0` (moc mierzona/wygładzona). Jeśli `m − zadana ≥ 21` → `BO+0xEE = 0` (nagłe zdjęcie mocy – hamowanie po przekroczeniu); w przeciwnym razie jeśli `m + 30 < zadana` → `BO+0xEE = m + 30` (maks. wzrost **+30 punktów na sekundę** ponad moc bieżącą); inaczej `BO+0xEE = zadana`. 
3. **Czas pracy podajnika** (`0x08063A18`): `t₁ = BO+0xEE · BO+0xFA / 100` (BO+0xFA = kalibracja podajnika – „Feeder rate 0x2272” w przeliczeniu), porównane z długością cyklu `[BO+0x270]`: czas włączenia = `t₁`, czas przerwy = `max(0, cykl − t₁)`; gdy `[BO+0x280] == 1` (blokada) oba zerowane. Wynik trafia do pierwszego wyjścia czasowego (`BO+0x10`: `+2` = czas ON, `+6` = czas OFF, `+0x12` = 1 odświeżenie). 
4. **Drugie wyjście czasowe** (`BO+0x30`; prawdopodobnie dmuchawa/drugi podajnik): `t₂ = t₁ · BO+0x114 / 100`-podobne skalowanie stałą `0xA3D70A3E` (÷100·…), ON = `t₂`, OFF = `max(0, cykl − t₂)`. 
5. **Watchdog płomienia w modulacji** (`0x08063AB8`): licznik `BO+0x15C` rośnie, gdy obydwa czujniki/wejścia obecności płomienia (`[BO+0x1AC]`, `[BO+0x1B4]`) zgłaszają brak; po **3001 tikach (≈ 5 min)** → flaga `BO+0x15A` = 1 i alarm **140** (`0x8C`, jeśli `[BO+0x1E4]==0`), reset stanu `BO+0x269 = 0`. Licznik zerowany, gdy płomień wykryty. (To trzecie miejsce alarmu 140 z `ALARMY.md`; próg 5 min w stanie 5 vs 30 min w stanie 2.)

Wniosek dla sterownika zastępczego: dozowanie = cykl stały `[BO+0x270]` (przy domyślnej konfiguracji), czas podawania `= moc% · kalibracja / 100`; zmiany mocy ograniczone do +30 %/s w górę i nagłego zdjęcia (→ 0) przy przekroczeniu o ≥ 21 %.

## Runda 34 – weryfikacja dozowania i watchdoga płomienia w emulacji (`tools/dose_probe.py`) [W]

Stan 5, domyślna konfiguracja: `BO+0x270` (cykl) = **200** tików palnika (20 s), `BO+0xFA` = **30**, `BO+0x114` = **400**.
- `EE = zadana` (50–54 %); `ON1 = EE·FA/100 = 50·30/100 = 15`, `OFF1 = 200 − 15 = 185`; `ON2 = ON1·BO+0x114/100 = 15·400/100 = 60`, `OFF2 = 140` – **zgodne co do jednostki ze wzorem z rundy 33** (przy EE = 54: ON1 = 16, ON2 = 64 ✓). 
- Zmiana „Feeder rate” 0x2272 (130 → 300) **nie zmienia** `BO+0xFA` ani czasów – `BO+0xFA` pochodzi z innego źródła (kalibracja wydajności, runda 7: `BO+0x270/0x274/0xFA`), a 0x2272 działa gdzie indziej (np. przeliczenie kg/h) [Ś]. 
- Moc mierzona `F0` dochodzi do zadanej bardzo wolno (30 → 50 w ≈ 360 s – to wygładzanie 20-próbkowe, nie limiter +30/s; limiter w praktyce nie hamuje, bo różnica `zadana − F0` ≤ 30). 
- **Watchdog płomienia w stanie 5 – potwierdzony:** po odcięciu płomienia (jasność 4500) licznik `BO+0x15C` rośnie o 10 na sekundę, w 60 s = 198, w 330 s = 2898, po ≈ 300 s od utraty płomienia osiąga **3001** → `BO+0x15A = 1`, **stan palnika = 10 (Alarm)**, wszystkie wyjścia czasowe (`ON1/OFF1/ON2/OFF2`) zerowane. Alarm 140 powstaje tu z ≈ 5 min opóźnieniem (nie 30 min jak w stanie 2). 

Poprawka do wzoru: czas włączenia podajnika w ticach 100 ms = `EE%·FA/100` w cyklu 20 s (np. 50 % → 1,5 s podawania co 20 s przy FA = 30). 

## Runda 35 – korekta nazw: pola dozowania to parametry użytkownika [W]

Mapowanie `BO+offset → RAM parametru` (BO = `0x20020C4C`, `parametry.csv`):
| Pole BO | Parametr | Wartość domyślna | Rola w dozowaniu |
|---|---|---|---|
| `+0xF0` | **0x4005 Burner power [%]** | 0 | moc palnika mierzona/wygładzona (to „moc” z rund 7/31; PID 16389 = 0x4005) |
| `+0xFA` | **0x2257 Max Feeding [s]** | 30 | współczynnik czasu podawania: `ON₁ = moc%·MaxFeeding/100` (w jednostkach 0,1 s: 50 % → 15 → 1,5 s) |
| `+0x114` | **0x370B Burner feeder % of stor. feeder** | 400 | drugie wyjście (podajnik zasobnika/magazynu) = `ON₁ · 400 / 100` = 4× dłużej niż podajnik palnika |
| `+0x270/0x272/0x274` | **0x3700 Storage feeder period [s]** | 20 | okres cyklu (20 s = 200 tików po 0,1 s) |
| `+0x118` | 0x2253 Burner igniter | 0 | wyjście zapalarki (stan) |
| `+0x1C4` | 0x299F Burning type | 0 | żądanie pracy (10655) |
| `+0x276` | – (zadana moc po `SetPower`) | – | |

Zatem „kalibracja podajnika” z rund 7/33/34 to **parametr użytkownika 0x2257 „Max Feeding”**, a nie `Feeder rate` (0x2272, który służy do przeliczeń zużycia kg/h; zmiana 130 → 300 nie wpłynęła na czasy – test rundy 34). 
Skutek: **dozowanie jest w pełni parametryczne**: `ON_zasobnik = P% · 0x2257 / 100`, `ON_palnik = ON_zasobnik · 0x370B / 100` (nazwy poprawione w r.96, zmierzone 15 i 60 tików), okres = 0x3700. W trybie pelletu przy 100 % mocy: 30 jednostek (3 s) co 20 s – dla stanu 1/2 wartości wynikają z innych parametrów (np. „Pellet predose” 0x2256 = 15 s, „Fireup…”).

## Odpowiedź PID przy uchybie ujemnym (runda 50) [W emulacja]
Test `HOFF=20 TMAX=90 TSTEP=100 tools/pellet_cycle.py 450 900 2000` (zestaw 10; histereza wył. 0x2291=20, żeby palnik nie gasił; w t=900 skok PV do ≈70 °C, zadana 65 → e<0, gałąź zestawu 2):
- skok PV wywołuje przejściowy „kopniak” pochodnej: wyjście 0x4006 69 → 50 → **100** (w ciągu 2 kroków), po czym
- wyjście **maleje liniowo ≈ −3…−4 %/min** (98, 94, 91, 88 … 61 w 11 min), a moc zmierzona (wygładzona, limiter przyrostu +30/10 tików) idzie za nim z opóźnieniem (92 % → 69 %), dmuchawa 51 → 43 % wg tabeli charakterystyki.
- Brak gwałtownego zejścia do Min power – regulator jest wolny (krok 60 s); w zamienniku nie wolno dodawać szybszej reakcji bez zmiany zachowania.
Zamknięcie otwartego punktu „uchyb ujemny”.

## Wpływ „Pwr reg. speed” (0x225A) (runda 51) [W emulacja]
`SETP=0x225A=N tools/pellet_cycle.py 450 -1 1300`, stały uchyb (T=30, zadana 65), nachylenie wyjścia PID po wejściu w modulację: speed **10** → +4 %/min (50→93 % w ≈11 min), speed **5** → ≈+2 %/min (53→71 w 9 min) – **proporcjonalne do speed** (zgodnie ze wzorem `gain = param·speed/10000`). Wartość 1 dała zachowanie jak 10 (zapis zapewne odrzucony/clamp – dolny zakres 0x225A nie ustalony, [N]). Speed działa jak globalny mnożnik wszystkich wzmocnień Kp/Ki/Kd, więc skaluje prędkość regulacji, nie jej kształt.
