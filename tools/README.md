# Narzędzia (tools/) – indeks

Wygenerowany automatycznie (opis = pierwsza linia docstringu/komentarza). Pliki bez opisu oznaczone „–”.

## Rdzeń emulatora i bazy

| plik | opis |
|---|---|
| `boot.py` | – |
| `burner_full_cycle.py` | Pelny, potwierdzony cykl palnika: zimny start -> Rozpalanie(1) -> Rozzarzanie(2) -> Modulacja(5), |
| `canlog.py` | Podsluch ramek CAN w emulatorze: hak na CanSend (0x0807e59c): r1 = {u16 id; u8 dlc; u8 data[8]}. |
| `emu.py` | Emulator Unicorn dla FW2213TK (STM32F4, Cortex-M4). Mapuje flash 0x08010000, RAM, CCM, peryferia jako RAM |
| `fwlib.py` | Wspolna biblioteka: wczytanie obrazu (baza 0x08000000), wyszukiwanie wskaznikow, disasm. |
| `ntc2_cal.py` | Kalibracja krzywej NTC, wspolnej dla wszystkich czujnikow (r.96). |
| `param_reads.py` | Jeden przebieg: ktore parametry czyta logika (hook odczytu na 6 zakresach RAM parametrow, filtr: pomijamy czytnik tabeli 0x08021600-0x08021700). |
| `probe_base.py` | Wspolna baza skryptow testowych (runda 83) - zamiast kopiowania tego samego kodu w kazdym *_probe.py. |
| `sched.py` | Mini-HLE FreeRTOS: uruchamia petle zadania aplikacji (EstymaTask 0x08072C94) w emulatorze. |
| `service_tests.py` | Runda 69: testy serwisowe wyjść palnika z modułem IO BIG obecnym; kocioł wyłączony (0x2005=0) i włączony. |

### Zmienne środowiska emulatora (runda 83)

| zmienna | domyślnie | znaczenie |
|---|---|---|
| `EMU_EE_FF` | 1 | strony emulacji EEPROM 0x08008000/0x0800C000 w stanie skasowanym (0xFF). Bez tego funkcja 0x08024C58 przeszukiwała całą stronę przy każdym zapisie (70% instrukcji). Wynik bit w bit identyczny (ramki CAN, 639 parametrów). |
| `EMU_COUNT` | 0 | 1 = stary limit instrukcji w `emu_start(count=…)`; licznik dokładany do każdej instrukcji spowalniał ~3×. Zatrzymanie robi `delay_hook`. |
| `EMU_TIMEOUT_S` | 600 | bezpiecznik czasu jednego `run_estyma` (zamiast licznika instrukcji). |
| `EMU_MMIO` | 0 | peryferia przez `mmio_map` (+~25% szybkości), ale przebieg **nie jest identyczny** (pętla RCC_BDCR 0x08028AF4) – tylko do eksperymentów. |

Zysk łącznie: krok 1000 tików 0,25 s → 0,14 s (1,8×), wyniki identyczne.

## Pozostałe skrypty

| plik | ost. zmiana | opis |
|---|---|---|
| `alarm_dyn.py` | 2026-12-15 | Dynamiczny test alarmow: log zgloszen/skasowan (0x8025198 / 0x8025104) z czasem. Faza A: normalnie, B: brak CAN (alarm 110 ...), C: czujniki poza zakr |
| `alarm_scan.py` | 2026-12-14 | Skan statyczny: wszystkie miejsca wywolania alarm_raise/alarm_deactivate/alarm_test |
| `alarmnames.py` | 2026-12-14 | Dynamiczne dopasowanie ID alarmu -> ID tekstu (ekran Historia alarmow). |
| `annot.py` | 2026-12-14 | Adnotowany dezasemblacja funkcji: python3 tools/annot.py <adres_funkcji_hex> [maxlinii]. Komentarze: parametry, ktore instrukcja czytala/zapisywala w  |
| `blower_probe.py` | 2026-12-15 | Pelny cykl palnika: log co 20 s: stan, dmuchawa % (0x4007), RPM (0x299c), PID % (0x4006), moc BO+0xF0, zapalarka/podajnik (BO), plus czytniki tabeli b |
| `bright_sweep.py` | 2026-12-14 | Szukanie zrodla 'Burner brightness' (0x2250): skan slow TPDO1-4 modulow CAN IO (0x40,0x41,0x56) wartosciami testowymi. |
| `bt2_fallback.py` | 2026-12-16 | – |
| `bt2_probe.py` | 2026-12-16 | – |
| `buffer_hold.py` | 2026-12-16 | – |
| `buffer_hyst.py` | 2026-12-16 | Histereza bufora: wstrzykniecie temperatur bufora (CAN IO 0x45: TPDO2 w0 T1, w1 top, w2 bottom; TPDO3 w0 T2; TPDO4 w1 T3) - rampa gora/dol. |
| `buffer_out.py` | 2026-12-16 | Wyjscie pompy/zaworu bufora: kociol goracy, bufor zimny vs goracy; porownanie wszystkich RPDO 0x200-0x5FF i parametrow pomp. |
| `buffer_pump.py` | 2026-12-16 | Runda 64: pompa ladowania bufora i ograniczenie mocy od energii bufora (0x3011). |
| `buffer_thresh.py` | 2026-12-16 | – |
| `burn_force.py` | 2026-12-14 | Wymuszenie trybu palnika (obj 0x20020c4c +0x1c4 = 0x20020e10) i obserwacja maszyny stanow + RPDO. 4 procesy. |
| `burn_force2.py` | 2026-12-14 | Wymuszenie pol obiektu palnika (lista poke: offset->wartosc), 4 procesy. Obserwacja stanu 0x11c + parametrow + RPDO. |
| `burn_run.py` | 2026-12-14 | Dlugi przebieg z realistycznymi temperaturami: os czasu zmian RPDO i stanu palnika 0x2007. |
| `burn_trace.py` | 2026-12-14 | Trace stanu palnika: co 500 ticków odczyt parametrow wyjsc/stanu + zmiany RPDO. 4 scenariusze rownolegle. |
| `burner_after_shutdown.py` | 2026-12-15 | Co dzieje sie PO zniesieniu zadania: stany 5 -> ? (8 Podtrzymanie / 0). Haki zapisu na BO+0x11C (adres+wartosc). |
| `burner_auto_co.py` | 2026-12-15 | Pelna petla z odbiornikiem: kociol program 2 (AUTO), CO1 program 3 zada 60 C. |
| `burner_cold_sweep.py` | 2026-12-15 | Zadana 50 C (limity 45..60, reczna, program 3). Temperatura kotla spada od 58 do 0 C; czy palnik sie odpali i przy jakiej temperaturze. |
| `burner_gate_probe.py` | 2026-12-15 | Sonda łańcucha bram uruchamiajacych palnik: SDO write "Burning type" (10655) -> BO+0x1C4, |
| `burner_hyst0_rise.py` | 2026-12-15 | Zadana 41 C (limity 40..50), histereza ON/OFF=0. Spadek temperatury do odpalenia, po stanie 5 wzrost temperatury ponad 50 C i dalej: co robi palnik (g |
| `burner_mode_probe.py` | 2026-12-15 | Sonda logiki trybu palnika w boiler_main_tick (0x8068f44..0x8068fb0): rejestry w momencie decyzji. |
| `burner_natural_start.py` | 2026-12-15 | Naturalny start palnika: symulacja obecnosci modulu CAN IO BIG (heartbeat 0x756 + TPDO |
| `burner_percent_probe.py` | 2026-12-15 | Procenty w stanie 5: moc palnika %, dmuchawa %, podajniki % w funkcji temperatury i czasu. |
| `burner_real_cycle.py` | 2026-12-15 | Naturalny pelny cykl palnika z realna zadana kotla (Boiler program=3 manual, zadana 65 C) i modelem temperatury. |
| `burner_shutdown_seq.py` | 2026-12-15 | Sekwencja gaszenia: stan 5, temperatura przekracza zadana (mode->1). Loguje zapisy stanu (PC), dmuchawe, plomien. |
| `burner_temp_sweep.py` | 2026-12-15 | Sweep temperatury kotla w stanie 5: sprawdza mode(BO+0xF2) i stan palnika. Weryfikuje logike 0x8068f44 (histereza zadana +/-). |
| `burntype_probe.py` | 2026-12-15 | Pelny cykl palnika: log co 20 s: stan, dmuchawa % (0x4007), RPM (0x299c), PID % (0x4006), moc BO+0xF0, zapalarka/podajnik (BO), plus czytniki tabeli b |
| `cap_probe.py` | 2026-12-15 | Argumenty SetPower (0x08063E48) w stanie 5: r1=PID, r2=Min, r3=pulap; odbiornik wirtualny 0x300F = argv[1]. Log rozkladu wywolan i BO+0x276. |
| `catalog.py` | 2026-12-14 | Katalog funkcji firmware (statyczny): granice funkcji (push ... lr), rozmiar, wywolywane funkcje (bl), liczba wywolujacych, |
| `cg.py` | 2026-12-14 | Graf wywolan: linearny disasm (skipdata) calego zakresu kodu 0x08010000-0x080A6000. bl/b.w + literal-pool xref. |
| `ch_curve.py` | 2026-12-16 | Weryfikacja krzywej grzewczej CO w emulatorze: zmienia temp. zewnetrzna (TPDO2 w3 CAN IO BIG) i czyta 0x22AD/0x22F5/0x2166. 4 procesy po zakresie. |
| `ch_curve3.py` | 2026-12-16 | Runda 75: obieg CO1 – krzywa pogodowa, korekta pokojowa, lato, obnizenie. Temperatura zewn. wymuszana hookiem |
| `ch_curve_full.py` | 2026-12-16 | Pelna krzywa grzewcza CO1 (tryb pogodowy): temp. zewn. wstrzykiwana TPDO2 w3 CAN IO BIG przez kalibracje NTC (raw()), surowe ADC 1000..4095. Wynik doc |
| `ch_curve_probe2.py` | 2026-12-16 | Krzywa pogodowa CO obwod 1: temp zewn. (0x215F, dC) -> CH temp calc (0x22AD). tryb pogodowy 0x2142=1, program 2065 argv. |
| `ch_mixer.py` | 2026-12-16 | Runda 76: mieszacz obiegu CO1 – kiedy pracuje, skad temperatura zasilania. Hook odczytu 0x22B5 (0x2002095E). |
| `chan_sweep.py` | 2026-12-14 | Sweep kanalow TPDO: baza 2500 na wszystkich, jeden word=300; diff parametrow (SDO) i RPDO vs baza. |
| `chan_sweep_buf.py` | 2026-12-16 | Sweep kanalow TPDO z wlaczonym buforem+CWU+solar: baza 2500 na wszystkich, jeden word=300; diff parametrow (SDO) i RPDO vs baza. |
| `crawl_bitmapy.py` | 2026-12-15 | Crawl menu (menucrawl) z hookiem odczytu BitmapData: gdzie (sciezka dotkniec) pojawia sie kazda bitmapa. Uzycie: crawl_bitmapy.py <out.json> <cfg.json |
| `cwu_buf.py` | 2026-12-16 | Runda 72: CWU i bufor skonfigurowane jednoczesnie - ktore wyjscie dostaje pompa CWU, a ktore pompa bufora. |
| `cwu_extra.py` | 2026-12-16 | Runda 80: cyrkulacja CWU (0x374B/0x374C) i antylegionella (0x2297) - weryfikacja dynamiczna |
| `cwu_probe.py` | 2026-12-15 | Odbiornik CWU: zadanie/flaga/temperatura w funkcji temperatury zasobnika (komfort 45, histereza 5). Sweep w dol i w gore. |
| `dead_params.py` | 2026-12-16 | Ktore parametry sa czytane przez logike (poza tabela 0x08021664 / GUI): hook odczytu na RAM kazdego parametru. argv: BT kroki |
| `dose_probe.py` | 2026-12-16 | Stan 5: log BO+0xEE,0xF0,0x276,0x270,0xFA,0x114 i czasow ON/OFF (BO+0x10/+0x30). argv: feederRate(0x2272) flame(1/0) temp |
| `ekrany_bitmapy.py` | 2026-12-15 | Dla widoku (instancja idx0): baseline + kazdy parametr z ekrany_wiazania.json ustawiany na kilka wartosci -> nowe bitmapy (odczyt tablicy BitmapData). |
| `ekrany_doc.py` | 2026-12-15 | Scala /tmp/cr/ekr_*.json (tools/ekrany_zasoby.py) -> docs/ekrany_zasoby.json, docs/EKRANY_ZASOBY.md, zasoby/ekrany/*.png |
| `ekrany_edycje.py` | 2026-12-15 | Po jump-renderze widoku tapuje CAND; gdy tap otwiera okno (nowe teksty bez zmiany widoku) wykonuje edit() (+/-/OK) i zapisuje |
| `ekrany_hooki.py` | 2026-12-15 | Mapuje znane stany GUI (z /tmp/cr/ekr_*.json) na widoki: hooki CODE na konstruktorach widokow i funkcjach goto (docs/ekrany_statyczne.json). |
| `ekrany_menu_koniec.py` | 2026-12-15 | – |
| `ekrany_popupy.py` | 2026-12-15 | Dla instancji (jump) tapuje siatke CAND; raportuje otwarte okna/popupy (nowe teksty) + zmiany parametrow. Zapis: /tmp/cr/o/pop_<idx>.json + png. |
| `ekrany_sciezki.py` | 2026-12-15 | Celowane sciezki: jump do widoku idx0, potem kroki [['tap',x,y],['swipe',n],['run']] z hookiem BitmapData po kazdym kroku. |
| `ekrany_scroll.py` | 2026-12-15 | Jump do widoku, potem kolejne swipe w gore; zapis tekstow na kazdym offsecie az hash FB sie nie zmieni. Uzycie: ekrany_scroll.py <cfgjson> <idx0...> |
| `ekrany_skok.py` | 2026-12-15 | Render ekranu przez bezposrednie wywolanie goto...Impl (r0=FrontendApplication 0x20020784) zamiast sekwencji dotkniec. |
| `ekrany_stany.py` | 2026-12-15 | Jeden boot; dla param pid i listy wartosci -> teksty ekranu (instancja idx). Uzycie: ekrany_stany.py <pid> <idx0> v1,v2,... [pid2=val,...baza] |
| `ekrany_statyczne.py` | 2026-12-15 | Statyczny spis ekranow TouchGFX: instancje makeTransition<View,Presenter,Transition> (asercje 'Presenter/Transition allocation' + MVPApplication.hpp), |
| `ekrany_wiazania.py` | 2026-12-15 | Dla kazdego z 18 widokow (jump-render goto) zbiera ID parametrow czytanych przez GUI w oknie rysowania (hook odczytu RAM parametrow). |
| `ekrany_zasoby.py` | 2026-12-15 | Powiazanie ekranow GUI z zasobami: dla kazdego wezla z docs/menu_tree_<n>.json odtwarza ekran (sciezka dotkniec od main, |
| `exch_probe.py` | 2026-12-16 | Runda 66: czyszczenie wymiennika (obiekt 0x20024650) – kiedy startuje (0x08075DD6), ile trwa (0x3121), jakie wyjscie. |
| `flag_sweep.py` | 2026-12-14 | Sweep flag bloku zdarzen palnika obj+0x1c7..0x1f0: wymusza po kolei kazda =1 (scenariusz zimny kociol), notuje stany/wyjscia. 4 procesy. |
| `flag_sweep2.py` | 2026-12-14 | Sweep flag bloku zdarzen palnika obj+0x1c7..0x1f0: wymusza po kolei kazda =1 (scenariusz zimny kociol), notuje stany/wyjscia. 4 procesy. |
| `flame_run.py` | 2026-12-14 | Rozpalanie z jasnoscia plomienia (Burner brightness 0x2250 vs Brightness threshold 0x226a, debounce 51 probek, detektor @0x08020924). |
| `fuel_probe.py` | 2026-12-16 | Runda 80: rachunek paliwa – ubytek 0x3601, licznik 0x3507/0x2294, zuzycie 0x3710, rezerwa 0x3603 (alarm 50), brak 0x3604 (alarm 51), dosypywanie 0x226 |
| `func_xref.py` | 2026-12-14 | Mapa funkcja -> parametry: sledzenie dynamiczne (hook kodu, wyliczanie adresu efektywnego instrukcji ldr/str). |
| `func_xref2.py` | 2026-12-14 | Rozszerzona mapa funkcja<->parametry: dodatkowe scenariusze (CO aktywne z zimna temp. zewn., CWU, solar, kaskada mistrz). |
| `func_xref2_shared.py` | 2026-12-14 | – |
| `func_xref3.py` | 2026-12-14 | Trzecia runda mapowania funkcja<->parametr: bufor, kaskada (dluzszy czas), alarmy (test wszystkich 0..999 ID). |
| `func_xref4.py` | 2026-12-14 | Czwarta runda mapowania funkcja<->parametr: regulacja O2 (lambda), z symulacja ramek CAN |
| `fuzz_all.py` | 2026-12-14 | Pelny fuzz odbioru: ID 0..0x7FF x wzorce danych -> zmiany RAM (adres, stare, nowe) + ramki TX. Wynik: docs/rx_fuzz.json |
| `fuzz_rx.py` | 2026-12-14 | Fuzz odbioru CAN w emulatorze: dla kazdego ID 11-bit wstrzykuje ramke do dyspozytora 0x08073b80 |
| `gen_esp32_params.py` | 2026-12-14 | Generuje esp32/estyma_gateway/src/params_gen.h z docs/parametry.csv (655 parametrow z rejestru firmware). |
| `gen_funkcje.py` | 2026-12-14 | Generuje docs/FUNKCJE.md z docs/func_param_xref.json (funkcje firmware i parametry ktore czytaja/zapisuja; zrodlo: emulacja, tools/func_xref.py). |
| `gen_konf.py` | 2026-12-16 | – |
| `gen_martwe.py` | 2026-12-16 | – |
| `gen_strings.py` | 2026-12-14 | Katalog napisow ASCII (>=5 znakow, NUL-terminated) z adresami w mapie flash (baza 0x08010000). |
| `grate_rd.py` | 2026-12-16 | – |
| `gui_try.py` | 2026-12-14 | – |
| `gui_try2.py` | 2026-12-14 | – |
| `gui_try3.py` | 2026-12-14 | – |
| `gui_try4.py` | 2026-12-14 | – |
| `gui_try5.py` | 2026-12-14 | – |
| `guisim.py` | 2026-12-14 | Emulacja GUI (TouchGFX) FW2213TK: GUITask w Unicorn, HLE kolejki DMA (blit/fill) i kolejek FreeRTOS; zrzut ramki LTDC do PNG. |
| `hw_thresh.py` | 2026-12-16 | – |
| `ignite_run.py` | 2026-12-14 | Pelny przebieg rozpalania w emulatorze z symulowanym plomieniem (CAN IO BIG 0x4D6 w3: jasnosc = clamp((4420-raw)/10,0..100)). |
| `io_map.py` | 2026-12-14 | Mapowanie wyjsc metoda czarnej skrzynki: wlacz test urzadzenia (parametr *test) i porownaj ostatnie payloady RPDO do modulow. |
| `io_map_par.py` | 2026-12-14 | Rownolegle (4 procesy) mapowanie wyjsc: dla kazdego testu osobny emulator; porownanie zbiorow payloadow RPDO z przebiegiem kontrolnym. |
| `katalog_drzewo.py` | 2026-12-15 | Generuje sekcje 'drzewo menu' do docs/KATALOG_EKRANOW.md z docs/menu_tree_*.json. |
| `klasyfikuj_funkcje.py` | 2026-12-15 | Klasyfikacja funkcji FW2213TK: biblioteka (TouchGFX / FreeRTOS / HAL STM32 / runtime IAR) vs aplikacja Estymy |
| `klasyfikuj_v3.py` | 2026-12-15 | Klasyfikacja v3: propagacja klas na NIEOSIAGALNA / INNE? (bez Ghidry z sygnaturami) – glosowanie po grafie wywolan |
| `klasyfikuj_v4.py` | 2026-12-15 | v4 = v3 + dowody z napisow: (a) funkcje odwolujace sie do sciezek zrodel TouchGFX (assert .hpp: MVPApplication/TypedText/Bitmap/...) -> TOUCHGFX (W); |
| `loss_probe.py` | 2026-12-16 | Runda 78: reakcja palnika i wyjsc na utrate modulu IO BIG oraz na awarie czujnikow w trakcie modulacji (stan 5). |
| `menucrawl.py` | 2026-12-14 | Crawler menu panelu igneoTouch w emulatorze GUI. DFS po ekranach (snapshot/restore), dla kazdego ekranu: taps na siatce, |
| `movwscan.py` | 2026-12-14 | Skan movw/movt: znajduje instrukcje budujace stala z zakresu (lo,hi). Uzycie: movwscan.py lo hi |
| `ntc_cal.py` | 2026-12-14 | Kalibracja: surowe u16 w TPDO2 w0 CAN IO BIG (0x2D6) -> 0x2001 [dC]. |
| `objmap.py` | 2026-12-14 | Mapa obiektow urzadzen CAN z dyspozytora 0x08073b80 (adres obiektu, handler, bajty +8..+0x1b po inicjalizacji w emulatorze). |
| `out_cycle.py` | 2026-12-16 | Weryfikacja mapy wyjsc CAN (PROTOKOL_CAN §7c) w NORMALNYM cyklu pellet: dekoduje ostatnie RPDO 0x256/0x356/0x456/0x201 i porownuje ze stanem palnika i |
| `outtest_force_on.py` | 2026-12-15 | Test wyjsc z wartoscia 2 (= wymuszone ZAL w 3-stanowym wzorcu 0=auto/1=wyl/2=zal) -- wczesniejsze |
| `outtest_gpio.py` | 2026-12-14 | Sledzi zapisy do calej przestrzeni peryferiow APB1/APB2/AHB1/AHB2 (0x40000000-0x50061000) |
| `outtest_idle.py` | 2026-12-14 | Odwrotny eksperyment do outtest_working.py: palnik w stanie 0/6 (wylaczony/bezczynny), |
| `outtest_working.py` | 2026-12-14 | Test wyjsc fizycznych (RPDO) z palnikiem realnie w stanie 2 (praca/modulacja), nie bezczynnym. |
| `paramram.py` | 2026-12-14 | Odczyt wartosci parametrow z RAM emulatora wg docs/parametry.csv |
| `params_full.py` | 2026-12-14 | Pelna ekstrakcja rejestru parametrow: dla kazdego bl AddParam(0x0802143c) odczyt id, adresu RAM, typu, min, max, nazwy. |
| `params_live.py` | 2026-12-14 | Rejestr parametrow z zywego RAM po rozruchu w emulatorze (rejestr @0x20008d84, 0x294 wpisow x 0x2c B, start +8). |
| `pellet_cycle.py` | 2026-12-16 | Sciezka PELLET (Burning type 0, bez zewnetrznego zadania): mode z kotla steruje maszyna stanow. |
| `pid_cap.py` | 2026-12-15 | Odpowiedz regulatora PID mocy na uchyb: po wejsciu w stan 5 trzymamy temperature kotla na stalych poziomach (zadana 65), log co 60 s: PV, rampa+0x24,  |
| `pid_neg.py` | 2026-12-15 | Odpowiedz regulatora PID mocy na uchyb: po wejsciu w stan 5 trzymamy temperature kotla na stalych poziomach (zadana 65), log co 60 s: PV, rampa+0x24,  |
| `pid_probe.py` | 2026-12-15 | Kto czyta/pisze parametry regulatora mocy (Pwr reg Kp/Ki/Kd, 0x20020FF2..0x20021003) w pelnym cyklu palnika. |
| `pid_step.py` | 2026-12-15 | Odpowiedz regulatora PID mocy na uchyb: po wejsciu w stan 5 trzymamy temperature kotla na stalych poziomach (zadana 65), log co 60 s: PV, rampa+0x24,  |
| `pinmap.py` | 2026-12-14 | Mapa pinow: hooki kodu na GPIO_Init (0x08067D70) i GPIO_PinAFConfig (0x08067DF4) podczas bootu+kilku ticków; wynik docs/PINY.md |
| `pokrycie.py` | 2026-12-15 | Pokrycie dynamiczne kodu wg fazy (BOOT / LOGIKA / CAN / GUI): ktore bloki bazowe wykonuja sie w emulatorze. |
| `pokrycie_ekranow.py` | 2026-12-15 | Pokrycie kodu per ekran GUI: dla kazdego unikalnego ekranu (z /tmp/cr/ekr_<drzewo>.json) odtwarza sciezke i zapisuje bloki wykonane |
| `pressure_probe.py` | 2026-12-16 | Runda 74: czujnik cisnienia (0x350D=1) i wezel 0x57 – skala 0x3333, alarm 53, wplyw na palnik; rezerwa paliwa (0x3607). |
| `pump_demand.py` | 2026-12-15 | Kto pisze zadanie pompy (+0x15) w obiektach pomp: lista obiektow z 0x080696D6 i PC zapisow. |
| `pump_probe.py` | 2026-12-15 | Pompy CWU/kociola: stan w funkcji temperatury kotla przy stalym zadaniu CWU (zasobnik zimny). Sweep kotla w gore i w dol. |
| `pump_probe_tmin.py` | 2026-12-15 | Pompy CWU/kociola: stan w funkcji temperatury kotla przy stalym zadaniu CWU (zasobnik zimny). Sweep kotla w gore i w dol. |
| `regparams.py` | 2026-12-14 | Wyciaga rejestracje parametrow: bl 0x0802143c z movw r1,#ID oraz nazwa z literalu (ldr rX,[pc,#i]). |
| `sdo_client.py` | 2026-12-14 | Klient SDO panelu igneoTOUCH (wezel 4): odczyt/zapis parametrow po CAN (0x604 -> 0x584). |
| `sdo_scan.py` | 2026-12-14 | Skan serwera SDO panelu (wezel 4) w emulatorze: odczyt kazdego ID z rejestru + proba zapisu. Wynik: docs/sdo_scan.csv |
| `selector_probe.py` | 2026-12-15 | Kto czyta/zapisuje 0x370A Boiler image selector (RAM 0x20021fa6). |
| `solar_probe.py` | 2026-12-16 | Runda 81: solar - pompa, statusy 0x3120, moc 0x2101, alarmy czujnikow 40-42 |
| `state67_probe.py` | 2026-12-15 | Wymuszenie flag wejscia do stanu 6/7: argv: stan_docelowy_do_zalozenia(1|2|5) offset_flagi(hex) ; po osiagnieciu stanu ustawia BO+offset=1 i loguje st |
| `state_graph.py` | 2026-12-14 | Graf przejsc maszyny stanow palnika: dla kazdego stanu S (0..10) i flagi k (obj+0x1c6..0x1f0) wymusza stan S + flage=1, |
| `structmap.py` | 2026-12-14 | Mapa pol struktury na parametry: python3 tools/structmap.py <id_param_hex> <offset_pola_hex_tego_param> [od] [do] |
| `sweep_probe.py` | 2026-12-16 | Runda 67: tryb kominiarza 0x3750 – zachowanie zadanej, mocy, pomp, czas trwania (pole 0x20021108). |
| `symexec.py` | 2026-12-14 | Mini-interpreter liniowy (z podazaniem za bezwarunkowym b) do odczytu argumentow wywolan. |
| `tekstyUI.py` | 2026-12-14 | Wyciaga tablice tekstow UI (TouchGFX): 8 jezykow x 495 tekstow, tablica wskaznikow @0x080697B8 (UTF-16LE). Zapis docs/TEKSTY_UI.tsv |
| `test_outputs.py` | 2026-12-16 | Testy wyjsc serwisowe: ustaw parametr testu i obserwuj wyjscia. Palnik wylaczony (Boiler on/off=0). |
| `timer_probe.py` | 2026-12-15 | Czasy przejsc stanow palnika (s) w zaleznosci od parametru: argv = PID_dec wartosc [PID_dec wartosc ...]. Zadanie 10655=1 trzymane, plomien 3000. |
| `tpdo_inject.py` | 2026-12-14 | Wstrzykiwanie symulowanych TPDO/heartbeat modulow i obserwacja RPDO (4 procesy). |
| `tx_profile.py` | 2026-12-14 | Profil okresowych ramek TX panelu: symulacja EstymaTask przez N ms; wynik docs/tx_profile.md |
| `tx_profile2.py` | 2026-12-14 | Profil okresowych ramek TX panelu PRZY OBECNOSCI modulow (heartbeat + TPDO1-4 ze wszystkich |
| `verify_crc.py` | 2026-12-14 | Weryfikacja trailera: STM32 HW CRC (poly 0x04C11DB7, init 0xFFFFFFFF, slowa LE, bez odbicia) |
| `vt_probe.py` | 2026-12-15 | – |
| `wyciagnij_bitmapy.py` | 2026-12-15 | Eksport bitmap TouchGFX z FW2213TK: tablica BitmapData @0x08064450 (188 wpisow x 20 B): |
| `wyciagnij_fonty.py` | 2026-12-15 | Eksport fontow TouchGFX (ConstFont) z FW2213TK. |
| `xref_find.py` | 2026-12-14 | Generyczny skan: wszystkie bl/blx do podanych adresow docelowych, z adresem wywolania |

## Dodane po indeksie (rundy 86–87)
| skrypt | runda | opis |
|---|---|---|
| `fuelstore_probe.py` | 86 | Dodatkowy magazyn paliwa: cykl silników, czujnik pełnego 0x7F, alarm 150 |
| `doc_consistency.py` | 87 | Wartości `0xNNNN = V` w dokumentach vs parametry.csv / presety 10 i 180 |
| `static_access.py` | 87/88 | Statyczne śledzenie rejestrów (arg+offset, literał, tail call) → dostępy ldr/str; moduł dla static_this. v2 (r.88): przepływ danych po CFG (b/bcc/cbz/tbb/tbh, bloki IT z warunkowymi mov/add i stanem krawędzi skoku po IT, scalenie = część wspólna). Nie widzi adresów liczonych w pętli/indeksie (tablice) |
| `static_this.py` | 87 | Mapa funkcja → obiekt this (ziarno: planista + vtable, propagacja przez bl/b) → `docs/static_param_access.json` |
| `burnoff_probe.py` | 87 | Stan 6 Wygaszanie z gaśnięciem płomienia, weryfikacja 0x226B |
| `hall_probe.py` | 87 | 0x299D HALL Activated: regulacja obrotów dmuchawy i alarm 201 |
| `verify_dyn.py` | 96 | Sprawdzenie treści opisów: palnik, kocioł, pompy, CWU, CO, alarmy |
| `verify_dyn2.py` | 97 | Sprawdzenie treści opisów: mieszacze, bufor, solar, kaskada, drewno. Nie zakładać szerokiego `UC_HOOK_MEM_WRITE` na polach palnika (psuje blok IT) |
| `verify_dyn3.py` | 98 | Sprawdzenie treści opisów: ramki nadawane przez panel, kocioł podrzędny, rzadkie alarmy, harmonogramy (podstawiany RTC), czyszczenie, magazyn paliwa |
| `verify_dyn4.py` | 99 | Sprawdzenie treści opisów: warianty modułów od startu, węzeł 0x57, Wi-Fi, bramka nadawania wykonana naprawdę, korekta pokojowa, 0x22F9, alarmy 1/36/201/250, cisza rusztu |
| `variant_map.py` | 99 | Mapa wejść/wyjść dla wariantów 0x3500/0x3502/0x350B; `start(cfg)` daje świat z konfiguracją od startu |

**Zasada (runda 87):** zanim uznasz parametr za nieczytany, sprawdź `docs/static_param_access.json` – hooki dynamiczne nie widzą nieodwiedzonych gałęzi.
