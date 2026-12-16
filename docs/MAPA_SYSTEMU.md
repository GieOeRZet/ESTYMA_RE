# Mapa systemu sterowania (stan po rundach RE – aktualizowana na bieżąco)

Ten dokument to skrócony, uporządkowany przewodnik po logice całego firmware'u – indeks do pozostałych dokumentów. Pewność poszczególnych punktów jak w dokumentach źródłowych (W/S); to wyłącznie synteza, nie nowe ustalenia.

## 1. Rdzeń czasowy
- `main 0x08072D82` → `EstymaTask 0x08072C94` (tyk logiki 10 ms, `vTaskDelayUntil`) i `GUITask 0x08072C8A` (TouchGFX) jako zadania FreeRTOS, plus `CanRxTask`/`CanTxTask`.
- Centralny agregator zapotrzebowania na moc: **`FUN_080267C6`** (0–100%, uśrednia zadane temp. do 5 odbiorców vs temp. źródła) – wspólny dla modulacji pojedynczego kotła i regulatora kaskady.

## 2. Palnik (`docs/LOGIKA_PALNIKA.md`)
**Korekta (runda 83):** poniższy opis stanów jest z wczesnej rundy i jest nieaktualny. Obowiązuje: 0 Postój, 1 Rozpalanie, 2 Rozżarzanie, 5 Modulacja, 6 Wygaszanie, 7 Czyszczenie, 8 Podtrzymanie, 10 Alarm – `SPECYFIKACJA_ZAMIENNIKA.md` §3.
Obiekt `BO=0x20020C4C`. Maszyna stanów: 0 wył. → 1 rozpalanie (`burner_fireup`, detekcja płomienia po ≥ `Burner inertia`×60 ticków, timeout 10 min) → 2 praca (detekcja utraty płomienia po 3 min / timeout 30 min) → 5 wygaszanie → 8 dogaszanie. Detektor płomienia: jasność > próg przez 51 próbek. Zapłon: `BO+0x118=1` w 5. ticku rozpalania. Statystyki wydajności podajnika: bufor pierścieniowy 20 próbek, średnia ważona (`FUN_08063D44/DD8`).

## 3. Kocioł (pojedynczy) – `boiler_main_tick 0x08068A68`
Decyzja grzania (`FUN_08069158`): źródło gotowe + płomień + brak alarmu 3 + temp. poniżej progu. Liczniki przegrzania → alarmy 0xA0/0xA1. `obiekt+0x8` (pkt 9) – generyczna tablica rozgłoszeniowa do powiązanych obwodów, nie kaskada/drzwiczki (zamknięte, pewność S).

## 4. Kaskada kotłów (nowe, pewność S)
- `FUN_08020530` – regulator krokowy poziomu mocy (histereza czasowa wg `Cascade minimal/maximal energy[%]` i `…time to inc/dec power level[min]`).
- `FUN_080204A4` – dyspozytor co 1 s: ustala kolejność włączania kotłów (progi rosnące master→slave1→2→3), wysyła tryb pracy/stop.
- `FUN_0807369E`/`slave_poll 0x08073592` – SDO do/z kotłów podrzędnych (zadana temperatura, parametry `Remote boiler N requested temp`).

## 5. Obiegi grzewcze (CO) – `ch_circuit_control 0x0806E3C4`
Program: 0 wył / 1 eco / 2 harmonogram (`schedule_active 0x08069714`, maska bitowa 24h×7 dni) / 3 komfort. Krzywa grzewcza 3-punktowa (`map_linear 0x080252D6`). Czujnik pokojowy: `room_sensor_read 0x0806E834`.

## 6. CWU – `FUN_08071D38`
Histereza załącz/wyłącz, cyrkulacja co interwał, pompa przez generyczny sterownik. Bramkowana
przez resolver konfiguracji (pkt 6b) – gdy nieaktywna: `alarm_raise(0x1f)`+`alarm_raise(0x20)`.

## 6a. Bufor ciepła (zasobnik) – `buffer_tick 0x080264f4` / `buffer_update_temps 0x080266b8`
Histereza wokół T1-T3/góra/dół, modulacja mocy wg centralnego zapotrzebowania (`FUN_080267C6`),
rozgłoszenie stanu do powiązanych obwodów (pkt 9, tablica `obiekt+0x8`). Bramkowana przez
resolver konfiguracji (pkt 6b).

## 6b. Resolver konfiguracji/obecności podsystemów – `FUN_0802837c`
Centralny mechanizm decydujący, które obiegi (bufor/CH1-4/solar/kaskada/CWU) są fizycznie
obecne – odpytuje moduły CAN przez vtable, **sam nadpisuje** parametry "...configuration"
(np. `8454` "Hot water configuration") na podstawie wykrycia. Wynik bramkuje tiki obiegów
(potwierdzone dla bufora i CWU: `FUN_080281e4(*(obj+0x8c))==0` → obieg nieaktywny/alarm).
To prawdopodobnie główny mechanizm stojący za "menu zależne od wykrytej konfiguracji" – **wciąż
nie potwierdzono wprost powiązania z GUI** (czy TouchGFX czyta też ten sam resolver, czy tylko
parametry "...configuration" przez SDO/model ekranu Konfiguracja – efekt praktyczny jest ten sam).

## 7. Solar – `FUN_08073798`
Progi delta zał/wył, przegrzanie kolektora/zbiornika, zamarzanie; liczenie mocy z przepływu i ciepła właściwego.

## 8. Moduł Lambda (sonda tlenu) – `FUN_08073E10`
Dekodowanie TPDO (tlen×10, temp. spalin), walidacja zakresu + flaga obecności modułu.

## 9. Generyczne sterowniki wyjść (reużywane wszędzie)
- Pompa z zabezpieczeniem czasowym: `0x0806967C`.
- Zawór mieszający 3-drogowy: `0x08069428`.
- Alarmy: `alarm_raise 0x08025198` (nowy wpis, ring-buffer 20), `alarm_deactivate 0x08025104` (kasuje bit aktywny), `alarm_test 0x0802516C`, klasyfikacja `FUN_0802503C` (krytyczne: ID 0x33/0x8C; "przypomnienia": {0x32,0xA0,0xA1,0x34,0xFA..0xFE}).

## 10. Protokół CAN / SDO / parametry
Pełny opis: `docs/PROTOKOL_CAN.md`, `docs/PARAMETRY.md` (655 parametrów). Rejestr parametrów RAM `0x20008D84`, setter z kontrolą min/max `param_setter 0x08021812`.

## 11. GUI / interfejs
`docs/EMULACJA_GUI.md` – emulacja TouchGFX 1:1, teksty `docs/TEKSTY_UI.tsv` (495×8 jęz.), crawler menu `tools/menucrawl.py` (wyniki w `docs/menu_shots/`, JSON drzewa w toku).

## 12. Otwarte wątki (do kolejnych rund)
- [CZĘŚCIOWO] Lista ID alarmów: 26/37/24 literałowych miejsc wywołania raise/deactivate/test
  namierzonych statycznie (`tools/alarm_scan.py`, `docs/ANALIZA_FUNKCJI.md`), ale część ID jest
  obliczana dynamicznie (np. `FUN_0806e834`: `idx+0x14`/`idx+0x18`) i nie mieści się w skanie.
  Próba dynamicznego dopasowania ID→tekst na ekranie "Historia alarmów" nie powiodła się –
  ekran czyta z innego źródła niż tablica aktywnych alarmów pod `0x20024794` (patrz ANALIZA_FUNKCJI.md).
- [ZAMKNIĘTE] Bufor ciepła: `buffer_tick 0x080264f4` / `buffer_update_temps 0x080266b8` –
  namierzone przez dynamiczny func_param_xref (dostęp do parametrów T1-T3/góra/dół/energia%).
- [ZAMKNIĘTE, pewność S] Semantyka `obiekt+0x8`: generyczna, reużywalna tablica "powiązanych
  obwodów/peerów" (rozgłoszenie fault/gotowość/temperatura), używana identycznie przez kocioł
  i bufor – nie jest specyficzna dla kaskady ani czujników drzwi.
- Pełne drzewo menu – zależne od konfiguracji: zebrano płytkie drzewa bez przewijania dla
  3 konfiguracji (`docs/menu_tree_broad.json` 10 węzłów, `menu_tree_cascade.json` 13 węzłów z
  ekranem CASCADE/Master+Slave power level, `menu_tree_buffer.json` 13 węzłów z ekranem Buffer
  min/max temp). Próba przebiegu z przewijaniem (`doscroll=1`) ponownie okazała się
  niepraktycznie wolna (>500s realnego czasu emulacji na pojedynczym węźle z wieloma polami
  nastaw) – przerwana. Crawler z przewijaniem wymaga albo znacznie mniejszego zakresu
  kandydatów na węzeł, albo szybszej emulacji; na razie pełne drzewo budowane ręcznie/częściowo
  (parametry per ekran znane z `docs/parametry.csv` + `docs/TEKSTY_UI.tsv`, połączenie z
  `FUN_0802837c` – resolverem obecności podsystemów – jako źródłem reguł widoczności).
- **Nowo znaleziony kluczowy element** `FUN_0802837c` (0x0802837c) – centralny resolver
  obecności/konfiguracji podsystemów (bufor/CH1-4/solar/kaskada), prawdopodobnie źródło reguł
  "które ekrany menu pokazać zależnie od wykrytej konfiguracji". Powiązanie z kodem GUI
  (TouchGFX) – nie zbadane, priorytet na kolejną rundę.
- Mapowanie bitów RPDO dla zapłonu/dmuchawy/podajników (wyjścia fizyczne per moduł CAN) –
  próba pod emulacją dała wynik szumowy (wartości zmieniające się niezależnie od testowanego
  wyjścia), odłożone do czasu dokładniejszej emulacji modułów/stanu palnika.

## 16. Dodatek – runda 3: mapa menu pogłębiona (BUFFER/CASCADE/HEATING-2/SOLAR bez scrolla domknięte), seria negatywów parametrycznych

- **[ZAMKNIĘTE]** Ekrany BUFFER/CASCADE/HEATING-2/SOLAR (SETTINGS) są **w pełni zebrane bez
  przewijania** – każdy ma małą, stałą liczbę pól (2–7), odkrywalną zwykłym BFS bez scrolla.
  Wcześniejsza ocena "wymaga scrolla" była błędna dla tych 4 ekranów – scroll pozostaje otwartym
  wątkiem tylko dla ewentualnych innych, faktycznie długich list (harmonogram 24h, historia
  alarmów), nie dla ustawień modułów.
- **Seria testów nowych/nieprzetestowanych parametrów konfiguracyjnych z `parametry.csv`** –
  wszystkie dały negatyw (brak nowych ekranów menu): `13573` (czujnik temp. zewn., wart. 1 i 2),
  `13830` (IN17 config, wart. 1), `13569` (autoconfig=0), `8194` (Boiler program=1 – pokazuje
  już znany ekran BOILER), `8212` (Hot water 1 program=2). Wniosek: większość parametrów typu
  "configuration"/"program" w CSV **nie** steruje widocznością menu – tylko `8453`/`8455`/`8456`
  (liczba CH / bufor / solar) i para kaskady (`13580`/`13594`) to robią; reszta to parametry
  logiki regulacji/kalibracji bez własnego ekranu.
- **Alarm ID→nazwa, retry**: potwierdzony negatyw niezależnie od kolejności wywołań – ekran
  Historii nie reaguje na `alarm_raise` wcale (ten sam, stały zestaw tekstów dla każdego z 15
  testowanych ID). Analiza statyczna funkcji klasyfikującej (`FUN_0802503C`, wywoływana z
  `0x08024e6c`) ujawniła, że obiekt nadrzędny ma **dwie odrębne tablice**: aktywne alarmy
  (20×0xC B, offset `+0xc`) ORAZ osobny log/historię (10×0x18 B, zerowany przez `FUN_08024f98`)
  – potwierdza wcześniejszą hipotezę "osobne źródło danych dla ekranu Historii". Konstruktor tego
  obiektu (`~0x801ddc0`, vtable `0x80a43dc`) zlokalizowany statycznie, ale wywoływany przez
  wskaźnik (brak literalnego `bl`) – adres instancji (globalnej) nieznaleziony w tej rundzie;
  wymaga analizy w Ghidrze z pełnym cross-referencingiem (poza zasięgiem prostego skanu
  capstone/linear-sweep). Wątek pozostaje otwarty, z konkretniejszym tropem niż wcześniej.
- **Wyjście fizyczne testu**: `FUN_08020640` (kandydat "obiekt zapłonnika") odrzucony – to
  generyczny filtr uśredniający, bez zapisów do peryferiów. Wątek pozostaje otwarty bez nowego
  tropu.
- **Ocena ogólna**: mapa menu zależna od konfiguracji jest już praktycznie kompletna na poziomie
  "które moduły dodają jakie ekrany". Dalsze zyski wymagają albo głębszej pracy w Ghidrze
  (alarm history, wyjścia fizyczne), albo innego kierunku pracy wskazanego przez użytkownika.

## 13. Dodatek – regulacja O2 (lambda), runda 4 dynamicznego mapowania

Parametry progu O2 (`8526` "Oxygen for 30% power", `8530` "Oxygen for 100% power", `14109`
"Oxygen target [0.1%]", `13829` "Lambda oxygen control" enable) **nie są dotykane przez żadną
z 71 zmapowanych dotąd funkcji** nawet po dedykowanym scenariuszu z symulowanymi ramkami CAN
modułu Lambda (węzeł 0x50) i włączonym `13829=1` (`tools/func_xref4.py`, scenariusz
`lambda_o2_ctrl`). Jedyna funkcja dotykająca tematu Lambda to generyczny watchdog komunikacji
`0x8073d38` (odczyt/zapis `8480` surowe O2, `14111` uśrednione O2, `8483` obecność modułu,
`13914/13915` wersja SW modułu) — sam odbiór/dekodowanie danych, bez regulacji. Prawdopodobna
przyczyna: pętla regulacji O2 uruchamia się tylko gdy palnik jest w stanie "praca"/modulacja
(nasze scenariusze nie doprowadzają realnie do tego stanu bez pełnej symulacji czujników
płomienia/temperatury), albo funkcja jest osiągalna tylko przy konkretnym, nie dotąd
wypróbowanym ustawieniu progu `13829`/trybu palnika. Otwarte do kolejnej rundy.

## 14. Dodatek – 3 kolejne drzewa menu z crawlera (solar/CH2/broad głębszy)

- **Solar aktywny** (`cfg {"8456":1}`, `docs/menu_tree_solar.json`): potwierdzony ekran
  **"SOLAR HEATING"** zamiast "Ogrzewanie obwód 1" na 3. pozycji listy MENU – menu **jest**
  zależne od konfiguracji (co najmniej na poziomie podmiany pozycji listy), z polami "Flow
  [l/min]", "Delta switch on/off [°C]" – zgodnie z opisaną logiką `FUN_08073798`.
- **Próba CH2** (`cfg {"8453":1,"8293":2}` – włączenie "CH program" obwodu 2 na "Harmonogram",
  `docs/menu_tree_ch2.json`): **"Ogrzewanie obwód 2" NIE pojawiło się** w niewinniętej (bez
  przewijania) liście MENU – lista pozostała identyczna jak domyślna (Kocioł/Palnik/Ogrzewanie
  obwód 1/Historia alarmów). Wniosek częściowy: albo CH2-4 wymagają osobnego parametru "liczba
  obwodów" (nieznalezionego dotąd w `parametry.csv`), albo są dostępne tylko po przewinięciu listy
  niezależnie od tego pojedynczego ustawienia, albo ten wariant GUI/produktu ogranicza widoczny
  wybór do jednego obwodu CH mimo 4 instancji struktury w pamięci. Do zweryfikowania: przewinięta
  wersja tej samej konfiguracji.
- **Głębszy przebieg domyślny** (`docs/menu_tree_broad_deeper.json`, maxdepth=4): bez nowych
  pozycji menu ponad już znane (BOILER, BURNER+ustawienia, HEATING 1+ustawienia, ALARM HISTORY,
  INFO) – przy domyślnej konfiguracji i braku przewijania drzewo menu wydaje się już w pełni
  zbadane na tym poziomie głębokości.

## 15. Dodatek – runda 2 crawlerów: pełne potwierdzenie menu zależnego od konfiguracji

- **`8453 "Heating configuration"=2`** (`docs/menu_tree_ch2b.json`): potwierdzone, że ten
  parametr to **liczba aktywnych obwodów CO (1-4)**, nie on/off – przy wartości 2 pojawia się
  pełny, działający kafelek/ekran **"OGRZEWANIE 2"** w siatce szybkiego dostępu ekranu głównego
  (`docs/menu_shots/2059013f.png`), identyczny layoutem do OGRZEWANIE 1. To rozstrzyga wcześniej
  otwarty wątek (próba z `8293` per-obwodowym "CH program" nie dawała efektu).
- **Bufor + kaskada razem** (`cfg {"8455":1,"13580":1,"13594":2}`, `docs/menu_tree_bufcasc.json`):
  potwierdzone, że **oba** ekrany pojawiają się jednocześnie i niezależnie – "BUFFER" jako
  4. pozycja listy MENU (podmienia "Historia alarmów" na tej pozycji, która przesuwa się dalej),
  "CASCADE" jako kolejna pozycja po przewinięciu/kolejnym wejściu do MENU, z pełnym podekranem
  "Master/Slave 1-3 power level, Slave boilers number". Menu nie jest więc zestawem rozłącznych
  wariantów – każdy wykryty/skonfigurowany moduł dokłada swoją pozycję niezależnie od innych.
- **Głębszy przebieg domyślny (maxdepth=5)** (`docs/menu_tree_broad_d5.json`): bez nowych pozycji
  menu ponad znane wcześniej – przy konfiguracji domyślnej (tylko 1× CO, bez bufora/solaru/
  kaskady) drzewo menu najwyraźniej jest już kompletnie zbadane na tym poziomie (bez przewijania
  list ustawień wewnątrz ekranów, co pozostaje osobnym, kosztownym wątkiem).

**Wniosek ogólny**: potwierdzono mechanizm „menu jako suma niezależnie włączanych modułów” -
każdy z `8453` (liczba obwodów CO), `8455` (bufor), `8456` (solar), `13580`/`13594` (kaskada)
niezależnie dokłada swoją pozycję/pozycje do listy MENU i/lub siatki szybkiego dostępu, zgodnie
z wynikiem resolvera `FUN_0802837c` (dla modułów wykrywanych automatycznie) lub wprost z wartości
parametru (dla liczby obwodów CO). To domyka główny cel sesji na poziomie koncepcyjnym; dalsza
praca to już tylko wyczerpujące zebranie wszystkich kombinacji i głębsze przeszukanie (przewijanie
list, głębsze menu ustawień) – następne rundy.

## 17. Dodatek – wyjścia fizyczne ROZWIĄZANE (22/22) + ramka 0x201

- Długo otwarty wątek „fizyczny zapis testu wyjścia” zamknięty: parametry `… test` są 3-stanowe
  (0=auto, 1=wymuś WYŁ, 2=wymuś ZAŁ); wcześniejsze negatywy wynikały z zapisu 1 zamiast 2 i z
  niemonitorowania ramki `0x201`. Pełna mapa 22 wyjść → bajt/bit RPDO: `PROTOKOL_CAN.md` §7c.
- `0x201` = moc dmuchawy %·36 dla węzła 1 (zewn. sterownik wentylatora), równolegle z PWM TIM2 (§5d).
- Testy podajników są impulsowe (autokasowanie ~1 s, `0x08063F88`).
- Konsekwencja dla zastąpienia panelu: znany jest komplet bitów, którymi panel steruje wyjściami
  przez CAN IO BIG / CAN IO 0 / moduły 0x27x.

## 18. Klasyfikacja funkcji: biblioteka vs aplikacja (`tools/klasyfikuj_funkcje.py`)

Wynik: `docs/klasyfikacja_funkcji.tsv` (addr, size, klasa, nazwa, osiągalna_z, n_wywołujących, ram, mmio, uzasadnienie).
Klasa z `?` = średnia/niska pewność (S/N), bez `?` = wysoka (W).

**Granice funkcji:** 2555 funkcji z Ghidry pokrywa tylko 250 KB z ~612 KB kodu (0x08010000–0x080A6000).
Emulator wykonał 1998 bloków poza tymi granicami (głównie 0x08011000–0x0801E000 przy starcie).
Luki (360, 362 KB) podzielono na 367 dodatkowych „funkcji” `LUKA_xxxxxxxx`. Początki wzięto z celów BL zaczynających się od PUSH, ze starego katalogu i z wykonanych bloków.
Duże bloki z luk (powyżej 4 KB) mają klasę obniżoną do `?`, bo granice wewnątrz nie zostały wykryte.
Przykład: `LUKA_08011ce8` (48 KB, wykonywana przy starcie, liczne zapisy stałych do RAM parametrów), najpewniej rejestracja/inicjalizacja tablicy parametrów [N].

**Dowody (w kolejności siły):**
1. Asercje ze ścieżkami źródeł (odwołania `ldr`/`adr` do stringów). `touchgfx\framework\source\…` daje 24 kotwice TouchGFX (Color, Application, Bitmap, Slider, CanvasWidget, Canvas, LCD16bpp, HAL, DMA). `igneoTFT\gui\src` daje GUI Estymy [W].
2. Funkcje nazwane, xref parametrów i dostęp do adresów RAM parametrów (`parametry.csv`) wskazują aplikację [W].
3. Instrukcje systemowe (svc/basepri/ldrex/cpsid) i kotwice FreeRTOS wskazują FreeRTOS. MMIO peryferiów wskazuje HAL [W].
4. Kierunek wywołań BL: biblioteka nie woła bezpośrednio aplikacji. Wołający aplikację to aplikacja (domknięcie w górę: 109→273 funkcji). Wołani przez bibliotekę to biblioteka (39→71). **Konfliktów: 0**, czyli reguła spójna [W].
5. Pokrycie dynamiczne (`tools/pokrycie.py` → `docs/pokrycie_dynamiczne.json`): faza start 4167 bloków, logika 1905, CAN 198, GUI 7295. Funkcja wykonana tylko w GUI i bez RAM aplikacji to `TOUCHGFX?`. Funkcja bez globali, wykonywana w GUI i w logice/CAN, to `RUNTIME` [S].
6. Vtable: 297 tablic metod, 789 funkcji. Klasa większości w tablicy przechodzi na nieustalone metody. Metody obecne w 3+ tablicach to metody bazowe (dziedziczone) i nie są przypisywane [S].
7. Sąsiedztwo adresowe (IAR układa moduł w ciągły blok) [N].

**Wynik (bajty kodu, 612 KB):**

| strona | pewne (W) | średnie/niskie (S/N) |
|---|---|---|
| APLIKACJA Estymy (logika + GUI) | 91 KB (15%) | 113 KB (18%) |
| BIBLIOTEKI (TouchGFX, FreeRTOS, HAL, runtime IAR) | 32 KB (5%) | 169 KB (28%) |
| DANE w obszarze kodu (tablice, źle dekodowane) | 66 KB (11%) | — |
| NIEUSTALONE | 46 KB (7%) | 96 KB (16%) |

Szacunek całości: aplikacja ok. 1/3, biblioteki ok. 1/3, dane ok. 1/10 obszaru kodu, reszta nieustalona.
Biblioteki to głównie TouchGFX (`TOUCHGFX?` 96 KB). Moduły TouchGFX i GUI Estymy są przemieszane w 0x0803C000–0x08068000.
Logika kotła skupia się w 0x08010000–0x08030000 i 0x0806E000–0x08076000.

**Ograniczenia:** klasa `TOUCHGFX?` opiera się głównie na kryterium „wykonywane tylko w GUI, bez RAM aplikacji”. Część z tych funkcji to widgety Estymy bez dostępu do parametrów.
Precyzyjny podział wymagałby sygnatur TouchGFX (FLIRT/BSim z biblioteki `touchgfx_core.a` tej samej wersji), których nie mamy.

**Mapa obszarów (16 KB, dominujące klasy):**

| obszar (16 KB) | dominujące klasy (% bajtów) |
|---|---|
| 0x08010000 | APP-logika 99 |
| 0x0801c000 | APP-logika 68, ? 19 |
| 0x08020000 | ? 63, APP-logika 34 |
| 0x08024000 | APP-logika 50, ? 24, LIB-runtime 19 |
| 0x08028000 | DANE 79 |
| 0x0802c000 | DANE 99 |
| 0x08030000 | LIB-HAL 99 |
| 0x08038000 | DANE 93 |
| 0x0803c000 | LIB-TouchGFX 64, APP-GUI 32 |
| 0x08040000 | LIB-TouchGFX 49, APP-GUI 35 |
| 0x08044000 | LIB-TouchGFX 75, APP-GUI 22 |
| 0x08048000 | ? 38, APP-GUI 26, LIB-TouchGFX 25 |
| 0x0804c000 | APP-GUI 36, LIB-TouchGFX 35, DANE 18 |
| 0x08050000 | LIB-TouchGFX 45, APP-GUI 34, ? 11 |
| 0x08054000 | ? 34, LIB-TouchGFX 34, APP-GUI 29 |
| 0x08058000 | APP-GUI 39, LIB-TouchGFX 21, DANE 19 |
| 0x0805c000 | APP-GUI 55, LIB-TouchGFX 25, ? 14 |
| 0x08060000 | APP-GUI 37, APP-logika 34, ? 17 |
| 0x08064000 | APP-logika 26, LIB-FreeRTOS 23, LIB-TouchGFX 22 |
| 0x08068000 | LIB-FreeRTOS 72, APP-logika 14, ? 10 |
| 0x0806c000 | LIB-FreeRTOS 33, APP-logika 22, ? 21 |
| 0x08070000 | APP-logika 49, LIB-HAL 29, ? 11 |
| 0x08074000 | ? 66, APP-logika 20 |
| 0x08078000 | LIB-HAL 91 |
| 0x0807c000 | ? 56, APP-GUI 31 |
| 0x08080000 | APP-GUI 89, ? 10 |
| 0x08084000 | APP-GUI 54, ? 45 |
| 0x08088000 | ? 97 |
| 0x0808c000 | ? 98 |
| 0x08090000 | LIB-FreeRTOS 97 |
| 0x08094000 | ? 98 |
| 0x08098000 | LIB-TouchGFX 96 |
| 0x0809c000 | LIB-TouchGFX 50, ? 36, LIB-FreeRTOS 12 |
| 0x080a0000 | ? 57, LIB-TouchGFX 41 |
| 0x080a4000 | LIB-TouchGFX 37, APP-logika 37, ? 23 |

## 19. Zasoby GUI: bitmapy TouchGFX (`tools/wyciagnij_bitmapy.py` → `zasoby/`)

- Tablica deskryptorów `BitmapData` @ **0x08064450**, **188 wpisów × 20 B**: `{data*, extraData*, szer|wys<<16, solidRect (pakowane), szer|wys}` [W]. Wykryta jako najdłuższy ciąg wskaźników do obszaru zasobów (0x080A6000+) ze stałym krokiem 20 B.
- Format: **RGB565 LE, 2 B/px**, plus opcjonalny kanał alfa **A8 (1 B/px)** w `extraData`. Potwierdzone różnicami adresów sąsiednich wskaźników: stosunek 2,00 B/px dla wszystkich 188 wpisów, alfa 1,00 B/px dla 109 [W].
- Indeks wpisu = ID bitmapy w kodzie TouchGFX (`BITMAP_..._ID`) [Ś]. Nazw symbolicznych binarka nie zawiera.
- Wyjście: `zasoby/bitmapy/bmp_NNN_WxH.png` (188 plików), `zasoby/bitmapy.tsv` (id, adresy, wymiary, alfa, duplikaty), `zasoby/arkusz_bitmap.png` (przegląd z numerami).
- Zawartość: schemat podajnik/zasobnik (0), 3 modele kotłów (11–13), palnik (17), ikony obiegów CO/CWU/solar/pompy/wentylatora/WiFi/zegara/trybów (AUTO/MAN/eco/comfort), przyciski OK/+/−, suwaki, paski temperatury, osie czasu 0–24.
- Teksty UI wyciągnięto wcześniej: `docs/TEKSTY_UI.tsv`, `docs/napisy.tsv`. **Fonty** (glyph tables TouchGFX) jeszcze nie wyciągnięte.

## 20. Zasoby GUI: fonty TouchGFX (`tools/wyciagnij_fonty.py` → `zasoby/fonty/`, `zasoby/fonty.tsv`)

- **6 fontów** (ConstFont). Deskryptory 4-słowowe od ~0x08051920: `{obiekt RAM 0x2002457x–0x2002461x, wskaźnik kerning 0x080A5B3C+, tablica GlyphNode, piksele}` [W].
- **GlyphNode = 14 B**: `u32 dataOffset, u16 unicode, u8 szer, u8 wys, u8 top, i8 left, u8 advance, u8 0xFF, u16 0` [W]. Pierwszy rekord tablicy to nagłówek (unicode 0x02).
- **Piksele: A4** (4 bit alfa), ciasno upakowane (bez wyrównania wierszy do bajtu), **niższy nibble = pierwszy piksel** [W]. Potwierdzone wizualnie i po rozmiarach: 0,50 B/px dla każdego glifu.
- Spójność układu danych (koniec jednego fontu = początek następnego): font 1 → 5 (0x08039E20), font 3 → 6 (0x0802D90C), font 6 → 2 (0x080319B4) [W].

| font | wys. | glify | tablica | piksele | uwagi |
|---|---|---|---|---|---|
| 1 | 21 | 151 (0x20–0x21B) | 0x08068218 | 0x08037978 | Latin + PL/CZ/RO, krój typu Roboto Condensed |
| 2 | 27 | 126 | 0x0806DCD0 | 0x080319B4 | j.w. |
| 3 | 36 | 94 | 0x0806EAFC | 0x08029490 | j.w. |
| 4 | 13 | 75 (0x20–0x17D) | 0x0806F030 | 0x0806D598 | mały |
| 5 | 60 | 18 (0x20–0x3A) | 0x08074730 | 0x08039E20 | cyfry/duże wartości |
| 6 | 86 | 18 (0x20–0x3A) | 0x0807483C | 0x0802D90C | największe cyfry |

- Piksele fontów leżą **w obszarze kodu** (0x08029490–0x0803BDEF, 0x0806D598), wstawione między funkcje. To wyjaśnia bloki „DANE”/źle zdekodowane w klasyfikacji §18 (0x08029490, 0x080319B4, 0x08037978 itd.).
- Wyjście: arkusze `zasoby/fonty/font_N_hXX.png` (glify ×2) i `zasoby/fonty.tsv` (font, unicode, znak, wymiary, top/left/advance, offset).

## 21. Klasyfikacja funkcji — wersja 2 (krok „doprecyzowanie”)

Zmiany względem §18 (`tools/klasyfikuj_funkcje.py`, wynik `docs/klasyfikacja_funkcji.tsv`):
1. **Znane dane w obszarze kodu** odjęte od „kodu” (z RE zasobów, §19–20): teksty UI 0x08074A2C–0x080A6000 (≈ 190 KB), piksele 6 fontów (≈ 63 KB), tablice glifów, tablica `BitmapData`, tablica wskaźników tekstów 0x080697B8 (15,8 KB). W §18 były one błędnie liczone jako funkcje (stąd część „LIB-TouchGFX 96%” w 0x08098000+). Luki Ghidry przecięte z tymi zakresami (297 dodatkowych bloków).
2. **Pokrycie per ekran GUI** (`tools/pokrycie_ekranow.py` → `docs/pokrycie_ekranow.json`, 18 ekranów): funkcja wykonywana na ≥ 90% ekranów bez RAM aplikacji → `TOUCHGFX?` (szkielet); na 1–2 ekranach → `GUI_ESTYMA?` (widok). **Walidacja na kotwicach ze ścieżek źródeł:** kotwice TouchGFX wykonane na ekranach to 7 × „wszystkie”, 0 × „1–2” (reguła szkieletu wsparta); kotwic Estymy wykonanych na ekranach jest tylko 1 (leży w „1–2”) — reguła widoku ma **słabą walidację** [N/Ś].
3. Kierunek wywołań i vtable bez zmian (§18).

**Wynik (bajty, 612 706 B; w tym 303 KB = 49% to dane):**

| klasa | funkcji | bajty | % kodu bez danych (309 KB) |
|---|---|---|---|
| APLIKACJA (logika + GUI Estymy), pewne + `?` | 1043 | 180 KB | 58% |
| BIBLIOTEKI (TouchGFX, FreeRTOS, HAL, runtime), pewne + `?` | 773 | 86 KB | 28% |
| NIEUSTALONE (`NIEOSIAGALNA`, `INNE?`) | 451 | 43 KB | 14% |
Pewne (bez `?`): aplikacja 85 KB (27%), biblioteki 18 KB (6%). Nieustalone spadło z 23% (§18) do 14% kodu.

**Ograniczenia:** 14% nadal nieustalone (funkcje bez wykonania w żadnej fazie, bez RAM aplikacji, bez kotwic); `TOUCHGFX?` (55 KB) to głównie „wykonywana tylko w GUI / na każdym ekranie”, bez dowodu ze źródeł; pokrycie obejmuje tylko 18 odtworzonych ekranów, więc kod widoków niewykonanych w emulatorze (alarmy, harmonogramy, ekrany zależne od modułów) wpada do „nieustalone”. Pełny podział nadal wymaga Ghidry z sygnaturami TouchGFX.

**Mapa obszarów (16 KB):**

| obszar (16 KB) | dominujące klasy (% bajtów) |
|---|---|
| 0x08010000 | APP-logika 99 |
| 0x0801c000 | APP-logika 72, ? 17 |
| 0x08020000 | ? 63, APP-logika 34 |
| 0x08024000 | APP-logika 52, ? 24, LIB-runtime 15 |
| 0x08028000 | DANE 77 |
| 0x0802c000 | DANE 100 |
| 0x08030000 | DANE 100 |
| 0x08034000 | LIB-HAL 55, DANE 44 |
| 0x08038000 | DANE 87, LIB-TouchGFX 12 |
| 0x0803c000 | LIB-TouchGFX 48, APP-GUI 47 |
| 0x08040000 | APP-GUI 45, LIB-TouchGFX 42 |
| 0x08044000 | LIB-TouchGFX 63, APP-GUI 34 |
| 0x08048000 | ? 38, APP-GUI 32, LIB-TouchGFX 24 |
| 0x0804c000 | APP-GUI 39, LIB-TouchGFX 32, DANE 18 |
| 0x08050000 | APP-GUI 50, LIB-TouchGFX 32, ? 11 |
| 0x08054000 | APP-GUI 43, LIB-TouchGFX 27, ? 27 |
| 0x08058000 | APP-GUI 41, LIB-TouchGFX 20, DANE 19 |
| 0x0805c000 | APP-GUI 58, LIB-TouchGFX 20, ? 16 |
| 0x08060000 | APP-GUI 37, APP-logika 34, ? 18 |
| 0x08064000 | APP-logika 23, DANE 23, LIB-TouchGFX 22 |
| 0x08068000 | DANE 82, APP-logika 14 |
| 0x0806c000 | DANE 52, APP-logika 23, APP-GUI 13 |
| 0x08070000 | APP-logika 50, LIB-HAL 29, ? 12 |
| 0x08074000 | DANE 99 |
## 22. Ekrany GUI ↔ zasoby (krok 3): `docs/EKRANY_ZASOBY.md`

`tools/ekrany_zasoby.py` + `tools/ekrany_doc.py`: dla każdego węzła z 12 drzew menu (`docs/menu_tree_*.json`, każde z własną konfiguracją) ekran odtworzono ze ścieżki dotknięć i zebrano odczyty tablicy tekstów oraz tablicy `BitmapData` w oknie rysowania. **18 unikalnych ekranów**, 3 węzły z jednej konfiguracji odrzucone (klucz tekstów niezgodny przy odtwarzaniu). Wynik: `docs/EKRANY_ZASOBY.md` (zrzut ekranu + bitmapy specyficzne + teksty PL + tabela dotknięć → nawigacja/parametr, plus odwrotna tabela „bitmapa → ekrany”), `docs/ekrany_zasoby.json`, montaże `zasoby/ekrany/ekran_NN.png`. **76 z 188 bitmap** zaobserwowano na odtworzonych ekranach; 112 nie (ekrany zależne od modułów/alarmów/stanu kotła, animacje, stany przycisków).

## 23. Klasyfikacja v3 – propagacja (tools/klasyfikuj_v3.py)
Bez Ghidry z sygnaturami: glosowanie po grafie wywolan (bl/b.w/blx + wskazniki w calym obrazie) i po sasiedztwie adresowym na funkcjach NIEOSIAGALNA/INNE? z v2 (iteracyjnie). Wynik (docs/klasyfikacja_funkcji_v3.tsv, kolumny klasa_v3/powod_v3): APLIKACJA 65,5%, BIBLIOTEKI 28,3%, NIEUSTALONE 6,2% (bylo 58,3/27,7/14,0). Pewnosc dodanych etykiet: N ('?') – "wolana tylko przez aplikacje" nie wyklucza funkcji bibliotecznej uzywanej tylko przez aplikacje.

## 24. Klasyfikacja v4 + proba Ghidry i zrodel bibliotek (tools/klasyfikuj_v4.py)
- v4 = v3 + (a) 40 funkcji odwolujacych sie do sciezek zrodel TouchGFX w napisach assert (MVPApplication.hpp itd.) -> TOUCHGFX [W]; (b) FUN_08021a20 (10 KB, lancuch wywolan konstruktora parametru 0x8024700) -> inicjalizacja tablicy parametrow = APP [Ś]. Wynik: APLIKACJA 68,7%, BIBLIOTEKI 28,6%, NIEUSTALONE 2,7% (128 funkcji, ~8 KB, w wiekszosci male thunk/akcesory).
- Ghidra 11.4.3 zbudowana ze zrodel (prepDev, Java 21; bez PostgreSQL/CDT) i uruchomiona headless na obrazie: z zasiewem tylko wektorow znajduje 1780 funkcji (67% naszych 2360), z 169 nieustalonych v3 widzi 19 – nie poprawia klasyfikacji (brak sygnatur IAR/TouchGFX, brak natywnego dekompilatora).
- Zrodla jawne dostepne w sesji: FreeRTOS-Kernel, stm32f4xx_hal_driver, framework TouchGFX w repo uzytkownikow (np. Namsange/TouchGFXF429). Dopasowanie sygnatur nie jest oplacalne: pozostale nieustalone to male funkcje, a okolice FreeRTOS (0x8066-0x806e) maja ~5 funkcji nieustalonych. Napisy .cpp (Color, Container, Application, Bitmap, Slider, CanvasWidget, Canvas, LCD16bpp, HAL, DMA) nie maja referencji w kodzie (martwe rodata) – daja tylko liste zlinkowanych plikow frameworka.
