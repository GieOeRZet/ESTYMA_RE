# Analiza funkcji (pseudokod odtworzony z dezasemblacji)
Metoda: `tools/annot.py <adres>` (dezasemblacja + parametry odczytane/zapisane w emulacji), `tools/structmap.py` (nazwy pól struktury z rejestru parametrów). Pewność: [W] – wynika wprost z kodu/emulacji, [Ś] – interpretacja średniej pewności, [N] – hipoteza.
Uwaga: w rejestrze (`parametry.csv`) kolumna `min` bywa śmieciem (wskaźnik/tag zamiast wartości) – dla takich parametrów zakres min trzeba ustalać z kodu setera.

## Biblioteka pomocnicza
| Adres | Funkcja | Pewność |
|---|---|---|
| `0x080252D6` | `map(x, in_lo, in_hi, out_lo, out_hi, noclamp)` – interpolacja liniowa: `out_lo + (x-in_lo)*(out_hi-out_lo)/(in_hi-in_lo)`; przy `noclamp==0` ogranicza x do przedziału wejściowego (arg `out_hi` i `noclamp` na stosie) | [W] |
| `0x08025104 / 0x08025198 / 0x0802516C` | alarmy: ustaw / skasuj / testuj bit alarmu o numerze r1 w obiekcie alarmów (`[0x20024794+0xC]`) | [Ś] |
| `0x08069710` | zwraca wskaźnik struktury czasu (0x20024880) | [W] |
| `0x08069714(tablica_harmonogramu)` | odczyt RTC (0x08028F18 czas, 0x08028FF8 data), dzień tygodnia = (dzień mod 7); zwraca czy bieżąca godzina jest „aktywna” w harmonogramie | [Ś] |
| `0x0806955A / 0x08069554` | ustawienie stanu wyjścia (pompa/mieszacz, obj+0x48); działanie wyjść zmierzone: PROTOKOL_CAN §7c | [Ś] |
| globalna struktura `0x20024794` | `[+0]` s16 temp. zewnętrzna [dC], `[+2]` temp. odczytana z czujnika pokojowego, `[+4]` obiekt, `[+8]` obiekt konfiguracji (`+0xF` = „Heating configuration” 0x2105 = liczba obiegów CO), `[+0xC]` obiekt alarmów | [Ś] |

## Obieg CO (grzewczy) – `0x0806E3C4` (obiekt per obieg; wywoływany co tick zadania)
Pola struktury (`r7 = obj+0x78`, `r5 = obj+6`, `r4 = obj+0x98`), nazwy z rejestru:
`+0 CH comf temp set(0x2032) +2 CH eco temp set(0x2048) +4 CH res(0x2166) +6 Room temp hysteresis(0x22BD) +8 CH temp calc(0x22AD) +A CH program(0x2064) +B CH thermostat state(0x2301) +C Room sensor cal(0x22C1) +E CH room set temp adjustment(0x2305) +10 Room temp sensor type(0x22A1) +11 CH sensor use(0x22A5) +12 CH mode(0x2142) +13 Tch set manual(0x2146) +16 CH temp for -20C(0x22C5) +17 …-10C(0x400C) +18 …0C(0x22C9) +19 …+10C(0x22CD, w firmware błędnie nazwany „-20C”) +1A CH max temp(0x22D5) +1B CH correction factor(0x22D9) +1E CH temp lowering(0x22E5) +1F Min CH temp for pump(0x22E9) +21 Permament pump(0x22F1)`.

Pseudokod [W dla struktury, Ś dla znaczenia):
```
if circuit_index >= HeatingConfiguration: wyzeruj wyjścia; return
# 1. zadana temperatura pokojowa CH res [dC]  (70 = 7,0 °C = tryb przeciwzamrożeniowy/OFF)
switch CH_program:                      # tbb @0x806E3EE
  0: res = 70                           # wyłączony / ochrona
  1: res = eco_set
  2: res = schedule_active(obj+0xBC) ? comf_set : eco_set   # program czasowy (RTC)
  3: res = comf_set
if adjustment == -100: res = 70 elif res != 70: res += adjustment     # 0x2305
# 2. histereza termostatu pokojowego (flaga obj+0x9E)
if room_temp >= res:               flag_satisfied = 1
if res - hysteresis >= room_temp:  flag_satisfied = 0
# 3. temperatura zasilania CH temp calc [C] (0x22AD)
if CH_mode == 0: calc = Tch_set_manual
else:   # krzywa grzewcza (pogodowa), 3 odcinki
   x = T_out - res + 200   (gdy czujnik pokojowy typ 0 lub 4: x = T_out)     # [dC]
   if x >= 0:      calc = map(x, 0,100, T0*10, T+10*10 ,noclamp=1)/10         # 0..+10 °C: z "CH temp for 0C" do "…+10C"
   elif x >= -100: calc = map(x, 0,-100, T0*10, T-10*10, 1)/10                # -10..0 °C
   else:           calc = map(x, -100,-200, T-10*10, T-20*10, 1)/10           # -20..-10 °C
   # korekta od temp. pokojowej (gdy jest czujnik): ± (room - res) * CorrectionFactor / 10
   if room < res: calc += (res-room)*factor/10   # chłodniej niż zadana -> woda cieplejsza [W emulacja r.99, kod 0x0806E5A8..E5EA]
   if room > res: calc -= (room-res)*factor/10   # od room >= res do room <= res - 0x22BD dochodzi jeszcze obniżenie 0x22E5
# 4. obniżenie nocne: gdy program 2 i harmonogram nieaktywny albo program 0/eco: calc -= CH_temp_lowering (0x22E5)
# 5. limity: calc = clamp(calc, 0, CH_max_temp(0x22D5)); jeśli res == 70: calc = 7
# 6. tryb ograniczania zużycia energii (0x22F9): licznik/zmniejszanie calc o 'lowering' (rampa +1 co ~600 ticków)
# 7. CH needed temp (0x22F5) = calc + CH delta source (0x22B1)
# 8. pompa obiegu: histereza względem "Min CH temp for pump"(0x22E9): pompa ON gdy calc > min lub Permanent pump
# 9. błędy czujnika pokojowego -> alarmy 0x14+n/0x18+n/0x50+n, awaryjnie calc = min(Tch_set_manual, CH_max)
```
Parametry krzywej (domyślne z rejestru): −20 °C → 55, −10 °C → 50, 0 °C → 45, +10 °C → 30 [°C], max 70, współczynnik korekty 6, obniżenie 5, min dla pompy 20.
**Weryfikacja numeryczna [W]** (`tools/ch_curve.py`, `docs/ch_curve_raw.json`): przy CH mode=1, program=3, brak czujnika pokojowego, temperatura zewnętrzna −15,1 °C → `CH temp calc`=52, −20,6 °C → 55, −23,4 °C → 56, a `CH needed temp`(0x22F5) = calc + 10 (CH delta source 0x22B1). Wzór dla x < −10 °C: `T(-10)*10 + (x+100)*(T(-20)-T(-10))*10/(-100)` zgodny z wartościami (50→55 °C).
Kierunek korekty pokojowej i tryb oszczędzania `0x22F9` potwierdzone w emulatorze (runda 99): PSEUDOKOD §8.

## Funkcja pokojowa – `0x0806E834` (odczyt czujników temperatury pokojowej)
Dla każdego obiegu: typ czujnika `Room temp sensor type` (0x22A1..): 1,2,5 = czujnik z modułu VideRoom/CAN (wywołanie wirtualne `obj+0x14+4`), 3 = czujnik radiowy (`0x0801FF24`), 4 = styk termostatu (stan bitu), 0 = brak. `Room measured temp` (0x2016..) = odczyt + `Room sensor cal` (0x22C1..). Brak odpowiedzi → alarm (bity `0x14+n`, `0x18+n`) [Ś].

## Pass Ghidra #2 – sterowniki wyjść siłowych (pompy/mieszacze) (pewność: S, z dekompilacji, bez weryfikacji sprzętowej)
- **Sterownik pompy z zabezpieczeniem min. czasu pracy/przerwy `0x0806967C`**: obiekt (param_1): `+0x8` wskaźnik do wyjścia (obiekt z vtbl+8 = setter), `+0xC` wymuszenie (1=wymuś WYŁ, 2=wymuś ZAŁ, inaczej wg żądania `+0xD`/stanu poprzedniego `+0x15`), `+0x6` wynikowy stan wyjścia, `+0x10` licznik odliczający po wyłączeniu do progu (literał `DAT_0806970C`, do zweryfikowania dokładnej wartości – prawdopodobnie czas gwarancji/histereza przed ponownym załączeniem), `+0x14` licznik narastający do 0x32 (50) przy włączonym - prawdopodobnie limit czasu pracy ciągłej/`timeout potwierdzenia przepływu`. Ustawianie żądania: `0x080696C6(obj,val)` → `obj+0xD=val`.
- **Sterownik zaworu mieszającego 3-drogowego `0x08069428`**: steruje dwoma parami wyjść (`+0x8`/`+0x10` = OTWÓRZ, `+0xC`/`+0x14` = ZAMKNIJ – pary bo niektóre moduły mają podwójne wyjście np. dla kaskady/dwóch siłowników), kierunek `+0x2E` (1=otwórz, 2=zamknij, inaczej stop i aktualizacja stanu pośredniego poprzez obiekt wyjścia analogowego z vtbl+8). Takty pracy liczone w `+0x23`(do 10 = krok), `+0x24` (do 600 = pełny cykl – prawdopodobnie `Mixing valve time [s]` param 0x xxxx przeliczony na 0,1 s), `+0x20`/`+0x21` liczniki 10 (1 s) przy zmianie stanu krańcowego.
- Wniosek ogólny: te same "niskopoziomowe" sterowniki (pompa z guardem, zawór 3-drogowy) są reużywane dla wszystkich obiegów (CO1-4, CWU, bufor, kaskada, CWU cyrkulacja) – różnią się tylko parametrami (histereza, czas zaworu) powiązanymi z param ID per obieg (np. `Mixing valve time [s]` 0x…, `Delta temperature pump on` 0x…).
- Do zweryfikowania: dokładna wartość `DAT_0806970C` (literał z puli stałych) i jednostka licznika 0x32 w `0806967C`.

## Pass Ghidra #2 – obieg CWU (pewność: S)
- `0x08071D38` – tyk obiegu CWU: aktywny tylko gdy moduł źródła gotowy (`*(mod+0x10)!=0`) i obieg CWU włączony (`param+0x68==1`); woła `0x08071E30` (prawdopodobnie odczyt/kontrola czujnika CWU), `0x08071E76`, `0x08071EEC`, `0x08072004` (regulacja – histereza załącz/wyłącz, podobnie jak krzywa CO w `0806E3C4`), potem co 10 ticków (sprawdzenie `tick%10==0` na globalnym liczniku `_DAT_080720F8`) obsługuje cyrkulację (`0x08072066`, pola `+0x59/+0x5A`). Na końcu woła generyczny sterownik pompy `080696C6(param_1+0x24, żądanie)` – **potwierdza, że pompa CWU używa tego samego sterownika co pompy CO**.

## Pass Ghidra #2 – obieg solarny `0x08073798` (pewność: S)
Reguluje pompę solarną na podstawie: temp. kolektora (`+0x3E`), temp. zasobnika/bufora (`+0x3C`), progi delta załącz/wyłącz (`+0x4C`/`+0x4D`, w °C×10 – par. `Delta switch on/off [°C]`), próg przegrzania zasobnika (`+0x50` – `Max water temp.[°C]`), próg przegrzania kolektora (`+0x52` – `Max solar temp.(alarm)[°C]`), próg zamarzania (`+0x54` – `Min solar temp.(alarm)[°C]`). Koduje stan w bajcie (`0`=wył,`1`=zał normalnie,`3`=zamarzanie,`4`=przegrzanie zasobnika,`5`=przegrzanie kolektora,`7`=hister. pomiędzy). Gdy pompa aktywna i temp. kolektora ≥ próg przepływu (`+0x40`), liczy moc cieplną: `moc ∝ przepływ(+0x4E) × ciepło_właściwe(+0x4A) × (T_kolektor−T_próg) × 6` (parametry: `Flow [l/min]`, `Liquid specific heat [kJ/(kg*K)]`) i zapisuje do `+0x48` (energia/moc wyświetlana w INFO). Steruje pompą generycznym sterownikiem `0x080696C6(param_1+0x24,…)` – **ta sama rodzina sterowników pomp co CO/CWU**.
**Korekta (runda 81/83):** kolejność i znaczenie są inne: `+0x3C` = T1 kolektor (0x2109), `+0x3E` = T2 zasobnik (0x2102), `+0x40` = T3 powrót; statusy 0 wył., 1 ładowanie, 3 mróz, **4 przegrzanie kolektora**, **5 zasobnik nagrzany**, 7 schładzanie zasobnika; moc = (T1 − T3)·przepływ·c/60 [W]. Szczegóły: LOGIKA_PALNIKA.md runda 81.

## Korekta: mechanizm alarmów (pewność: S)
Weryfikacja kodu pokazała, że wcześniejsze nazwy `alarm_set`/`alarm_clear` były zamienione:
- **`0x08025104`** (poprawnie: **`alarm_deactivate`**) – w tablicy 20 wpisów (obiekt @`0x20024794`, wpisy po 0xC B, pole 0: ID w bitach 0–15 + bit16=aktywny) **kasuje bit „aktywny”** dla wpisu o pasującym ID (nie usuwa wpisu z historii – zostaje jako nieaktywny, do potwierdzenia).
- **`0x08025198`** (poprawnie: **`alarm_raise`**) – jeśli nie ma już aktywnego wpisu o danym ID, **dopisuje nowy** do tablicy w pozycji wskazywanej przez licznik pierścieniowy (`obiekt+0xFC`), ustawia bity aktywny(0x10000)+niepotwierdzony(0x20000), znacznik czasu z RTC (`*(obiekt+0x108)+0xC`), zeruje licznik wystąpień, przesuwa indeks pierścieniowy (mod 20).
- **`0x0802516c alarm_test`** – zwraca 1 tylko gdy istnieje wpis o danym ID **z bitem aktywny ustawionym** (czyli „czy alarm X jest aktualnie aktywny”).
To wyjaśnia wzorzec kodu widziany w palniku (`0806e3c4`-sąsiedzi): `alarm_raise(x,ID)` przy wykryciu usterki, `alarm_deactivate(x,ID)` przy jej ustąpieniu warunku, `alarm_test(x,ID)` do odczytu stanu bez modyfikacji.

## Pass Ghidra #2 – `boiler_main_tick 0x08068A68` (struktura kotła, ~100 ms) (pewność: S)
Obiekt kotła (param_1) ma m.in.: `+0x8` podobiekt czujników/wyjść drzwi (wywołania `FUN_08020E44/E20/E06/D74/D96/DD2/F30`), `+0x8C` wskaźnik na obiekt palnika (BO), `+0x90` obiekt "źródło aktywne"(wywołanie vtbl+4 gdy trzeba wyłączyć po przegrzaniu), `+0x94` obiekt alarmów kotła, `+0x99` tryb pracy (0/1/2/3 – zał/pauza/..), `+0x7C` temperatura kotła bieżąca×10, `+0x82` temperatura zadana×10, `+0x9A` histereza (próg wyłączenia, w jednostkach×10, porównanie `temp < zadana-histereza/10`), `+0xA8` obiekt dot. gotowości źródła (sprawdzany bit+0x15), `+0x204` limit/próg dodatkowy.
- **Decyzja "czy grzać" `FUN_08069158`**: źródło gotowe (`*(+0xA8)+0x15==1`) AND płomień aktywny (`*(BO)+0x11E!=0`) AND brak aktywnego alarmu ID **3** (prawdopodobnie „No fire/fuel”) AND temperatura kotła poniżej (próg `+0x204`−1°C) AND test flagi drzwi/bezpieczeństwa (`0x08020E20`) → zwraca żądanie mocy=1.
- **Liczniki przegrzania** (koło offsetu `0x22C,0x210,0x214,0x232/0x234`): śledzą czas pracy w nadmiarowej temperaturze, zgłaszają `alarm_raise`/`alarm_deactivate` dla ID **0xA0**/**0xA1** (przegrzanie kotła – w tekstach UI: *Boiler overheating*, licznik *Boiler overheat number*).
- Modulacja mocy (pole `+0x17A`, 0–100%) liczona: jeśli płomień i stan palnika `0x05` (wygaszanie) → z `FUN_080691DE` (funkcja mocy wygaszania na bazie `BO+0xF0`), inaczej z parametru modulacji `+0x21C` (podstawa mocy zadanej np. z PID/krzywej zapotrzebowania).
- Do dalszej analizy: `FUN_08020E44`,`FUN_08069264`(obsługa stanu 5 – wygaszanie z `BO+0x118` = pole zapłonu/dmuchawy), `FUN_080691DE`.

## Pass Ghidra #2 – agregator źródeł/kaskady `boiler+0x8` (pewność: S)
Podobiekt kotła pod offsetem `+8` to **tablica wskaźników do N "źródeł"** (liczba w `+0x50`, każdy wpis to wskaźnik do struktury źródła z polami: `+0`(bool, odczyt przez podwójną dereferencję – flaga typu "drzwi otwarte"/wejście cyfrowe), `+1`(bool – uszkodzenie/błąd czujnika), `+4`(bool – "wybrane/aktywne"), `+6`,`+7`,`+9`,`+0xA`,`+0xD` (bool/pola rozgłaszane do wszystkich źródeł)):
- `FUN_08020E44` – pilnuje, czy wszystkie źródła mają otwarte „drzwi” (brak płomienia/sensor) dłużej niż `pole+0x5E×600` ticków (minuty→0,1s); po przekroczeniu czasu zeruje flagę `+9` we wszystkich źródłach (np. zezwolenie na podtrzymanie pracy mimo braku detekcji), inaczej nalicza (`FUN_08020E7C`).
- `FUN_08020E20` – zwraca 1 jeśli **którekolwiek** źródło ma ustawioną flagę błędu `+1` (test uszkodzenia czujnika/awarii źródła) – używane w `boiler_main_tick`/`FUN_08069158` jako blokada grzania.
- `FUN_08020E06/DD2/F30` – rozgłaszają wartość (odpowiednio pola `+0xA`,`+7`,`+0xD`) do wszystkich N źródeł (ustawienie np. zadanej temperatury/zezwolenia/potwierdzenia pracy).
- `FUN_08020D74` – rozgłasza pole `+6`, ale z wyjątkiem: gdy źródło ma `+4==1` (aktywne/wybrane) a flaga globalna input `param_2==0`? — rozgłasza normalnie do wszystkich, inaczej tylko do źródeł z `+0xC==1`.
To wygląda na mechanizm obsługujący **kilka fizycznych źródeł ciepła na kotle** (może to być też po prostu "drzwiczki" wielu modułów podajnika w jednym kotle, nie koniecznie kaskada sieciowa – kaskada sieciowa (CASCADE, node 0x78/0x7A-0x7F) ma odrębną logikę przez CAN, jeszcze nie zlokalizowaną). Wymaga dalszej weryfikacji (dynamicznej, przez wstrzyknięcie danych do tej tablicy w emulatorze) zanim zostanie nazwane ostatecznie.

## Pass Ghidra #2 – regulator kaskady (pewność: S) – namierzony dzięki rozszerzonemu func_xref (scenariusz `cascade_master`)
**`FUN_08020530`** – regulator poziomu mocy kaskady (histereza czasowa, krok ±1 "aktywny kocioł"):
- `param_1+0x24` – wskaźnik obiektu źródła/bufora z polami: `+0x68` (aktywne/gotowe), `+0xAA` (próg mocy), `+0xAC` (aktualna moc×10), odczyt obciążenia przez `FUN_08026836(obj)` (prawdopodobnie % zapotrzebowania/energii bufora).
- `param_1+0x17`/`+0x18` – progi **minimalnej/maksymalnej energii [%]** (par. `Cascade minimal/maximal energy [%]` 0x3515/0x3516).
- `param_1+0x19`/`+0x1A` – **czas do zwiększenia/zmniejszenia poziomu mocy [min]** (par. 0x3517/0x3518), przeliczany ×60 na sekundy.
- `param_1+0x1B` – **bieżący poziom mocy kaskady** (liczba aktywnych kotłów, par. `Cascade current power lvel` 0x3519), `+0x1C` – limit górny (liczba kotłów w kaskadzie, z `Cascade slaves number`+1).
- `param_1+0x1E`/`+0x20` – liczniki czasu utrzymywania warunku (odpowiednio dla zwiększenia/zmniejszenia); gdy przekroczą próg czasowy → `+0x1B` zmienia się o ±1 (z ograniczeniem 1..+0x1C), liczniki zerowane. Gdy źródło nieaktywne (`+0x68==0`) – wszystko zerowane.
- To jest klasyczny **regulator krokowy kaskady kotłów** (step controller): dokłada kolejny kocioł gdy zapotrzebowanie/obciążenie przekracza próg maksymalny przez zadany czas, zdejmuje gdy spada poniżej progu minimalnego.

**`FUN_0807369E`** – obsługa odpowiedzi SDO/TPDO od kotła podrzędnego w kaskadzie: dekoduje odpowiedź SDO (ID `0x584+node`) na żądanie parametru `0x2001` (Boiler temp) lub ramkę `0x1EE+node`; przy poprawnym odczycie ustawia wartości wewnętrzne (`+0x10` = wynik, prawdopodobnie zadana temp. dla danego slave'a, z przeliczeniem przez funkcję odwrotną `0x0802534C` gdy `+0x12==1`). Wywoływana per-slave (3 instancje → zapis do param `0x200D/0x200E/0x200F` "Remote boiler N requested temp[C]").
- Razem: `FUN_08020530` liczy ile kotłów podrzędnych ma pracować, a `FUN_0807369E`/otaczająca go pętla w `slave_poll 0x08073592` rozsyła do nich przez SDO zadaną temperaturę.

## Pass Ghidra #2 – dyspozytor kaskady `FUN_080204A4` (co 1 s) (pewność: S)
Wołany co 10 ticków (1 s) gdy kaskada aktywna (`param_1+6==1`). Kroki:
1. Woła regulator poziomu mocy `FUN_08020530` (patrz wyżej) → aktualizuje `+0x1B` (liczba kotłów, które mają pracować).
2. Odczytuje tryb źródła `+0x6A` obiektu bazowego (`+0x24`) do `+0x12` (prawdopodobnie tryb pracy: zima/eko/wył.).
3. Dla **4 jednostek** (kocioł master + do 3 slave, pola progów `+0x13`(master),`+0x14`(slave1),`+0x15`(slave2),`+0x16`(slave3) – próg poziomu mocy, przy którym dana jednostka ma zostać włączona): jeśli bieżący poziom mocy kaskady `+0x1B` < próg danej jednostki → wysyła komendę **7 (STOP/standby)**, inaczej wysyła bieżący tryb pracy `+0x12`. Master dostaje komendę przez zapis bajtu (`+0x38`), slave'y przez obiekty-polecenia (`+0x3C/0x40/0x44`, wywołanie vtbl+4 – prawdopodobnie kolejkujące wysyłkę SDO zapisu parametru trybu pracy do danego węzła CAN).
- **Wniosek**: kaskada włącza kolejne kotły w ustalonej kolejności (progi rosnące master→slave1→slave2→slave3), nie naprzemiennie/rotacyjnie w tej wersji FW (brak tu licznika rotacji motogodzin – mogą go realizować same wartości progów ustawiane gdzie indziej, do zweryfikowania).

## Pass Ghidra #2 – klasyfikacja alarmów `FUN_0802503C` (pewność: S)
Funkcja licząca aktywne alarmy wg kategorii (dla ekranu "Historia alarmów"/ikony na pasku): przechodzi tablicę 20 wpisów alarmów (ten sam format co `alarm_raise`), zlicza:
- **wszystkie aktywne** (bit 0x10000 ustawiony),
- **"krytyczne"**: tylko ID **0x33 (51)** i **0x8C (140)**,
- **"kategoria/przypomnienia"**: ID z tabeli `DAT_0802524C` = **{0x32(50), 0xA1(161), 0xA0(160), 0x34(52), 0xFB(251), 0xFC(252), 0xFD(253), 0xFE(254), 0xFA(250)}** – tu mieszczą się m.in. `0xA0/0xA1` (przegrzanie kotła, patrz `boiler_main_tick`), czyli przegrzania są traktowane jako „przypomnienie/informacja”, nie jako alarm krytyczny blokujący pracę.
Selektor `param_2`: 0→suma wszystkich aktywnych, 1→tylko z kategorii przypomnień, 2→tylko krytyczne (0x33/0x8C), 3→aktywne pomniejszone o krytyczne i o kategorię (czyli "zwykłe" alarmy robocze).
Do zweryfikowania: pełna lista 20+ ID alarmów z nazwami (częściowo w `docs/TEKSTY_UI.tsv` id 270-331, ale bez numerycznego ID – wymaga dopasowania dynamicznego).

## Pass Ghidra #2 – centralny agregator zapotrzebowania na ciepło `FUN_080267C6` (pewność: S)
Kluczowa funkcja licząca **% zapotrzebowania na moc** (0–100%), wspólna podstawa dla modulacji palnika na pojedynczym kotle i dla regulatora kaskady (`FUN_08026836` to zwykły getter tej wartości z `obj+0xB6`, ustawianej w `FUN_080264F4` co tyk obiektu źródła):
- Uśrednia **zadane temperatury do 5 odbiorców** (`obj+0xAC/0xAE/0xB0/0xB2/0xB4`) z pominięciem wyłączonych (flagi `obj+0x96..0x9A`), licząc tylko aktywne (dzielnik `obj+0x94` = liczba aktywnych odbiorców).
- Wzór: `zapotrzebowanie[%] = clamp( (śr._zadana − temp._źródła[obj+0xA3]) × 100 / (temp._max[obj+0x9E] − temp._źródła), 0, 100 )`.
- Innymi słowy: im dalej bieżąca temperatura źródła od uśrednionej temperatury zadanej (w stosunku do rozpiętości do maksimum), tym wyższe żądane % mocy palnika/kaskady.
- 5 odbiorców prawdopodobnie odpowiada: CO (zagregowane z aktywnych obiegów), CWU, bufor, (+ 2 zapasowe/rozszerzenia) – do potwierdzenia przez dynamiczne wstrzyknięcie wartości per-slot.
To domyka obraz regulacji mocy: **jeden wspólny sygnał zapotrzebowania napędza zarówno modulację palnika pojedynczego kotła, jak i krokowy regulator kaskady** (`FUN_08020530`/`FUN_080204A4`).

## Pass Ghidra #2 – harmonogram tygodniowy `schedule_active 0x08069714` (pewność: S)
Odczytuje RTC (dzień tygodnia, godzina), oblicza indeks dnia (0=Pn..6=Nd, przeliczenie modulo 7 przez odwrotność/mnożenie – typowa sztuczka kompilatora dla `% 7`), i testuje **bit o numerze = bieżąca godzina (0–23) w 32-bitowej masce danego dnia** (`param_2 + dzień*4`). To dokładnie pasuje do formatu parametrów typu `Boiler schedule monday..sunday` (`u32`, zakres `0..16777215 = 0x00FFFFFF`, czyli **24 bity = 24 godziny**, jeden bit na godzinę = "aktywny tryb komfortowy/sterowanie zał." w tej godzinie). Wynik (0/1) zwracany do funkcji obiegu CO (`0806E3C4`, program=2 "Harmonogram") decyduje, czy w danej godzinie obowiązuje temperatura komfortowa czy ekonomiczna. Ten sam mechanizm (inny zestaw 7 parametrów) obsługuje harmonogram CWU (parametry "Boiler schedule monday..sunday" w `docs/parametry.csv`).

## Pass Ghidra #2 – licznik wydajności podajnika/paliwa `FUN_08063D44`/`FUN_08063DD8` (pewność: S)
Bufor pierścieniowy 20 próbek (`BO+0x238`, indeks `BO+0x260`), aktualizowany co cykl podawania (stan palnika 2, "praca") **licznikiem impulsów podajnika/enkodera** (`BO+0x1C`, różnica względem poprzedniej próbki `BO+0x262`), przeliczanym przez kalibrację (`BO+0x270`,`BO+0x274`,`BO+0xFA`) na wartość % (prawdopodobnie chwilowe zużycie paliwa/wydajność podajnika). `FUN_08063DD8` liczy **średnią ważoną** tych 20 próbek (tabela wag `DAT_08063FFC`, arytmetyka zmiennoprzecinkowa VFP) – wynik to wyświetlane w menu "Statystyki" wartości typu `Average blower power 50 hours [%]`/`Test fuel mass [kg/h]`. W stanie rozpalania/dogaszania (`BO+0x11C` 1 lub 2) bufor jest resetowany (wypełniany wartością 30).

## Pass Ghidra #2 – odbiór danych z modułu Lambda `FUN_08073E10` (pewność: S)
Dekoduje TPDO modułu Lambda (węzeł 0x50): **TPDO1** (`0x180+node`) → bajty: `+0x29`/`+0x28` i `+0x1E`/`+0x1F` (prawdopodobnie napięcie sondy/temperatura spalin w dwóch formatach). **TPDO2** (`0x280+node`) → trzy słowa `+0x22/+0x24/+0x26` (kandydaci: tlen docelowy, tlen zmierzony, temperatura spalin) i słowo `+0x20` = **zawartość tlenu ×10** (dzielone przez 10 do `+6` = `Lambda oxygen [%]`). Flaga poprawności komunikacji (`+0xA`) ustawiana tylko gdy wartość `+0x24` mieści się w oknie ok. 600±300 (zakres sensowny dla temperatury spalin w dziesiątych °C) **i** dwie flagi `+0x44`/`+0x1A` aktywne (moduł obecny + autodetekcja OK).

## Pass Ghidra #2 – mapa ID alarmów: miejsca wywołania `alarm_raise`/`alarm_deactivate`/`alarm_test` (pewność: S)

Statyczny skan (`tools/alarm_scan.py`) wszystkich `bl`/`blx` do `alarm_raise (0x08025198)`,
`alarm_deactivate (0x08025104)`, `alarm_test (0x0802516c)`, z cofnięciem do 6 instrukcji
wstecz w poszukiwaniu `movs/mov.w/movw r1,#imm` bezpośrednio zasilającego argument ID
(r0=wskaźnik obiektu alarmów, r1=ID — potwierdzone w rozbiorze `alarm_raise`/`alarm_deactivate`:
`adds r0,#0xc; ldr r3,[r0]; uxth r4,r3; cmp r4,r1` — pętla po 20 wpisach co 0x18 bajtów).

Znaleziono **26** miejsc wywołania `alarm_raise`, **37** `alarm_deactivate`, **24** `alarm_test`
z ID zapisanym jako literał (część wywołań — patrz niżej — używa ID obliczanego dynamicznie
i nie jest tu uwzględniona). Literały ID pogrupowane wg funkcji wołającej (adres funkcji →
nazwa z `docs/nazwy_funkcji.tsv` jeśli znana):

| ID (dec/hex) | funkcja wołająca | moduł/domysł |
|---|---|---|
| 1,2,3,4,5,6 | `0x8068fe4` (CH-circuit, wywoływana z `boiler_main_tick 0x8068a68`), `0x8062e76` (feeder temp.) | prawdopodobnie: 1=przegrzanie CPU? 2=brak ognia/paliwa, 3=nieudane rozpalanie, 4=przegrzanie palnika, 5=uszkodzenie czujnika kotła, 6=przegrzanie kotła — dopasowanie wg kolejności w `docs/TEKSTY_UI.tsv` id 271–276 (NIEPOTWIERDZONE dynamicznie, patrz niżej) |
| 30,31,32 (0x1e,0x1f,0x20) | `0x8071dd4` (obwód HW) | prawdopodobnie czujnik CWU (Short/Break HW sensor i pokrewne) |
| 36 (0x24) | `0x80266b8` (bufor, patrz "Buffer internal energy") | alarm bufora |
| 40,41,42 (0x28,0x29,0x2a) | `0x80286ae`/`0x8028768` | nieokreślony moduł |
| 50 (0x32) | `0x8064162` | nieokreślony |
| 52 (0x34) | `0x8028768` | nieokreślony |
| 53 (0x35) | `0x8068a68` (boiler_main_tick) | **0xA0/0xA1 (160/161, patrz niżej) to przegrzanie; 53 to inny alarm główny kotła** |
| 115 (0x73) | `0x8073d38` (solar) | alarm obwodu solarnego (przegrzanie/zamarzanie kolektora) |
| 139 (0x8b) | `0x8063240` | podajnik/palnik |
| 140 (0x8c) | `0x806391c` | podajnik/palnik — **to samo ID 0x8c potwierdzone wcześniej jako próg w logice rozpalania palnika** |
| 150,151 (0x96,0x97) | `0x807423c` | moduł komunikacyjny (CAN?) |
| 160,161 (0xa0,0xa1) | `0x8068a68` (boiler_main_tick) | **potwierdzone we wcześniejszej analizie: liczniki przegrzania → `alarm_raise/deactivate(0xa0/0xa1)`** = przegrzanie kotła (para alarm/potwierdzenie) |
| 200,201 (0xc8,0xc9) | `0x8062b0c` | podajnik |
| 203 (0xcb) | `0x8062db2` | podajnik |
| 250 (0xfa) | `0x80286ae` | nieokreślony |

### Dynamiczne ID (nie-literałowe) — `FUN_0806e834`

Funkcja `0x0806e834` (obsługa pojedynczego "źródła"/kanału w tablicy wielo-źródłowej, patrz
sekcja o `boiler+0x8`) **oblicza ID alarmu w locie**: `alarm_deactivate(obj, idx+0x14)` oraz
`alarm_raise(obj, idx+0x18)`, gdzie `idx` to indeks źródła/kanału (`ldrb r0,[r6]`, pole
offsetu `+0`). To wyjaśnia, dlaczego część ID z tabeli tekstów (np. "Communication with the
module 0..7", id tekstu 279–286, prawdopodobnie ID alarmu 0x14+n / 0x18+n dla n=0..7) **nie
pojawia się** w statycznym skanie literałów — są budowane z indeksu kanału, nie z literału.
Wniosek: pełna przestrzeń ID alarmów jest szersza niż 26/37/24 literały znalezione statycznie;
dynamiczny skan (patrz niżej) będzie potrzebny do jej domknięcia.

### Próba dynamicznego dopasowania ID→nazwa (ekran "Historia alarmów") — NIEUDANA, udokumentowana jako otwarty wątek

Spróbowano wywołać `alarm_raise(0x20024794, id)` bezpośrednio w emulatorze (`Emu.call`,
analogicznie do `Sim.inject`) i zaobserwować ekran GUI "Historia alarmów" (`tools/alarmnames.py`).
Zapis do tablicy przy `0x20024794` **działa poprawnie** (potwierdzone diff'em pamięci: bajt
indeksu ring-bufora pod `+0xFC` inkrementuje się, wpis z ID trafia do tablicy), ale ekran
"Historia alarmów" **nie pokazuje nowego wpisu** — pozostaje pusty nawet po `settle2()`.
Wniosek: tablica pod `0x20024794` to **tablica alarmów aktywnych** (używana przez
`alarm_test`/logikę sterowania — np. blokadę grzania przy aktywnym ID 3), a ekran
"Historia alarmów" czyta z **innego, osobnego źródła danych** (prawdopodobnie log
historyczny/zdarzeń, zapisywany przez inny, jeszcze nieznaleziony mechanizm — możliwe że
poprzez SDO/CAN do innego węzła, albo przez osobną strukturę w pamięci nieadresowaną literałem
0x20024794, tylko przez wskaźnik przekazywany z innej, nieustalonej jeszcze funkcji). Literał
`0x20024794` występuje w całym obrazie **tylko raz** (`0x0806ea1c`, wewnątrz `0x0806e834`) —
wszystkie pozostałe wywołania `alarm_raise/deactivate/test` dostają wskaźnik obiektu
przekazany przez wywołującego (łańcuch `self`), a nie z literału — stąd obiekt "historii"
może być osobnym, analogicznie przekazywanym wskaźnikiem gdzie indziej. **Otwarte**:
znaleźć funkcję zasilającą listę ekranu Historia alarmów (prawdopodobnie Model/Presenter
TouchGFX czytający inną strukturę RAM lub kolejkę zdarzeń).

Skrypty: `tools/alarm_scan.py` (skan statyczny literałów), `tools/alarmnames.py` (próba
dynamicznego dopasowania ID→tekst, wynik: nieudana, zachowana do dalszych prób).

## Pass Ghidra #2 – regulacja obwodu bufora (zasobnika ciepła) `FUN_080264f4`/`FUN_080266b8` (pewność: S)

Znaleziono funkcję **obwodu bufora**, dotąd brakującą na liście otwartych wątków
(`docs/MAPA_SYSTEMU.md`). Zidentyfikowana przez `func_param_xref.json`: `0x080266b8` czyta/pisze
parametry `8469` (Buffer bottom set temperature), `8833` (Buffer minimal pump temperature),
`12660` (Buffer internal energy [%]), `8466/8467` (Buffer top/bottom measured temperature),
`12657..12659` (Buffer T1/T2/T3 measured temperature) — jednoznacznie obwód bufora.

- **`FUN_080264f4`** (rozmiar 452B) — **główny tick obwodu bufora**, struktura analogiczna do
  `boiler_main_tick (0x08068a68)`: woła `FUN_080266b8()` (odczyt czujników bufora, patrz niżej),
  potem `FUN_080267c6(param_1)` (centralny agregator zapotrzebowania, wynik → `+0xb6`, dokładnie
  jak w kotle/kaskadzie). Brama włączenia: `+0xa6==1 && +0xa7==1` (dwa warunki konfiguracyjne/
  gotowości) inaczej stan `+0x6a=7` (off) i reset. Docelowa temperatura `+0xaa`: albo stała
  `+0x9c`, albo z harmonogramu (`FUN_08020d50`/`FUN_08020cd2` na poddobiekcie `+8` — ten sam
  mechanizm co `schedule_active`). Histereza wokół zmierzonej `+0xac` vs zadanej×10 ustawia
  tryb pracy `+0x6a = +0x9e + hysteresis(+0xa1)`. Modulacja mocy `+0x6d`: jeśli włączona
  (flaga `+0xa5`) i zapotrzebowanie centralne `+0xb6>29` → `0x50/0x3c/0x28` (80/60/40%) wg progów
  50/80%, inaczej 100%. Druga histereza (`+0x72` vs `+0xae+próg×10`) steruje flagą pompy `+0x69`/
  `+0x76`. Flaga ładowania/rozładowania bufora `+0xa8`. Na końcu woła na poddobiekcie `+8`
  (tablica N "powiązanych obwodów/źródeł", patrz niżej): `FUN_08020d74` (rozgłoszenie
  fault/potrzeby, warunkowe per-wpis flagą `+0xc`="aktywny"), `FUN_08020dd2` (rozgłoszenie
  flagi, bezwarunkowe), `FUN_08020e06` (rozgłoszenie 16-bit temperatury = max(`+0x72`,`+0xac`)).
- **`FUN_080266b8`** (270B) — odczyt/przeliczenie czujników bufora (T1/T2/T3, góra/dół),
  zapis `12660` (energia bufora w %) używanej następnie przez `FUN_080264f4` jako próg modulacji
  i przez centralny agregator demand.

### Doprecyzowanie semantyki tablicy `obiekt+0x8` ("multi-source/door")

Odkrycie, że **dokładnie te same funkcje** (`FUN_08020d74`/`FUN_08020dd2`/`FUN_08020dec`/
`FUN_08020e06`/`FUN_08020e20`/`FUN_08020e44`) są wołane zarówno przez `boiler_main_tick`
(kocioł) jak i `FUN_080264f4` (bufor) na ich WŁASNYCH poddobiektach `+8`, dowodzi że to
**generyczny, wielokrotnego użytku mechanizm rozgłaszania stanu obwodu do powiązanej listy
"odbiorców/peerów"** (tablica wskaźników, licznik w `+0x50`), używany identycznie przez każdy
typ obwodu grzewczego (kocioł, bufor, prawdopodobnie też CH/solar/kaskada) — **nie** jest to
coś specyficznego dla fizycznych czujników drzwi ani wyłącznie dla kaskady kotłów. Rozbiór
`FUN_08020d74`: dla każdego wpisu `i` w tablicy (wskaźnik na obiekt peera) ustawia bajt
`peer+6` na `param_2`, warunkowo zależnie od `peer+0xc` ("czy wpis aktywny") — czyli żywi
najwyraźniej stan "fault/potrzeba" do pod-struktur `peer`. `FUN_08020dd2`/`FUN_08020dec`
analogicznie ustawiają `peer+7`/`peer+8` bezwarunkowo. `FUN_08020e06` ustawia 16-bit `peer+0xa`
(temperaturę). `FUN_08020e20` (używana w bramie decyzyjnej kotła `FUN_08069158`) zwraca true
jeśli **którykolwiek** `peer+1` ma ustawiony bit awarii — czyli to międzyobwodowa blokada
("nie grzej, jeśli powiązany obwód zgłasza awarię"). `FUN_08020e44` dodatkowo odczytuje
podwójną referencję `**peer` (bajt spod wskaźnika we wskaźniku) z timeoutem `peer_count×600`
ticków — zachowanie zgodne z wcześniejszym opisem "flaga po utrzymującym się stanie
(np. wszystkie drzwi otwarte) dłużej niż próg", ale może równie dobrze dotyczyć utrzymującego
się braku zapotrzebowania z żadnego powiązanego obwodu. **Wniosek końcowy**: to generyczny,
reużywalny mechanizm "circuit link/interlock array", nie osobna struktura kaskady ani czujnik
drzwi — temat uznaję za domknięty na poziomie S (średnia pewność, pełna pewność wymagałaby
dynamicznego namierzenia wskaźników w RAM, co nie było celem tej sesji).

Aktualizacja `docs/nazwy_funkcji.tsv`: `0x080264f4 buffer_tick`, `0x080266b8 buffer_update_temps`.

## Pass Ghidra #2 – magazyn paliwa zewnętrzny (fuel storage), sterowniki silników `FUN_080756d4`/`FUN_080756ee` (pewność: S)

Przez `func_param_xref.json` zlokalizowano funkcje dotykające parametrów magazynu paliwa
(`13598..13611`, "External fuel storage motor 1/2 test/state", transport/pause/overrun times,
czujnik rezerwy, max liczba cykli): `0x080756d4` (reset/init: zeruje tryb testu, ustawia stan=6),
`0x080756ee` (**ten sam wzorzec co generyczny sterownik pompy/mieszacza `0x0806967c`/
`0x08069428`**: 3-stanowe nadpisanie testowe pole `+0xc`: 1=wymuś 0/off, 2=wymuś 1/on, inaczej
normalny tryb z pola `+0xd`; wynik zapisywany też do powiązanego pod-obiektu `+8` i wołany przez
wskaźnik na funkcję w jego vtable `*piVar3+8` — identyczny schemat jak przy generycznych
sterownikach wyjść). Potwierdza to wcześniejszy wniosek: firmware ma jeden uniwersalny
"wzorzec sterownika wyjścia z nadpisaniem testowym", reużywany dla pomp, mieszaczy, silników
transportera paliwa itd. `0x807423c` (wcześniej namierzona jako "moduł komunikacyjny",
alarm ID 150/151) czyta `13609`/`13611` (czujnik rezerwy / max cykli) — potwierdza, że to
uchwyt komunikacji z modułem zewnętrznego magazynu paliwa (CAN). `0x8063f88` reużywa też pola
silnika 2 magazynu (`13599`,`13603`) razem z parametrami podajnika palnika (`8785,8786,8793,8813`)
— wskazuje na współdzielony blok logiki "podajnik/transporter" między palnikiem a magazynem.

## Pass Ghidra #2 – korekta: `FUN_08073d38` to generyczny watchdog komunikacji modułu (nie tylko solar) (pewność: S)

Wcześniej `0x8073d38` była przypisana jako "obwód solarny" (z racji sąsiedztwa z dekoderem
Lambda `0x08073e10` i tabelą dyspozytorską modułów CAN `DAT_08073ce8..DAT_08073d34`, która woła
rejestr funkcji per-moduł: solar, lambda, SDO server/client, kaskada (`FUN_0807369e`×3 dla
slave1-3) itd.). Rozbiór pokazuje, że `FUN_08073d38` to w rzeczywistości **ogólny watchdog
komunikacji z modułem CAN**: licznik brakujących ramek `param_1+0x18`; po przekroczeniu progu
(100) podnosi `alarm_raise(obiekt, 0x73)` (ID 115) i zeruje flagę gotowości `param_1+0xd`;
inaczej zależnie od `(*(param_1+0x14))+0x13` albo `alarm_raise` albo `alarm_deactivate(...,0x73)`.
To ta sama funkcja-szablon instancjowana per moduł (solar, lambda, itd. — tabela dyspozytorska
wywołuje wiele takich uchwytów z różnymi `param_1`), więc **alarm ID 0x73 (115) nie jest
jednoznacznie "solar"** — to ogólny komunikat "utracono komunikację z modułem X", którego X
zależy od tego, który z wielu takich obiektów wywołał `alarm_raise`. Koryguje wcześniejszy wpis
w tabeli ID alarmów (sekcja "mapa ID alarmów" wyżej) — kolumnę "moduł/domysł" dla ID 115
należy czytać jako "generyczny watchdog komunikacji (instancja per moduł)", nie wyłącznie solar.

## Pass Ghidra #2 – potwierdzenie 4 instancji obwodu CH (CH1-4) wprost z adresów RAM (pewność: W)

Parametry obwodów grzewczych (np. `8242-8245` "CH comf temp set", `8264-8267` "CH eco temp
set", `8292-8295` "CH program", `8486-8501` harmonogramy dzień-po-dniu) występują w
`docs/parametry.csv` jako 4 kolejne wpisy o adresach RAM różniących się o stałe **0xD8 bajtów**
(np. `0x20020964, 0x20020a3c, 0x20020b14, 0x20020bec`) — jednoznaczny dowód na **4 identyczne
instancje struktury obwodu CH (CH1..CH4)**, rozmiar struktury 0xD8 (216) bajtów, obsługiwane
przez jeden współdzielony kod (podobnie jak potwierdzono wcześniej dla pompy/mieszacza/
sterowników wyjść). Dynamiczny skan parametrów (4 rundy, 71 funkcji) **nie wykrył** jednak
żadnej funkcji czytającej/piszącej te konkretne adresy — prawdopodobnie dlatego, że odczyt
zachodzi dopiero przy konkretnym programie (`CH program` z harmonogramem) i aktywnym obiegu,
którego nasze scenariusze (poke tylko `Heating configuration=1`) nie wyzwoliły w pełni, albo
obiekt czytany jest przez wskaźnik przekazywany z zewnątrz (nie literałem) i wymaga osobnego
scenariusza z SDO ustawiającym `CH program` na "Harmonogram"/"Komfort" wprost. Pozostaje
otwarte dla kolejnej rundy dynamicznego mapowania.

## Pass Ghidra #2 – potwierdzenie dynamiczne `ch_circuit_control 0x0806e3c4` (pewność: W)

Scenariusz: `Heating configuration=1`, `CH1 program=2 (Harmonogram)`, `CH1 comfort=22.0°C`,
`CH1 eco=18.0°C`, `CH1 schedule monday=0xFFFFFF` (cała doba), 30000 ticków. Potwierdzono
dynamicznie, że `ch_circuit_control 0x0806e3c4` (nazwa nadana wcześniej statycznie) rzeczywiście
czyta `8242` (CH comf temp), `8264` (CH eco temp), `8292` (CH program), `8893` (Room temp
hysteresis), `8865` (Room temp sensor type) oraz szereg pokrewnych id (8869,8877,8881,8917,
8933,8937,8945,8949-8953,8965,8514,8518,8550,8214,8453) — pisze `8550,8877,8949-8952`.
Potwierdzono też, że `schedule_active 0x08069714` czyta `8486` (CH schedule monday) — czyli
jest współdzielona między obwodem CWU i CH, zgodnie z wcześniejszym opisem ogólnego mechanizmu
harmonogramu. Zaktualizowano `docs/func_param_xref.json` (72 funkcje).

## Pass Ghidra #2 – centralny resolver obecności podsystemów `FUN_0802837c` (pewność: S)

Funkcja `0x0802837c` (256B, czytana z `param_1+0x84` tablicy 4 elementów — prawdopodobnie
obiekty obiegów CH1-4) odpytuje przez wskaźniki na vtable (`(**(code**)(*obj+4))(obj,&out)`)
każdy z kilku pod-modułów (bufor `+0x6c`, coś przy `+0x70`/`+0x68+0xb8` prawdopodobnie solar/
kaskada, 4×CH przy `+0x74+{8,c,10,14}`, w pętli 4 obiekty CH przy `+0x84` sprawdzające dwa
warunki `+0x18`/`+0x1c` per obiekt, i dwa warunki przy `+0x78+{0x7c,0x78}`) i na tej podstawie
ustawia pakiet bitów obecności/wykrycia: `+0x10` (bufor obecny?), `+0x11`, `+0x12` (którykolwiek
CH aktywny), `+0x13` (wybrany "zwycięski" indeks/tryb), `+0x15`, oraz licznik/indeks aktywnego
obiegu `+0xf` (iterowany 0..3, z flagą `+0x89` ustawianą na "wybranym" obiekcie CH). Czyta
jednocześnie parametry `8453` (Heating configuration), `8456` (Solar configuration – korekta: nie "Buffer configuration" jak omyłkowo wcześniej, prawdziwy "Buffer configuration" to `8455`),
`13568`/`13570` (prawdopodobnie kaskada/solar), `13605` (Additional fuel storage), pisze `8454`.

**Doprecyzowanie (ważne)**: `8454` to w `docs/parametry.csv` wprost **"Hot water configuration"**
– zwykły, zapisywalny parametr włączający obieg CWU, czytany dalej przez `HW circuit 0x8071d38`
jako brama "czy obieg CWU jest aktywny". To, że `FUN_0802837c` **pisze** do niego, a nie tylko
czyta, oznacza że **firmware automatycznie nadpisuje ustawienie "Hot water configuration" na
podstawie wykrycia modułu/czujnika CWU** (wynik zapytań przez vtable do pod-obiektów modułów).
To prawdopodobnie **dokładnie mechanizm stojący za "menu zależne od wykrytego sprzętu"** z celu
tej sesji: użytkownik nie tyle ręcznie włącza CWU/bufor/solar, co firmware wykrywa fizyczną
obecność modułu na CAN i **sam ustawia** odpowiedni parametr "...configuration", co z kolei
(przez te same parametry odczytywane przez GUI/model ekranu Konfiguracja) decyduje, które
pozycje menu są widoczne. Wniosek częściowy (S) — należałoby to jeszcze potwierdzić dynamicznie:
wysłać fałszywą odpowiedź "moduł obecny" przez odpowiedni wskaźnik vtable i zobaczyć czy `8454`
się realnie zmienia.

**To jest centralny resolver "co jest fizycznie/konfiguracyjnie obecne"** — dokładnie ten rodzaj
mechanizmu, którego brakowało do wyjaśnienia, jak firmware decyduje, które ekrany/obiegi są
aktywne zależnie od wykrytej konfiguracji (temat wprost z celu sesji: "menu z zależnościami
jak w binarce, zależnie od konfiguracji, wykrytego modelu kotła"). Wywoływana z `0x08028... `
(kontekst `FUN_0802847c` zaraz po niej, prawdopodobnie kontynuacja tej samej inicjalizacji
konfiguracji — do zbadania w kolejnej rundzie). Nie zbadano jeszcze, czy wynik `+0x10.."+0x15`
jest czytany bezpośrednio przez logikę GUI (TouchGFX) do ukrywania pozycji menu, czy tylko przez
logikę sterowania (EstymaTask) do włączania/wyłączania obiegów — **otwarte pytanie kluczowe dla
pełnej mapy menu zależnej od konfiguracji**.

## Pass Ghidra #2 – potwierdzenie: resolver `FUN_0802837c` bramkuje tiki obiegów (pewność: W)

Dwa niezależne miejsca wywołania potwierdzają, że wynik resolvera `FUN_0802837c` (zapisany w
jego obiekcie pod offsetem `+0x11`, odczytywany gettererm `FUN_080281e4`) **realnie bramkuje
wykonanie tików obiegów**, nie tylko jest odczytywany biernie:
- `FUN_080264f4` (**buffer_tick**, linia ok. 12730): `FUN_080281e4(*(param_1+0x8c))==0` → tick
  bufora przechodzi od razu do stanu off/reset (etykieta `LAB_0802667e`).
- Druga, bliźniacza funkcja (linia ok. 12935, offsety `+0x90` obiekt alarmów, `+0x94` licznik,
  `+0xb0..+0xb4` pola progowe — **obwód CWU**, zgodnie z istniejącą dokumentacją `0x8071d38`/
  pokrewnych): `FUN_080281e4(*(param_1+0x8c))==0` → `alarm_raise(obiekt, 0x1f)` **i**
  `alarm_raise(obiekt, 0x20)`, po czym wyjście z funkcji. **To precyzuje wcześniejszy wpis w
  tabeli ID alarmów** (ID 30/31=0x1e/0x1f, 32=0x20, przypisane dotąd ogólnikowo do "obwodu HW"):
  ID **0x1f (31) i 0x20 (32) to konkretnie "moduł/obiekt CWU nie jest gotowy/wykryty"**
  (brak potwierdzenia obecności przez centralny resolver konfiguracji), nie np. awaria czujnika.

`*(param_1+0x8c)` w obu obiegach wskazuje na **ten sam, współdzielony obiekt resolvera**
(`FUN_0802837c`), co dowodzi, że to jeden centralny mechanizm "czy ten obieg jest fizycznie/
konfiguracyjnie obecny", używany jako pierwszy warunek w tiku **każdego** obiegu dodatkowego
(bufor, CWU, zapewne solar/kaskada analogicznie – do potwierdzenia). To bezpośrednio wyjaśnia
mechanizm stojący za „zależnie od konfiguracji” z celu tej sesji – na poziomie logiki sterującej
(nie GUI) jest już potwierdzony na W. Powiązanie z widocznością pozycji menu GUI pozostaje
otwarte (ekran mógłby albo czytać ten sam resolver, albo oddzielnie odpytywać parametry
konfiguracyjne przez SDO/model TouchGFX).

## Pass Ghidra #2 – test wyjść (Out Test) vs RPDO: wynik negatywny, ale czysty i rozstrzygający (pewność: S)

Powtórzono test parametrów "Igniter/Blower/Storage feeder/Grate/Burner feeder test" (`8836,
8835, 8793, 8825, 8853`), tym razem z palnikiem **realnie wymuszonym w stanie 2 (praca/
modulacja)** przez bezpośrednie poke'owanie obiektu palnika (`BO+0x11c=2` co tick + flagi bazowe
`+0xF2=3,+0x1C4=1,+0x1C5=1,+0x1CB=0`, jak w `tools/state_graph.py`), zamiast bezczynnego biegu
jak w poprzedniej (odrzuconej jako szum) próbie. `tools/outtest_working.py`: 6 biegów po 8000
ticków (1 baseline "none" + 5 z pojedynczym testem aktywnym), odczyt ostatnich ramek RPDO
`0x256/0x356/0x456`. Wynik: **identyczny, w pełni deterministyczny** dla wszystkich 6 wariantów
(`1110(0x456)=0000d90200000000`, `854(0x356)=0000000000000000`, `598(0x256)=0008200000000000`)
— brak jakiejkolwiek różnicy. W przeciwieństwie do poprzedniej próby (szum/jitter z powodu
niezdeterminowanego stanu bezczynnego) ten wynik jest **czysty i powtarzalny**, więc traktuję
go jako rozstrzygnięcie (nie tylko brak dowodu): **parametry testowe wyjść nie wpływają na te
3 ramki RPDO, gdy palnik jest wymuszony w stanie "praca"**. Hipoteza wyjaśniająca (nie
zweryfikowana): tryb "Out Test" w realnym sprzęcie prawdopodobnie działa tylko gdy palnik jest
**wyłączony/bezczynny** (ręczny test serwisowy aktuatorów), a logika modulacji w stanie
roboczym nadpisuje/ignoruje te flagi testowe — do potwierdzenia przez odwrotny eksperyment
(stan 0/6 + test) w kolejnej rundzie. Zamyka obecną fazę wątku "mapowanie RPDO wyjść" jako
**"nie w stanie pracy" – potwierdzone**, pozostawia otwarte: mapowanie w stanie bezczynnym.

## Pass Ghidra #2 – test wyjść vs RPDO: wynik negatywny potwierdzony też w stanie bezczynnym (pewność: S)

Odwrotny eksperyment (`tools/outtest_idle.py`): palnik wymuszony w stanie 0 (wyłączony) i 6
("gotowy po resecie"), z każdym z 5 parametrów testowych po kolei aktywnym. Wynik: **również
brak jakiejkolwiek różnicy** w ramkach `0x256/0x356/0x456` względem baseline, w obu stanach —
odrzuca hipotezę "test działa tylko gdy palnik nie pracuje" z poprzedniego wpisu. Połączenie obu
czystych (deterministycznych, powtarzalnych) wyników – pracujący i bezczynny – prowadzi do
nowej, mocniejszej hipotezy: **wyjścia fizyczne (zapalarka/dmuchawa/podajniki) tego kontrolera
mogą być sterowane lokalnie przez peryferia STM32 (PWM/GPIO) bezpośrednio na tej płycie, a nie
przesyłane przez CAN/RPDO do zewnętrznego modułu wykonawczego** – co tłumaczyłoby, czemu żadna
z 3 obserwowanych ramek RPDO się nie zmienia niezależnie od testowanego wyjścia czy stanu
palnika. Pobieżny rozbiór funkcji rampy dmuchawy `0x080258d8` (czyta `8835` Blower test) nie
pokazuje bezpośrednich zapisów do rejestrów peryferyjnych (0x4000xxxx) w pierwszej części kodu –
wartość trafia do pól obiektu palnika i dalej przez wywołanie wirtualne (`0x08026310`), które
nie zostało jeszcze rozłożone. **Kolejny krok**: prześledzić `0x08026310` i dalsze wywołania
wirtualne aż do faktycznego zapisu (CAN TX albo GPIO/TIM peryferia) – to jedyna droga do
ostatecznego zamknięcia wątku mapowania wyjść fizycznych.

## Pass Ghidra #2 – pierwsze potwierdzenie fizycznego wyjścia: dmuchawa = PWM na TIM2 CH1 (0x40000034) (pewność: W)

Śledzenie zapisów do obszaru peryferiów STM32F4 (`tools/outtest_gpio.py`, dekodowanie adresu
efektywnego przez `UC_HOOK_CODE` zgodnie z zasadą projektu – bez `UC_HOOK_MEM_*`) podczas
wymuszonej pracy palnika (stan 2) pokazało **dokładnie jeden** dotknięty adres peryferyjny we
wszystkich wariantach: **`0x40000034`** = rejestr **TIM2_CCR1** (compare/capture kanału 1,
standardowa mapa rejestrów ogólnego timera STM32F4: CR1=0x00…ARR=0x2C…CCR1=0x34). To **pierwsze
twarde potwierdzenie, że przynajmniej jedno wyjście fizyczne (dmuchawa, sterowana przez rampę
`0x080258d8` czytającą `8835` "Blower test") jest generowane lokalnie przez PWM na TIM2**, a
nie przesyłane przez CAN RPDO – potwierdza hipotezę z poprzedniego wpisu i wyjaśnia, czemu
ramki `0x256/0x356/0x456` nigdy się nie zmieniały w testach wyjść.

Ten sam adres pojawia się identycznie we **wszystkich** wariantach (także "none"), co sugeruje,
że to po prostu ciągła praca PWM dmuchawy w wymuszonym stanie 2, niezależna od badanych flag
testowych igniter/storage_feeder/grate/burner_feeder – te prawdopodobnie sterują zwykłymi
wyjściami cyfrowymi (GPIO ODR/BSRR), nieuchwyconymi przez obecny dekoder instrukcji (adresowanie
GPIO bywa przez `orr`/`and`/`bfi` na rejestrze, nie tylko `ldr`/`str` z literalnym offsetem) albo
wymagają osobnego wyzwolenia/zbocza nieuchwyconego w tym scenariuszu. **Kolejny krok**: rozszerzyć
dekoder instrukcji o `orr`/`bic`/`bfi`/`strb` z adresowaniem bit-band (0x42000000+), oraz
sprawdzić GPIOx_BSRR (zwykle GPIOA=0x40020000, GPIOB=0x40020400, ... krok 0x400) w tym samym
oknie czasowym.

## Pass Ghidra #2 – rozszerzony test peryferiów (+GPIO): nadal tylko TIM2_CCR1 (pewność: S)

Rozszerzono zakres śledzenia z `tools/outtest_gpio.py` o obszar GPIO (AHB1, `0x40020000-
0x40023000`, GPIOA..GPIOI). Wynik identyczny jak poprzednio: **jedyny dotknięty adres to nadal
`0x40000034` (TIM2_CCR1)**, żadnych zapisów do GPIO ODR/BSRR w 6000-tickowym oknie testowym,
dla żadnego z 5 wariantów testu wyjść ani baseline. Możliwe przyczyny (nierozstrzygnięte):
(a) wyjścia cyfrowe (zapalarka/podajniki/kratka) są na tej płycie sterowane przez zewnętrzny
układ (ekspander I2C/SPI, nie bezpośrednio GPIO STM32) – spójne z architekturą modułową CAN
widoczną w całym firmware; (b) dekoder instrukcji (`func_xref2_shared.build()`) nie łapie
wszystkich form adresowania (post-indexed, DMA deskryptory, zapis przez `orr`/`bfi` na już
załadowanym rejestrze bazowym caczonym poza oknem hooka); (c) parametry testowe w tym
konkretnym wariancie firmware/modelu kotła (`0x370A "Boiler image selector"=3`, patrz
`docs/LOGIKA_PALNIKA.md`) rzeczywiście nie są podłączone do żadnego wyjścia (martwy kod /
funkcja serwisowa wymagająca dodatkowego sprzętu diagnostycznego). **Zamykam ten kierunek badań
na tę rundę** – temat zostaje otwarty, wymaga albo analizy I2C/SPI peryferiów (0x40013000 SPI1,
0x40005400 I2C1 itp.), albo weryfikacji na realnym sprzęcie.

## Pass Ghidra #2 – pełnozakresowy test peryferiów (APB/AHB + bit-band): zamknięcie rundy (pewność: W – metoda; S – wniosek)

Ostatnie rozszerzenie (`tools/outtest_gpio.py`, zakres `0x40000000-0x50061000` + alias
bit-band `0x42000000-0x44000000` – praktycznie cała przestrzeń peryferyjna STM32F4) dało 7
dotkniętych adresów, **identycznych w każdym z 6 wariantów** (baseline + 5 testów wyjść):
`0x40000034` (TIM2_CCR1, PWM dmuchawy – jak poprzednio), oraz `0x40024050,54,58,5c,0x40024154,
0x40024174` – to zakres **BKPSRAM** (backup SRAM, `0x40024000` na STM32F42x), **już wcześniej
udokumentowany** w `docs/LOGIKA_PALNIKA.md` jako okresowy zapis trwałego stanu palnika
(`0x08062BC4/BC8`), niezwiązany z wyjściami testowymi.

**Wniosek końcowy tej rundy**: przy pełnym pokryciu przestrzeni peryferyjnej MCU, parametry
testowe wyjść (igniter/blower/storage_feeder/grate/burner_feeder) **nie generują żadnego
możliwego do zaobserwowania zapisu peryferyjnego** poza istniejącą, niezwiązaną z nimi pracą
PWM dmuchawy i zapisem stanu do BKPSRAM. To wyklucza zarówno hipotezę "CAN RPDO", jak i prostą
hipotezę "GPIO/inny peryferał bezpośrednio". Pozostałe możliwości: (1) ścieżka zapisu wymaga
dodatkowego wyzwolenia nieobecnego w czystym SDO-write (np. zatwierdzenie przez interfejs GUI,
które wykonuje dodatkową logikę poza prostym ustawieniem parametru), (2) efekt jest realizowany
przez obiekt zapłonnika/wyjścia wskazywany przez `FUN_08020640` (patrz `LOGIKA_PALNIKA.md`,
`obj BO+0x198`), którego nie rozłożono jeszcze do końca – **następny krok, jeśli wątek wróci**:
rozebrać `FUN_08020640` instrukcja po instrukcji zamiast metodą czarnej skrzynki. Zamykam ten
wątek na tę sesję — brak dalszych tanich eksperymentów dynamicznych do wypróbowania.

## Pass Ghidra #2 – rozstrzygnięcie: `8453 "Heating configuration"` = liczba aktywnych obwodów CO (1-4), nie zwykły on/off (pewność: W)

Zakres parametru `8453` w `docs/parametry.csv` to 0-4 (kolumna "min" to śmieć/tag jak w
wielu innych wpisach, prawdziwy zakres to kolumna "max"=4). Test crawlerem z `cfg {"8453":2}`
(`docs/menu_tree_ch2b.json`) **potwierdza wprost**: na ekranie głównym, w siatce szybkiego
dostępu (pozycja `330,225`), pojawia się nowy kafelek **"OGRZEWANIE 2" (HEATING 2)** – pełny,
działający ekran obwodu CO2 z ikoną grzejnika, przełącznikiem trybu i wykresem harmonogramu
24h – identyczny layoutem do CO1. Wcześniejsza próba z `8293` (CH2 program) samodzielnie **nie
dawała** tego efektu – **rozstrzygnięty mechanizm**: to `8453` (nie per-obwodowy "program")
decyduje, ile z 4 instancji struktury CO (patrz wcześniejszy wpis o rozstawie adresów RAM co
0xD8 bajtów) jest aktywnych i widocznych w GUI. To bezpośrednie, w pełni potwierdzone dynamicznie
(nie tylko statycznie) zamknięcie wątku "menu zależne od konfiguracji" dla obwodów CO – dokładnie
analogicznie jak resolver `FUN_0802837c` dla bufora/CWU/solar (ale dla CO mechanizm jest prostszy:
wprost liczba z parametru użytkownika, bez pośredniczącego "wykrywania modułu").

Dodatkowo potwierdzono crawlerem z `cfg {"8455":1 (Buffer), "13580":1, "13594":2 (kaskada)}`
(`docs/menu_tree_bufcasc.json`, w toku): pozycja menu nr 4 zmienia się z "Historia alarmów" na
**"BUFFER"** (z podekranem "Min. temp. (top)"/"Max. temp. (bottom)") – dalsze pozycje
(w tym ewentualny CASCADE) wymagają przewinięcia listy, do potwierdzenia po zakończeniu przebiegu.

## Pass Ghidra #2 – FUN_08020640: NIE jest ścieżką zapisu wyjścia fizycznego (negatyw)

Zdysasemblowano statycznie `0x08020640` (kandydat z wątku "output test" jako "obiekt zapłonnika").
Wynik: to **generyczna funkcja uśredniająca/licznikowa** (ring-buffer 10 próbek, licznik próbek,
dzielenie `sdiv` do uśredniania, reset bufora wartościami sentinel 0xffff) – wzorzec typowy dla
filtra pomiarowego (np. uśrednianie odczytu czujnika/sygnału), **nie ma żadnych zapisów do
przestrzeni peryferiów** (brak odwołań do adresów >=0x40000000). Wątek "fizyczny zapis wyjścia
testowego" pozostaje otwarty – `FUN_08020640` odrzucony jako kandydat.

## Pass Ghidra #2 – Retry ID alarmu -> nazwa: potwierdzony negatyw (inna kolejność też nic nie zmienia)

Powtórzono próbę dynamicznego dopasowania ID->tekst na ekranie "Historia alarmów", tym razem
podnosząc alarm (`alarm_raise(0x20024794,id)`) **przed** wejściem na ekran (poprzednio: po), dla
15 różnych ID (w tym 0x1f/0x20 – CWU, 0x73 – CAN watchdog, oraz 1-10). Wynik: dla **każdego** ID
ekran rysuje dokładnie ten sam zestaw tekstów (ID: 38,39,51,72,263,264,265,266,268,269,292,436,
437,454,470) – prawdopodobnie stały "chrom" ekranu (nagłówki/pusta lista), bez realnej wstawki.
**Potwierdza to wcześniejszy wniosek**: ekran Historii nie czyta z bufora aktywnych alarmów pod
`0x20024794` wprost przez `alarm_raise` – musi istnieć osobna funkcja "zapisz zdarzenie do
historii" (różna od `alarm_raise`, który tylko ustawia stan "aktywny"), jeszcze niezlokalizowana.
Wątek pozostaje otwarty na przyszłą sesję (wymaga znalezienia funkcji zapisującej per-zdarzeniowy
log, nie stanu aktywnego).

## Pass Ghidra #2 – Scrollowane crawl-y BUFFER/CASCADE: porzucone (zbyt wolne, nie trafiły w gałąź)

Dwie próby scrollowanego crawla (`doscroll=1`, maxnodes=6, maxdepth=2) celowane na ekrany
ustawień BUFFER i CASCADE zostały przerwane po ~29 min realnego czasu – crawler w tym budżecie
węzłów utknął w ogólnej gałęzi "MAIN/BURNER" (eksploracja kafelka palnika), nie docierając do
hamburger->MENU->BUFFER/CASCADE. Potwierdza to wcześniejszy wniosek: `doscroll=1` jest przy
obecnej szybkości emulacji niepraktyczny do eksploracji nawet wąsko ukierunkowanej – wymagałby
albo dedykowanej nawigacji "na sztywno" (bez ogólnego BFS), albo przyspieszenia emulatora.

## Pass Ghidra #2 – Weryfikacja: ekrany BUFFER/CASCADE/HEATING-2/SOLAR NIE wymagają przewijania

Analiza istniejących (już zebranych, bez scrolla) drzew crawlera (`menu_tree_bufcasc.json`,
`menu_tree_ch2b.json`, `menu_tree_solar.json`) pokazuje, że wszystkie podekrany ustawień nowo
odkrytych modułów są **już w pełni zebrane** bez potrzeby przewijania list — każdy ma małą,
stałą liczbę pól, w pełni odwiedzonych przez generyczny BFS (wszystkie taps prowadzą do tego
samego węzła, bez nowych dzieci):
- **BUFFER/SETTINGS**: 2 pola (Min. temp. top, Max. temp. bottom).
- **CASCADE/SETTINGS** (MAIN/SETTINGS pod "Power level"): 5 pól (Master/Slave1-3 power level,
  Slave boilers number).
- **HEATING 2/SETTINGS**: 6 pól (Comfort/Economical temp, Histeresis, Work mode [manual/weather –
  oba warianty przechwycone], Room sensor calib.).
- **SOLAR HEATING/SETTINGS**: 3 pola (Flow, Delta switch on/off).

**Wniosek**: wcześniejsza próba scrollowanego crawla tych ekranów (porzucona jako zbyt wolna) była
**niepotrzebna** – te konkretne ekrany nie mają przewijanych list, tylko siatkę 2x2(+pasek dolny)
pól na podekranie "SETTINGS", w pełni odkrywalną bez scrolla. Realne długie, przewijane listy
(jeśli istnieją – np. harmonogram 24h, kalibracja paliwa, lista alarmów w Historii) pozostają
osobnym, nierozwiązanym wątkiem – ale nie dotyczą tych czterech modułów.

## Pass Ghidra #2 – `13573` (czujnik temp. zewn.) i `13830` (IN17 config): negatyw, brak nowych ekranów

Przetestowano trzy nieprzetestowane wcześniej parametry typu "configuration" z `parametry.csv`:
- `13573` "Outside temperature sensor configuration" (zakres 0-2), wartości 1 i 2,
- `13830` "Input IN17 config" (zakres 0-2), wartość 1.

Wynik (crawler maxnodes=14 maxdepth=4 bez scrolla, identyczny budżet jak udane rundy
8453/8455/8456/kaskada): **żadna z trzech konfiguracji nie dodaje nowej pozycji menu** – drzewo
identyczne jak domyślne (HEATING 1, MENU->ALARM HISTORY, INFO). Prawdopodobnie te parametry
wpływają tylko na logikę odczytu/kalibracji czujnika (zewnętrzny czujnik temp., wejście cyfrowe
IN17), bez własnego ekranu ustawień w GUI – albo sterują zachowaniem istniejącego ekranu
(np. kalibracja czujnika zewnętrznego może być polem w ekranie pogodowym już odkrytym gdzie
indziej). Zamyka wątek dla tych dwóch parametrów jako "bez wpływu na strukturę menu".

## Pass Ghidra #2 – `13569`/`8194`/`8212`: negatyw (bez nowych ekranów)

- `13569` "Autoconfig activation"=0: drzewo identyczne jak domyślne.
- `8194` "Boiler program"=1: pokazuje ekran "BOILER" (Set temperature/Histeresis on/off) – ale
  to ekran **już znany** z domyślnego drzewa (`menu_tree_broad.json`), nie nowy.
- `8212` "Hot water 1 program"=2: drzewo identyczne jak domyślne.

Zamyka te trzy wątki jako "bez wpływu na strukturę menu" – dalsze przeszukiwanie parametrów typu
"configuration"/"program" z `parametry.csv` losowo daje malejące zwroty; pozostałe otwarte wątki
(funkcja zapisu do Historii alarmów, fizyczna ścieżka zapisu testu wyjścia) wymagają głębszej
analizy statycznej (vtable/Ghidra), nie dalszych przebiegów crawlera.

## Pass Ghidra #2 – Próba dynamicznego namierzenia instancji obiektu "historii" (vtable 0x80a43dc): negatyw

Zahookowano (UC_HOOK_CODE + dekodowanie adresu efektywnego z `func_xref2_shared.build()`) każdy
zapis do RAM (`0x20000000-0x20040000`), sprawdzając czy zapisywana wartość == adres vtable
`0x80a43dc` (konstruktor klasy z dwiema tablicami, opisany w poprzednim wpisie). Testowano w 3
scenariuszach: (1) cały boot od wektora resetu do pierwszego SVC, (2) `Gui()` + `start()` +
`settle2()` (uruchomienie GUITask), (3) jak wyżej + nawigacja hamburger->MENU->Historia alarmów.
**We wszystkich trzech – zero trafień.** Możliwe przyczyny: a) obiekt konstruowany przez
`ldm/stm` (kopiowanie bloku), niewidoczne dla `MI` (buduje mapę tylko dla pojedynczych
ldr/str/vldr/vstr), b) konstruktor w ogóle nieużywany w tej konfiguracji/ścieżce kodu (martwy
kod/inny wariant ekranu), c) prosty linear-sweep capstone nie wystarcza do znalezienia pośrednich
wywołań (wymaga realnego cross-referencingu jak w Ghidrze). Wątek "źródło danych ekranu Historii"
pozostaje otwarty, ale **wymaga narzędzi poza obecnym zestawem** (Ghidra z pełną analizą, nie
sam capstone/Unicorn) – rekomendacja: odłożyć do sesji z dostępem do Ghidry lub pogłębionego
narzędzia statycznego, nie dalszych prób tym samym podejściem.

## Pass Ghidra #2 – uzupełnienie: dekodowanie domyślnej maski harmonogramu CO/CWU

`schedule_active 0x08069714` był już rozstrzygnięty (maska 24-bitowa, bit=godzina, pewność S).
Dekodowanie wartości domyślnej z `parametry.csv` (`4194240 = 0x3FFF80`) dla **wszystkich** dni
tygodnia CO/CWU: bity 6–21 ustawione (16 bitów) = **godziny 06:00–21:59 "komfort"**, reszta doby
"ekonomiczny". To typowy fabryczny harmonogram (budzenie 6:00, koniec komfortu 22:00) – potwierdza
poprawność wcześniejszej interpretacji bez potrzeby dalszej emulacji.

## Pass Ghidra #2 – VideRoom PIN: ekran niedostępny bez symulacji wykrycia modułu (CAN)

Ekran "videROOM PIN" (`docs/TEKSTY_UI.tsv` #179, string `0x0806f860` "videRoom PIN %d") nie
występuje w żadnym dotychczas zebranym drzewie menu (`docs/menu_tree_*.json`) — wymaga
prawdopodobnie flagi "moduł wykryty" (analogicznej do `0x20024675` dla panelu głównego), czyli
**symulacji heartbeat/TPDO modułu VideRoom RÓWNOCZEŚNIE z nawigacją GUI** (menucrawl.py obecnie
nie wstrzykuje ramek CAN podczas chodzenia po menu). To wymaga nowego narzędzia łączącego
`Gui()` z okresowym wstrzykiwaniem CAN w tle (podobnie jak `sched.Sim.inject`, ale wywoływane
między krokami `g.run()`) – nie zrobione w tej rundzie, odłożone jako konkretne zadanie na
kolejną (narzędzie: "gui + wstrzykiwanie CAN w tle" – rozszerzenie `guisim.py` lub nowy skrypt).

## Pass Ghidra #2 – sprostowanie: "ekran VideRoom PIN" to po prostu linia na ekranie INFO (bez detekcji modułu)

Poprzedni wpis (potrzeba narzędzia GUI+CAN do zbadania "ekranu VideRoom PIN") był błędny –
`videRoom PIN %d` (string `0x0806f860`) to **statyczna linia na zwykłym ekranie INFO**
(`< MENU / INFO`, widoczna razem z wersją FW i modelem kotła: "igneoTouch v2.213 TE / Bio Compact
10kW / videRoom PIN 5460 / Controller by Estyma..."), wyświetlana zawsze, niezależnie od obecności
jakiegokolwiek modułu VideRoom na magistrali – to po prostu odczyt parametru `VideRoom PIN`
(0x2170/8560, RO) wyświetlany jako informacja identyfikacyjna panelu (PIN **generowany przez
panel**, służący do sparowania fizycznego modułu VideRoom z zewnątrz, a nie coś co panel odbiera
od modułu). Nie wymaga żadnego nowego narzędzia – zrzut `/tmp/cr/vr_info.png` (lokalny,
niewypchnięty do repo) potwierdza. Zamyka ten wątek całkowicie (nie "potrzebuje kolejnej rundy").
