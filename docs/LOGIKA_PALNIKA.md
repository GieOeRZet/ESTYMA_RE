# Logika palnika / kotła – ustalenia z emulacji (stan: w toku)

> **Dziennik dochodzenia (rundy 1–89).** Obowiązujący opis: `SPECYFIKACJA_ZAMIENNIKA.md` i `PSEUDOKOD_STEROWNIKA.md`. Tezy obalone w tym pliku (m.in. rundy 5, 6, 8, 10, 12–14, 36–38): `AUDYT_SPOJNOSCI.md` §B. Pomiary rund 4–36 z harnessów zapisujących 0x299F = 1 dotyczą **drewna**.
>
> Znaki [N] i [Ś] w tym pliku pokazują stan wiedzy z dnia danej rundy. Pytania o palnik, pompy, CO, CWU, bufor, magazyn i alarmy zamknęły rundy 62–99; bieżący stan każdego tematu jest w PSEUDOKOD i ALARMY, a lista spraw tylko na sprzęt w `PLAN_TESTOW_SPRZET.md`.

Wszystko z analizy statycznej + emulacji Unicorn (bez sprzętu). Pewność: Ś = średnia, N = niska.

## Obiekty i adresy [W = zweryfikowane w emulatorze]
- **Obiekt kotła** (klasa z `0x08068A68`, ~1 s tick: licznik `[obj+0x210+0x1c]` modulo 10): duży obiekt, wskaźnik palnika w `[obj+0x8c]`; stan palnika kopiowany do `obj+0xc` = parametr 0x2007 (RAM 0x20020F6C) [W].
- **Obiekt palnika** @ `0x20020C4C` [W]: bajt stanu `+0x11C` (RAM 0x20020D68), tryb pracy `+0xF2`, bajt „żądanie pracy” `+0x1C4` (RAM 0x20020E10), flaga „aktywny” `+0x1C5`, licznik ticków `+0x234`. Funkcja głównego tyknięcia: **0x08062B0C**; maszyna stanów (tbb, stany 0..10): **0x08062F20**; ścieżka stanu „bezczynny/wyłączony”: 0x08063240; reset: 0x08063690.
- Tick palnika wywoływany z planisty zadań `0x080247C8` (lista obiektów z licznikami) z EstymaTask [W].
- **Stan trwały w BKPSRAM (0x40024154)**: przy starcie (0x08063FC2) stan = `[node]`, flaga = `[node+0x20]`; gdy flaga = 0 → stan 6 [W]. Zapis zwrotny przy każdym ticku (0x08062BC4/BC8). Wniosek: stan palnika przeżywa reset zasilania [Ś].
- Stan 6 po zimnym starcie (pusty BKPSRAM) = „zatrzymany/gotowy po resecie”; wyjście z 6 wymaga ustawienia stanu 0 i żądania pracy (`+0x1C4` = 1/2) [W: wymuszenie zapisu stanu 0 → palnik przechodzi do 0, dmuchawa 100→0, podajnik 1→0].
- Wyjścia palnika (parametry): 0x2251 podajnik zasobnika, 0x2252 podajnik palnika, 0x2253 zapalarka, 0x2254 dmuchawa [%] (zapis dmuchawy: funkcja 0x080258D8, rampa ze skokiem do 100 %, potem wartość docelowa; w stanie 6 po inicjalizacji 100→50).

## Wnioski z przebiegów (`tools/burn_run.py`, `burn_trace.py`, `burn_force.py`; surowe `docs/burn_*_raw.json`)
1. Temperatury z TPDO (kocioł/podajnik/CWU/zewn.) przy braku żądania pracy **nie uruchamiają** palnika – stan pozostaje 6 niezależnie od 150..850 dC kotła i programu 0x2002 = 1/2/3 [W].
2. Samo wymuszenie `+0x1C4` nie wystarcza (stan 6 blokuje, bo flaga `+0x1C5` nigdy się nie ustawia); po ręcznym wyzerowaniu stanu palnik wchodzi w stan 0 i wyłącza wyjścia [W].
3. Brakuje jeszcze: źródła „żądania pracy” (zapisy do `obj+0x1C4` nie pojawiły się w 12 000 ticków – ustawiane prawdopodobnie przez logikę zapotrzebowania kotła w 0x08068A68 po spełnieniu warunków: harmonogram czasu RTC, `0x2208` histereza, `0x2003` temperatura zadana) – **kolejny krok**.
## Skalowanie NTC (`tools/ntc_cal.py`, `docs/ntc_cal.json`)
**[OBALONE w r.96]** Wartości niżej mierzono po 0,3 s, przed ustaleniem filtra czujnika. Są zawyżone nawet o 18 °C. Obowiązuje jedna krzywa: `ntc2_cal.json`.
Surowe u16 w TPDO2 w0 CAN IO BIG → 0x2001 [dC]: raw<768 → 0 (zwarcie/brak), 768→1013, 1536→665, 2048→514, 3008→282, 3968→17, ≥4032 → przekroczenie (~65500 = ujemne). Zależność odwrotna, nieliniowa [W]. Wartości po filtrze mogą różnić się o kilkanaście % od odczytu chwilowego.

## Otwarte (kolejne przebiegi)
- Źródło „żądania pracy” `obj+0x1C4`: nie znaleziono zapisów (tylko odczyty w 0x8062E36/0x8062E76 i ustawianie przez wskaźnik r5 w 0x08062B0C). Hipoteza: ustawiane pośrednio przez metodę wirtualną obiektu z `[obj+0x180]` (wynik 0/1/2 + odczyt temperatury `obj+0x112`, progi 0x2BC=70,0 °C i 0x2A8=68,0 °C przesuwane o 10·`obj+0x284`).
- [SKORYGOWANE w rundzie 42] Klasy z `mov r0,#0x1C6` (0x0805F1C8…0x080612E0, 11 vtable w 0x0808EEC0…0x0808F5C0) to widoki GUI (TouchGFX), NIE warianty palnika. Palnik ma jedną klasę (vtable 0x80A1BB0).
- Plan: wstrzyknąć stan obiektu (flaga 0x1C5=1, stan 0) oraz sprawdzić zapisy do RPDO podczas pracy; potem zmapować bity wyjść na zapalarkę/dmuchawę/podajniki.

## Aktualizacja: naprawa limitu emulatora + zapisy do `obj+0x1C4` (runda 4, cel: logika zastępująca sterownik)
- **Naprawiony błąd w `tools/sched.py`**: `Sim.run_estyma` zatrzymywał się zawsze dokładnie na `t=22500` ticków (225 s symulacji) niezależnie od żądanej liczby ticków. Błędnie podejrzewano przerwanie sprzętowe (`UC_HOOK_INTR`, `e.svc`/`e.last_intr`=1/2) – **to był fałszywy trop**: `e.svc=1,last_intr=2` są ustawione już PRZED `run_estyma` (pozostałość po starcie schedulera w `boot()`). Prawdziwa przyczyna: domyślny budżet instrukcji `maxins=400_000_000` w `emu_start(count=maxins)` wyczerpywał się właśnie po ok. 225 s symulacji pełnej emulacji instrukcja-po-instrukcji (HLE `param_lookup` przyspieszyło czas rzeczywisty ~5× ale NIE przesunęło punktu zatrzymania, co ostatecznie obaliło hipotezę przerwania i wskazało na budżet instrukcji). **Fix**: podniesiono domyślne `maxins` do `4_000_000_000` – pozwala to dojść do `t=60000` (10 min symulacji) w ~10 s. To odblokowuje dalsze badanie logiki kotła wymagające dłuższych scenariuszy (np. pełny timeout rozpalania 10 min = 6000 ticków, patrz sekcja „Pass Ghidra #1” wyżej) [W].
- **Zapisy do `obj+0x1C4` (RAM 0x20020E10, „żądanie pracy”) ZNALEZIONE** (metoda: `UC_HOOK_MEM_WRITE` na dokładny adres podczas `run_estyma` z wymuszonym zapotrzebowaniem: `Boiler on/off`=1, `Boiler set manual temp`=80 °C, `Boiler temp`=20,0 °C) [W]:
  - **`0x08062b9c`/`0x08062b9e`** (wewnątrz `0x08062b40`, blok obsługi alarmów palnika wołany z głównego tyknięcia `0x08062B0C`): `strb r0,[r5+1]`/`strb r0,[r5+2]` zeruje `+0x1C4` i sąsiedni bajt `+0x1C5` razem, gdy stan palnika (`[r5]`, czyli `obj+0x11C`) ≠ {1,2} (gałąź `cbnz r0,#0x8062ba2` pomijana) – czyli to jest **zerowanie żądania przy stanie spoczynkowym**, nie jego ustawianie.
  - **`0x08063fd2`** (wewnątrz funkcji startowej/odczytu stanu `0x08063fc2`, wywoływanej co tick palnika): `ldrh r2,[r2,#0x20]` → `strb r2,[r1,#0x1d]` gdzie `r1 = *(BO+0x1A8)` = **`0x40024154`** (ten sam wskaźnik co stan trwały w BKPSRAM, sekcja wyżej) a `r2 = *(r1)` – czyli to jest podwójna pośredniość: w BKPSRAM pod `0x40024154` zapisany jest wskaźnik do struktury detektora (prawdopodobnie ten sam obiekt detektora płomienia `BO+0x1AC`/`0x08020924` z sekcji „Detektor płomienia”), a `[r2]`/`[r2+0x20]` to prawdopodobnie liczniki próbek jasności (patrz: detektor wymaga 51 próbek > progu). W moich testach ten licznik był zawsze 0 (bo nie wstrzykiwałem danych jasności/CAN IO BIG TPDO4), więc `+0x1C4` zawsze wychodził 0 → **stąd w 12 000+ ticków nigdy nie zaobserwowano zapisu niezerowego**.
- **Wniosek**: `obj+0x1C4` NIE jest ustawiane bezpośrednio przez prosty próg temperatury/histerezy na poziomie kotła (`0x08068A68`), tylko pośrednio przez wynik detektora płomienia/jasności (ten sam mechanizm co flagi `+0x1DA`/`+0x1EE` opisane wyżej w sekcji „maszyna stanów”) – **trzy niezależne dotąd ścieżki (żądanie pracy, +0x1DA, +0x1EE) zbiegają się prawdopodobnie do jednego źródła: struktury detektora płomienia/jasności wskazywanej z `BO+0x1A8`/`BO+0x1AC`, zasilanej danymi CAN IO BIG TPDO4 (jasność 0x2250)**.

### Powtórzenie `tools/ignite_run.py` z naprawionym `maxins` (60000 ticków zamiast ucinanych na 22500) [W]
Po naprawie limitu instrukcji powtórzono pełny przebieg rozpalania (4 scenariusze: `flame_never`, `flame_immediately`, `flame_at_9000`, `flame_9000_off_30000`; każdy wymusza `BO+0xF2=3,+0x1C4=1,+0x1C5=1,+0x1CB=0` co tick). Wynik koryguje wcześniejszą hipotezę:
- **Przejście stan 1 → 2 (`Burner power` 0x4005: 0→30 %) następuje zawsze dokładnie przy `t≈18000`, NIEZALEŻNIE od obecności płomienia** – identycznie w `flame_never` (jasność 0x2250 cały czas 0) jak i w `flame_immediately` (jasność już 100 od t≈3500). To oznacza, że **w tym wariancie palnika (tryb `obj+0xF2=3`) przejście `+0x1DA` jest sterowane licznikiem czasu (timeout rozpalania), a nie bezpośrednio wynikiem detektora płomienia** – sprzeczne z wcześniejszą hipotezą „ustawiane przez detektor/jasność”. Detektor płomienia (jasność>próg przez 51 próbek) może jedynie przyspieszać/blokować tę ścieżkę pośrednio (np. przez licznik prób rozpalania `BO+0x268`), ale w testowanym zakresie nie zmienił momentu przejścia.
- W scenariuszu `flame_9000_off_30000` po zgaśnięciu płomienia (t=30000) jasność 0x2250 opada z powrotem do 0 w ciągu ~2000 ticków (filtr opadania), ale stan `0x2007` i moc `0x4005=30` **nie cofają się** w badanym oknie (60000 ticków) – brak natychmiastowej reakcji na zgaśnięcie w tej konfiguracji (prawdopodobnie dopiero kolejny próg/alarm po dłuższym czasie, poza zasięgiem tego przebiegu).
- **Uwaga metodologiczna**: ponieważ `+0x1C4`/`+0x1C5` są w tym teście wymuszane na stałe co tick (nadpisują ewentualny prawdziwy zapis), przebieg NIE pokazuje naturalnego momentu, w którym logika kotła sama ustawiłaby żądanie pracy od zera – pokazuje tylko zachowanie palnika PO otrzymaniu żądania. Pytanie „co realnie ustawia +0x1C4 z poziomu 0” pozostaje otwarte; ścieżka zapisu (funkcja `0x08063fd2`, zależna od licznika w strukturze spod `0x40024154`) jest znana, ale warunek jej zadziałania (jaka dokładnie wartość w tej strukturze odpowiada „zapotrzebowaniu z kotła”) nie został jeszcze prześledzony do źródła.
- Kolejny krok: prześledzić kto/co zapisuje do struktury pod `0x40024154` (poza odczytem w `0x8063fd2`) – to może być właściwe miejsce łączące logikę kotła (`0x08068A68`, histereza/temperatura zadana) z żądaniem pracy palnika, zamiast zakładanego wcześniej bezpośredniego wywołania z poziomu kotła.

### Korekta ważna: `0x40024154`/`0x40024174` to tylko LUSTRO (persystencja), nie źródło [W]
Dokładniejsza analiza `0x08062b40` (główny tick palnika) pokazuje, że kierunek zapisu jest odwrotny niż wstępnie zapisano wyżej:
- `0x08062bc2-0x08062bc8`: co tick kopiuje **żywe** pola `[r4+0xc]`→BKPSRAM `0x40024154` i `[r5+1]` (= `BO+0x1C4`, żądanie pracy) → BKPSRAM `0x40024174` (**zapis, nie odczyt źródłowy** – to backup stanu na wypadek resetu).
- `0x08063fc2` (funkcja startowa tyku) przy starcie/co tick robi odwrotnie: czyta BKPSRAM `0x40024154`→`BO+0x11C` (stan) i `0x40024174`→`BO+0x1D` (towarzyszący bajt) – **odtworzenie stanu po restarcie**, pętla zamknięta.
- **Prawdziwa „bramka” żądania pracy znaleziona** w `0x08062b7e..0x08062bb8` (ten sam blok): `r0=[r5]` czyli **`BO+0x1C3`** (RAM `0x20020E0F`, bajt tuż przed żądaniem pracy) to **poziom żądania wejściowego**: `0`→ czyszczenie (`+0x1C4=+0x1C5=0`); `1` lub `2`→ ustawia `+0x1C5=1`, i jeśli warunek blokady `[r4+0xc]==0` (jakiś inny obiekt/flaga blokady), to dopiero wtedy **`+0x1C4=1`** (prawdziwe ustawienie żądania pracy); `2` + dodatkowy warunek `[r7+0x1a]==1` → zerowanie całości (żądanie anulowane/potwierdzone zatrzymanie).
- **Test**: wymuszono `Boiler on/off=1`, `manual temp=80°C`, `measured temp=20°C` ORAZ pełne ramki CAN IO BIG (obecność modułu + czujniki spalin/CWU/zewn.) przez 30000-32500 ticków (5-5.4 min), **bez** ręcznego nadpisywania `+0x1C4` – `BO+0x1C3` pozostał cały czas na wartości początkowej (`0x20`, poza zakresem {0,1,2} sprawdzanym przez bramkę) i **nigdy nie został zapisany** (hook na dokładny adres `0x20020E0F`, zero trafień); palnik pozostał w stanie 6 (bezczynny po resecie) przez cały czas.
- **Wniosek**: samo zapotrzebowanie temperaturowe na poziomie kotła (parametry 0x2003/0x2208/on-off) + obecność modułu CAN IO BIG **nie wystarczają** do wygenerowania `BO+0x1C3`. Brakujący element jest albo (a) gdzie indziej niż `0x08068A68` – możliwe że w logice obwodu CO (`ch_circuit_control 0x0806E3C4`) lub harmonogramie czasowym (RTC/program grzania `0x2292` CH program), albo (b) wymaga dodatkowego modułu CAN (sam sterownik palnika na osobnym węźle, nie tylko czujniki) którego obecność/komunikacja nie jest symulowana. **Kolejny krok**: sprawdzić xref do `BO+0x1C3` (statycznie przez offset, nie przez stały adres – offsetowe `#0x1c3` w kodzie) oraz przetestować wymuszenie `ch_circuit_control`/programu CO=1 (zamiast samego trybu kotła) jako źródła żądania.

### KOREKTA (ważna): błąd zakresu hooka Unicorn + prawdziwa tożsamość pól [W]
Powyższe ustalenia o „zapisach do `obj+0x1C4`” były częściowo błędne z powodu błędu w moim własnym kodzie testowym: `uc.hook_add(..., begin=addr, end=addr+1)` w Unicorn traktuje `end` jako **włącznie**, więc zakres `[addr, addr+1]` obejmował **2 bajty**, nie 1. W efekcie wszystkie „zaobserwowane zapisy do `BO+0x1C4`” w testach wyżej były w rzeczywistości zapisami do **`BO+0x1C5`** (sąsiedni bajt), nigdy do `BO+0x1C4` samego.
Po poprawce (`begin=end=addr`, zakres dokładnie 1 bajt) – **zero zapisów do prawdziwego `BO+0x1C4` (0x20020E10)** w 32500 ticków z pełnym wymuszeniem (kocioł on=1, temp zadana 80°C, ramki CAN IO BIG z czujnikami) [W, potwierdzone ponownie].
**Kluczowe odkrycie – `0x20020E10` to NIE wewnętrzna zmienna logiki kotła, tylko udokumentowany parametr**: wg `docs/parametry.csv`: **`0x20020e10` = param 10655 „Burning type” (u8, zakres 0–2, writable=1)**, **`0x20020e11` = param 16392 „Burning type active” (u8, read-only, status)**. To w pełni pasuje do kodu w `0x08062b7e..0x08062bb8`: `[r5]`=„Burning type” (ustawienie 0/1/2, **wejście z zewnątrz – z CANopen SDO lub GUI, nie z logiki kotła**), `[r5+1]`=„Burning type active” (pochodna, ustawiana przez tę funkcję gdy `[r5]≠0` i stan palnika `BO+0x11C==0`), `[r5+2]`=dodatkowa flaga sticky „zażądano” ustawiana gdy `[r5]∈{1,2}`.
**Wniosek**: pytanie „co ustawia żądanie pracy palnika” sprowadza się do „co zapisuje parametr 10655 (Burning type) przez SDO (0x604) lub bezpośrednio z GUI”. Statyczne wyszukanie literału `0x299f` (ID parametru) w obrazie dało **tylko 1 trafienie** poza tabelą parametrów: `0x8015722 movw r1,#0x299f` → `bl 0x802143c` – ale kontekst (budowanie łańcucha z ID tekstu `0x4d9`, kilku parametrów pod rząd: `0x299a`, `0x299f`, stałe `2,3,5,1`) wygląda na **funkcję formatowania/wyświetlania** (prawdopodobnie ekran diagnostyczny/serwisowy wypisujący aktualne wartości, nie setter). Prawdziwy zapis „Burning type” prawdopodobnie idzie generyczną ścieżką `param_lookup`/`param_push_changed`/SDO (bez literału ID w kodzie wywołującego – ID przychodzi w danych ramki CAN 0x604, nie jako stała w asm) – **wymagałoby to śledzenia dynamicznego: hook na `param_lookup`/funkcję zapisu SDO z filtrem po ID=10655 podczas wstrzykiwania SDO write z `sm.sdo_write(10655, 1)`** (test do wykonania w kolejnej rundzie). To bezpośrednio tłumaczyłoby też, czemu żadna z naszych prób samego zapotrzebowania kotła/CH nigdy nie ustawiła tego pola: **„Burning type” nie jest wyliczane przez logikę kotła – jest to ustawienie trybu palenia wybierane z zewnątrz (interfejs/CANopen), niezależne od temperatur**.

### POTWIERDZENIE EKSPERYMENTALNE [W] – `sm.sdo_write(10655, 1)` RZECZYWIŚCIE ustawia `BO+0x1C4`
Test: `Sim()`, warm-up 2500 ticków, `sm.sdo_write(10655, 1)` (prawdziwa ramka SDO 0x604, generyczna ścieżka zapisu parametru – **bez** ręcznego poke'owania `BO+0x1C4`). Wynik: `BO+0x1C4=1`, `BO+0x1C5=1`, `BO+0x1C6=1` natychmiast po zapisie i trwale w kolejnych 30000 ticków [W]. **To ROZWIĄZUJE pierwotne pytanie z sekcji „Wnioski z przebiegów” (pkt 3) o źródło żądania pracy** – nie jest to logika kotła, tylko zewnętrzne ustawienie parametru 10655.

### Kolejna bariera znaleziona: `mode` (`BO+0xF2`) jest re-derywowany co tick przez `boiler_main_tick`, nie trzyma się poke'a [W]
Mimo `BO+0x1C4=1`, stan nie posuwał się dalej niż 0 – bo wejście do `burner_fireup` (`0x80631c6`, wywoływane z `0x8062f4a`, handler stanu 0 w drugiej tablicy skoków w `0x08062f20`) wymaga DODATKOWO: `mode(BO+0xF2)==3` ORAZ `BO+0x15a≠1` ORAZ `BO+0x1CB==0`. Okazało się, że `BO+0xF2` jest **nadpisywany co tick** przez `boiler_main_tick` (`0x08068A68`), konkretnie instrukcją `0x08068c72: strb.w r0,[r1,#0xf2]` kopiującą pole poziomu kotła (adresowane jako `[r4+0xd]` w tej funkcji) z powrotem do obiektu palnika. To pole kotła samo jest zerowane wcześniej w tej samej funkcji (`0x8068c66..0x8068c6c: cmp r0,#1; movne r0,#0; strbne r0,[r4,#0xd]`) na podstawie wyniku wywołania wirtualnego i funkcji `0x80285ac` – wygląda na **walidację obecności/konfiguracji modułu palnika** (podobnie jak znany `config-presence resolver FUN_0802837c`), niezależną od parametru „Burning type”. Bezpośredni poke `BO+0xF2` nie trzyma się dłużej niż do następnego tyku tej funkcji.
- **Obejście testowe (HLE – tylko do diagnozy, nie do produkcji)**: pominięcie instrukcji `0x08068c72` (przeskok PC o 4 bajty w hooku `UC_HOOK_CODE`) pozwoliło utrzymać `mode=3` trwale. Efekt: `BO+0x1C4=1` trzyma się, ale **stan palnika przeskakuje na 6 (reset)** zamiast 1 (rozpalanie) – blower = 50 % (pasuje do zmapowanej wcześniej wartości „burning off” 0x300C). To oznacza **trzecią, jeszcze nieznalezioną barierę** (prawdopodobnie jakiś alarm/bezpiecznik wyzwalany przez niespójność innych pól kotła, skoro wymusiliśmy `mode` sztucznie bez przejścia normalnej walidacji) – nierozwiązane w tej rundzie.
- **Podsumowanie łańcucha bram (stan wiedzy na koniec rundy)**: (1) `BO+0x1C4` („Burning type”, param 10655) – ZNALEZIONE, ustawiane z zewnątrz przez SDO/GUI, potwierdzone eksperymentalnie; (2) `mode=BO+0xF2==3` – wymaga poprawnej konfiguracji/detekcji modułu palnika na poziomie kotła (`0x08068A68`, walidacja przez `0x80285ac` + wywołanie wirtualne), re-derywowane co tick, NIE da się trwale wymusić zwykłym poke'iem RAM; (3) stan skacze do 6 – **wyjaśnione**: to pojedyncze zdarzenie „zimnego startu” z BKPSRAM (`0x8063fc2`/`0x8063fda`, odpala się raz przy liczniku tyków palnika `BO+0x234==0`), potwierdzone przez `0x080636f2` (funkcja `0x080636d2`, sprawdza `[state]==6` i `[state+1]==1` i jedynie **re-asercja** tej samej wartości w tym samym tyku – NIE jest to osobny, powtarzający się alarm). Mój poke `BO+0x11C=0` wykonany PO `run_estyma(2500)` i tak został nadpisany, bo licznik tyków palnika `[BO+0x70+0x1C4]` (= `BO+0x234`) prawdopodobnie zresetował się do 0 przy wcześniejszym wymuszaniu `+0x1CB=0`/`+0x15a=0` (oba poke'i mogły uruchomić funkcję `reset() 0x08063690`, która zeruje liczniki) – stąd „pierwszy tyk” (i jego efekt: stan→6 z pustego BKPSRAM) odpalił się PONOWNIE mimo wcześniejszego warm-upu. **Prawdziwy wniosek**: żeby uzyskać trwałe wyjście ze stanu 6, trzeba albo (a) nie wymuszać `+0x1CB`/`+0x15a` w sposób wywołujący reset licznika, albo (b) poke'ować stan PO tym zdarzeniu, nie przed, i pilnować by nic po drodze nie zresetowało licznika tyków obiektu palnika.
- **Rekomendacja na kolejną rundę**: dalsze RAM-poke'owanie poszczególnych bitów (`+0x1CB`, `+0x15a`, `mode`, `state`) osiągnęło punkt malejących zwrotów – każdy poke wywołuje kolejny efekt uboczny gdzie indziej. Właściwa droga to **zasymulowanie prawdziwej obecności modułu palnika na CAN** (heartbeat + odpowiednie TPDO, analogicznie do już działającej symulacji CAN IO BIG w `ignite_run.py`), żeby `boiler_main_tick`'s walidacja konfiguracji (`0x80285ac`) przeszła naturalnie, zamiast obchodzić ją przez HLE/skip instrukcji.

### SUKCES: naturalny start palnika z symulacją modułu CAN (`tools/burner_natural_start.py`) [W]
Zrealizowano rekomendację powyżej. Zamiast poke'ować `mode (BO+0xF2)` bezpośrednio, wstrzyknięto realne ramki CAN modułu IO BIG (heartbeat `0x756`=węzeł 0x56 + TPDO czujników `0x2d6/0x3d6/0x4d6`, jak w `ignite_run.py`) – **`mode` sam, poprawnie ustawił się na 3** (walidacja obecności modułu w `boiler_main_tick` przeszła naturalnie, bez HLE/skip instrukcji `0x8068c72`). Żądanie pracy nadal przez prawdziwą ramkę SDO (`sm.sdo_write(10655,1)`, „Burning type”).
Jedyne pozostałe ręczne wymuszenia – **jednorazowe** (nie co tick): `BO+0x1CB=0` (odblokowanie – domyślnie 1, blokuje start) i `BO+0x11C=0` (wyjście ze stanu 6, bo inaczej jednorazowy efekt zimnego startu BKPSRAM trzyma 6 w nieskończoność, patrz wyżej).
**Wynik**: stan przechodzi **6→1 (rozpalanie) i TRWALE się utrzymuje** (bez odbicia do 6, w przeciwieństwie do wcześniejszych prób bez symulacji modułu) – dmuchawa 20 % (= „Fireup blower power on wood” 0x3005, dokładnie zgodnie z udokumentowaną sekwencją startową), a moc palnika (param 16389 „Burner power”, 0x4005) rośnie do **30 % przy t≈18750-19000** (licząc od `Sim()`), niezależnie od obecności symulowanego płomienia (sprawdzono też bez: identyczny wynik) – **potwierdza ponownie wcześniejszą korektę („czasowe”, nie zależne od detektora)**.
**[AKTUALIZACJA – patrz sekcja „DOMKNIĘCIE” niżej]** Flaga `BO+0x1DA` pozostawała `0` w tym krótkim (≤100000 ticków) teście – **ale to był po prostu za krótki bieg**: `+0x1DA` ustawia się poprawnie, tylko znacznie później (próg 6001× w `0x80631c6`, ~t=647000, zob. niżej), już PO tym jak moc osiąga 30% (~t=19000). Czyli wzrost mocy i `+0x1DA` to jednak NIE są niezależne zjawiska w sensie "różne mechanizmy" – `+0x1DA` po prostu odpala się dużo później niż się spodziewano (to flaga przejścia 1→2, nie flaga "wzrostu mocy w stanie 1"; wzrost mocy do 30% ma inną, osobną przyczynę w samym stanie 1 – wciąż nieznalezioną, ale nie jest to już sprzeczne z `+0x1DA`).
**Znaczenie dla celu „zastąpić sterownik”**: mamy teraz **w pełni odtwarzalną, czystą (bez HLE-patchy) ścieżkę uruchomienia palnika od zimnego startu przez prawdziwe wejścia zewnętrzne** (SDO + symulacja modułu CAN) – to pierwszy kompletny, end-to-end potwierdzony łańcuch: zewnętrzne żądanie → walidacja konfiguracji → wyjście ze stanu spoczynku → rozpalanie → narastanie mocy. Brakuje jeszcze: wejścia w stan 2 (praca), prawdziwego mechanizmu detekcji sukcesu rozpalania (skoro `+0x1DA` nie jest tym mechanizmem) i pełnego cyklu do stanu 5/8.

### DOMKNIĘCIE: pełny cykl 0→1→2→5 potwierdzony, sterowany WYŁĄCZNIE zewnętrznym żądaniem [W]
Kontynuacja powyższego (`tools/burner_full_cycle.py`). Trzeci, dodatkowy static-read wyjaśnił dyspozytor **`0x08063f88`**: wywołuje `0x80631c6` **co tick** (nie jednorazowo – gating przez `BO+0x1C4≠0` i `mode≠0`, NIE przez stan), a na końcu robi **wywołanie wirtualne** (prawdopodobnie właściwa logika konkretnego wariantu palnika – „8 wariantów klas palnika”, nie zbadane dalej). Wewnątrz `0x80631c6`: licznik **`BO+0x1D8` jest 16-bitowy** (nie 8-bitowy, jak błędnie odczytano wcześniej – stąd pozorne „zawijanie” w poprzednich próbach), inkrementowany co wywołanie, z twardym progiem **`0x1771` (6001)** → **`BO+0x1DA=1`** – **bezwarunkowo, niezależnie od płomienia** (potwierdzone długim biegiem, patrz niżej). Pole `BO+0x1CB` okazało się **oscylować co tick** (kod robi logiczne NOT na jego aktualnej wartości, nie ustawia stałej) gdy stan==1 – tłumaczy to wcześniejsze sprzeczne odczyty „raz 0, raz 1”.
**Przebieg długi (rzeczywisty czas emulacji ~2.5 min na 730000 ticków, czyli ~122 min symulacji @10ms/tick)**:
- `t=647000`: `BO+0x1D8` osiąga dokładnie `6001` → `BO+0x1DA=1` → **stan 1→2** (praca/stabilizacja). Dmuchawa 20%→30%. Płomień był obecny od ok. t=3750 – **bez wpływu na moment przejścia** (potwierdza wcześniejszą korektę „czasowe, nie detektorowe”).
- Stan 2 **utrzymuje się stabilnie przez kolejne ~480 000 ticków (80 min symulacji)** bez żadnej zmiany – bo nasza symulacja CAN IO BIG trzyma temperaturę kotła na stałe 15°C (nie modelujemy akumulacji ciepła) – **zgodnie z uwagą użytkownika, zapotrzebowanie nigdy nie zostaje zaspokojone, więc to POPRAWNE zachowanie, nie błąd**.
- **Test kluczowy**: `sm.sdo_write(10655, 0)` (zniesienie żądania „Burning type” przez SDO – symulacja zdjęcia zapotrzebowania z poziomu kotła, np. po osiągnięciu temp. zadanej+histerezy) → **w ciągu 1-2 ticków `BO+0x1C4→0` i stan natychmiast 2→5 (wygaszanie)**, dmuchawa chwilowo 100% (impuls) potem ~32-33%.
**Wniosek końcowy**: cały cykl palnika (0 spoczynek → 1 rozpalanie → 2 praca → 5 wygaszanie) jest **w pełni sterowany jednym zewnętrznym sygnałem – parametrem 10655 „Burning type” – ustawianym/zdejmowanym przez logikę kotła na podstawie temperatury zadanej i histerezy** (zgodnie z sugestią użytkownika: „wygaszanie będzie po osiągnięciu zadanej temperatury + histereza”). Jedyny wewnętrzny, niezależny od tego sygnału mechanizm to **czasowy timeout rozpalania (6001×~10ms≈10 min)** przechodzący 1→2 niezależnie od detektora płomienia – to jest METODA KONTROLI BEZPIECZEŃSTWA (rozpalanie nie trwa w nieskończoność), nie normalna ścieżka sterowania. **To jest już kompletny, odtwarzalny model logiki palnika do użytku w zastępczym sterowniku** (`tools/burner_full_cycle.py`).
**Otwarte, drugorzędne**: (a) co DOKŁADNIE ustawia/zdejmuje param 10655 w oryginalnym sterowniku (literał ID nie znaleziony statycznie – prawdopodobnie generyczna ścieżka param_lookup/boiler_main_tick, nie prześledzona do końca); (b) wywołanie wirtualne na końcu `0x08063f88` (warianty paliwa) – nie zbadane, może zawierać dodatkowe warunki bezpieczeństwa (np. utrata płomienia w stanie 2 → alarm, zamiast cichego wygaszania) które nasz test (z utrzymanym płomieniem) nie ujawnił.

**Wynik dodatkowych testów [W]**: (a) statyczne wyszukanie `#0x1c3` w obrazie dało tylko 2 trafienia poza `0x08062b40` (`0x8054c52`, `0x8055cba`) i oba to **fałszywy trop** – `movw r0,#0x1c3` tam zapisuje identyfikator parametru 0x1c3=451 jako dane do innej funkcji, nie offset struktury; (b) wymuszenie `CH program=1` + `CH comf temp set=30°C` razem z pełnym zapotrzebowaniem kotła i ramkami CAN IO BIG przez 32500 ticków **też nie ustawiło** `BO+0x1C3` (palnik dalej w stanie 6). Wniosek: skoro `BO+0x1C3` jest zapisywany WYŁĄCZNIE wewnątrz `0x08062b40` (brak innych statycznych odwołań do tego dokładnego przesunięcia w całym obrazie), **źródłem musi być coś, co karmi ten sam adres pamięci z zupełnie innej ścieżki niż offset-literal** – albo przez CAN RX (bezpośredni zapis do RAM z handlera ramki, bez przechodzenia przez `#0x1c3` jako stałą w kodzie), albo przez wskaźnik przekazywany między zadaniami (kolejka/semafor RTOS) niewidoczny w prostej analizie liniowej. To wykracza poza zakres tej rundy – wymaga albo pełnego sledzenia CAN RX dispatchera, albo Ghidra-class xref na poziomie wskaźników (uznane wcześniej za mało efektywne bez sygnatur). Temat pozostaje otwarty.

## Maszyna stanów palnika – wyniki eksperymentów z wymuszaniem flag (`tools/flag_sweep.py`, `flag_sweep2.py`, `state_graph.py`; surowe: `flag_sweep*_raw.json`, `state_graph_raw.json`) [W: zachowanie w emulatorze; Ś: nazwy]
Obiekt palnika `BO=0x20020C4C`. Blok flag zdarzeń (bajty) od `BO+0x1C6`; wymuszenie flagi = 1 przy zimnym kotle (150 dC), tryb `BO+0xF2`=3, żądanie `BO+0x1C4`=1, `BO+0x1C5`=1:
| Flaga | Efekt [W] | Interpretacja [Ś] |
|---|---|---|
| `+0x1CB` (domyślnie 1 po starcie) | =0 → stan 0 (wyłączony), dmuchawa 0 | „blokada/zezwolenie” – 1 wpuszcza w tryb oczekiwania (6→1) |
| `+0x1C7` | w stanie 1 dmuchawa 20 → 1 % | tryb minimalnej dmuchawy / pauza |
| **`+0x1DA`** | **stan 1 → stan 2**, dmuchawa 100→30 %, później „Burner power” 0x4005 → 30 % | warunek startu/pracy (np. rozpalenie zakończone); w stanie 2 działa funkcja `0x08063C04` (cykl podajnika wg `obj+0xFA`, moc dmuchawy z `obj+0x179`) |
| **`+0x1EE`** | stan 2 → **stan 5**, dmuchawa 70 % (= „Modulation blower power on wood” 0x3000) | warunek zakończenia/wypalania [N] |
| `+0x1C8` | w stanie 2 dmuchawa 30 → 1 % | |
Sekwencja startowa (zimny kocioł): stan 0 → 6 (po inicjalizacji z BKPSRAM: flaga zapisu = 0) → 1 (dmuchawa 100 % kopniak, potem **20 %** = „Fireup blower power on wood” 0x3005) → [flaga 0x1DA] → 2 (dmuchawa **30 %** = „Blower power during fire up” 0x2289 / „Incandescing blower power on wood” 0x3006) → [flaga 0x1EE] → 5 (dmuchawa **70 %** = „Modulation blower power on wood” 0x3000).
Nie znaleziono dotąd funkcji ustawiających flagi `+0x1DA`/`+0x1EE` (nie wykonują się w scenariuszach z modułami CAN IO bez żywych czujników spalin/jasności) – to kolejny cel (**źródło flag = logika wykrywania rozpalenia: temperatura spalin 0x2xxx, jasność płomienia 0x2250, czas minimalny rozpalania 0x370C=1 min, preheat zapalarki 0x370D=30 s**).
Wymuszenie samego stanu `BO+0x11C` jest nadpisywane w pierwszym ticku (poke stanu nie ma efektu) – graf przejść z dowolnego stanu wymaga poke'owania flag zamiast stanu.
Mapowanie parametrów dmuchawy na wartości zaobserwowane: 0x3005=20, 0x2289=30, 0x3006=30, 0x3000=70, 0x300C=50 (burning off), 0x3007/0x3705/0x3717=20 (pauza/hold).

## Detektor płomienia i rozpalanie [W = emulacja/kod; Ś = interpretacja]
- **Jasność płomienia** `Burner brightness` (0x2250) pochodzi z **CAN IO BIG (węzeł 0x56) TPDO4 (COB 0x4D6), słowo w3** [W: skan `tools/bright_sweep.py`, `docs/bright_sweep_raw.json`]. Charakterystyka (emulacja): `jasność ≈ clamp((4420 − raw)/10, 0, 100)`; raw ≤ ~3400 → 100 %, raw ≥ ~4420 → 0 %; raw = 0 → 0 (brak czujnika). Wartość jest filtrowana (narasta ~12→100 w ~8000 ticków). Pomiar: fototranzystor, im jaśniej tym niższe napięcie ADC [Ś].
- **Detektor płomienia** – funkcja `0x08020924` (obiekt wskazywany przez `BO+0x1AC`, vtable 0x080A1C3C, slot 1 = `0x08020967` zwraca flagę `+0x18`): jasność > `Brightness threshold` (0x226A, domyślnie 20) przez **51 kolejnych próbek** → płomień = 1; ≤ progu przez 51 próbek → 0 [W – z kodu]. Odczyt jasności przez wirtualne `obj+0x10` (kopiuje `[mod+6]` gdy moduł aktywny `[mod+8]≠0`, `0x0801EDD0`). [r.97: to detektor pelletu; drewno używa osobnego `0x080209BE`.]
- **Procedura rozpalania** `0x080634FE` (ustawia stan 1; licznik wywołań `BO+0x1D8..`=`[r5+0x2C]`, licznik prób `BO+0x268`): kroki w czasie: t=0 nastaw dozowania podajnika (czas z `BO+0xF4`, prób 1/2/3 → 100 % / 50 % / 33 %), t=5 wywołanie `0x08020640`, t=0x14 impuls dmuchawy, po `BO+0x10F`·600 (`Min fire up time` 0x370C minut) odpytuje detektor płomienia (`slot1`); wynik 1 → ustawia flagę `BO+0x1DA`=1 (sukces) i planuje czas; po 0x1771 wywołań bez płomienia ustawia `BO+0x1DB`=1 (timeout). Próba nr ≥ 3 + `1DB` → alarm 0x8B (nieudane rozpalanie) [Ś].
- W emulacji przy symulowanym płomieniu (`tools/ignite_run.py`, `ignite_run_raw.json`) palnik pozostaje w stanie 1, a `Burner power` rośnie do 30 po ~18000 ticków niezależnie od jasności – **do dokończenia**: temperatura kotła z TPDO była ujemna (−1 °C → możliwa blokada czujnika/alarm), nie zweryfikowano alarmów (`Number of alarms`, `Alarm register`).
- Zapalarka (`Burner igniter` 0x2253 = `BO+0x118`) jest zerowana w `0x08063CCA`; **kod ustawiający** pole jest w funkcji kotła `0x08068A68` (adres `mov.w r0,#0x118` @0x8068C76 → `0x08069264/0x08069258` – wywołania zapisu/zerowania zapalarki w zależności od stanu==5) – do rozpracowania.

## Pass Ghidra #1 – flagi i rozpalanie (źródło: docs/dekompilacja/FW2213TK_ghidra.c; pewność: S – z dekompilatora, nieweryfikowane na sprzęcie)
Czasy w tickach 100 ms (BO tick ≈ 10 Hz; 6000 ticków = 10 min).
- `0x080631c6` (stan 1, tryb paliwa `BO+0xF2`<2 = drewno/…): wejście → stan 1, `burner_outputs_reset`, `BO+0x1DA=0`, `[obj BO+0x1B0 vtbl+8]()` (reset), licznik `BO+0x1D8=0`. Co tick `BO+0x1D8++`; po >6000 ticków (10 min) **timeout: `BO+0x1DA=1`** → przejście 1→2 (`0x08063026`). Dmuchawa = `BO+0x1C7` (clamp 100) do `BO+0x4E` (lub `*(BO+0x1C0)+6` gdy `BO+0x17C==1`).
- `burner_fireup 0x080634FE` (rozpalanie z detekcją): licznik prób `BO+0x268++` przy wejściu; przy `BO+0x1D8==0` ustawia 3 regulatory (czasów) zależnie od próby (×10, /2, ×DAT); przy `BO+0x1D8==5` **zapłon: `BO+0x118=1` + `FUN_08020640(obj BO+0x198)`** (obiekt zapłonnika – kandydat na zapis RPDO); `BO+0x1D8>=BO+0x11A*10` (próba 1) / >9 (kolejne) → dmuchawa `BO+0x10A`; przy `==0x14` drugi regulator; gdy `BO+0x1D8 > BO+0x10F*600` (minuty→ticki) i **detektor płomienia (`BO+0x1AC` vtbl+4) zwraca 1 → `BO+0x1DA=1`**, zapis do loga (`0x0802070A`), `BO+0x268=0`; po 6000 ticków `BO+0x1DB=1` (nieudane rozpalanie).
- `0x08063026` (stan 2, stabilizacja płomienia): `BO+0x1EC` licznik; dmuchawa `BO+0x1C8`; po >0x708 (1800 ticków=3 min) i detektorze `==1` → **`BO+0x1EE=1`** (→ stan 5 wygaszanie `0x080630D4`); po 18000 ticków: detektor 0 → `BO+0x15A=1`, `alarm_clear(0x8C)`; inaczej `BO+0x1EE=1`.
- Stan 5 (`0x080630D4`) → wygaszanie: dmuchawa `BO+0x1C9`, po 0x1C20 (7200) **sekundach** (licznik co 10 tików, 2 h) i detektorze 0 → `BO+0x15A=1`, stan 0 bez alarmu [W emulacja r.97; detektor drewna = przyrost temperatury kotła `0x080209BE`]. Stan 8 (`0x08063174`): dmuchawa `BO+0x1CA`.
- Wniosek: w stanie 1 brak przejścia w emulacji = detektor płomienia (`0x08020924`, wymaga 51 próbek jasności>progu) nie zwraca 1 przez >`BO+0x10F` min, albo trwa do 10 min timeoutu. Do sprawdzenia: wymusić 6001 ticków (tryb szybki) i symulowaną jasność ≥ próg.

## Potwierdzenie polami parametrów (pewność: W – dopasowanie adresu RAM 1:1)
Zestawienie adresów RAM BO (offsety) z rejestrem parametrów potwierdza wcześniejsze ustalenia:
- `BO+0xFA` = param **"Feeding max [s]"** (8791) – próg w `burner_state_action`/ringbuforze wydajności.
- `BO+0x10F` = param **"Min fire up time [min]"** (14092) – dokładnie próg użyty w `burner_fireup` (`BO+0x1D8 > BO+0x10F*600`) do uznania rozpalania za zakończone przy wykryciu płomienia.
- `BO+0x11A` = param **"Igniter preheat time [s]"** (14093) – próg porównywany z `BO+0x1D8/10` w `burner_fireup` (czas podgrzewu zapłonnika przed uruchomieniem dmuchawy na pełną moc).

## KOREKTA NAZW STANÓW + mechanizm alarmu „max continuous work time” (runda 5)
**Ważna korekta**: nazwy stanów nadane wcześniej w tym dokumencie na podstawie samej analizy kodu (np. „stan 2 = praca”, „stan 5 = wygaszanie”) były **błędne**. Poprawna, **oficjalna tabela tekstów GUI** dla parametru 8199 „Burner state” (= `BO+0x11C`) jest już udokumentowana w `docs/KATALOG_EKRANOW.md:341`:

| Stan | Nazwa oficjalna (GUI) | Status w tej sesji |
|---|---|---|
| 0 | Wyłączony | potwierdzone (czeka na żądanie) |
| 1 | Rozpalanie | potwierdzone (dmuchawa 20%, timeout 6001×~10ms≈10 min → 2) |
| 2 | **Rozżarzanie** (nie „praca”!) | potwierdzone (dmuchawa 30%, trwa dopóki jest żądanie LUB do alarmu) |
| 3 | Moc 1 | NIE zaobserwowane (2.4 mln ticków z żądaniem, nigdy nie wystąpiło) |
| 4 | Moc 2 | NIE zaobserwowane |
| 5 | Modulacja | zaobserwowane raz, zaraz po zniesieniu żądania (patrz niżej – niejasne czy to stan docelowy czy przejściowy) |
| 6 | **Wygaszanie** (nie „reset”!) | stan 6 zaobserwowany tylko jako artefakt zimnego startu z BKPSRAM – prawdziwe wygaszanie „na żądanie” może przechodzić przez 5 najpierw, nie sprawdzone do końca |
| 7 | **Czyszczenie** | NIE zaobserwowane – hipoteza: zależy od **zużytej masy paliwa w kg** (`Grate move interval in modulation [kg]`=5kg, `Clean burner monit period [kg]`=300kg), nie od czasu – nasza symulacja nie modeluje zużycia paliwa, więc nigdy nie mogło się uruchomić |
| 8 | Podtrzymanie | NIE zaobserwowane w tej rundzie (choć funkcja `0x8063174` zidentyfikowana wcześniej) |
| 9 | Postój | NIE zaobserwowane |
| **10** | **Alarm** | **ZAOBSERWOWANE** – patrz niżej |
| ≥11 | brak tekstu | – |

### Mechanizm alarmu (stan 10) – ZNALEZIONY [W]
Długi bieg z żądaniem utrzymanym stale (bez zdejmowania SDO), 2 405 000 ticków (~400 min symulacji): stan pozostał w 2 (Rozżarzanie) od t=605000 aż do t=2404980, gdzie **nagle przeskoczył na 10 (Alarm)** – zapis `strb r1,[r0]` w funkcji **`0x08063804`** (ta sama funkcja, do której prowadzą gałęzie z `+0x15a` w stanie 2 i `+0x1FC` w stanie 10 w tabeli skoków – patrz wcześniejsza sekcja).
`0x08063804`: ustawia `BO+0x11C=10` (Alarm), zeruje `BO+0x1F6` i `BO+0x132`, woła `0x8063cca` (reset zapalarki), potem **`alarm_test(obiekt BO+0x1a0, id=0x8C)`** (`0x802516c`).
Przyczyna najprawdopodobniej: **param 10649 „Burner max continuous work time [h]”** (`0x2999`, domyślnie 3h, zakres 1–12h, RAM `BO+0x13C`=`0x20020d88`) – kod tuż przed wejściem w tę gałąź (`0x080637d0-0x080637ec`) porównuje licznik czasu pracy z progiem `0x8ca1` (36001) obliczonym z tego parametru. **Sens praktyczny**: to bezpiecznik chroniący przed palnikiem działającym bez końca bez zakończenia cyklu (np. gdy temperatura nigdy nie osiąga zadanej – dokładnie nasz scenariusz testowy, w którym temperatura kotła była utrzymywana na stałe 15°C) – **w pełni sensowne, zgodne z uwagą użytkownika o roli temperatury zadanej/histerezy**: jeśli boiler nigdy „nie mówi dość”, po ok. 3h (parametr konfigurowalny) palnik uznaje to za usterkę i przechodzi w alarm zamiast pracować bez końca.
**Wniosek końcowy sesji**: potwierdzony pełny, poprawny model nazw stanów (z GUI) + dwa niezależne mechanizmy bezpieczeństwa czasowego: (a) timeout rozpalania 10 min (stan 1→2, param pewnie `Min fire up time`/stały 6001), (b) timeout pracy ciągłej 3h (stan 2→10 Alarm, param 10649). Stan 7 (Czyszczenie) pozostaje niezbadany – wymaga symulacji zużycia paliwa w kg, nie czasu; **kolejny krok**: zasymulować narastający licznik zużycia (np. przez param `Feeder rate [dkg/h]` 0x2272) i sprawdzić czy po przekroczeniu `Clean burner monit period [kg]` (300kg) pojawia się stan 7.

## Stan 7 „Czyszczenie” oraz stany 3/4/9 – KOREKTA: martwe etykiety, brak zapisu w kodzie [Ś]

**Korekta poprzedniej wersji tej sekcji** (hipoteza „wariant klasy palnika przez vtable” była błędna): obiekt `BO+0x1B0` → `0x20014448` → vtable `0x080a1c28` to **filtr/detektor czujnika** (slot 0 `0x080209BE`: co 600 wywołań zapis historii 10 próbek z `[obj+0x10]+0x7C`, porównanie z progiem 50; slot 2 `0x0801FF3A` = reset: `[+0x18]=0`, `[+6]=2`) – prawdopodobnie detektor płomienia („slot1”) – a nie strategia konkretnego wariantu palnika. Wywołanie wirtualne na końcu `0x08063F88` to więc **tick/reset detektora**, nie logika czyszczenia.

**Pełny przegląd statyczny całego obrazu** (każde odwołanie do offsetu `0x11C` w całym firmware, w tym formy `mov.w rX,#0x11c`+`add`, `strb.w [rX,#0x11c]`): literałowe zapisy stanu palnika to WYŁĄCZNIE:
| wartość | miejsce | 
|---|---|
| 0 | `0x8062F2E` (6→0 przy wejściu), `0x80636A0` (reset `0x08063690`) |
| 1 | `0x80631EA`, `0x8063524` |
| 2 | `0x8063044`, `0x8063C1C` |
| 5 | `0x80630F2` |
| 8 | `0x806318C`, `0x8063B5A` |
| 10 | `0x806381C`, `0x8063852` (alarm) |
| dowolna | `0x8063FCC/FDA` – odtworzenie z BKPSRAM (źródło dla 6 przy zimnym starcie) |
Poza tym są tylko odczyty (`0x8068C7A`, `0x8068DF2` – porównanie ze stanem 5 w `boiler_main_tick`; `0x8068FD0` – kopia do `obj+0xC`).

**Wniosek [Ś]**: stany **3 (Moc 1), 4 (Moc 2), 7 (Czyszczenie), 9 (Postój)** **nie są nigdzie ustawiane przez kod tego firmware** – są tylko etykietami tekstu GUI (tabela `KATALOG_EKRANOW.md:341`, prawdopodobnie wspólna z innymi wariantami produktu). Zgadza się to z: (a) pustym współdzielonym handlerem tych stanów w `0x08062F20`, (b) brakiem któregokolwiek z nich w jakimkolwiek biegu (2,4 mln ticków, pełne cykle). Rzeczywisty graf: **0 → 1 → 2 → 5 → 8 → …**, alarm → 10, zimny start → 6 (z BKPSRAM). Poprzednia hipoteza „czyszczenie wg kg paliwa” jest nieaktualna dla tego obrazu – czyszczenie rusztu (`Is grate cleaning on` 0x218A, `Grate cleaning number`) realizowane jest najpewniej poza maszyną stanów (ruch rusztu w stanach pracy), nie jako osobny stan.

**Otwarte**: co powoduje 5→8 (Podtrzymanie) i 8→0/1 (kod w `0x8063178`, `0x8063B4C`) – do prześledzenia dynamicznie przez zniesienie żądania w stanie 5.

## Wyjście z modulacji: decyzja kotła o trybie palnika (`mode`) i sekwencja gaszenia (runda 6) [W/Ś]

**Zasada**: palnik NIE decyduje sam o końcu modulacji. Co 10 ticków kotła `boiler_main_tick` (`0x08068A68`, fragment `0x08068F44..0x08068FB0`) wylicza **`mode`** (`[kocioł+0xD]`, kopiowany do `BO+0xF2` instrukcją `0x08068C72`) z temperatury kotła (`[sl+0x16]`, 0,1 °C) względem zadanej (`[r5+0x16]`) i histerezy (`[sb+0x2A]` dół, `[sb+0x2C]` góra):
- `mode=0` – blokady/alarmy (alarm 5, 2, 0x35 lub brak zezwolenia) → palnik wyłączony,
- `mode=3` – grzanie: T < (zadana − histereza dolna)·10 lub wymuszenie (`[r7]==1`) → stan 5 Modulacja,
- `mode=2` – T > (zadana + histereza górna)·10 lub T ≥ 85,1 °C (0x353),
- `mode=1` – nadpisanie `0x08068F9A` gdy flagi `[fp+1]`, `[kocioł+0xAC]` ≠0 i próg osiągnięty (zadana==7: porównanie literału `#7`, wygląda na kod specyficzny dla trybu pracy) – „zadana osiągnięta, gaś”,
- między progami **`mode` zostaje bez zmian** (histereza – brak zapisu), co potwierdza uwagę użytkownika (zadana + histereza).

**Eksperyment** (`tools/burner_temp_sweep.py`, `burner_mode_probe.py`, `burner_shutdown_seq.py`; start z wymuszonym stanem 5): `mode=3` utrzymuje stan 5 (dmuchawa 70 %); po wzroście T ponad próg `mode→1` → **stan 5 → 8 (zapis `0x0806318C`, dmuchawa 20 %) → po ~100 ticków 0** (reset `0x08063690`, dmuchawa 0, jasność płomienia opada dalej do 0 w ~1500 ticków). Przy `mode=1` w stanie 0 reset wywoływany jest co tick (`0x08063240` → `0x08063690`). Zniesienie samego żądania (`BO+0x1C4=0`) NIE kończy stanu 5 (bieg 900 tys. ticków: stan 5 trwa), bo koniec zależy od `mode`, nie od żądania.

**Niezgodność z opisem użytkownika** (kolejność: Postój → Czyszczenie → Rozpalanie → Modulacja → Wygaszanie → Stop; w Wygaszaniu dmuchawa na wysokich obrotach do zgaśnięcia płomienia): w kodzie i emulacji **nie wystąpiły stany 6 Wygaszanie, 7 Czyszczenie, 9 Postój** (brak zapisów, patrz wyżej); gaszenie to 5 → 8 → 0 w ok. 100 ticków i NIE zależy od płomienia (test z płomieniem utrzymanym), dmuchawa tylko 20 %. Możliwe, że pełny wariant (Wygaszanie z dmuchawą do zgaśnięcia płomienia, Czyszczenie, Postój) istnieje w innym wariancie sprzętowym/firmware (np. peletowym) i jest wyłączony tutaj; **[N]** – nie obserwowane. Zastrzeżenie: w emulacji zadana kotła = 7 (niekonfigurowana), a kalibracja NTC TPDO daje odczyt ≈ 1/3 podanej temperatury – progi bezwzględne wymagają weryfikacji po ustawieniu realnej zadanej.

## Procenty: skąd bierze się „Burner power [%]” (0x4005 = `BO+0xF0`) (runda 7) [Ś]

Jedyny zapis do `BO+0xF0` to `0x08062D10` (`strh r0,[r6]`, co `[BO+0x26C+8]` ticków) z wyniku `0x08063DD8` po wywołaniu `0x08063D44`:
- `0x08063D44` (co okres): przyrost licznika `[BO+0x1C]` (aktywność podajnika) od poprzedniej próbki × `[BO+0x270]` × 100 / `[BO+0x274]` / `[BO+0xFA]` → **procent względem nominalnego dozowania**; wpis do 20-elementowego bufora kołowego `u16 BO+0x238..` (indeks `BO+0x260`). W stanach 1 i 2 bufor jest zerowany na stałą **30** (stąd moc 30 % w rozżarzaniu).
- `0x08063DD8`: **średnia ważona z 20 próbek** (wagi ze stałej tablicy, znormalizowane, zaokrąglenie +0,5) → moc %.
Wniosek: moc % to **wygładzony wskaźnik faktycznego dozowania paliwa**, nie wprost funkcja temperatury; temperatura wpływa pośrednio przez cykl podajnika w modulacji. W moich testach (stan 5 wymuszony pokiem, zadana kotła niekonfigurowana) podajniki stały (0 %), więc moc = 0 – procentów modulacji nie da się zobaczyć bez realnej zadanej i pełnego dojścia do stanu 5 naturalną drogą. **Do zrobienia**: bieg 0→1→2→5 bez poka stanu + ustawienie zadanej kotła, wtedy odczyt mocy/dmuchawy/podajników.

## KOREKTA (runda 8): alarm po długim biegu to 140, nie „max continuous work time”; źródło zewnętrzne [Ś]

Notatki użytkownika z innego kotła (adres tam + 0x10000 = adres w naszym obrazie; zgodność potwierdzona: `FUN_08052b0c`=`0x08062B0C`, `FUN_08053840`=`0x08063840`, pętla nadzorcza sprawdza alarmy 4, 6, 0x33(51), 0xC8(200), 0xC9(201) → stan 10) pozwoliły poprawić moje wcześniejsze wnioski:
- Alarm po 1 799 980 ticków emulatora w stanie 2 to **alarm 140 „brak ognia/opału”** (`0x08063830: movs r1,#0x8c`): 1 tik palnika = 100 ticków emulatora → **18000 tików palnika = 30 min** bez płomienia w stanie 2 (flaga `BO+0x15A`). Hipoteza „param 10649 Burner max continuous work time (3 h)” **odrzucona**.
- Próg `0x8ca1` (36001) przy `0x080637E2` zgłasza **alarm 131 „błąd wygaszania”** (`movs r1,#0x83`), nie alarm pracy ciągłej.
- Czyszczenie to **alarmy serwisowe 160/161** (suma spalonego paliwa ≥ ostatnie czyszczenie + okres: `0x3128`=1500 kg wymiennik, `0x3127`=300 kg palnik), a nie osobny stan – spójne z brakiem zapisu stanu 7 w kodzie. Stany 3, 4, 6, 7, 9 pozostają etykietami GUI [Ś].
- Pozostałe warunki alarmów (przegrzanie kotła 90/88 °C, palnika limit+70/+68 °C, STB, ciśnienie, tlen w stanie 5 itd.) z notatek – **do weryfikacji w kodzie** [N] przed uznaniem za potwierdzone.

## Cykl 0→1→2→5→8→0 – stan wiedzy po porównaniu z opisem zewnętrznym (runda 10)

| przejście | z kodu/emulacji | uwagi |
|---|---|---|
| źródło żądania `BO+0x1C4` | **param 10655 „Burning type” (zapisywalny, SDO/GUI)** [W]; w kodzie brak wewnętrznego zapisu | kto ustawia go w pracy normalnej (panel/logika kotła) – otwarte |
| 0→1 | wymaga: `BO+0x1C4≠0`, **`mode(BO+0xF2)==3`** (wylicza kocioł z temperatury, wymaga modułu CAN w sieci), `BO+0x15A≠1`, **`BO+0x1CB==0`** (nie „=1”: jest to flaga blokady, oscyluje co tik w stanie 1) [W] | opis zewnętrzny myli polaryzację `+0x1CB` |
| 1→2 | w emulacji **zawsze przez timeout 6001 tików (10 min), niezależnie od płomienia** (`0x80631C6`, `BO+0x1DA`) [W]; procedura `0x080634FE` z detektorem płomienia jest wołana z selektora (`0x8063352`) przy powtórce/próbie, nie na ścieżce obserwowanej [Ś] | |
| 2→5 | `BO+0x1EE==1` (selektor `0x8063302` → `0x8063374`). W emulacji przejście obserwowane 1–2 tiki po zniesieniu żądania [W]; ścieżka „płomień potwierdzony po 1800 tikach” nieobserwowana (w długim biegu brak płomienia → 18000 tików → alarm 140) [N] | |
| 5→8 | **`mode` kotła = 1** (temp. kotła ponad próg zadana+histereza górna; `0x08068F44..FB0`) → stan 8 (`0x0806318C`), dmuchawa 20 % [W – **drewno**, korekta rundy 87; pellet: mode 1 → 6, mode 2 → 8 → 6] | bez stanu 6 [W – drewno] |
| 8→0 | po ~100 tikach reset `0x08063690` (selektor, `mode≠3`) [W, emulacja z pokiem stanu 5 i niekonfigurowaną zadaną] | czas w realnym kotle może być inny [N] |
| alarmy | 4, 6, 51, 200, 201 → stan 10 [W] | |

Brak: zmierzone czasy i procenty w realnym kotle. Najlepszy sposób domknięcia: rejestracja tylko-do-odczytu parametrów 8199 (stan), 16389 (moc), 8788 (dmuchawa), 8784 (jasność), 8787 (zapalarka), 8785/8786 (podajniki), temperatury kotła i zadanej – co 1 s z czasem, podczas pełnego cyklu.

## Zadana kotła: „Boiler program” (0x2002) i wynikowa zadana (0x2004) – potwierdzone w kodzie `0x080690BA` (runda 11) [W]

Dane z kotła użytkownika (0x2003 zadana ręczna 60–80, domyślnie 65; 0x2004 wynik, tylko odczyt, w postoju 7; 0x2002 program; 0x2001 = temperatura rzeczywista w 0,1 °C, np. 627 = 62,7 °C) zgadzają się z kodem funkcji obliczającej zadaną (`0x080690BA`, program = `[kocioł+0x1E4]`):
- **3** → zawsze zadana ręczna `0x2003` (MAN);
- **1** → zadana ręczna `0x2003`, ale tylko gdy aktywny harmonogram kotła (`schedule_active`), inaczej 7 (MAN wg harmonogramu);
- **2** → zadana z zapotrzebowania odbiorców (struktura `[kocioł+8]`: flaga + temperatura), brak zapotrzebowania → 7 (AUTO);
- **0** → jak 2, ale tylko przy aktywnym harmonogramie (AUTO wg harmonogramu);
- dodatkowo: gdy „Boiler on/off” (`[kocioł+0x87]`=0) lub „Burner external permission” (`[kocioł+0xAC]`=0) → wynik **7**; wynik wg trybu jest podnoszony do dolnego limitu (`[+0x1E0]`, ok. 60) i ograniczany górnym (`[+0x1DE]`).
Wynik 7 = „brak grzania”. Potwierdza hipotezę użytkownika: 1 i 3 = MAN, 0 i 2 = AUTO. W emulacji ustawienie 0x2002=3 daje realną zadaną (u nas 65 °C zamiast 7), co umożliwia naturalny cykl 5→8→0.

## NATURALNY cykl z realną zadaną (65 °C, program 3) – wynik `tools/burner_real_cycle.py` (runda 12) [W emulacji]
 **[Korekta rundy 87: harness pisał 10655 = 0x299F Burning type = 1 → pomiar na ścieżce DREWNA; pellet: runda 39–41 / 87.]** Progi `mode` kotła (histerezy, zadana) nie zależą od paliwa i pozostają ważne; sekwencja stanów palnika – ścieżka drewna.

Bez pokowania stanu (jednorazowa inicjalizacja jak wcześniej), krok = 1000 ticków emulatora = 10 tików palnika ≈ 1 s, model temperatury: +0,015 °C/krok w stanach 1–2, +0,03 w stanie 5, −0,01 poza grzaniem; płomień obecny od kroku 5.
| krok (~s) | zdarzenie | dmuchawa | moc % |
|---|---|---|---|
| 0–550 | stan 1 Rozpalanie | 20 % | 30 |
| ~560–600 | **1→2** po 10 min (timeout 6001 tików) | 30 % | 30 |
| ~750–800 | **2→5** po ok. 3 min z potwierdzonym płomieniem (zgodne z handlerem stanu 2) | 70 % | 30 |
| 800–1200 | 5 Modulacja: **moc 30→18→4→0 %** gdy temp. rośnie 42→51 °C (spadek ≈ −4 %/°C, wygładzony średnią 20 próbek) | 70 % | 30→0 |
| ~1250 (T≈55 °C) | **5→8** (mode 2) | 20 % | 0 |
| 1300–2300 | 8 Podtrzymanie; temp. opada | 20 % | 0 |
| ~2350 (T≈47 °C) | **8→5** (mode 3), bez przechodzenia przez 0 | 70 % | 0 |
| ~2650 (T≈55 °C) | znów 5→8 | 20 % | 0 |
Wniosek [W emulacji]: normalna praca to **5 ⇄ 8 z histerezą ok. 8 °C** (zadana 65 °C, parametry „Boiler on histeresis” 10, „off histeresis” 0; progi przełączania wypadły przy ≈55 i ≈47 °C w skali emulacji – skala NTC niedokładna, wartości bezwzględne [N]); 8→0 następuje dopiero przy `mode 1`/0 (wyłączenie, alarm, zniesienie zezwolenia), nie z samego osiągnięcia zadanej. Podajniki (8785/8786) i zapalarka w całym cyklu 0 % – nie sterują się z tego harmonogramu w emulacji [N].

## Naturalny cykl – zdarzenia z zapisem stanu (runda 13, bieg zakończony: 5000 kroków ≈ 4,2 mln ticków ≈ 70 min) [W w emulacji]
Czasy z hooka zapisu `BO+0x11C` (1 tik emulatora = 1 ms; 1 tik palnika = 100 ms), liczone od startu rozpalania:
| zdarzenie | czas | miejsce zapisu |
|---|---|---|
| start 0→1 (mode=3) | 0 s | `0x80631EA` |
| **1→2** | **600,0 s** (10 min dokładnie) | `0x8063044` |
| **2→5** | **180,2 s** po wejściu w 2 (3 min, płomień potwierdzony) | `0x80630F2` |
| **5→8** (mode 2) | po 462 s modulacji | `0x806318C` |
| **8→5** (mode 3) | po 1071 s podtrzymania | `0x80630F2` |
| 5→8 ponownie | po 357 s | `0x806318C` |
| 8→5, 5→8 | okres powtarza się: ≈ 357 s modulacja + ≈ 1071 s podtrzymanie (tu: model temperatury, czasy zależą od tempa nagrzewania/stygnięcia) | |
**8→0 nie wystąpiło** w całym biegu (70 min): przy realnej zadanej 65 °C palnik pracuje cyklicznie 5⇄8, a stan 0 pojawia się dopiero przy `mode` 0/1 (wyłączenie kotła, brak zezwolenia, alarm). Moc palnika: 30 % w stanach 1–2 i na początku modulacji, spada do 0 przy zbliżaniu do zadanej (podajniki 0, zapalarka 0, jasność płomienia 100). Dmuchawa: 20 % (1) → 30 % (2) → 70 % (5) → 20 % (8). Czasy 600 s i 180 s są sztywne (z kodu), pozostałe wynikają z temperatury [Ś].

## Czyszczenie rusztu siedzi W stanie 1 (Rozpalanie), nie jako osobny stan 7 (runda 14) [Ś]
Zgodnie z opisem użytkownika (po Wygaszaniu → 0 Wyłączony → Czyszczenie → Rozpalanie) w kodzie znaleziono ogon funkcji rozpalania `0x0806340A..0x080634FA` (tuż przed `0x080634FE`), który realizuje **czyszczenie rusztu przed zapłonem**:
- licznik `[r6+4]` (tiki w fazie) ≥ 0x65 (101) i brak flagi `[r5+0x1D]`;
- licznik wykonanych czyszczeń `[r6]` < **`BO+0x12A` = „Grate cleaning number” (0x2258, 1–3)**;
- włączone, gdy **`BO+0xBE` = „Is grate cleaning on” (0x218A) == 1** i spełnione warunki (`[BO+0xBA]`, flagi `[r5]`, `[r7+0x1C]`, wynik `0x80285AC`);
- wtedy wywołanie **`0x08064232`** (ruch rusztu = wyjście rusztu) i `[r6]++`; poza tym licznik `[r6+2]` do 0x12C (300) i flaga `[r6+6]` (zakończenie fazy).
Wniosek: **czyszczenie to podfaza stanu 1**, liczba czyszczeń = „Grate cleaning number”; etykieta „Czyszczenie” (7) w tabeli GUI nie jest nigdzie ustawiana. W naszej emulacji ścieżka nie działa (brak wywołania: flagi rusztu niewłączone) – do sprawdzenia po włączeniu „Is grate cleaning on” i konfiguracji rusztu. Okresowe alarmy 160/161 (suma paliwa) to oddzielne przypomnienie serwisowe.

## Test: zadana 50 °C (limity 45–60), spadek temperatury kotła od ~70 °C do ~8 °C (`tools/burner_cold_sweep.py`, runda 15) [W w emulacji]
 **[Korekta rundy 87: harness pisał 10655 = 0x299F Burning type = 1 → pomiar na ścieżce DREWNA; pellet: runda 39–41 / 87.]** Progi `mode` kotła (histerezy, zadana) nie zależą od paliwa i pozostają ważne; sekwencja stanów palnika – ścieżka drewna.
Konfiguracja: „Boiler program” 3 (ręczny), zadana ręczna 50 (RAM `0x200210B6`), limity wyniku: dolny 45 (`0x200210B4`), górny 60 (`0x200210B2`) – wynikowa zadana (0x2004) = **50** (limity działają jako obcięcie, nie zmieniają wartości w zakresie). Temperatura (odczyt 0x2001, 0,1 °C) malała o ok. 0,06 °C/s.
- Odczyt > 40 °C: tryb **2**, stan 0, wszystko 0 % (kocioł „zadowolony”: brak grzania).
- Przy odczycie ok. **40,0 °C = zadana (50) − „Boiler on histeresis” (10)** tryb → **3**, stan 0→1 (t = 657,66 s), dmuchawa 20 %, moc 30 %; po 600 s → stan 2 (30 %). Palnik się **odpala** i grzeje dalej przy dalszym spadku do ~8 °C (dolny zakres czujnika w emulacji).
Wniosek: próg załączenia = **zadana − histereza ON (10 °C)**; histereza OFF = 0 (tryb 2 od zadanej w górę). Dolne limity zadanej (45/60) tylko przycinają wynik. Czujnik w emulacji nie schodzi poniżej ≈ 8 °C (kalibracja), alarm czujnika nie wystąpił w tym zakresie [Ś].

## Test: zadana 41 °C, limity 40–50, histereza ON/OFF = 0, wzrost temperatury po odpaleniu (`tools/burner_hyst0_rise.py`, runda 16) [W w emulacji]
 **[Korekta rundy 87: harness pisał 10655 = 0x299F Burning type = 1 → pomiar na ścieżce DREWNA; pellet: runda 39–41 / 87.]** Progi `mode` kotła (histerezy, zadana) nie zależą od paliwa i pozostają ważne; sekwencja stanów palnika – ścieżka drewna.
- Spadek: tryb 2, stan 0 do odczytu ≈ **41 °C (= zadana, histereza 0)**, potem tryb 3, stan 1 (dmuchawa 20 %, moc 30 %); 1→2 po 600 s, 2→5 po ~180 s (dmuchawa 70 %).
- Wzrost (+≈0,9 °C/s): moc 30 → 18 → 2 → 0 % w trakcie modulacji, przy przekroczeniu zadanej (odczyt ≈ 41–50 °C) tryb **2**, stan **5→8** (dmuchawa 20 %, moc 0). Dalej wzrost do **79 °C (nasycenie czujnika w emulacji)**: stan **8 się utrzymuje, mode 2, nigdy 0 i nigdy 6**.
- Wniosek: przy zadanej ręcznej (program 3) zapotrzebowanie nigdy nie znika, więc po przekroczeniu zadanej palnik zostaje w **podtrzymaniu (8)** i wraca do 5 po spadku temp.; **do 0 prowadzi dopiero „brak zapotrzebowania”** (zadana wynikowa = 7: program AUTO bez odbiorców, wyłączony kocioł/brak zezwolenia) → mode 1 → 8 → 0 w ~10 s (wcześniejszy test przy zadanej 7). Alarm przegrzania (>90 °C) nie sprawdzony – czujnik w emulacji nasyca się ≈79 °C. Bieg przerwany przy kroku ~1950 (środowisko), listy zdarzeń nie zapisano [N].

**Doprecyzowanie (uwaga użytkownika, runda 17):** „brak zapotrzebowania → 0” działa na poziomie samego palnika/kotła (wynikowa zadana 7 ⇒ `mode`=1 ⇒ 8 → 0, kod `0x08068F88..F9C`; wyjątek: gdy temp. < 7 °C tryb 3 – ochrona przed zamarzaniem). Zapotrzebowanie pochodzi jednak z odbiorników (struktura `[kocioł+8]`, agregator `0x080267C6`), a **to oni odpowiadają za „dogrzanie” do zadanej** – odbiornik (CO, CWU, bufor) trzyma żądanie, dopóki jego własna zadana + histereza nie zostanie osiągnięta, i dopiero wtedy zdejmuje. Kocioł sam nie „dogrzewa”; w teście w trybie ręcznym (program 3) zapotrzebowanie nie znika, stąd utrzymanie stanu 8. **Do zbadania**: gdzie odbiorniki zdejmują żądanie (histerezy CWU/CO/bufora) – to ustala moment przejścia 8 → 0 w pracy normalnej [N].

## PĘTLA Z ODBIORNIKIEM (AUTO + CO1 60 °C) – pełny cykl potwierdzony w emulacji (`tools/burner_auto_co.py`, runda 18) [W]
 **[Korekta rundy 87: harness pisał 10655 = 0x299F Burning type = 1 → pomiar na ścieżce DREWNA; pellet: runda 39–41 / 87.]** Progi `mode` kotła (histerezy, zadana) nie zależą od paliwa i pozostają ważne; sekwencja stanów palnika – ścieżka drewna.
Konfiguracja: „Boiler program” = 2 (AUTO), „Heating configuration” 0x2105 = 1, CO1 program 0x2064 = 3 (komfort) → odbiornik CO1 zgłasza flagę 1 i temperaturę 60 °C, wynikowa zadana kotła (0x2004) = **60** (max z żądań odbiorników; patrz „Odbiorniki” niżej). Histereza ON = 10 °C, OFF = 0. Czas t = sekundy emulacji.
| t [s] | zdarzenie | odczyt kotła |
|---|---|---|
| 474 | mode 2→**3**, stan 0→**1** Rozpalanie (dmuchawa 20 %, moc 30 %) | ≈ 50 °C (= 60 − 10) |
| 1074 | 1→**2** Rozżarzanie (600 s), dmuchawa 30 % | |
| 1254 | 2→**5** Modulacja (180 s po wejściu w 2), dmuchawa 70 % | |
| 1752 | mode 3→**2**, stan 5→**8** Podtrzymanie (dmuchawa 20 %, moc 0) | ≈ 60–66 °C (≥ zadana) |
| ~1790 | użytkownik/odbiornik zdejmuje żądanie: CO1 program 0 → flaga 0, temp 7 → wynikowa zadana **7** | |
| 1887 | mode 2→**1**, stan 8→**0** Wyłączony (natychmiast po zdjęciu żądania, dmuchawa 0) | 79 °C (czujnik nasycony) |
| ~2000 | CO1 program 3 → żądanie wraca (60 °C), mode 1→2 (temp. wysoka, bez grzania) | 76 °C |
| 2332 | temp. spada do ≈ 50 °C → mode **3**, stan 0→**1** (ponowne rozpalanie) | ≈ 50 °C |
**Wnioski [W]:** (1) start zawsze przy `zadana − histereza ON`; (2) w 5/8 przełączają progi `zadana` (grzej/podtrzymuj, histereza OFF 0); (3) **do 0 prowadzi wyłącznie zdjęcie żądania przez odbiorniki** (wynikowa zadana 7 → mode 1) – kocioł „dogrzewa” tak długo, jak jakikolwiek odbiornik trzyma flagę (CO, CWU, bufor, wirtualny kaskady); (4) ponowny start wymaga i żądania, i spadku temperatury poniżej `zadana − histereza ON`.
**Odbiorniki** (`0x08020CD2`, lista 7 wskaźników w `[kocioł+8]`, licznik `[+0x50]`): `+0` flaga (1 = chce ciepła), `+2` żądana temperatura (u16, 7 = brak), `+5` moc (0–100, suma ograniczona do 100). Wynik: flaga = OR, temperatura = **maksimum** żądań, moc = suma. Adresy w emulacji: CWU `0x2002214E`, CO1..CO4 `0x200208F2/9CA/AA2/B7A`, bufor `0x200220F8`, wirtualny kaskady `0x20008CD6`. Zapis temperatury CO: `0x0806E6E6` (`calc + korekta`), flagi: `0x0806E4B6`.

## Odbiornik CWU (`tools/cwu_probe.py`, runda 19) [W w emulacji]
Konfiguracja: „Hot water configuration” 0x2106 = 1, „Hot water 1 program” 0x2014 = 3 (komfort 45 °C), „Hot water 1 histeresis” 0x2212 = 5, „delta source” 0x2216 = 5. Temperatura zasobnika: **TPDO3 CAN IO BIG (`0x3D6`) słowo 0** → param 0x2110.
- Odbiornik (`0x2002214E`): żądana temperatura = **komfort + delta źródła = 50 °C** (param 0x2111 „needed temp”), moc 100, flaga 1.
- **Załączenie** przy odczycie zasobnika **< komfort − histereza = 40 °C** (spadek: 43,1 → brak; 38,7 → żądanie); **wyłączenie** przy **≥ komfort = 45 °C** (wzrost: 44,0 → nadal żąda; 48,6 → brak): histereza asymetryczna, ładowanie dopóki zasobnik nie osiągnie komfortu [W].
- Wynikowa zadana kotła przy samym żądaniu CWU 50 °C = **60 °C**: wynik jest podnoszony do dolnego limitu `[kocioł+0x1E0]` (domyślnie 60); bez żądań 7.
- Pompa CWU (0x2278) w tym teście 0 (brak gotowości źródła – kocioł zimny) – warunki załączenia pompy do zbadania [N].

## Pompy: CWU i kotła w funkcji temperatury kotła (`tools/pump_probe.py`, runda 20) [W w emulacji, progi przybliżone do kroku 4–5 °C]
Stałe żądanie CWU (zasobnik 17 °C < 40 °C), temperatura kotła zmieniana co 5 °C wejścia (odczyty poniżej – parametr 0x2001):
- **Pompa kotła (0x2277)**: załącza się przy odczycie rosnącym między 33,5 i 38,1 °C (≈ 35 °C), wyłącza przy spadku między 36,3 i 31,8 °C (≈ 32–35 °C).
- **Pompa CWU (0x2278)**: załącza się między 42,8 i 46,8 °C (≈ 45 °C, „Boiler minimal pump temperature” 0x2207 = 45), wyłącza między 45,3 i 40,8 °C (≈ 41–45 °C) – histereza ok. 4 °C; wymaga aktywnego żądania CWU (flaga odbiornika 1) i gorącego źródła; gdy żądania brak → pompa 0.
Wniosek: pompa odbiornika rusza dopiero, gdy kocioł jest „gorący” (≥ ≈ 45 °C), pompa kotła wcześniej (≈ 35 °C) – ochrona przed wychłodzeniem wymiennika [Ś]. Dokładne progi/histerezy z kodu do potwierdzenia [N].

## Runda 21 – obiekt pompy z kodu (`0x0806967C..0x08069706`)

Wspólny sterownik wszystkich pomp (kotła 0x2277, CWU 0x2278, CO 0x2299–0x229C, solar 0x311C, cyrkulacja 0x3749 – to ta sama funkcja, kolejne obiekty). Pola obiektu pompy: `+0x0C` tryb, `+0x0D` wartość ręczna/testowa, `+0x15` żądanie automatyki, `+0x06` stan wyjściowy, `+0x08` obiekt wyjścia (sprzętowy), `+0x10` licznik bezczynności, `+0x14` licznik ćwiczenia. [W]

- **Wybór stanu** (`0x08069684..0x0806969A`): tryb 1 → pompa 0 (wymuszone wyłączenie); tryb 2 → zawsze `+0x0D` (ręczne/test: parametry „pump test” 0x2286, 0x2296, 0x229D…); inny tryb (automatyka) → 1, gdy żądanie `+0x15 == 1`, w przeciwnym razie `+0x0D`. Stan trafia do wyjścia przez metodę vtable `+8` obiektu wyjścia; dla wyjścia w trybie 1 → 0, w trybie 2 → 1 (polaryzacja wyjścia). [W]
- **Ćwiczenie pompy (anti-seize)** (`0x080696D6..0x08069706`): gdy pompa stoi (`+0x06==0`) licznik `+0x10` rośnie co wywołanie; po przekroczeniu `0x69781` (= 432 001 wywołań) wymusza żądanie `+0x15=1`, a licznik `+0x14` ogranicza to ćwiczenie do 51 wywołań (`0x33`), po czym żądanie opada. Przy tiku 1 s: **co 5 dni pompa załączana na ≈51 s**, żeby się nie zatarła. [W co do mechanizmu, Ś co do okresu wywołań]
- Samo **wyliczenie żądania `+0x15`** (progi temperaturowe) leży poza tą funkcją – w emulacji progi pomp zmierzono (pompa kotła ≈35 °C, pompa CWU ≈45 °C z histerezą ≈4 °C, runda 20); odnalezienie kodu wystawiającego `+0x15` pozostaje [N].

Dla sterownika zastępczego: pompa = {tryb: wył./ręczny/auto; żądanie z automatyki; ćwiczenie co 5 dni 51 s}.

## Runda 22 – pompa kotła: skąd bierze się żądanie (`boiler_main_tick`, `0x08068C8E..0x08068DC0`, `tools/pump_demand.py`)

Metoda: w emulacji zaczepiono zapisy do pól `+0xD` obiektów pomp (`0x080696C6` = setter „stan automatyki”) i zapisano adresy wywołujących. Siedem obiektów pomp ma następujących wywołujących: pompa kotła `0x20020FA4` ← `0x08068FC6` (w `boiler_main_tick`), pompa CWU `0x2002216C` ← `0x08071DC6`, pompy CO `0x2002091C/…9F4/…ACC/…BA4` ← `0x0806E826`, solar `0x20022204` ← `0x0807388A`, cyrkulacja `0x20022184` ← `0x080247EE`. [W]

**Pompa kotła** – żądanie `fp[2]` wyliczane przed `0x08068FC2`. Temperatura kotła `T = [sl+0x16]/10` (°C), próg `Tmin = [r4+0xE]` (parametr „Boiler minimal pump temperature”, domyślnie 45 °C [Ś]), program pompy `[sb]` (0/1/2):
- **Histereza flagi „kocioł ciepły”** (`[sl+0x15]`): ustawiana gdy `T ≥ Tmin − 10`, kasowana gdy `T < Tmin − 12` (stąd zmierzone w emulacji: włączenie ≈ 35 °C, wyłączenie ≈ 33 °C przy Tmin = 45). [W]
- **Program 0** (`[sb]==0`): żądanie = flaga ciepłego kotła, ale gdy palnik pracuje (`[obiekt+0x11E]`≠0) pompa wymuszona na 1 natychmiast; w przeciwnym razie opóźnienie wyłączenia `600 · [sl]` tików (parametr w minutach), po czym decyzja z `0x08020E20` (stan odbiorników). [W]
- **Program 1**: wynik z `0x08069158` (osobna funkcja – zależna od odbiorników; do rozbioru). [N]
- **Program 2**: pompa 1 gdy `T ≥ Tmin` (z `0x0802683C`), 0 gdy `T < Tmin − 1`, między progami bez zmian. [W]
- **Zabezpieczenie nadrzędne**: gdy `T ≥ 85,1 °C` (`0x353`) lub flaga `[r7]==1` → pompa wymuszona na 1 (`0x08068DBC`) i dodatkowo sygnał do mieszacza (`0x8020DD2`). [W]
- Zasięg: `T < Tmin` oraz flaga `[r7]==1` powodują również polecenie zamknięcia/otwarcia obiegu przez `0x8020D74` (zawór/mieszacz kotłowy). [Ś]
- Poza automatyką pompa może być w trybie ręcznym/testowym/wyłączonym (obiekt pompy, tryby 1/2 – patrz „Runda 21”).

Wniosek dla sterownika zastępczego: pompa kotła = `ON` gdy `T ≥ Tmin−10`, `OFF` gdy `T < Tmin−12`, przy pracującym palniku zawsze ON, po wygaszeniu dobieg `[sl]` minut, awaryjnie ON przy ≥ 85,1 °C.

## Runda 23 – pompa CWU: warunki z kodu (`0x08071EEC..0x08072002`)

Funkcja co tik wylicza stan pompy ładowania zasobnika `r6[0]` (przekazywany do pompy przez setter `0x080696C6`, `0x08071DC0`) oraz żądanie do kotła `[odbiornik+1]`. Oznaczenia: `Tz` = temperatura zasobnika CWU `[r6+2]` (dC), `Tk` = temperatura źródła (kocioł) `[odbiornik+0xA]` (dC), `Δ` = „delta źródła” `[r5+0xA]` (°C, ×10 do dC), `Tmax` = górny limit zasobnika `[r5+9]` (°C). [Ś co do znaczenia pól, W co do arytmetyki]

1. **Załączenie** (tryb ładowania aktywny – `[odbiornik+9]≠1` i flaga żądania aktywna): pompa **ON gdy `Tk ≥ Tz + Δ`**, licznik zwłoki `[r5+0x11]` zerowany; **OFF gdy `Tk ≤ Tz + Δ − 1 °C`**; między tymi progami stan bez zmian (histereza 1 °C). W przeciwnym razie licznik zwłoki `[r5+0x11]` rośnie do 10 i gdy dojdzie do 10 – pompa OFF. [W]
2. **Tryb `[odbiornik+9]==1`** (priorytetowy/„szybkie ładowanie”): progi `Tz + Δ − 1 °C` / `Tz + Δ` odwrócone (pompa 0 gdy `Tk` jest poniżej `Tz+Δ−1`, 1 gdy `Tk` pomiędzy). [Ś]
3. **Pompa wymuszona** (`0x08071FB2`): przy włączonym ładowaniu bez przeszkód (`[r5]≠0`, brak blokady `[r5+7]`, `[odbiornik+0xD]==0`) i `Tk ≥ Tz + Δ`, gdy `0x0806EAF0(zasobnik)` zgłasza zapotrzebowanie, a licznik `[r6+6]` ≥ 18000 tików (`0x4650`, ≈ 5 h przy tiku 1 s) – wymuszone ładowanie na 1800 tików (`0x708`, 30 min) z kasowaniem licznika (zabezpieczenie przed zbyt rzadkim dogrzewaniem / okresowe przeładowanie). [Ś]
4. **Ogranicznik górny**: gdy `Tz > 10·Tmax [dC]` (zasobnik cieplejszy niż limit) → pompa 0 i żądanie do kotła `[odbiornik+1]=0` (`0x08071FF2..F8`). W przeciwnym razie żądanie do kotła = stan pompy. [W]
5. **Anty-żądanie przy braku danych**: gdy `Tz − [r1+0x30..] ≥ 10·limit` (zasobnik już ciepły) funkcja `0x08071E76` zeruje flagę i ustawia żądaną temperaturę 7 („brak”): ładowanie kończy się, gdy `Tz ≥ komfort` (ten sam próg 45 °C co zmierzony); ponowne żądanie, gdy `Tz < komfort − histereza (5 °C)` – zgodnie z pomiarem z rundy 19. [W]

Zgodność z pomiarem rundy 20: pompa CWU załączała się, gdy odczyt kotła rósł do ≈ 45 °C przy zimnym zasobniku (Tz ≈ 17–30 °C) – to próg „kocioł musi być przynajmniej `Tz + Δ`/limit minimalnej temperatury pompy 0x2207 = 45 °C”, który w kodzie wchodzi do wartości `Tk` jako dolne ograniczenie; dokładnego miejsca nałożenia 45 °C nie zlokalizowano [N].

Dla sterownika zastępczego: ładowanie zasobnika = ON gdy źródło ≥ zasobnik + Δ (i ≥ minimalna temperatura pompy), OFF gdy źródło ≤ zasobnik + Δ − 1 °C lub zasobnik ≥ Tmax; okresowe wymuszone ładowanie 30 min co ~5 h.

## Runda 24 – obwód CO: pompa i żądanie do kotła (`0x0806E6E0..0x0806E826`) [Ś]

Funkcja obwodu CO (jeden z czterech: CO1..CO4) kończy się wywołaniem `0x080696C6(pompa CO = obiekt+0x30, stan [obiekt+0x2C])`. Struktura odbiornika `r5` (flaga `+0`, żądana temperatura `+2`, patrz „Odbiorniki”), stan obwodu `r7`, wejścia zewnętrzne `sb`. [W co do przepływu, Ś co do nazw pól]

- **Histereza żądania** (`0x0806E6F0..0x0806E710`): porównanie bieżącej wielkości regulowanej `[r7+8]` z wartością odniesienia `[r7+0x1F]`: żądanie ciepła ustawiane (`[r5]=0` → nowa decyzja 1 w `[r4]`), gdy `ref − 1 ≥ wartość`; podtrzymanie, gdy `ref ≥ wartość` i poprzednia decyzja była 1 (histereza 1 °C). [Ś]
- **Pompa CO**: jeśli żądanie `[r5]==1` → pompa `[obiekt+0x2C]=1`, licznik dobiegu `[+0x2D]=0`. Brak żądania → licznik rośnie do 10 tików, po czym pompa = 0; żądana temperatura dla kotła ustawiana na 7 („brak”). [W]
- **Wymuszenia**: `[r5+9]` (tryb „grzej”) → pompa 1 i zadana = `min([r7+0x13],[r7+0x1A])`; `[r5+7]` (tryb „max”) → pompa 1 i zadana = `[r7+0x1A]` (limit górny obwodu); `[sb+1]` (blokada obwodu, np. tryb lato/wyłączony, `0x0806E790`) → pompa 0, żądanie 0, zawór zamknięty; ochrona przed zamarzaniem obwodu: sprawdzenie warunków przez `0x0802516C` dla alarmów (`[r5+0xE]+0x14` i `+0x50`). [Ś]
- Po każdym przebiegu inkrementowany licznik cykli `[r4+8]` (`0x0806E82C`).

Wniosek: dla sterownika zastępczego obwód CO = (zadana z krzywej/harmonogramu → histereza 1 °C → flaga żądania → pompa ON/OFF z 10‑tikowym dobiegiem, zadana 7 przy braku żądania).

## Runda 25 – program 1 pompy kotła i zabezpieczenie 98,3 °C

- **`0x08069158` (pompa kotła, program 1)** [W]: żądanie = 1 tylko gdy jednocześnie: odbiornik aktywny (`[+0x8C+0x1C]→[+0x15]==1`), palnik pracuje (`[obiekt+0x11E]≠0`), brak blokady (`0x0802516C(...,3)==0` – alarm 3 nieaktywny), temperatura kotła `[+0x82]/10` jest **niższa niż próg `[+0x204] − 1 °C`** (próg = temperatura wymagana przez odbiorniki) oraz `0x08020E20` zgłasza zapotrzebowanie odbiorników. Czyli program 1 = „pompa tylko gdy kocioł jest jeszcze poniżej zadanej i ktoś potrzebuje ciepła”.
- **Zabezpieczenie nadmiarowe `0x080691AA`** [W]: gdy temperatura kotła `[+0x7C] ≥ 0x3DF` (**98,3 °C**) i flaga `[+0x22B]==0` → uruchomienie procedury awaryjnej `0x080208AC` (zrzut ciepła/wymuszenie pomp i zaworów) i `[+0x22B]=1`; flaga kasowana dopiero przy `< 0x37A` (**89,0 °C**). Histereza 9,3 °C. To zabezpieczenie niezależne od alarmu 2 (>90 / <88 °C).

## Runda 26 – korekta: „45 °C” to parametr 0x2207 (potwierdzone w emulacji)

Wcześniej błędnie zapisano, że źródło minimalnej temperatury pompy jest nieznane. **To parametr użytkownika 0x2207 „Boiler minimal pump temperature” (zakres 20–70, domyślnie 45 °C, RW; `docs/PARAMETRY.md`).** Pełny wykaz identyfikatorów (PID-ów) parametrów: `docs/PARAMETRY.md`.

Test (`tools/pump_probe_tmin.py`, zapis SDO 8711 = 0x2207, przemiatanie temperatury kotła w górę):
- 0x2207 = 45 → pompa kotła ON przy odczycie ≈ 38 °C (OFF przy 33,5 °C),
- 0x2207 = 60 → pompa kotła ON przy odczycie ≈ 51 °C (OFF przy 46,8 °C).
Przesunięcie progu o 15 °C razem z parametrem potwierdza wzór `ON ≥ Tmin − 10` (z dokładnością skali NTC emulatora) [W]. ~~Analogicznie parametr 0x2281 – próg pompy bufora.~~ **[Nieaktualne – runda 64: 0x2281 to dolna granica energii bufora (0 %) i próg zezwolenia poboru z bufora dla obiegów; pompę bufora steruje 0x3170.]**
Wniosek: progi pomp, histerezy i limity są parametrami konfiguracyjnymi (PARAMETRY.md), nie stałymi w kodzie; sterownik zastępczy ma je czytać z tabeli parametrów.

## Runda 27 – mapowanie wartości z kodu na parametry (PID) – audyt „nieznanych” [N]

Przeszukanie `docs/PARAMETRY.md` pod kątem wartości z rund 21–25. Pola z kodu, które w dokumentacji oznaczono jako nieznane, to **parametry użytkownika**:

| Pole w kodzie | Parametr (PID) | Zakres / domyślnie | Uwagi |
|---|---|---|---|
| `[r4+0xE]` Tmin pompy kotła | **0x2207** Boiler minimal pump temperature | 20–70 / 45 °C | potwierdzone testem (runda 26) [W] |
| program pompy kotła `[sb]` 0/1/2 | **0x299E** Boiler pump work mode | 0–2 / 0 | 0 = z dobiegiem, 1 = tylko gdy odbiornik wymaga, 2 = wg Tmin [Ś] |
| dobieg pompy kotła `[sl]` (min) | **0x3708** Boiler pump overrun [min] | 0–120 / 0 | tiki `600·[sl]` [Ś] |
| Δ źródła CWU (`[r5+0xA]`) | **0x2216** Hot water 1 delta source | do 30 / 5 °C | warunek `źródło ≥ zasobnik + Δ` [Ś] |
| minimalna Δ CWU | **0x2218** Hot water 1 delta min temperature | do 20 / 5 | [Ś] |
| komfort CWU | **0x2010** Hot water 1 comfort temperature | do 70 / 45 | próg końca ładowania [W] |
| „wymuszone ładowanie co ≈5 h/30 min” | prawdopodobnie **0x2297** HW1 anti legionella | 0/1 | do sprawdzenia, czy to nie jest antylegionella [N] |
| min. temp. pompy CO (obwody 1–4) | **0x22E9..0x22EC** Min CH temp for pump | do 60 / 20 °C | [Ś] |
| Δ źródła CO | **0x22B1..0x22B4** CH delta source | do 30 / 10 °C | [Ś] |
| histereza CO (wartość „1 °C” w kodzie) | **0x22BD..0x22C0** Room temp hysteresis [C] | 0–50 / 5 (0,1 °C) | wartość 5 = 0,5 °C – do zweryfikowania z „ref−1” [N] |
| pompa stała CO | **0x22F1..0x22F4** Permament pump | 0/1 | wymusza pompę ON [Ś] |
| pompa bufora (runda 64) | **0x3170** Δ źródło–dół bufora (ON ≥ Δ, OFF < Δ−1); **0x2281** = 0 % energii i próg poboru z bufora (nie próg pompy) | 2–20 / 5; 15–60 / 25 | [W] |
| zadana bufora góra/dół | **0x2114 / 0x2115** | 45 / 65 | automatyczna: **0x2282** [Ś] |
| solar | **0x3116 / 0x3117** Solar delta on/off | 3 / 2 °C | [Ś] |
| kaskada | **0x3515 / 0x3516** Cascade min/max energy % | 50 / 80 | [Ś] |
| zasobnik paliwa: rezerwa | **0x3603/0x3604** Fuel reserve [kg], **0x3529** Ext. fuel storage reserve sensor | 40 kg; 0/1 | alarmy 50/150/151 (polaryzacja czujnika = 0x3529 [Ś]) |
| cyrkulacja CWU | **0x374B / 0x374C** fork/pause time | 2 / 10 | [Ś] |
| minimalna temperatura powrotu | **0x216C** Boiler minimal return temperature | 35–75 / 50 | [Ś] |

Zasada na przyszłość: przed oznaczeniem czegokolwiek jako [N] najpierw sprawdzić `PARAMETRY.md` (nazwa + zakres + domyślna) i zmapować pole RAM → PID (odczyt SDO lub literał adresu). Wszystkie progi regulacji pomp/CO/CWU/bufora są konfigurowalne – sterownik zastępczy ma mieć tabelę parametrów, a nie stałe.

## Runda 36 – parametry czasowe palnika: co zmienia czas przejścia 1→2 (`tools/timer_probe.py`) [W – drewno]
 **[Korekta rundy 87: harness pisał 10655 = 0x299F Burning type = 1 → pomiar na ścieżce DREWNA; pellet: runda 39–41 / 87.]** W pellecie 1 → 2 następuje po wykryciu płomienia (runda 39), 600 s to limit próby.

Pełna mapa pól obiektu palnika na parametry: `docs/MAPA_POL_OBIEKTOW.md`. Test: zmiana parametru przez SDO przed startem, żądanie pracy 10655 = 1 trzymane, płomień obecny:
| Zmieniony parametr | Wartość | Przejście 0→1 | Przejście 1→2 |
|---|---|---|---|
| 0x370C Min fire up time [min] (domyślnie 1) | 3 | t = 0 | **t = 600 s** |
| 0x2290 Incandescing time [min] (domyślnie 1) | 4 | t = 0 | **t = 600 s** |
| 0x2153 Burner inertia [min] (domyślnie 5) | 10 | t = 0 | **t = 600 s** |
**Czas rozpalania 600 s jest stały (próg 6001 tików w kodzie) i nie zależy od tych trzech parametrów.** Stan 2 pozostaje do końca testu (1500 s) przy utrzymanym żądaniu – przejście 2→5 wymaga zdjęcia żądania (potwierdza rundy 12/13).

Czytniki parametrów czasowych w kodzie palnika (adresy instrukcji budujących wskaźnik `BO+offset`) [W]: Pellet predose s (`+0xF4`) `0x08063548` (stan 1), Blower power during fire up (`+0x10A`) `0x080633CC`, Burning off burner feeder work time (`+0x10C`) `0x080636D8` (gaszenie), Grate cleaning number (`+0x12A`) `0x08063488`, Burner pause time/power/blower (`+0x166..0x168`) `0x08063B74` (stan 8 „Podtrzymanie”), Incandescing fuel % (`+0x179`) `0x08063C2C/58` (stan 2). 
**Stan 8 „Podtrzymanie” (`0x08063B58..0x08063C02`)**: pętla co 600 tików × „Burner pause time [min]” (0x3715, domyślnie 0 min = natychmiastowy powrót do `0x08063CC4`); w pauzie podajnik palnika pracuje `ON = MaxFeeding · PausePower(0x3716, 10 %) / 100`, podajnik magazynu `ON · 0x370B/100`, dmuchawa = „Burner pause blower power” (0x3717, 20 %). 
**Stan 2** ustawia: dmuchawa „Incandescing blower power” i dawkę „Incandescing fuel [%]” (0x299A, 20 %) na drugim wyjściu (`BO+0x30`, `+0x1E`).

## Runda 37 – KOREKTA: stany 6 i 7 SĄ ustawiane w kodzie (`tools/state67_probe.py`) [W]

**Błąd wcześniejszych rund (zasada „stany 3,4,6,7,9 nigdzie nie są ustawiane”)**: przegląd statyczny szukał zapisów do `BO+0x11C` tylko z literałem tego offsetu. Kod używa różnych baz (`BO+0x10A` z `+0x12`, `BO+0x10C` z `+0x10`, `BO+0x110` z `+0xC` itd.), więc zapisy 6 i 7 przeoczono. Poprawny wynik skanu wzorca „`movs rX,#N` → `strb rX,[baza,#off]`” w obszarze palnika (`0x08062000..0x08064600`): 

| Stan | Miejsce zapisu | Funkcja wejścia |
|---|---|---|
| 1 Rozpalanie | `0x080631E8` | `0x080631D6` / `0x08063514` |
| 2 Rozżarzanie | `0x08063C1A` (`0x08063042`) | `0x08063C04` / `0x08063026` |
| 5 Modulacja | `0x08063956` (`0x080630F0`) | `0x0806391C` / `0x080630D4` |
| **6 Wygaszanie** | **`0x080636F0..F2`** | **`0x080636D2`** |
| **7 Czyszczenie** | **`0x080633EA..EC`** | **`0x080633C6`** |
| 8 Podtrzymanie | `0x08063B58` (`0x0806318A`) | `0x08063B42` / `0x08063174` |
| 10 Alarm | alarm10 | `0x08063804/0840` |
Stany 3, 4 i 9 nadal nie mają zapisu (tabela selektora kieruje je na `0x080633C4` = brak akcji) – to rzeczywiście etykiety GUI/rezerwa.

**Tablica skoków selektora `0x08063240`** (tbb): stan 0 → `0x0806326C`, 1 → `0x080632B4`, 2 → `0x080632F6`, 3/4/9 → `0x080633C4` (nic), 5 → `0x08063314`, 6 → `0x0806339E`, 7 → `0x0806327C`, 8 → `0x08063354`, 10 → `0x0806338E`.

**Pomiary wejść:**
| Wymuszenie (w stanie 1, żądanie 0) | Efekt |
|---|---|
| `BO+0x1DA = 1` („rozpalanie zakończone”, normalnie ustawia je licznik 6001) | natychmiast stan 2 (`0x08063C1C`), potem 5 po zdjęciu żądania – **skrót rozpalania** |
| `BO+0x1DB = 1` | zapis stanu **7** (`0x080633EC`, Czyszczenie) i w tym samym przebiegu **6** (`0x080636F2`, Wygaszanie) – stan 7 jest przejściowy (zerowanie flag `+0x1D4`, `+0x1F6/F7`) |
| `BO+0x1DB = 1` przy żądaniu 1 w stanie 1 | stan **6** (wygaszanie) od razu |
| `BO+0x1C6 = 1` | brak efektu: flaga jest co tik zerowana (`0x08062B9E`) przy żądaniu 0 i ustawiana na 1 przy żądaniu pracy (`0x08062BAC`) – `BO+0x1C6` = „żądanie pracy aktywne” |
| `BO+0x1C6/0x1DB = 1` w stanie 5 (żądanie 0) | brak efektu (selektor nie ma tej gałęzi dla stanu 5) |
Stan 6 pozostaje do 700 s (test) mimo flagi `BO+0x1DB` – kończy się dopiero po zgaśnięciu płomienia (w emulacji jasność płomienia jest stała) lub po 36001 tikach (alarm 131). 

**Stan 6 „Wygaszanie” – zawartość funkcji `0x080636D2`:** dmuchawa „Blower power in burning off” (0x300C, 50 %), czas podawania „Burning off burner feeder work time” (0x370F, 60 s ×10 = 600 tików) na wyjściu BO+0x30, po 600 tikach dmuchawa na 100 % (zgodnie z opisem użytkownika: „wygaszanie na wysokich obrotach”), po 1200 tikach (2 min) sprawdzenie obecności płomienia (vtable), minimalny czas wygaszania = „Burning off time” 0x226B (3 min × 600 tików) – po nim `BO+0x1F6=1`; zakończenie (→ 0 przez `0x08063690`) po zgaśnięciu płomienia; limit awaryjny 36001 tików → alarm 131. 
**Konsekwencja:** poprzednie wnioski „8 = Wygaszanie producenta” i „gaszenie idzie 5→8→0 bez 6” dotyczą zachowania w emulacji bez wejścia w stan 6; wyzwalacz stanu 6 w normalnym gaszeniu pozostaje do ustalenia (flaga `BO+0x1DB`/`0x1DA`-podobna ustawiana z zewnątrz [N]).

## Runda 38 – sekwencja nieudanego rozpalania: 1 → 7 → 6 → 0 → ponowna próba [W/Ś]

Spięcie rund 36–37 z procedurą rozpalania `0x08063514` (opis wyżej): 
1. W stanie 1 licznik wywołań `[r5+0x2C]` liczy tiki; po `BO+0x10F · 600` (Min fire up time) pytany jest detektor płomienia – wynik 1 → `BO+0x1DA = 1` (sukces → stan 2); 
2. po ≈ 6000 tikach bez płomienia → `BO+0x1DB = 1` (nieudane rozpalanie); 
3. selektor (stan 1, żądanie 0) przy `BO+0x1DB = 1` i liczniku prób `BO+0x268 < 3` wchodzi w **stan 7 Czyszczenie** (`0x080633C6`, zeruje flagi, włącza czyszczenie rusztu `BO+0xB4`/`0x0806441E`), a z niego w **stan 6 Wygaszanie** (`0x080636D2`: dmuchawa 50 % → 100 %, podajnik wygaszający 60 s, min. 3 min, aż zgaśnie płomień), następnie reset do **stanu 0** (`0x08063690`) i **nowa próba rozpalania** (licznik prób `BO+0x268 ++`, dozowanie 100 % / 50 % / 33 %); 
4. przy `BO+0x268 ≥ 3` → **alarm 139 (0x8B) „nieudane rozpalanie”** i stan 10 (Alarm). 
To odtwarza kolejność opisaną przez użytkownika: **Postój (0) → Czyszczenie (7) → Rozpalanie (1) → Modulacja (5) → Wygaszanie (6) → Stop (0)**, przy czym Czyszczenie występuje przed ponowną próbą po nieudanym rozpalaniu (oraz – wg `0x080634FA` – jako podfaza rozpalania), a Wygaszanie 6 jest ścieżką zatrzymania „awaryjnego/nieudanego”, normalne zatrzymanie w modulacji idzie przez 8 (Podtrzymanie) → 0. Poprzednie zdanie „stany 6/7 nie występują” jest nieaktualne (runda 37).

## Runda 39 – ścieżka PELLET (Burning type 0) – pełny cykl [W emulacja]

Skrypt `tools/pellet_cycle.py` (argv: t_płomienia, t_wzrostu_temp, kroki). Bez żądania 10655, `mode`=3 z kotła.
Uwaga: czasy to sekundy czasu palnika (1 krok = 1000 tików emu).

| Scenariusz | Przebieg |
|---|---|
| Płomień od 450 s | 0→**7** Czyszczenie (dmuchawa 100 %, 383 s) →**1** Rozpalanie (zapalarka 1, podajniki 1, dmuchawa 30 %, moc 30) → po wykryciu płomienia (+76 s od pojawienia) →**2** Rozżarzanie (dmuchawa 40 %, +60 s) →**5** Modulacja (moc/dmuchawa wg PID i tabeli char; przy 30 °C moc 100 %, dmuchawa 55 %, podajniki cyklują) |
| Brak płomienia | 7 (383 s) → 1 (600 s) → 7 (40 s, dmuchawa 30 %) → 1 → 7 → 1; licznik prób `BO+0x268` = 1,2,3; po trzeciej nieudanej próbie (t≈2263) **stan 10 Alarm** (139), wszystko wyłączone |
| Płomień + temp. rosnąca do 80 °C | stan 5 trwa; PID zbija moc (95 %, PID 97, dmuchawa 53 %) – **wygaszanie nie następuje** przy samej temp. kotła 80 °C przy mode=3; wygaszanie wymaga zmiany `mode` z `boiler_main_tick` (histereza bufora/kaskady – do zbadania) |

Wniosek: ścieżka pellet startuje sama z `mode`; cykl prób = 3 × (czyszczenie → rozpalanie 600 s) → alarm 139. Sekwencja zgodna z opisem użytkownika (Postój → Czyszczenie → Rozpalanie). Otwarte: co przełącza `mode` na wygaszanie (stan 6) w trybie pellet.

### Runda 40 – wygaszanie na ścieżce pellet: normalny wyzwalacz stanu 6 [W emulacja]
Test `TMAX=100 TSTEP=0.2 tools/pellet_cycle.py 450 700 2200` (płomień od 450 s, temperatura rośnie 0,2 °C/s od 700 s):
- 5 Modulacja: PID 50→61 %, moc 51→61 %, dmuchawa 37→40 % (tabela blower char), podajnik 1 cyklicznie;
- po przekroczeniu progu `zadana + histereza górna` kocioł ustawia **`mode=2`** (t=967, T≈≥90 °C emu) → palnik przechodzi **5 → 6 Wygaszanie** (dmuchawa 50 %, podajniki 0, PID 0, moc spada do 0);
- przy utrzymanym płomieniu (jasność 100) stan 6 trwa bez końca (czeka na zgaśnięcie płomienia, jak w opisie użytkownika: „dmuchawa na wysokich obrotach do zgaśnięcia”). Wcześniejszy test z T=80 °C nie wygasił, bo próg (zadana 65 + histereza) w skali emulatora leży wyżej.
**Normalny cykl pellet:** 0 → 7 → 1 → 2 → 5 → (mode=2) 6 → 0; poprawia tezę z rundy 6 („5→8→0”) – to była ścieżka z mode=1 / poke’a.

### Runda 41 – zamknięcie cyklu pellet: 6 → 0 [W emulacja]
Test `FOFF=1150 TMAX=100 TSTEP=0.2 tools/pellet_cycle.py 450 700 3000` (płomień gaśnie w 1150 s): stan 6 (wejście 967 s) kończy się w **t=1340 s → stan 0** (≈190 s po zgaśnięciu płomienia; zgodnie z kodem: min. 3 min „Burning off time”, sprawdzenie płomienia po 1200 tikach). W stanie 0 przy `mode=2` palnik stoi (dmuchawa 0, moc 0) – brak ponownego startu dopóki temperatura nie spadnie i `mode` nie wróci do 3.
**Pełny cykl pellet zamknięty [W]:** 0 →7 (czyszczenie, dmuchawa 100 %, ~380 s) →1 (rozpalanie, do 3 prób, każda ≤600 s, potem alarm 139) →2 (rozżarzanie 60 s, dmuchawa 40 %) →5 (modulacja PID) →[mode=2] 6 (wygaszanie, dmuchawa 50 %, czeka na brak płomienia, ≥3 min) →0 (postój) →[mode=3] 7 ...
Gałąź „cykl palnika pellet” uznana za domkniętą; otwarte: histerezy mode (zadana±hist w skali rzeczywistej), cykl wood (typ 1/2).


## Runda 42 – czy firmware jest „pod różne kotły”? Co wybiera typ kotła [W]
Pytanie użytkownika: czy ten sam soft obsługuje różne kotły zależnie od wyboru/rejestru. Wynik badania:
- **Jeden obraz, jedna klasa palnika.** Palnik tworzony bezwarunkowo w budowniczym systemu (`0x080101AC`, wywołanie `0x08010CC4` → konstruktor `0x0801F310`, vtable `0x80A1BB0`, obiekt `+0x360`). Brak fabryki wybierającej wariant palnika. Wcześniejsza teza „8 wariantów palnika” była błędna (to widoki GUI, 11 vtable 0x808EEC0…).
- **`0x370A Boiler image selector` (0..3)**: jedyny czytelnik to ogólny odczyt tabeli parametrów (`0x08021664`, 28 odczytów przy starcie) i GUI – wybiera **tylko bitmapę kotła** (KATALOG_EKRANOW: 0/3 wysoki czerwony, 1 szafka z podajnikiem, 2 duży z lejem). **Nie wpływa na sterowanie** (brak zapisów, brak odczytów w logice).
- **Typ/konfiguracja realnie zmieniająca logikę** (wszystko parametry, nie kod): `0x299F` Burning type (0 pellet / 1 drewno / 2 drewno→pellet [Ś]), `0x2105` Heating configuration (liczba obwodów CO 0..4), `0x2106` Hot water configuration, `0x2107` Buffer configuration, `0x2108` Solar configuration, `0x3500` Main module type, `0x3502` CH expansion module type, `0x3505` czujnik zewn., `0x3525` Additional fuel storage, `0x3707` EGT sensor type, `0x3629` Energy meter type, tryby CO ręczny/pogodowy; oraz wykryte moduły CAN (autokonfiguracja `0x3501`, resolver `0x0802837C`).
- `0x2125 Device type`=1000070001 i `0x3712 Blower type`=3 (RO) – identyfikacja/tylko odczyt, niepodpięte do logiki w testach [Ś].
**Wniosek dla zamiennika sterownika:** logikę trzeba zbudować jako jedną maszynę z parametrami konfiguracyjnymi powyżej; „wybór kotła” = zestaw nastaw (Burning type, konfiguracje hydrauliczne, zestaw modułów), a nie osobne algorytmy.

### Runda 43 – Burning type 1/2 (drewno) vs 0 (pellet): porównanie cykli [W emulacja]
`BT=1|2 FOFF=1150 TMAX=100 TSTEP=0.2 tools/pellet_cycle.py 450 700 1700` (to samo wymuszenie temperatury/płomienia):
| | Burning type 0 (pellet) | Burning type 1 i 2 (drewno / drewno→pellet) |
|---|---|---|
| start | 7 Czyszczenie (dmuchawa 100 %, 383 s) | od razu 1 Rozpalanie (dmuchawa 20 % = 0x3005) |
| 1→2 | po wykryciu płomienia (+76 s), do 600 s | stały timeout 600 s |
| Rozżarzanie | dmuchawa 40 %, 60 s | dmuchawa 30 % (0x3006), 180 s |
| Modulacja | PID + tabela blower char (dm 32→40 %), podajniki sterowane | dmuchawa stała 70 % (0x3000 Modulation on wood), brak PID mocy |
| koniec (`mode=2`) | 6 Wygaszanie (dm 50 %) → 0 po zgaśnięciu płomienia | 8 Podtrzymanie (dm 20 % = 0x3717..), pozostaje w 8 |
| nieudane rozpalanie | 3 próby 7→1, alarm 139 | nie testowano |
Typ 2 w tej konfiguracji nie różni się od 1 (różnica „→pellet” wymaga dodatkowego warunku, np. płomień/temperatura spalin; do zbadania, czytniki `BO+0x1C4`: `0x8062E68/E82`).
Wniosek: **dwa niezależne algorytmy spalania w jednym obrazie** – pellet (sterowany mocą, z czyszczeniem i wygaszaniem) oraz drewno (ręczne zasypywanie, dmuchawa stała, podtrzymanie). Zamiennik musi zaimplementować oba, przełączane parametrem 10655.

### Runda 44 – Burning type 2 „drewno→pellet”: mechanizm przełączenia [W kod + emulacja]
Kod `0x08062B88..B9A` (tik palnika `0x08062B0C`): gdy `BO+0x1C4`(typ)==2 **i** flaga błędu `BO+0x15A`==1 → typ zerowany (`strb 0,[BO+0x1C4]`), „aktywny” `BO+0x1C5`=0 i `BO+0x1C6`=0. Typ 1 tego nie robi. Odczyt `0x1C4` poza tym: tylko `0x08062E68/E82` (z `BO+0x17D` „plug disc possible”).
Test `tools/bt2_fallback.py` (typ 2 / typ 1, w stanie 1 poke `BO+0x15A=1`):
- typ 2: natychmiast typ → **0 (i parametr 10655 w tabeli = 0)**, aktywny 0; cykl przechodzi na ścieżkę pellet (…→7 Czyszczenie dmuchawa 100 % → 1 Rozpalanie …);
- typ 1: flaga 15a zerowana przez logikę, typ pozostaje 1, stan 1→2 normalnie.
**Sens:** „drewno→pellet” = start jak na drewnie; po błędzie (np. alarm 140 brak płomienia/opału, ustawiający `BO+0x15A`) palnik **trwale przełącza się na pellet** (nadpisując ustawienie użytkownika w 10655). Zamiennik: po błędzie spalania w typie 2 ustaw typ=0 i przejdź w cykl pellet. Hipoteza tekstów UI 367–369 (pellet/drewno/drewno→pellet) = typy 0/1/2 [W co do zachowania].

### Runda 45 – dokładne progi `mode` (histereza kotła) [W kod + emulacja]
Kod `boiler_main_tick` `0x08068F44..F88` + pomiar (pellet_cycle, zadana 8195=65 → „Boiler set result temp” 0x2004 = 65):
- `mode=0`: alarm 5, 2 lub 0x35, albo brak zezwolenia;
- `mode=3` (grzej): `T_kotła[dC] < (Zadana − 0x2208 „Boiler on histeresis”)·10` (domyślnie 10 °C → <55 °C przy zadanej 65), lub wymuszenie `[r7]==1`;
- `mode=2` (gaś): `T_kotła[dC] ≥ (Zadana + 0x2291 „Boiler off histeresis”)·10` (domyślnie **0** → ≥65 °C) lub `T ≥ 85,1 °C` (0x353);
- `mode=1`: nadpisanie przy `[fp+1]`, `[kocioł+0xAC]`≠0 i zadana≠7 („zadana osiągnięta”);
- między 55 a 65 °C `mode` zostaje bez zmian (histereza pętli).
Potwierdzenie liczbowe: stan 5→6 nastąpił przy odczycie 0x2001 = **651 dC** (65,1 °C; 0,1 °C po przekroczeniu zadanej 65). Wcześniejsze „progi w skali emulatora” były złudzeniem – wstrzykiwana temperatura 83 °C odpowiada odczytowi 65 °C (kalibracja NTC ~0,78).
Stąd praca: palnik grzeje poniżej Zadana−10 °C i gasi po osiągnięciu Zadanej (przy domyślnej histerezie wył. 0).

### Runda 46 – drewno bez płomienia: alarm po 30 min [W emulacja]
`BT=1 tools/pellet_cycle.py -1 -1 2700`: 1 Rozpalanie (600 s) → 2 Rozżarzanie (dmuchawa 30 %) → po **1800 s bez płomienia (t=2399) stan 10 Alarm** (rejestr alarmów 196748 = 0x3010C, inny niż 196747 w pellecie, gdzie to alarm 139; tu to alarm 140 „brak ognia/opału”, zgodnie z rundą 8). Na drewnie brak ponawiania prób (w pellecie: 3 próby po 600 s → alarm 139).

## Runda 47 – gdzie ustawić pellet/drewno i presety wg typu kotła [W/Ś]
- Parametr **Burning type (0x299F = 10655)**: RW, zapis w pamięci (flagi 3), czytany w kodzie tylko przez tik palnika `0x08062B0C` (`func_param_xref.json`). **Nie występuje w żadnym z 18 widoków GUI** (`ekrany_wiazania.json`, `menu_tree_broad.json`), w GUI jest tylko „Burning type active” (0x4008, RO). Teksty „Pelety / Dřevo / Dřevo->pelety” (367–369) istnieją w tabeli tekstów, ale nie znalazłem ich w żadnym z przebadanych ekranów – wybór pellet/drewno jest więc w menu, którego nie osiągnięto w emulacji (prawdopodobnie poziom serwisowy/instalatora – nie ruszamy PIN) albo ustawiany z zewnątrz protokołem parametrów (SDO), np. narzędziem serwisowym. **[N] – miejsce w menu nieustalone.**
- **Presety wg typu kotła:** w obrazie jest jedna kolumna wartości domyślnych (`parametry.csv`), brak wielu zestawów. Powiązane: `0x0004 Parameters set Number` (=10, u16, RW; **nikt go nie czyta w kodzie** – prawdopodobnie numer/wersja zestawu zapisywany przez narzędzie serwisowe) i `0x0005 Default settings request` (czytany w `0x08028634`, reset do domyślnych). `0x2125 Device type`=1000070001 (RO) – identyfikator urządzenia. Hipoteza [Ś]: presety dla konkretnego kotła są ładowane z zewnątrz (nadpisanie wielu parametrów przez protokół + numer zestawu), nie siedzą w tym firmware. Do weryfikacji na prawdziwym kotle: zrzut parametrów po wyborze typu kotła w menu serwisowym.

### Runda 48 – ponowny start po wygaszeniu i test z presetem 180 [W emulacja]
- **Ponowny start (pellet):** `TDN=1400 FOFF=1150 …` – po 6→0 (t=1340, odczyt 79,1 °C) temperatura spada 0,2 °C/s; gdy T < zadana−10 (odczyt **54,9 °C** < 55) `mode` wraca do 3 i po ≈200 s (t=1557) palnik startuje: **0→7 Czyszczenie → 1 Rozpalanie** (przy braku płomienia 3 próby i alarm 139, jak w rundzie 39). Pętla pracy zamknięta: grzanie ↔ postój wg histerezy 0x2208/0x2291.
- **Preset 180** (`PRESET=180 tools/pellet_cycle.py`, wartości z `docs/presety_modeli.csv`; zadana ręczna → 60 °C wg presetu): w modulacji PID rośnie +4 %/min (50→100 % po ≈14 min przy T=30 °C), moc wygładzona 30→93 %, **dmuchawa 52→72 %** zgodnie z charakterystyką 50/55/60/67/75 (interpolacja; przy mocy 93 % ≈72 %). Dla zestawu 10 było 32→40 % – różnica ok. +20 pkt, więc presety MUSZĄ być częścią zamiennika.
- Skrypt `pellet_cycle.py` ma teraz opcje: `PRESET=<numer zestawu>`, `BT=<typ>`, `FOFF`, `TMAX`, `TSTEP`, `TDN`.

### Runda 49 – dozowanie: zestaw 10 vs 180 [W emulacja]
`PRESET=10|180 tools/dose_probe.py 130 1 30` (stan 5, ten sam uchyb, cykl `BO+0x270`=200 tików = 20 s): przy zadanej mocy 57 % (EE=57)
| zestaw | Max Feeding (FA) | ON1 | ON2 = ON1·400/100 | wypełnienie cyklu 200 |
|---|---|---|---|---|
| 10 | 30 | 17 | 68 | **34 %** |
| 180 | 45 | 25 | 100 | **50 %** |
Wzór potwierdzony: ON1=⌊EE·FA/100⌋, ON2=ON1·0x370B/100; jednostka = tik palnika (0,1 s), więc ON2=100 = 10 s pracy podajnika na 20 s cyklu. Dla kotła 180 podajnik pracuje ~1,47× dłużej niż w zestawie 10 przy tej samej mocy – zgodnie z Max Feeding 45/30. Przy 100 % mocy: ON2 = 45·4 = 180 z 200 tików (90 % wypełnienia) w zestawie 180, 120 (60 %) w zestawie 10.

## Runda 52–53 – ruch rusztu w modulacji (Grate move in modulation) [W kod + emulacja]
Wskaźnik ruchu rusztu 0x2276 (8822: 0 stoi, 1/2 ruch) logowany w `pellet_cycle.py`:
- **Czyszczenie w starcie (stan 7/1):** ruszt rusza (8822=1/2) na „Grate full move time” 0x228B (120 s) – dla zestawu 10 widać 1 (0–112 s) → 2 (112–232 s) → 1 → 0 (353 s).
- **Modulacja (stan 5):** gdy `0x3003 Grate move in modulation` > 0 (zestaw 180: 50 = 5 s), ruszt wykonuje **ruch 5 s co 60 s** (579–584, 639–644, 699–704 s …). Zestaw 10 (0x3003=0) – brak ruchów w modulacji. Zmiana 0x3003 na 100 → impuls 10 s, okres bez zmian.
- Kod: `0x08063A00` – licznik, po osiągnięciu **0x3C (60) wywołuje `0x0806424C`** (ruch rusztu na czas 0x3003·0,1 s); okres 60 s jest **stałą w kodzie**.
- **Parametry `0x3010` (interwał [kg]), `0x3012` (interwał [min]) i `0x2151` (Grate silence mode) NIE są czytane przez logikę** (hook odczytu na `BO+0x14C/0x14E/0x146` – tylko ogólny odczyt tabeli `0x08021664`); zmiana 0x3012=20 i 0x3010=10 nie zmieniła okresu. To parametry martwe w tym wydaniu [W] (obecne w tabeli/GUI, bez efektu).
Dla zamiennika: modulacja – impuls rusztu co 60 s o długości 0x3003·0,1 s (tylko gdy >0), czyszczenie przy starcie 0x228B s × (0x2258 razy).

### Uwaga metodyczna (od użytkownika) do rund 52–53
Wszystko w kotle zależy od konfiguracji i funkcji. Wniosek „0x3010/0x3012/0x2151 martwe” dotyczy **tylko testowanej konfiguracji** (pellet, zestaw 10/180, jeden obwód CO, bez bufora/solara/kaskady, bez modułów rozszerzeń). Takie parametry mogą działać po włączeniu innej funkcji (np. Grate silence mode, tryb drewna, bufor). Stąd `docs/PARAMETRY_MARTWE.md` jest listą kandydatów; nieczytane parametry będą testowane w kolejnych konfiguracjach (drewno – w toku; potem CO/bufor/CWU/solar/kaskada/moduły), zanim którykolwiek zostanie uznany za nieużywany. Pierwszy przebieg: z 639 parametrów logika czyta 244 (pellet), 395 nieczytanych (241 zapisywalnych).

### Runda 54 – obiekt rusztu: funkcja żądania ruchu `0x0806424C` [W kod]
`0x0806424C(obj, czas)`: ruch jest żądany tylko gdy **flaga „włączony” `[obj+0xA]==1`** (źródło flagi – parametr/konfiguracja, jeszcze nieustalone) i nie trwa już ruch (`[obj+0x2D]`); wtedy ustawia `[obj+0x2D]=1` i zapisuje czas ruchu `[obj+0xE]=czas`. Wykonanie ruchu to maszyna `0x0806426C` (wyjście przez obiekt `+0x10`, `0x08028130/38/3C`; czas ×5 → rozdzielczość 0,1 s→0,5 s?). Zgodnie z uwagą użytkownika ruch rusztu zależy więc od flagi konfiguracyjnej obiektu rusztu, nie tylko od 0x3003 – do zbadania: co ustawia `[obj+0xA]` (kandydaci: 0x218A „Is grate cleaning on”, 0x2276, 0x2279 test rusztu).

### Runda 55 – co włącza ruszt: `[obj+0xA]` = parametr 0x218A [W]
Obiekt rusztu leży w `BO+0xB4`; `[obj+0xA]` = `BO+0xBE` = **0x218A „Is grate cleaning on”** (z MAPA_POL_OBIEKTOW: `+0xBE`). Zakres parametru w tabeli: **min 1, max 1, domyślnie 1** – w tym wydaniu nie da się go wyłączyć (stale „włączony”). Czyli ruch rusztu w modulacji zależy od 0x3003 (>0), a nie od konfiguracji ON/OFF; „Grate silence mode” 0x2151 i interwały 0x3010/0x3012 nadal nieczytane w testowanych konfiguracjach (sprawdzane w przeglądzie drewna).

### Runda 56 – parametry a konfiguracje; testy wyjść serwisowych [W/N]
- Pełny wykaz: `docs/PARAMETRY_KONFIGURACJE.md` (7 scenariuszy, 315 z 655 parametrów czytanych przez logikę; narzędzie `tools/param_reads.py` – ~100× szybsze od starego przeglądu, bo hook na 8 zakresach RAM zamiast hooka na każdy parametr).
- Najwięcej dodaje konfiguracja CO: 4 obwody + tryb pogodowy + harmonogram = +44 parametry (krzywa −20/−10/0 °C, harmonogramy, obwody 3–4); drewno +5 („on wood”); obwód CO 2 +15; kaskada/bufor/solar bez modułów CAN prawie nic.
- **Testy wyjść** (`tools/test_outputs.py`, `0x2283/84/85/86/59/79/95/96/9D` = 1 lub 2, palnik w stanie 0): jedynie `0x2286` (Boiler pump test) = **1 wyłącza** pompę kotła (zgodnie z setterem pompy 1=OFF, 2=ręczny ON); pozostałe testy nie zmieniły wyjść widocznych w SDO (zapalarka, podajniki, dmuchawa) – prawdopodobnie wymagają trybu/menu serwisowego lub czasu >8 s (nie ustalone, **[N]**). Test dmuchawy ma osobną moc 0x2288, test wentylatora spalin 0x2298.

### Runda 57 – krzywa pogodowa CO: korekta [W]
Wcześniejszy wpis „pomiar się nie udał” był błędny: krzywa została już zmierzona numerycznie (ANALIZA_FUNKCJI.md, `tools/ch_curve.py`, `docs/ch_curve_raw.json`): T(−20)=55, T(−10)=50, T(0)=45, T(+10)=30 °C, max 70; dla x<−10 °C `T(-10)·10 + (x+100)·(T(-20)−T(-10))·10/(−100)` – przy −15,1 °C calc=52, −20,6 → 55; `CH needed temp` (0x22F5) = calc + 0x22B1 (10). Moja próba z `ch_curve_probe2.py` (zapis 0x215F przez SDO, parametr RO) nic nie wnosi. Lekcja: najpierw przeszukać docs/ i tools/ (git log) zanim uruchomię nowy pomiar.

### Runda 58 – korekty: testy wyjść i krzywa CO [W/N]
- **[Częściowo nieaktualne – runda 69: testy zapalarki/dmuchawy/podajników/rusztu DZIAŁAJĄ, gdy moduł IO BIG nadaje heartbeat; „brak efektu” poniżej to artefakt emulacji bez modułu.]** Testy wyjść są już zmapowane w PROTOKOL_CAN.md §7 (`tools/io_map_par.py`): testy pomp/mieszaczy zmieniają bity RPDO 0x256 (pompa kotła bit 0x20, CO bit 0x02, mieszacz 0x08) i 0x245/0x27D; testy zapalarki/dmuchawy/podajników/rusztu nie zmieniają RPDO w emulacji bez modułów i czujników. Wynik rundy 56 (tylko test pompy działa) jest z tym zgodny – nie był nowym odkryciem. Fizyczne wyjścia idą ramkami RPDO do CAN IO BIG, nie przez parametry stanu (8785–8787), więc sprawdzanie testów przez SDO było złą metodą.
- **Krzywa CO:** próba pełnego przemiatania temp. zewn. (`tools/ch_curve_full.py`, TPDO2 w3 CAN IO BIG) dała niemonotoniczny odczyt (filtr uśredniający + inna charakterystyka czujnika zewn. niż NTC kotła) i calc=0 dla ciepłej temperatury (letnie wyłączenie). Ważna pozostaje weryfikacja 3-punktowa z ANALIZA_FUNKCJI.md. Dokładny pomiar wymaga dłuższego ustalania (filtr) i kalibracji czujnika zewn. – odłożone [N].

### Runda 61 – bufor: energia i wyjścia przy rampie temperatur [W pomiar / N interpretacja]
`tools/buffer_hyst.py` (bufor 0x2107=1, czujniki z CAN IO 0x45 wg PROTOKOL_CAN §9b; góra rośnie 30→90 i spada, dół = góra−15; kocioł stałe 60 °C):
- Czujnik bufora ma inną charakterystykę niż NTC kotła (wstrzyknięte 30/60/90 → odczyt 19,8/46,2/72,4 °C).
- **Energia bufora 0x3174 ≈ liniowa**: 0 % przy odczycie góry ≲33 °C, 100 % przy ≈72 °C (np. 36,7 °C → 11 %, 51,2 °C → 49 %); zgodne z obu kierunkami (bez histerezy na samej energii).
- `Buffer needed temp` 0x2211 = 85 °C stale; zadana kotła 0x2004 nie zmieniła się (65) – przy kotle 60 °C bufor nie podbił zadanej w tym teście (inaczej niż w przeglądzie kanałów, gdzie 0x2004 → 80; zależy od warunku ładowania [N]).
- **Korekta (powtórka ze stanem palnika):** zmiany RPDO 0x256 B1 nie pochodzą od bufora, tylko od palnika, który w tym teście przechodził 6 → 7 → 1: **B1 0x10 i 0x08 to dwa kierunki ruchu rusztu** (w Czyszczeniu: 0x10 przez 120 s, potem 0x08 przez 120 s – zgodnie ze wskaźnikiem 0x2276 = 1/2), B1 0x20 = zapalarka (stan 1). Bufor w tym teście nie sterował żadnym wyjściem 0x256 (pompa bufora/ładowania – nieustalona [N]; możliwe wyjście w module 0x45/0x445 lub w 0x27x).

### Runda 62 – bufor: progi ładowania i zadana kotła [W emulacja]
`tools/buffer_out.py`, `tools/buffer_hold.py`, `tools/buffer_thresh.py` (bufor włączony, czujniki z CAN IO 0x45, program kotła 0x2002=2 auto):
- **Start ładowania:** gdy odczyt **góry bufora < 0x2114 „Buffer top set temperature” (45 °C)** – zmierzono przejście przy 44,4 °C.
- **Koniec ładowania:** gdy **dół bufora ≥ 0x2115 „Buffer bottom set temperature” (65 °C)** – zmierzono przy 65,3 °C. Między progami stan ładowania się utrzymuje (histereza: zaczęty przy zimnym buforze trwa do góry 72 °C i dalej; z ciepłego bufora nie startuje do 44 °C).
- **Zapotrzebowanie bufora** 0x2211 „Buffer needed temp” = **85 °C = 0x2115 (65) + 0x299B „Increase source temperature” (20)** w czasie ładowania; poza ładowaniem 0 / 7 (brak).
- **Zadana kotła 0x2004 w programie auto (2)** = max zapotrzebowań, **obcięta do 80 °C**; bez zapotrzebowania **60 °C** (minimum). W programie ręcznym (3) zadana = 0x2003 (65), bufor jej nie podnosi.
- Bufor nie ma w tym układzie osobnego wyjścia pompy w RPDO 0x256 (ładowanie przez pompę kotła, B0 0x20, zależnie od T kotła); dedykowana pompa bufora (jeśli jest) – nie zaobserwowana [N].

### Runda 63 – CWU: progi ładowania i zapotrzebowanie [W emulacja]
`tools/hw_thresh.py` (CWU 0x2106=1, program CWU 0x2014=1 → temperatura wynikowa 0x201A = 30 °C = „economical” 0x2012; czujnik CWU = IO BIG TPDO3 w0; rampa w dół i w górę, program kotła auto):
- **Start ładowania:** CWU < wynikowa − 0x2212 „Hot water 1 histeresis” (5) = 25 °C – zmierzono przy 24,5 °C.
- **Koniec:** CWU ≥ wynikowa (30 °C) – zmierzono przy 30,2 °C.
- W czasie ładowania: pompa CWU 0x2278 = 1, zapotrzebowanie 0x2111 = **wynikowa + 0x2216 (5) = 35 °C**; poza: 7 (brak).
- Wcześniejsza reguła pompy CWU (ON gdy źródło ≥ zasobnik + Δ) dotyczy dodatkowego warunku na kotle – oba warunki razem.

### Runda 64 – bufor: pełna logika, pompa ładowania, moc od energii (0x3011) [W/Ś]
Funkcja `buffer_tick` **0x080264F4**, obiekt bufora **0x20022090** (pola: +0x68 ładowanie, +0x6A = 0x2211 zapotrzebowanie, +0x6D żądanie mocy %, +0x72 T źródła [dC], +0x76 histereza pompy, +0xA1..+0xA4 = 0x299B/0x3170/0x2281/0x2282, +0xA5 = 0x3011, +0xA6/+0xA7 zezwolenia, +0xA8 pompa bufora, +0xAA = 0x2280 wynikowa góra, +0xAC/+0xAE = 0x2112/0x2113, +0xB6 = 0x3174 energia). `tools/buffer_pump.py`.

**Ważne metodycznie:** cała ta logika (i parametry 0x2114, 0x2280, 0x2282, 0x299B, 0x3011, 0x3170, 0x3171–3) jest czytana **tylko gdy moduł bufora (CAN 0x45) nadaje heartbeat** – sama konfiguracja 0x2107 nie wystarcza. Przegląd parametrów powtórzony z modułem (`param_reads.py`, env MOD45=1, scenariusze B180/S180/X180): +14 parametrów względem poprzednich 7 konfiguracji.

Algorytm (co tik, gdy bufor skonfigurowany i zezwolenia +0xA6/+0xA7 = 1):
1. **Energia 0x3174** (`0x080267C6`) = (średnia z ważnych czujników T1..T5 − 10·0x2281) · 100 / (10·(0x2115 − 0x2281)), obcięte 0..100; wymaga ≥ 2 ważnych czujników, inaczej 0. Czyli 0 % przy 0x2281 (25 °C), 100 % przy 0x2115 (65 °C). **Korekta:** 0x2281 „Buffer minimal pump temperature” to nie próg pompy kotła – patrz pkt 6.
2. **Wynikowa góra 0x2280** = 0x2114 (ręcznie) albo, gdy 0x2282 „automatic top” = 1, najwyższe zapotrzebowanie obiegów zasilanych z bufora (brak → 7).
3. **Start ładowania:** góra < 0x2280 → ładowanie = 1, zapotrzebowanie 0x2211 = 0x2115 + 0x299B.
4. **Koniec:** dół ≥ 0x2115 → ładowanie = 0, zapotrzebowanie = 7 (brak). Pomiędzy – bez zmian. [Sprostowanie r.97: tylko gdy góra ≥ 0x2280 i dół > 0x2115.]
5. **Żądanie mocy palnika od bufora** (+0x6D): 100 %; gdy 0x3011 = 1 i energia ≥ 30 %: 30–49 % → 80, 50–79 % → 60, ≥ 80 % → 40 [W: zmierzone 40 %→80, 57 %→60]. Agregator odbiorników `0x08020CD2`: aktywny = OR, temperatura = max, moc = suma żądań obcięta do 100 [W kod]. [Sprostowanie r.97: bez ładowania 0 %.]
6. **Pompa ładowania bufora** = ładowanie ∧ T źródła (kocioł) ≥ dół + 0x3170 (5 °C); wyłącza przy T źródła < dół + 0x3170 − 1 (histereza 1 °C) [W: ON przy 45,9, OFF przy 42,9 °C odczytu przy dole ok. 40,5]. **Wyjście: 0x256 B0 bit 0x10** (ten sam bit co pompa CWU w konfiguracji z CWU) [W]. **[Sprostowanie r.97: bufor nie ma własnego wyjścia. Bit 0x10 w tej próbie był pompą CWU (autokonfiguracja włączyła CWU, bo czujnik CWU dawał pomiar). Bufor ładuje pompa kotła, zob. PSEUDOKOD §11.]**
7. **Zezwolenie poboru z bufora dla obiegów:** góra > 0x2281 → ON, < 0x2281 − 1 → OFF (`0x08020D74`).
8. **Przegrzanie:** góra > 90,0 °C → flaga przegrzania dla obiegów (`0x08020DD2`, odbiór ciepła) i pompa bufora OFF.
9. Temperatura źródła przekazywana obiegom = max(T kotła, góra bufora) (`0x08020E06`).

### Runda 65 – ślepa plamka hooków zamknięta; kaskada i tryb lato [W kod + W odczyty]
**Metoda:** zakres RAM 0x20023F6A–0x200246CA był wyłączony z hooków (bug Unicorna). `param_reads.py` dostał env `RANGES="a-b:…"` – hooki na **wąskich podzakresach** działają bez awarii (scenariusze G1/G2/G3_180). Tak więc „nieczytane” kaskada/magazyn zewn./czyszczenie wymiennika/pogoda były ślepą plamką, nie martwym kodem. Dodatkowo przegląd z heartbeat+TPDO wszystkich modułów (env `MODS`, M1–M3_180): tylko +3 parametry (0x2148, 0x2149, 0x3524) – poprzednie scenariusze były prawie kompletne. Razem czytanych: 332 + 40 z zakresu wyłączonego.

**Kaskada (master)** – `0x080204A4`, obiekt **0x2002435C** (+6 = 0x350C master, +8 = 0x351A liczba podrzędnych, +0x13..+0x16 = 0x3511..0x3514 „power level” mastera i podrzędnych 1–3, +0x17 = 0x3515 min. energia, +0x18 = 0x3516 maks. energia, +0x19/+0x1A = 0x3517/0x3518 czasy [min], +0x1B = 0x3519 bieżący poziom, +0x1C poziom maks., +0x1E/+0x20 = 0x351B/0x351C liczniki [s]); +0x24 → obiekt bufora. Wykonywana co 10 tików (≈1 s), tylko gdy 0x350C = 1. **Kaskada jest sterowana buforem:**
1. Poziom maks. = max(0x3511, 0x3512..0x351(1+N)).
2. **W górę:** gdy bufor się ładuje ∧ (energia < 0x3515 ∨ góra/10 < wynikowa góra 0x2280): poziom 0 → 1 od razu; dalej licznik_w_górę++ co s, po > 60·0x3517 s poziom++ (do maks.), liczniki = 0.
3. **W dół:** gdy energia > 0x3516 ∧ góra/10 > 0x2280: licznik_w_dół++, po > 60·0x3518 s poziom−− (nie niżej niż 1), liczniki = 0; inaczej licznik_w_dół = 0.
4. Bufor nie ładuje → poziom = 0, liczniki = 0.
5. Każdy kocioł (master i podrzędne) dostaje zadaną = zapotrzebowanie bufora 0x2211, gdy bieżący poziom ≥ jego „power level”, inaczej 7 (= wyłączony). Podrzędne – przez obiekty zdalnych kotłów (0x200D/E/F „Remote boiler n requested temp”, wysyłane SDO do węzłów 0x6F–0x71; odczyty 0x200A–C).

**Temperatura zewnętrzna / lato** – obiekt **0x20024630** (`0x0806EA62`): +0xC = 0x215F chwilowa, +0xE = 0x3721 uśredniona, +0x10 = 0x3747 kalibracja (dodawana do obu), +0x13 = 0x2164 ważność prognozy [min] (−1 co 600 tików = 60 s), +0x1C = 0x3729 lato, +0x1D = 0x372A próg lata. **Lato = 1 gdy uśredniona ≥ 0x372A; = 0 gdy ≤ 0x372A − 2 °C** (histereza 2 °C).

**Magazyn zewnętrzny paliwa** (G2): czytane 0x351E (test), 0x3522 (`0x08075706`) – logika podajnika magazynu `0x080756xx` [N do rozpisania]. Test zapalarki 0x2284 czytany w `0x08062E44` i `0x0801DAC4..` (sterownik wyjścia).

### Runda 66 – czyszczenie wymiennika (exchanger cleaner) [W/Ś]
Obiekt **0x20024650** (`0x08075D50` tik, `0x08075DD6` start): +6 = 0x2285 test, +7 = 0x216A żądanie czyszczenia, +0x10 wyjście auto, +0x11 wyjście wynikowe, +0x12 tryb testu, +0x14 licznik testu, +0x16 licznik czasu, +0x18 = 0x3121 czas czyszczenia [s] (0–30, domyślnie 0). `tools/exch_probe.py`.
- **Start** (`0x08075DD6`): jeśli żądanie = 0 → żądanie = 1, licznik = 10·0x3121 (tiki 0,1 s). Tik: licznik > 0 → wyjście = 1, licznik−−; licznik = 0 → żądanie = 0.
- **Wyzwolenie** z `boiler_main_tick` (`0x08068C3C`): flaga kotła 0x200210FE (+0x1A) = 1 ∧ (brak okna ciszy `0x080285AC` ∨ 0x216B „Exchanger silence mode” = 0) → start, flaga = 0. Flaga ma wartość 1 po starcie systemu (czyszczenie po włączeniu zasilania) [W emulacja]; w pełnym cyklu pellet (700 s) nie zaobserwowano kolejnego wyzwolenia – inne źródła flagi [N].
- **Test 0x2285:** 1 = wymuszone OFF, 2 = wymuszone ON, przez 300 tików obiektu; po przyjęciu wartość parametru → 0x6F (111, znacznik „przyjęto”).
- **Wyjście fizyczne: RPDO 0x27E B0 = 0x02** (bramka/osprzęt dodatkowy, węzeł 0x7E) [W: test 2].

### Runda 67 – czujniki opcjonalne: mieszacz powrotu, ciśnienie, przegrzanie, interwał czyszczenia [W kod]
Przegląd parametrów z włączonymi opcjami (`param_reads.py` Q1: 0x350A czujnik powrotu, 0x350D czujnik ciśnienia, 0x3529, 0x3629; Q2: 0x3712=1, 0x3750=1; Q3: 0x3712=0, 0x3707=0, 0x3500=1) odblokował: 0x216C, 0x216E, 0x3129, 0x312A, 0x3333, 0x352A (Q1) oraz 0x2264, 0x2275 (Q2, patrz runda 68).

**Mieszacz powrotu kotła** (`0x08069428`, wywoływany co 10 tików = 1 s; aktywny gdy czujnik powrotu 0x350A = 1):
- Tryb: pompa kotła ON → 1 (regulacja), pompa OFF → 3 (jeden pełny skok w kierunku 2). Tryby 2/3 = pełny skok kierunek 1/2 przez czas otwarcia; test 0x216D: 1/2 = wymuszenie.
- Regulacja co 31 s: T_pow [dC], Tmin = 0x216C [°C]. T_pow > 10·(Tmin+1) → kierunek 1, impuls = (T_pow − 10·Tmin)·0x216E/1000 s; T_pow < 10·(Tmin−1) → kierunek 2, impuls = (10·Tmin − T_pow)·0x216E/1000 s; pomiędzy → stop (martwa strefa ±1 °C). Impuls ≤ 0x216E (czas pełnego otwarcia). Czyli **1 % skoku na każdy 1 °C odchyłki, co 31 s**.
- Wyjście: RPDO 0x245 / 0x27D B0: kierunek 1 = 0x04, kierunek 2 = 0x02 (PROTOKOL_CAN §7c).

**Ciśnienie** (gdy 0x350D = 1; P = 0x3333 [mbar] z węzła 0x57 TPDO1 w3): P > 100·0x312A ∨ P < 100·0x3129 → licznik++ (1/s); licznik ≥ 300 (5 min) → **alarm 53**. P w paśmie [100·(0x3129+2), 100·(0x312A−2)] → licznik = 0, alarm 53 skasowany (histereza 0,2 bar). Alarm 53 → mode 0 (palnik wyłączony).

**Przegrzanie kotła** (`0x08068E4A`): T > 90,0 °C → alarm 2; T < 88,0 °C → kasowanie [W kod] (zamyka [N] z sekcji alarmów).

**Interwał czyszczenia wymiennika** (`0x08068B78`): przy pracującym palniku (BO+0x11E = 1) licznik++ co 1 s; > 60·0x3122 (domyślnie 180 min) → flaga czyszczenia (runda 66), licznik = 0.

### Runda 68 – tryb kominiarza (Sweep mode 0x3750) [W emulacja + kod]
`tools/sweep_probe.py` (pellet, preset 180, wejście w tryb w stanie 5 przy T kotła 55 °C). Pola: 0x20021104 = 0x3750, +2 licznik czasu [s], +4 rampa mocy [0,1 %].
- **Zadana kotła 0x2004 → 80 °C** (pole boiler+0x1DC+2 = maks. zadana kotła, [Ś] górna granica 0x2003) zamiast normalnego wyliczenia (`0x080690BA`).
- **Wszystkie pompy ON:** 0x256 B0 = 0x32 (pompa CO1 0x02 + pompa CWU 0x10 + pompa kotła 0x20) – odbiór ciepła; obiegi dostają zezwolenie (`0x08020D74(…,1)`) niezależnie od progu temperatury.
- **Moc:** rampa startuje od 10·(bieżąca moc), +1 (0,1 %) na sekundę, przekazywana do regulatora razem z mocą maks. (BO+0x11F); zmierzono wzrost mocy 29 → 56 % w ok. 190 s.
- **Koniec automatyczny:** licznik > 7200 s (**2 h**) albo brak zezwolenia (fp+1 = 0, kocioł wyłączony) → 0x3750 = 0. Po wyjściu rampa = 0.
- Q2 (0x3750 = 1): dodatkowo czytane 0x2264 „blower char. 4” i 0x2275 „exh. fan char. 4” – wyższe punkty charakterystyki dmuchawy/wentylatora spalin używane przy mocy > ok. 60 % [Ś].

### Runda 69 – testy serwisowe wyjść palnika (z modułem IO BIG obecnym) [W emulacja]
`tools/service_tests.py` (heartbeat 0x756 i 0x701 + TPDO; kocioł wył./wł.; stan palnika 0, 6 lub 7). **Korekta rundy 56 i PROTOKOL §7c:** testy zapalarki/dmuchawy/podajników/rusztu **działają** – wcześniejszy „brak efektu” wynikał z braku heartbeatu modułu IO BIG w emulacji. Działają w każdym stanie palnika (0, 6, 7) i niezależnie od 0x2005. Wartość testu: 1 = wymuszone OFF, 2 = wymuszone ON.

| Test (wartość 2) | Ramka | Efekt |
|---|---|---|
| 0x2284 zapalarka | 0x256 B1 | |= 0x20 |
| 0x2283 dmuchawa (moc 0x2288) | 0x201 B2–3 | = 0x2288·36 (50 % → 1800, 100 % → 3600) |
| | 0x556 B0–1 | = 0x2288·1024/100 (50 % → 0x200, 100 % → 0x400) – **PWM dmuchawy w module BIG** [Ś: w modulacji 0x151–0x166 ≈ 33–35 %] |
| | 0x356 B0–1 | 50 % → 719, 100 % → 1; w modulacji 731–741 – **opóźnienie zapłonu triaka (sterowanie fazowe dmuchawy AC)**, maleje z mocą [Ś] |
| 0x2259 podajnik zasobnika | 0x456 B0 | |= 0x01 |
| 0x2295 podajnik palnika | 0x356 B2 | |= 0x01; test 1 gasi bit także w stanie 7 (w stanie 7 bit był 1) |
| 0x2279 ruszt | 0x256 B1 | 0x08 (kier. 2) → 0x10 (kier. 1) |

### Runda 70 – typ dmuchawy 0x3712 = tabela triaka; granice zadanej; korekty [W]
- **0x3712 „Blower type” (RO, = 3)** wybiera w `0x08025874` jedną z 9 tabel (typy 0,1,2=5=6,3,4,7,8,9,10) po 101 wartości u16: moc % → **opóźnienie zapłonu triaka** wysyłane w 0x356 B0–1. Typ 3: 1 %→790, 30 %→744, 50 %→719, 99 %→250, 100 %→1 – zgodne z pomiarem z rundy 69 (50 % → 719). Tabele: `docs/dmuchawa_triak_tabele.csv`. Dmuchawa AC sterowana fazowo przez moduł IO BIG [W].
- **Q2/Q3 z rundy 67:** 0x3712 jest RO – zapis SDO odrzucony, więc znaleziska Q2 (0x2264, 0x2275) należą do trybu kominiarza 0x3750, a Q3 testował tylko 0x3707=0 i 0x3500=1 (0 nowych). `param_reads.py` sprawdza teraz odczyt po zapisie i dla parametrów RO pisze bezpośrednio do RAM.
- **80 °C** (limit programu auto z rundy 62 i zadana kominiarza z rundy 68) = pole 0x200210B2 = **górna granica zadanej kotła 0x2003**; dolna granica 0x200210B4 = 60. To nie parametr, tylko zakres 0x2003 (60–80) [W RAM]. Obiekt kotła `boiler_main_tick`: r8 = 0x20020ED4.
- Korekty w miejscu: 0x2281 (sekcja pomp kotła/tabela), testy wyjść (runda 56/§7c), SPECYFIKACJA §9a (trzy kanały dmuchawy), §10 Otwarte, nowa §11 (wartości zestawu 180: **0x3121 = 0 s → czyszczenie wymiennika nieaktywne w 180**; ciśnienie 0,1–2,0 bar).

### Runda 71 – pełna mapa wyjść z obecnymi wszystkimi modułami [W emulacja]
`tools/service_tests.py` (env MODS: heartbeat 0x40–0x47, 0x56, 0x01, 0x6F–0x71, 0x78, 0x7D–0x7F; CFG 4 obiegi + CWU + solar + czujnik powrotu; test = 2, stan palnika 0):

| Wyjście (test) | Ramka | Bit |
|---|---|---|
| pompa CO1 (0x229D) | 0x256 | B0 0x02 |
| pompa CO2 (0x229E) | 0x256 | B1 0x04 |
| **pompa CO3 (0x229F)** | **0x340** (CAN IO 0, węzeł 0x40) | B2 0x01 |
| **pompa CO4 (0x22A0)** | **0x440** | B0 0x01 |
| mieszacz CO1 (0x214A) | 0x256 | B0 0x04 (2 = otwieranie), 0x08 (1 = zamykanie) |
| mieszacz CO2 (0x214B) | 0x256 | B0 0x40 (2) |
| **mieszacz CO3 (0x214C)** | **0x240** | B0 0x08 (2) |
| **mieszacz CO4 (0x214D)** | **0x240** | B0 0x20 (2) |
| pompa CWU (0x2296) | 0x256 | B0 0x10 |
| pompa kotła (0x2286) | 0x256 | B0 0x20 |
| **pompa solarna (0x311F)** | **0x445** (moduł 0x45) | B2 0x01 |
| **pompa cyrkulacji CWU (0x374A)** | **0x27E** | B0 0x04 |
| czyszczenie wymiennika (0x2285) | 0x27E | B0 0x02 (runda 66) |
| **magazyn zewn. silnik 1 (0x351E)** | **0x27F** | B0 0x02 |
| mieszacz powrotu (0x216D) | 0x245 i 0x27D | B0 0x02 / 0x04 (0x02 = kierunek 2, także przez pełny czas po wyłączeniu pompy kotła, runda 67 i 97) |
| **wentylator spalin (0x2293, moc 0x2298)** | 0x456 | B2–3 = opóźnienie triaka wg tabeli **typ 1** (`dmuchawa_triak_tabele.csv`: 40 % → 729, 50 % → 704) [W] |

### Runda 72 – CWU i bufor jednocześnie [W emulacja]
`tools/cwu_buf.py` (0x2106=1, 0x2107=1, moduł 0x45 obecny, kocioł 70 °C). Gdy skonfigurowane są **oba**, bit 0x256 B0 0x10 = **pompa CWU**; flaga pompy bufora (0x20022138) przechodzi 0→1, ale **żadna ramka RPDO się nie zmienia** (sprawdzone wszystkie 0x200–0x5FF). Bez CWU (runda 64) ten sam bit 0x10 = pompa bufora. Wniosek: wyjście 0x10 jest wspólne „CWU albo bufor” – przy obu funkcjach bufor nie ma własnej pompy (ładowany pompą kotła 0x20) [Ś interpretacja hydrauliczna]. **[Sprostowanie r.97: także bez CWU bit 0x10 nie jest pompą bufora.]**

### Runda 73 – długie cykle z modułami dla typów spalania 0/1/2 [W emulacja]
`param_reads.py` L0/L1/L2_180 (MODS, preset 180, 1300 s, rampa T kotła 30→90 °C): 305/285/285 parametrów, **0 nowych** względem wcześniejszych ~25 scenariuszy. Tym samym dla 0x3010/0x3012 (interwały rusztu), 0x2151 (cisza rusztu), 0x226B (Burning off time), 0x3705/0x3716/0x3717 (pauza/podtrzymanie), 0x3008/0x3009 (powietrze wtórne), 0x300E/0x3013 (obroty dmuchawy), 0x370E/0x3748 (predozowanie) – brak odczytu **dynamicznego** w każdej testowanej konfiguracji (**korekta rundy 87: 0x2151, 0x226B, 0x3716/0x3717, 0x300E/0x3013 są czytane w gałęziach nieodwiedzonych przez testy**), z modułami i bez. Dla zamiennika zestawu 180: **pominąć** [Ś: najpewniej logika innych wariantów palnika, np. z czujnikiem obrotów lub lambda]. Zestawienie: `docs/PARAMETRY_KONFIGURACJE.md` (przegenerowane).

### Runda 74 – czujnik ciśnienia i węzeł 0x57 w praktyce; moduł lambda [W emulacja]
- `param_reads.py` N1 (moduł lambda 0x50, tlen 8 %), N2 (węzeł 0x57 + 0x350D=1), N3 (oba, drewno): **0 nowych parametrów** (poza 0x3708 dobieg pompy, czytany po wygaszeniu). Powietrze wtórne 0x3008/0x3009 i obroty 0x300E/0x3013 nie zależą od obecności lambdy/0x57 w tej wersji.
- `tools/pressure_probe.py` (0x350D=1, wejście 0x57 TPDO1 w3): skala 0x3333 [mbar] ≈ 2,3·raw − 800 (raw 1000 → 1509, 1500 → 2664), nasycenie 4000; silnie filtrowana [Ś].
- **Alarm 53 potwierdzony dynamicznie** (domyślnie 0x3129 = 1, 0x312A = 20 → pasmo 0,1–2,0 bar; pasmo kasowania 0,3–1,8 bar): ciśnienie 2,66 bar (> maks.) → licznik rośnie; 0,22 bar (w paśmie, ale poniżej pasma kasowania) → licznik zamrożony; alarm 53 zgłoszony przy kolejnym przekroczeniu maks. → mode 0, palnik do stanu 0; skasowany dopiero przy 1,5 bar (w paśmie kasowania). Czas do alarmu w emulacji krótszy niż 300 s przy założeniu 1 wywołania/s – częstotliwość wywołań tego fragmentu [N].
- Czujnik rezerwy 0x3607 (0x57 TPDO1 w2): raw ≤ 1000 → 1, raw ≥ 3000 → 0 (wejście cyfrowe przez ADC); bez alarmu w 30 s [N: znaczenie stanów].

### Runda 75 – obieg CO: dokładna krzywa, korekta pokojowa, obniżenie, lato, próg pompy [W emulacja + kod]
`tools/ch_curve3.py` – temperatura zewnętrzna wymuszana hookiem w `0x0806EAB6` (po odczycie czujnika, przed kalibracją → bez filtra), temperatura pokojowa w `0x0806E3D2` (po funkcji pokojowej). Zamyka [N] z rundy 58 i ANALIZA_FUNKCJI (kierunek korekty).

**Krzywa (A: tryb pogodowy 0x2142=1, program komfort 3, bez czujnika pokojowego)** – 0x22AD [°C] co 2 °C: −26→58, −20→55, −10→50, 0→45, +2→42, +10→30, +16→21, +24→9. Odcinki liniowe przez punkty 0x22C5/0x400C/0x22C9/0x22CD (−20/−10/0/+10), **ekstrapolacja poza zakres** (−26 → 58: nachylenie 0,5 °C/°C; powyżej +10 nachylenie 1,5 °C/°C), górne ograniczenie 0x22D5 (70), dolne 0. Zapotrzebowanie 0x22F5 = calc + 0x22B1 (10).
- **Próg pompy/obiegu:** calc ≤ 0x22E9 − 1 (Min CH temp for pump = 20) → obieg bez zapotrzebowania (0x22F5 = 7); włącza ponownie przy calc ≥ 0x22E9 (histereza 1 °C). Zmierzono: calc 21 → 31, calc 18 → 7.
- **Program eco (1) bez czujnika pokojowego:** calc = krzywa − 0x22E5 (5) (zmierzone 0 °C → 40), ale **zapotrzebowanie = 7 (obieg nie grzeje)** – flaga „temperatura osiągnięta” = 1 z definicji; wyjątek: 0x22F1 „Permament pump” = 1. Program 2 (harmonogram) bez czujnika: grzeje tylko w okresie komfortu, poza nim jak eco. Program 0: wyłączony (res = 7,0 °C → calc = 7).
- **Tryb ręczny (0x2142=0):** calc = 0x2146 (50), niezależnie od T zewn.

**Z czujnikiem pokojowym (B: 0x22A1=1, T zewn. 0, zadana pokojowa res 21,0):**
- Przesunięcie krzywej: x = T_zewn − res + 20,0 °C (czujnik typu 1/2/3/5; dla typu 0 i 4 x = T_zewn). Przy res 21: krzywa liczona dla −1 °C → 45.
- **Korekta pokojowa:** calc += (res − T_pok)·0x22D9/10 [dC·współczynnik/10 → °C], czyli **6 °C na 1 °C odchyłki** (współczynnik 6). Zmierzone: pokój 20 → 51, 19 → 57, 17 → 69, 15 → 70 (limit); pokój 22 → 45 − 6 − 5 = 34, 25 → 16.
- **Termostat (histereza 0x22BD = 5 → 0,5 °C):** T_pok ≥ res → „osiągnięta” (zapotrzebowanie 7, obniżenie 0x22E5 włączone); T_pok ≤ res − 0,5 → grzanie. Zmierzone: 20,6 → nadal osiągnięta, 20,4 → grzanie.
- Termostat stykowy (typ 4): stan 0x2301 = 1 → grzanie.

**Lato w obiegu:** działa tylko gdy **0x3505 „Outside temperature sensor configuration” ≥ 1** i 0x2315 „Automatic summer recognition” = 1: lato (uśredniona T zewn. ≥ 0x372A = 18) → calc = 7, brak zapotrzebowania, także w trybie ręcznym (E/F: +18 °C → 7). Przy 0x3505 = 0 lato nie wyłącza obiegu (A: krzywa liczy się dalej; D: ręczny 50 przy +24 °C).

**Pozostałe gałęzie (kod `0x0806E6E8..0x0806E7D6`) [W kod]:**
- Dobieg pompy obiegu: po zaniku zapotrzebowania pompa jeszcze 10 wywołań, potem OFF, 0x22F5 = 7.
- Brak zezwolenia źródła (obj+0xC = 0, zezwolenie z kotła/bufora `0x08020D74`) → pompa OFF.
- Przegrzanie źródła (obj+0xF, flaga z `0x08020DD2`: kocioł/bufor > 90 °C) → pompa ON, calc = min(0x2146, 0x22D5) – odbiór ciepła.
- Wymuszenie (obj+0xD, kominiarz) → pompa ON, calc = 0x22D5.
- Awaria czujnika obiegu → pompa OFF, mieszacz domykany (tryb 2), alarmy 0x14+n / 0x50+n.
- Oszczędzanie energii 0x22F9 = 1: co 600 tików (60 s) obniżenie +1 °C (do 20 °C), gdy aktywny warunek obj+0xE [N: źródło], inaczej −1 °C; nie schodzi poniżej 0x22E9.
- Okno ciszy (dla czyszczenia wymiennika/rusztu) = 0x3508–0x3509 (22–6).

### Runda 76 – mieszacz obiegu CO: czujnik zasilania i regulacja [W emulacja]
`tools/ch_mixer.py`, `ch_mixer`-wariant (CO1, tryb ręczny calc = 40 °C).
- **Mieszacz pracuje tylko przy 0x22A5 „CH sensor use” = 1** (czujnik zasilania obiegu). Przy 0 mieszacz stoi, a 0x22B5 nie jest czytany (dlatego był „nieczytany” we wszystkich przeglądach).
- **Czujnik zasilania CO1 = CAN IO BIG TPDO2 (0x2D6) słowo w1** → pole 0x20020916 (obok temp. pokojowej 0x2016). Skala inna niż NTC kotła (jak czujniki bufora): raw dla „25 °C” → 11,7 °C, „70 °C” → 55,5 °C, 2500 → 28,1 °C [W]. (Zamyka [N] z PROTOKOL §9/§9a: w1 TPDO2 to czujnik CO1; poprzedni sweep nie reagował, bo 0x22A5 = 0.)
- **Regulacja = ten sam algorytm co mieszacz powrotu (runda 67), cel = calc 0x22AD:** co 31 s impuls (|T_zas − 10·calc| [dC])·0x22B5/1000 s, martwa strefa ±1 °C, impuls dłuższy niż 31 s przechodzi na następny cykl. Zmierzone przy 0x22B5 = 180 s: T_zas 28,1 → impuls 20 s (wzór 21,4), 11,7 → 49 s (wzór 50,9), 55,5 → 26 s (wzór 27,9).
- **Kierunki:** T_zas < calc → kierunek 2 („cieplej”) = **0x256 B0 0x04**, 0x22B9 = 2; T_zas > calc → kierunek 1 („zimniej”) = **0x256 B0 0x08**, 0x22B9 = 1. Zgodne z testem 0x214A (2 → 0x04, 1 → 0x08).

### Runda 77 – obieg CO2 (czujnik, mieszacz) i harmonogramy [W]
- **CO2** (0x2105 = 2, 0x22A6 = 1): czujnik zasilania = **CAN IO BIG TPDO3 (0x3D6) w3** (pole 0x200209EE). Mieszacz CO2: cieplej → **0x256 B0 0x40**, zimniej → **0x256 B1 0x02** (uzupełnia mapę z rundy 71, gdzie znany był tylko kierunek 2). Algorytm jak CO1 (runda 76). `ch_mixer` wariant `mx3/mx4`.
- **Harmonogramy** (`0x08069714`, wspólne dla CO, CWU, kotła): parametr na dzień tygodnia = 24-bitowa maska godzin, **bit n = godzina n w komforcie**; aktywny = (maska[dzień] >> godzina) & 1. Tablice ciągłe: CO1 pon.–nd. = 0x2126, 0x212A, …, 0x213E (adresy 0x200209A8 + 4·dzień). Wartości domyślne: CO 4194240 = bity 6–21 → **komfort 6:00–22:00**; kocioł pon./wt. 507967 = godz. 0–5 i 14–18, pozostałe dni 131071 = godz. 0–16; CWU pon. 4194240. Indeks dnia z zegara RTC (`0x0804925E`); 0 = poniedziałek [Ś: kolejność parametrów].

### Runda 78 – utrata modułu IO BIG i awarie czujników w trakcie modulacji [W emulacja]
`tools/loss_probe.py` (pellet, stan 5, zdarzenie od t = 600 do 800 s, płomień cały czas obecny):

| Zdarzenie | Alarmy | Palnik | Wyjścia (RPDO) | Po ustąpieniu |
|---|---|---|---|---|
| **Brak ramek IO BIG** (heartbeat + TPDO) | **110 po 29 s** | od razu po alarmie **stan 5 → 0** (bez wygaszania), mode 0 | panel dalej nadaje RPDO: dmuchawa/podajniki/zapalarka = 0, **pompy CO1 i kotła pozostają ON** (0x256 B0 0x22) | 110 skasowany natychmiast po powrocie; palnik → **stan 6 wygaszanie** (płomień widoczny), czeka na zgaśnięcie |
| **Czujnik kotła = 0** (zwarcie/przerwa) | najpierw **2 (przegrzanie) po 9 s**, po 27 s **1 (czujnik kotła)** zastępuje 2 | 5 → 6 → 0 w 9 s, mode 0 | wszystkie pompy ON (0x256 B0 0x32 = CO1 + CWU + kocioł) | 1 skasowany, 2 chwilowo (2 s); palnik zostaje w 0 do czasu decyzji mode |
| **Czujnik podajnika = 0** | **6 (przegrzanie podajnika) po 8 s**, po 30 s **4 (czujnik)** | **stan 10 (alarm)** od razu przy 6 | dmuchawa, podajniki = 0 | 4 skasowany, 6 chwilowo; **palnik zostaje w stanie 10** (wymaga skasowania/restartu) |

Wnioski dla zamiennika [W]: (1) utrata modułu wykonawczego → natychmiastowe wyłączenie palnika bez wygaszania, pompy pracują; (2) czujnik w stanie 0 (raw 0) czytany jest najpierw jak bardzo wysoka temperatura (alarmy 2/6 – zabezpieczenie „fail-safe”), dopiero po ~20–30 s jako awaria czujnika; (3) alarm 6/4 (podajnik) to stan 10 – blokada, alarm 2/1 (kocioł) to tylko mode 0.

### Runda 79 – paliwo: zapas, rezerwa, brak, dosypywanie [W emulacja + kod]
`tools/fuel_probe.py` (pellet, preset 180, modulacja od ok. 520 s). Obiekt paliwa 0x20022300: +0x10 = 0x3600 pojemność zasobnika (135 kg), +0x12 = **0x3601 zapas [kg]** (180), +0x14 = 0x3507 licznik całkowity [kg], +0x1C = 0x2294 licznik użytkownika [kg], +0x1E = **0x3603 próg rezerwy** (40 kg), +0x20 = **0x3604 próg braku** (0 = wyłączony), +0x22 = 0x3602 „jest rezerwa”.
- **Księgowanie** (`0x08064146(obj, kg)`): zapas −= kg (min. 0), licznik całkowity += kg, licznik użytkownika += kg. W 480 s modulacji (zużycie 0x3710 = 9–13 [0,1 kg/h] ≈ 1,1–1,3 kg/h) zapas się nie zmienił – odejmowanie w pełnych kg [Ś].
- **Alarm 50 „Rezerwa paliwa”:** zapas < 0x3603 → zgłoś, inaczej skasuj (co 10 wywołań) [W kod; test: zapas 120 > próg 100 → brak alarmu].
- **Alarm 51 „Brak paliwa”:** zapas < 0x3604 → zgłoś **natychmiast**, palnik **stan 5 → 10** (blokada), moc 0 [W: 0x3604 = 100, zapas 90 → alarm 51 w tym samym kroku]. Przy domyślnym 0x3604 = 0 alarm 51 nigdy nie wystąpi.
- **Dosypywanie (0x2266 „Refueling need request” = 1):** podajnik zasobnika (0x456 B0 0x01) pracuje **ciągle przez 0x2260 s (30)**, licznik pozostałego czasu 0x2267 odlicza 30 → 0, potem 0x2266 → 0. Palnik pracuje dalej w stanie 5 [W]. (Napełnienie rury podajnika po dosypaniu paliwa.)

### Runda 80 – CWU: pompa, cyrkulacja, antylegionella [W kod + W emulacja]
Tik CWU `0x08071D38` (10 Hz, jak cała pętla obiegów), obiekt **0x20022148**: +0x54 = 0x2010 komfort, +0x56 = 0x2012 eco, +0x58 = 0x2014 program, +0x59 = **0x2297 antylegionella**, +0x5A flaga „antylegionella trwa”, +0x5C = 0x2212 histereza, +0x5E = 0x2210 „grzej teraz”, +0x5F = 0x2214 źródło, +0x60 = 0x2216 delta źródła, +0x61 = **0x201C temp. maks.**, +0x62 = 0x2218 delta min., +0x64 = **0x374B czas pracy cyrkulacji [min]**, +0x65 = **0x374C przerwa cyrkulacji [min]**, +0x66 licznik cyrkulacji (10 Hz), +0x88 pompa CWU, +0x89 cyrkulacja, +0x8A = 0x2110 temp. CWU, +0x8C = 0x201A wynikowa. Pompa CWU = obiekt +0x24 (0x2002216C), pompa cyrkulacji = obiekt +0x3C (0x20022184). `tools/cwu_extra.py`.

1. **Wynikowa 0x201A** (`0x08071E30`): program 0 → 7 (wył.), 1 → eco, 2 → harmonogram (komfort w godzinach z maski, inaczej eco), 3 → komfort; 0x2210 „grzej teraz” = 1 → komfort; antylegionella trwa → **0x201C (70 °C)** [W: 0x201A = 70, zapotrzebowanie 0x2111 = 75].
2. **Ładowanie / zapotrzebowanie** (`0x08071E76`): jak runda 63 (start < wynikowa − 0x2212, koniec ≥ wynikowa, zapotrzebowanie = wynikowa + 0x2216). W antylegionelli koniec, gdy CWU ≥ 0x201C → flaga = 0.
3. **Pompa CWU** (`0x08071EEC`) [W kod]: przy ładowaniu ON, gdy T źródła ≥ CWU + 0x2218 (5 °C), OFF przy T źródła ≤ CWU + 0x2218 − 1 °C (histereza 1 °C). Po zakończeniu ładowania pompa dobiega do 10 wywołań (1 s). **Zrzut ciepła:** gdy 0x2214 = 0 i T źródła ≥ CWU + 0x2218 oraz kocioł zgłasza przegrzanie (flaga +0x1C obiektu źródła, `0x0806EAF0`), pompa ON maks. 18000 tików (30 min) z dobiegiem do 1800 tików (3 min). **Twarde wyłączenie:** CWU > 10·0x201C → pompa OFF zawsze.
4. **Cyrkulacja** (`0x08072004`) [W]: aktywna, gdy (program 2 i godzina komfortu z harmonogramu) lub program 3, **oraz CWU ≥ 40,0 °C** (stała 0x190). Cykl: licznik 0…600·(0x374C + 0x374B); **pierwsze 0x374C min przerwa, potem 0x374B min praca**. Zmierzone (program 3, CWU 51,6 °C, domyślne 10/2 min): wyjście **0x27E B0 0x04** i 0x3749 = 1 od 600 s do 720 s, potem nowy cykl. Przy CWU 38 °C licznik stoi na 0, cyrkulacja wyłączona [W]. Nieaktywna → licznik = 0, wyjście 0.
5. **Antylegionella** (`0x08072066`, co 10 tików gdy 0x2297 = 1; przy 0x2297 = 0 flaga zerowana): czas z RTC (`HAL_RTC_GetTime` 0x08028F18, `GetDate` 0x08028FF8). **Start: dzień tygodnia RTC mod 7 = 2 (środa; panel zapisuje 0 = pon., sprostowanie r.98) o 01:00:00** → flaga = 1. **Koniec:** CWU ≥ 0x201C (pkt 2) albo **po 10800 s (3 h)** (licznik 0x2A31 wywołań co 1 s) [W start: hak na dzień RTC 2, 01:00 → flaga 1, wynikowa 70; dzień 3 → brak]. Uwaga: warunek sekundy = 0 sprawdzany co 1 s, więc start nie jest gubiony.
6. **Skala czujnika CWU** jest inna niż czujnika kotła (inna krzywa NTC). **Korekta (runda 83):** wartości podane tu pierwotnie (raw 1400 → 51,6 °C itd.) były mierzone przed ustaleniem filtra (6 s, stała czasowa ok. 8 s). Wartości ustalone: `docs/ntc2_cal.json` (raw 1408 → 55,5 °C, 1600 → 50,0, 2000 → 40,3). Wnioski rundy 80 bez zmian (cyrkulacja: przy raw 1400 CWU było ponad 40 °C, przy 2100 poniżej). (Wartości „°C” z rundy 63 to odczyty 0x2110 – są poprawne.)

### Runda 81 – solar: pompa, statusy, moc, czujniki [W kod + W emulacja]
Tik solara `0x08073798` (obiekt 0x200221E0; wymaga 0x2108 = 1 i heartbeatu modułu 0x45), `tools/solar_probe.py`. Pola (baza 0x20022200): +0 = **0x3120 status**, +1 = 0x311C pompa, +0x1C..+0x22 = T1..T4 (**0x2109 kolektor, 0x2102 zasobnik, 0x2103 powrót, 0x2104**), +0x28 = **0x2101 moc [W]**, +0x2A = 0x2116 przepływ; parametry +0x2C.. = 0x3116 Δon (3), 0x3117 Δoff (2), 0x3118 ciepło właściwe (25), 0x3119 maks. zasobnika (70), 0x311A alarm maks. (90), 0x311B alarm min. (−34). Czujniki: moduł 0x45 TPDO3 w1/w2/w3, TPDO4 w0 (PROTOKOL §9b); skala NTC taka jak bufora/CWU (np. raw(400) kotła → 28,2 °C). Wyjście pompy: **0x445 B2 0x01**.

Kolejne reguły w każdym tiku (ostatnia pasująca wygrywa; temperatury w dC):
1. T1 > T2 + 10·0x3116 → pompa 1, **status 1** (ładowanie) [W: ON przy T1 31,3 / T2 28,2].
2. T1 < T2 + 10·0x3117 → pompa 0, **status 0** [W: OFF przy 29,5 / 28,2].
3. T2 > 10·0x3119 → pompa 0, **status 5** (zasobnik nagrzany) [W: przy T2 71,0 °C; 69,3 → status 0].
4. T2 > 10·(0x3119 + 10) ∧ T1 < T2 → pompa 1, **status 7** (schładzanie zasobnika przez kolektor) [W: T2 108 °C, T1 51 °C]. Gdy status ∉ {0,1,5,7} i żadna z reguł 1–4 nie zachodzi → status 0.
5. T1 < 10·(0x311B + 5) (−29 °C) → pompa 1, **status 3** (ochrona przed mrozem) [W: T1 −30,4 °C → status 3, pompa 1; −24,6 °C → status 0 (runda 83, druga krzywa NTC)].
6. T1 > 10·(0x311A − 10) (80 °C) → pompa 1, **status 4** (przegrzanie kolektora – odbiór ciepła) [W: T1 92,2 °C].
7. **Moc 0x2101** (gdy pompa = 1 i T1 ≥ T3): P [W] = (T1 − T3)[dC] · 0x2116 · 0x3118 / 60 (stała 0xB60B60B6 · 6 >> 40) – czyli przepływ w 0,1 l/min, ciepło właściwe w 0,1 kJ/(kg·K) [W: ΔT 68,0 K, 40, 25 → 11333 W; ΔT 39,0 → 6500]. Inaczej 0.
8. Czujniki (`0x08073898`): status 1/2 czujnika T1/T2/T3 → **alarmy 40/41/42**, 0 → kasowanie; bez modułu kasuje 40–43 [W: alarm 40 przy raw 4094 na T1]. Czujnik w zwarciu (raw 0) czytany jest jako bardzo gorący (T1 → status 4, T2 → status 7) – jak w rundzie 78.

### Runda 82 – katalog wszystkich alarmów [W kod]
Znaleziona tabela firmware **0x0805098C** (72 pary: kod alarmu → id tekstu UI). Uzupełnione kody, których nie było w dokumentacji: 8 (czujnik spalin), 20–23 (czujnik pokojowy obiegu), 24–27 (czujnik zasilania CO), 80–83 (przekroczenie maks. CO: T > maks. + 10 °C przez 20 min – **korekta rundy 85**, pierwotnie błędnie 120 s), 100–107/116–124 (moduły), 130, 200, 202 (drzwi), 204–206 (przepływomierz), 251–254 (bateria czujnika pokojowego: < 2000 przez 3 h). Przegląd wszystkich wywołań raise/clear/test: kody 7, 8, 43, 116–120, 124, 130, 200, 202, 204–206 **nie są zgłaszane** przez FW2213TK. Pełna tabela z warunkami i reakcjami: `ALARMY.md`, sekcja „Tabela zbiorcza”.

### Runda 83 – przegląd i przyspieszenie narzędzi; druga krzywa NTC [W]
Na prośbę użytkownika przejrzałem narzędzia i dokumentację pod kątem wydajności i poprawności.

**Wydajność emulatora (profil instrukcji per funkcja):**
- **70% instrukcji** zjadała `0x08024C58` (zapis emulacji EEPROM, strony 0x08008000/0x0800C000). Emulator mapował ten obszar jako zera, czyli „strona pełna”, więc każdy zapis przeszukiwał całe 16 KB. Poprawka `EMU_EE_FF=1` (strony 0xFF, strona 0 = VALID) zmniejsza liczbę instrukcji na krok z 2,47 mln do 0,74 mln.
- `emu_start(count=…)` dokładał licznik do każdej instrukcji (~3× w mikroteście). Teraz `count=0` + timeout (`EMU_COUNT`, `EMU_TIMEOUT_S`).
- **Weryfikacja:** 60 s pracy z CO2/CWU/buforem – 3059 ramek CAN identycznych bit w bit i 639 parametrów identycznych. Krok 1000 tików: **0,25 s → 0,14 s (1,8×)**.
- Hak `UC_HOOK_MEM_READ` na peryferiach spowalnia wszystkie odczyty RAM (~3,5× w mikroteście). Wariant `mmio_map` (`EMU_MMIO=1`) daje kolejne ok. 25%, ale **zmienia przebieg** (pętla RCC_BDCR 0x08028AF4) – zostawiony jako opcja, domyślnie wyłączony.
- Następny największy koszt: `0x0802117C` param_push_changed (49% instrukcji: pętla po 660 parametrach co tik) – to normalna praca firmware, nie artefakt.

**Krzywa NTC** (`tools/ntc2_cal.py` → `docs/ntc2_cal.json`): [r.96] wspólna dla wszystkich czujników, także kotła i podajnika; „inna krzywa kotła” była błędem pomiaru. Zakres od −30,4 °C (raw 3968) do 150 °C (raw ≤ 128); raw ≥ 4032 = błąd czujnika (odczyt 0). **Filtr czujnika:** stała czasowa ok. 8 s, ustalenie ok. 40 s (zmierzone: skok raw 3000 → 1600 daje 20,0 → 49,9 °C w 40 s). Wcześniej dwa razy pomyliłem skale (runda 80 pkt 6 – poprawione; runda 81 – progi liczone z odczytów, więc poprawne).

**Nowa baza skryptów `tools/probe_base.py`:** klasa `Probe` (start, konfiguracja SDO z zapisem do RAM dla parametrów RO, temperatury w °C z właściwą krzywą dla kanału, heartbeat i TPDO modułów, hak alarmów, stan bitu wyjścia z ostatniej ramki, log tylko zmian). Zastępuje ok. 20 kopiowanych linii w każdym `*_probe.py`. Test: ochrona solara przed mrozem (status 3) – potwierdzona.

**Indeks narzędzi:** `tools/README.md` (146 skryptów; rdzeń, zmienne środowiska, pozostałe z datą ostatniej zmiany i opisem).

### Runda 84 – pętla główna i pseudokod całości [W emulacja + synteza]
Planista `0x080247C8`: ok. 227 obiektów z metodą tick, wszystkie z okresem 1, **jeden przebieg co 100 ms (10 Hz)**. Kolejność zmierzona hakiem na `0x080247EC` (konfiguracja CO2 + CWU + bufor + solar): magazyn paliwa → konfiguracja (0x080281EC) → menedżer alarmów (0x08024E6C) → rozsyłanie parametrów → nadzór węzłów CAN → lambda → kanały I/O (ok. 60) → timery (61) → **kocioł + pompa kotła + mieszacz powrotu + regulator mocy** → **palnik** i jego wykonawcze → solar → CWU → obiegi CO1–4 → wirtualny odbiornik → bufor → temp. zewn. → czyszczenie wymiennika → paliwo → … → kaskada → detektor płomienia i filtry. Odbiorniki są liczone po kotle, więc kocioł używa zapotrzebowania z poprzedniego przebiegu (100 ms). Pełny opis: **`docs/PSEUDOKOD_STEROWNIKA.md`** (architektura, kolejność, pseudokod wejść, kotła, palnika, PID, dozowania, dmuchawy, pomp/mieszaczy, CO, CWU, solara, bufora, kaskady, paliwa, alarmów, wyjść, szkielet zamiennika). Przy okazji poprawiony w specyfikacji §7 próg pompy CWU (0x2218, nie 0x2216).

### Runda 85 – weryfikacja pseudokodu: alarm 80, alarm 1, start logiki [W]
- **Alarm 80+n** (T zasilania CO > maks. + 10 °C): licznik 0x4B0 = 1200 leży w bloku wykonywanym co 10 wywołań (warunek `licznik mod 10 == 0`, `0x0806E96E`), więc to **1200 s = 20 min**, a nie 120 s. Zmierzone (`tools/co_overtemp.py`, CO1 z czujnikiem 0x22A5 = 1, T zasilania 95 °C): zgłoszenie po **1201 s**; przy 45 °C brak. Poprawione w ALARMY.md, specyfikacji §9, pseudokodzie §8 i rundzie 82.
- **Alarm 1 a `mode`:** w `boiler_main_tick` są testy tylko alarmów 2, 5 i 53 (`0x08068EEA/0x08068EFA/0x08068F38`), alarmu 1 nie ma. Mode 0 przy awarii czujnika kotła (runda 78) wynika więc z samego odczytu czujnika [Ś]. Oznaczone w ALARMY.md i w pseudokodzie.
- **Start logiki:** pole +5 obiektu planisty (licznik do wywołania) po starcie = 1 dla obiektów wejść/wyjść i komunikacji, a **30 dla obiektów logiki** (kocioł 0x20020ED4, palnik, obiegi CO, CWU). Logika rusza więc **3 s po starcie**, gdy wejścia już działają [W]. Dopisane w pseudokodzie §0.

### Runda 86 – dodatkowy (zewnętrzny) magazyn paliwa [W kod + W emulacja]
`tools/fuelstore_probe.py`. Trzy obiekty: **nadzorca 0x0807DE58** (obj 0x20024230, działa przy 0x3525 „Additional fuel storage” = 1), **magazyn 0x0807423C** (obj 0x20022238: +6 aktywny, +7 żądanie, +8 licznik cykli, +9 flaga cyklu; +0x38.. = 0x3529 czujnik rezerwy włączony, +0x48 stan czujnika pełnego, +0x49 = 0x3524, +0x4A = 0x352A, +0x4B = 0x352B maks. cykli; podajnik magazynu = obiekt czasowy +0xC: praca 0x3527 / przerwa 0x3528), **sekwencer silnika 1 0x08075630** (obj 0x20024504: +6 stan, +0x18 licznik 10 Hz, +0x1C rozbieg [s] (5, bez parametru), +0x1E = 0x3520, +0x20 = 0x3526, +0x22 = 0x3521).

1. **Kiedy napełniać** (nadzorca): poziom zasobnika kotła = 0x3601·100/0x3600 [%] (`0x08064216`). Poza godzinami ciszy 0x3508–0x3509: start, gdy poziom **< 50 %**. **W chwili wejścia w godziny ciszy** (raz, na zboczu): start, gdy poziom **< 80 %** (doładowanie przed nocą); w trakcie ciszy brak nowych startów. Start tylko, gdy czujnik pełnego nie jest aktywny. [W: 60 % poza ciszą → brak; 60 % na początku ciszy → start; 85 % w ciszy → brak.] Godziny ciszy (`0x080285AC`): godzina RTC w [od, do), z przejściem przez północ; od = do → okno wyłączone.
2. **Cykl transportu** (sekwencer, czasy ×10 tików): stan 3 rozbieg 5 s (silnik 1 ON) → stan 4 **transport 0x3520 (30 s)**: silnik 1 ON + podajnik magazynu (silnik 2) pulsuje **0x3527 (10 s) pracy / 0x3528 (10 s) przerwy** → stan 5 **wybieg 0x3526 (5 s)**: silnik 1 ON → stan 1 **opróżnianie węża 0x3521 (15 s)**: oba OFF → koniec (stan 6) i od razu następny cykl. Cykl = 55 s [W: dokładnie te czasy]. Wyjścia: **0x27F B0 0x02 = silnik 1 (transporter), B0 0x04 = silnik 2 (podajnik magazynu)** [W].
3. **Pełny:** czujnik pełnego = **węzeł 0x7F TPDO2 (0x2FF) w1 < 2000** [W emulacja r.98; dawniej błędnie 0x1FF w0]. Po 10 s (101 tików) ciągłej pełności → stop napełniania (podajnik stop, bieżący cykl silnika 1 dobiega do końca); po 60 s (600 tików) → **zapas 0x3601 := pojemność 0x3600** (zasobnik uznany za pełny) [W: 40 → 135 kg].
4. **Alarm 150:** liczba cykli bez pełności ≥ 0x352B (15; test 5) → stop wszystkiego, alarm 150 [W: po 5 cyklach, 260 s]. Gdy alarm 150 aktywny, magazyn nie startuje (żądanie wraca, ale jest blokowane), do skasowania/potwierdzenia alarmu (`0x08025134`) [Ś].
5. **Alarm 151:** przy 0x3529 = 1 151, gdy 0x352A = 0 (0x2FF w2 ≥ 2000); inaczej kasowanie [W emulacja r.98].
6. Testy: 0x351E silnik 1, 0x351F silnik 2 (1 = OFF, 2 = ON); stany 0x3522/0x3523.

### Runda 87 – spójność dokumentacji, statyczna mapa dostępów, korekta „martwych” parametrów [W]
1. **`tools/doc_consistency.py`**: wartości `0xNNNN = V` w dokumentach vs parametry.csv / presety 10 i 180. SPECYFIKACJA, PSEUDOKOD, ALARMY: 0 realnych rozbieżności (6 trafień to zakresy i zapis „(180: x)”); w pozostałych dokumentach trafienia to wartości ustawiane w testach. Ręczny przegląd mapy wyjść i alarmów: poprawione 2 rzeczy – warunek okna ciszy przy czyszczeniu wymiennika (okno działa tylko przy 0x216B = 1) i brakujące bity 0x256 w specyfikacji §9a (B1 0x02 mieszacz CO2 zimniej, B1 0x08 ruszt kierunek 2).
2. **Sprzeczność znaleziona przy przeglądzie:** 0x226B opisany w stanie 6 jako czas wygaszania, a w rundzie 71/§10 jako „nieczytany”. Przyczyna: hooki dynamiczne nie widzą gałęzi, do których testy nie doszły (płomień w emulacji nie gasł w stanie 6). **Wniosek metodyczny: lista „nieczytanych” z hooków jest nadmiarowa.**
3. **Analiza statyczna** (`tools/static_access.py` + `tools/static_this.py`): rejestry śledzone symbolicznie (argument + przesunięcie / literał), w tym wywołania końcowe `pop {..,lr}; b.w f`. „this” każdej funkcji: ziarno z emulatora (228 obiektów planisty `0x200246F0` → vtable → metody) i propagacja przez `bl f` z r0 = this + k → **211 funkcji z ustalonym obiektem**. Kalibracja: 0x226B → `0x080637AC` (a0+0x111), 0x300C → `0x08063730`, zgodnie z ręczną analizą. Wynik `docs/static_param_access.json`: **352 parametry z odczytem statycznym**; z 241 „zapisywalnych nieczytanych” 140 ma odczyt (głównie te same funkcje dla CO2–CO4, kaskady, magazynu – w testach aktywna była jedna instancja).
4. **Stan 6 Wygaszanie** (`0x080636D2`, `tools/burnoff_probe.py`) [W]: wejście: dmuchawa 0x300C, podajnik 0x370F raz. Licznik całkowity; przez pierwsze 1200 tików (120 s) nic więcej. Potem: płomień → licznik „bez płomienia” = 0; bez płomienia: jednorazowo ruch rusztu, licznik++; **> 600 (60 s bez płomienia) → dmuchawa 100 %**; **> 0x226B·600 i ruszt stoi → koniec** (BO+0x1F6 = 1). Pomiar: płomień gaśnie w 208 s → dmuchawa 100 % w 270 s, koniec w 390 s (0x226B = 3) / 570 s (0x226B = 6); płomień zgaszony od początku → 180 s / 300 s. Przy aktywnym żądaniu koniec → stan 7 (czyszczenie 280 s) → 1. Poprawka opisu rundy 37 („po 600 tikach 100 %” = 600 tików **bez płomienia**, po oknie 120 s).
5. **Stan 7 Czyszczenie** (`0x080633C6`) [W kod / N efekt]: jedna ścieżka startu ruchu rusztu (`0x080634BC` → `0x08064232`) jest pomijana, gdy okno ciszy 0x3508–0x3509 aktywne (`0x080285AC`) i **0x2151 Grate silence mode** ≠ 0. Pomiar (`SETP=0x2151=1,0x3508=0,0x3509=24 pellet_cycle.py -1 -1 420`): ruchy rusztu przy 0/112/232 s nadal występują (jedyna różnica: 2 s postoju przy 112 s), więc ruchy czyszczenia idą głównie inną ścieżką; praktyczny efekt 0x2151 nieustalony.
6. **Stan 8 Podtrzymanie/pauza w pellecie** – selektor `0x08063314` (stan 5): mode 1 → 6, **mode 2 → 8**; selektor stanu 8 (`0x08063354`): mode 3 → 5, mode 1 → 6, mode 2 i BO+0x1F2 = 1 (ustawiane po czasie pauzy, `0x08063CC4`) → 6. **Pomiar** (`SETP=0x3715=2 TMAX=100 TSTEP=0.2 pellet_cycle.py 450 700 1300`): 5 → 8 w 967 s (dmuchawa 20 %), 8 → 6 w 1087 s = 120 s [W]. Przy 0x3715 = 0 przejście 5 → 8 → 6 w jednym przebiegu (stąd w rundzie 40 widoczne 5 → 6). Zawartość stanu 8 (`0x08063B42`) [W kod]: czas **0x3715** min (×600 tików; domyślnie 0 → stan przejściowy, co tłumaczy obserwowane 5 → 8 → 0 po ~100 tikach); podajnik zasobnika ON = 2·(0x2257·**0x3716**/100), OFF = 2·cykl − ON (cykl BO+0x270), podajnik palnika ON·0x370B/100; dmuchawa **0x3717** (≤ 100 %).
7. **Dmuchawa z czujnikiem obrotów** (`0x080258D8`, obiekt BO+0x48, `tools/hall_probe.py`) [W]: przy **0x299D „HALL Activated” = 1** i mocy 0 < p < 100 % zadane obroty = mapa liniowa p → 0x300E·100 … 0x3013 obr./min, PID (`0x08026310`, obiekt +0x30) od uchybu względem 0x299C; poza tym (HALL = 0, p = 0/100) tabela triaka. Diagnostyka `0x08025A0A`: niezgodność (ON i obroty ≤ 0x300E·100 albo OFF i obroty > 0x300E·100; `cmp min,rpm; bge`) przez 600 tików → flaga BO+0x60 → **alarm 201** → stan 10 z flagą trzymania BO+0x1FC = 1. Pomiar **pellet** (0x299F = 0): HALL = 1, 0 obr./min, stan 7 (dmuchawa 100 %) → alarm 201 w 63 s, **stan 10 trwale** (hold BO+0x1FC = 1). HALL = 0 → brak alarmu. Uwaga: pierwszy przebieg był na drewnie (w harnessach zapis SDO 10655 = **0x299F Burning type**, nie „żądanie”) – tam palnik wracał 10 → 0 → 1 co 1 s [N, ścieżka drewna].
8. **Rzeczywiście bez odczytu w kodzie** (ani dynamicznie, ani statycznie): 0x3010, 0x3012, 0x3705, 0x3008, 0x3009, 0x370E, 0x3748 [Ś – pokrycie statyczne to 211 funkcji z ustalonym this].
9. **Błąd w harnessach (wykryty w rundzie 87):** zapis SDO 10655 to **0x299F Burning type** (0 pellet, 1 drewno, 2 drewno→pellet), a nie „żądanie pracy” (tak zinterpretowano go w rundach 4–6). 22 skrypty piszą 10655 = 1; większość później zapisuje 0, więc pomiary w stanie 5 (PID, dozowanie) były na pellecie. Na drewnie przez cały czas działały m.in. `burner_shutdown_seq.py`, `burner_mode_probe.py`, `burner_temp_sweep.py` – tabela przejść z rundy 6 („5 → 8 przy mode = 1”) opisuje **ścieżkę drewna**; ścieżka pellet: pkt 6 powyżej i rundy 39–41.
