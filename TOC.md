# TOC – pełny spis treści repozytorium ESTYMA_RE (z adnotacjami)

Generowany: `python3 tools/gen_toc.py` (po każdej zmianie plików – uruchomić i zacommitować).
Zasada: **najpierw ten plik**, potem konkretny dokument/sekcja; nie przeszukiwać repo w ciemno.
Graf kodu i dekompilacji: `graphify-out/` (patrz „Graphify” na końcu).

## 0. Od czego zacząć

| Pytanie | Gdzie |
|---|---|
| Jak działa sterownik (do zamiennika)? | `docs/SPECYFIKACJA_ZAMIENNIKA.md`, `docs/PSEUDOKOD_STEROWNIKA.md` |
| Co jest pewne, co obalone, co otwarte? | `docs/AUDYT_SPOJNOSCI.md`, SPEC §10 |
| Dowód / adres dla twierdzenia | `docs/LOGIKA_PALNIKA.md` (dziennik rund), `docs/dekompilacja/FW2213TK_ghidra.c` |
| Parametr: nazwa, zakres, RAM | `docs/parametry.csv`, `docs/PARAMETRY.md`; kto czyta: `docs/static_param_access.json` |
| Alarm: warunek i reakcja | `docs/ALARMY.md` |
| Ramki CAN, wejścia/wyjścia | `docs/PROTOKOL_CAN.md` |
| Realny kocioł użytkownika | `docs/kociol_real/` |
| Menu / ekrany / widgety | `docs/zewnetrzne_teklapellet/ui_model/`, `docs/KATALOG_EKRANOW.md` |
| Emulator i harnessy | `tools/README.md`; rdzeń `tools/emu.py`, `tools/sched.py`, `tools/fwlib.py` |
| Kto woła funkcję firmware | `graphify callers <nazwa>` / `callees` (nazwy z `docs/nazwy_funkcji.tsv`) |

## 1. Dokumenty – spis sekcji

### `docs/SPECYFIKACJA_ZAMIENNIKA.md`
**ŹRÓDŁO PRAWDY nr 1** – zwarta specyfikacja algorytmów zamiennika (wartości, progi, stany) — 151 linii
- [1. Architektura](docs/SPECYFIKACJA_ZAMIENNIKA.md#1-architektura)
- [2. Decyzja kotła: `mode` [W]](docs/SPECYFIKACJA_ZAMIENNIKA.md#2-decyzja-kotła-mode-w)
- [3. Maszyna stanów palnika [W]](docs/SPECYFIKACJA_ZAMIENNIKA.md#3-maszyna-stanów-palnika-w)
  - [3a. Pellet (typ 0)](docs/SPECYFIKACJA_ZAMIENNIKA.md#3a-pellet-typ-0)
  - [3b. Drewno (typ 1) [W emulacja, runda 97]](docs/SPECYFIKACJA_ZAMIENNIKA.md#3b-drewno-typ-1-w-emulacja-runda-97)
  - [3c. Drewno→pellet (typ 2)](docs/SPECYFIKACJA_ZAMIENNIKA.md#3c-drewnopellet-typ-2)
- [4. Regulator mocy PID (pellet, stan 5) [W]](docs/SPECYFIKACJA_ZAMIENNIKA.md#4-regulator-mocy-pid-pellet-stan-5-w)
- [5. Dozowanie paliwa (stan 5) [W]](docs/SPECYFIKACJA_ZAMIENNIKA.md#5-dozowanie-paliwa-stan-5-w)
- [6. Dmuchawa w modulacji [W]](docs/SPECYFIKACJA_ZAMIENNIKA.md#6-dmuchawa-w-modulacji-w)
- [7. Pompy [W]](docs/SPECYFIKACJA_ZAMIENNIKA.md#7-pompy-w)
- [8. Obwody CO [W] (runda 75)](docs/SPECYFIKACJA_ZAMIENNIKA.md#8-obwody-co-w-runda-75)
- [8a. Bufor i zadana kotła [W]](docs/SPECYFIKACJA_ZAMIENNIKA.md#8a-bufor-i-zadana-kotła-w)
- [8b. CWU – progi [W]](docs/SPECYFIKACJA_ZAMIENNIKA.md#8b-cwu--progi-w)
- [8c. Funkcje dodatkowe (rundy 65–68) [W]](docs/SPECYFIKACJA_ZAMIENNIKA.md#8c-funkcje-dodatkowe-rundy-6568-w)
- [8e. Solar [W] (runda 81)](docs/SPECYFIKACJA_ZAMIENNIKA.md#8e-solar-w-runda-81)
- [8d. Paliwo i utrata modułów [W] (rundy 78–79)](docs/SPECYFIKACJA_ZAMIENNIKA.md#8d-paliwo-i-utrata-modułów-w-rundy-7879)
- [8f. Dodatkowy magazyn paliwa (0x3525) [W] (runda 86)](docs/SPECYFIKACJA_ZAMIENNIKA.md#8f-dodatkowy-magazyn-paliwa-0x3525-w-runda-86)
- [9. Alarmy kluczowe [W]](docs/SPECYFIKACJA_ZAMIENNIKA.md#9-alarmy-kluczowe-w)
- [9a. Wyjścia fizyczne (CAN IO BIG, węzeł 0x56) [W]](docs/SPECYFIKACJA_ZAMIENNIKA.md#9a-wyjścia-fizyczne-can-io-big-węzeł-0x56-w)
- [10. Otwarte](docs/SPECYFIKACJA_ZAMIENNIKA.md#10-otwarte)
- [11. Wartości zestawu 180 dla funkcji dodatkowych](docs/SPECYFIKACJA_ZAMIENNIKA.md#11-wartości-zestawu-180-dla-funkcji-dodatkowych)

### `docs/PSEUDOKOD_STEROWNIKA.md`
**ŹRÓDŁO PRAWDY nr 2** – pseudokod całości w kolejności pętli 10 Hz — 479 linii
- [0. Architektura czasowa [W]](docs/PSEUDOKOD_STEROWNIKA.md#0-architektura-czasowa-w)
  - [0a. Kolejność jednego przebiegu [W, emulacja: hak na 0x080247EC, konfiguracja CO2+CWU+bufor+solar]](docs/PSEUDOKOD_STEROWNIKA.md#0a-kolejność-jednego-przebiegu-w-emulacja-hak-na-0x080247ec-konfiguracja-co2cwubuforsolar)
- [1. Wejścia [W]](docs/PSEUDOKOD_STEROWNIKA.md#1-wejścia-w)
- [2. Kocioł – decyzja `mode` dla palnika [W] (`0x08068A68`, co przebieg = 100 ms [W emulacja, r.96]; czujniki temperatury odświeżają się co 1 s)](docs/PSEUDOKOD_STEROWNIKA.md#2-kocioł--decyzja-mode-dla-palnika-w-0x08068a68-co-przebieg--100-ms-w-emulacja-r96-czujniki-temperatury-odświeżają-się-co-1-s)
  - [2.1 Zadana kotła](docs/PSEUDOKOD_STEROWNIKA.md#21-zadana-kotła)
- [3. Palnik – maszyna stanów [W] (`0x08062B0C`, BO = 0x20020C4C)](docs/PSEUDOKOD_STEROWNIKA.md#3-palnik--maszyna-stanów-w-0x08062b0c-bo--0x20020c4c)
- [4. Regulator mocy [W] (`0x0806926C`, co 60 s w stanie 5)](docs/PSEUDOKOD_STEROWNIKA.md#4-regulator-mocy-w-0x0806926c-co-60-s-w-stanie-5)
- [5. Dozowanie paliwa [W] (stan 5)](docs/PSEUDOKOD_STEROWNIKA.md#5-dozowanie-paliwa-w-stan-5)
- [6. Dmuchawa [W]](docs/PSEUDOKOD_STEROWNIKA.md#6-dmuchawa-w)
  - [Regulacja lambda (korekta dmuchawy, `0x3605`) [W kod, runda 90]](docs/PSEUDOKOD_STEROWNIKA.md#regulacja-lambda-korekta-dmuchawy-0x3605-w-kod-runda-90)
  - [Uzupełnienia palnika/kotła (runda 91) [W kod, o ile nie zaznaczono]](docs/PSEUDOKOD_STEROWNIKA.md#uzupełnienia-palnikakotła-runda-91-w-kod-o-ile-nie-zaznaczono)
- [7. Pompy i mieszacze – sterowniki generyczne [W]](docs/PSEUDOKOD_STEROWNIKA.md#7-pompy-i-mieszacze--sterowniki-generyczne-w)
- [8. Obieg CO n (n = 0..3) [W] (`0x0806E3C4`, obj 0x200208EC + 0xD8·n)](docs/PSEUDOKOD_STEROWNIKA.md#8-obieg-co-n-n--03-w-0x0806e3c4-obj-0x200208ec--0xd8n)
  - [8.1 Temperatura zewnętrzna i lato (`0x0806EA62`)](docs/PSEUDOKOD_STEROWNIKA.md#81-temperatura-zewnętrzna-i-lato-0x0806ea62)
- [9. CWU [W] (`0x08071D38`, obj 0x20022148)](docs/PSEUDOKOD_STEROWNIKA.md#9-cwu-w-0x08071d38-obj-0x20022148)
- [10. Solar [W] (`0x08073798`, wymaga 0x2108 i modułu 0x45)](docs/PSEUDOKOD_STEROWNIKA.md#10-solar-w-0x08073798-wymaga-0x2108-i-modułu-0x45)
- [11. Bufor [W] (`0x080264F4`, obj 0x20022090, wymaga modułu 0x45)](docs/PSEUDOKOD_STEROWNIKA.md#11-bufor-w-0x080264f4-obj-0x20022090-wymaga-modułu-0x45)
- [12. Kaskada, czyszczenie, ciśnienie [W]](docs/PSEUDOKOD_STEROWNIKA.md#12-kaskada-czyszczenie-ciśnienie-w)
- [13. Paliwo [W] (`0x08064104`, obj 0x20022300)](docs/PSEUDOKOD_STEROWNIKA.md#13-paliwo-w-0x08064104-obj-0x20022300)
  - [13.1 Dodatkowy magazyn paliwa (0x3525 = 1) [W, runda 86]](docs/PSEUDOKOD_STEROWNIKA.md#131-dodatkowy-magazyn-paliwa-0x3525--1-w-runda-86)
- [14. Alarmy [W] (`0x08025198` zgłoś, `0x08025104` kasuj, `0x0802516C` test)](docs/PSEUDOKOD_STEROWNIKA.md#14-alarmy-w-0x08025198-zgłoś-0x08025104-kasuj-0x0802516c-test)
- [15. Wyjścia [W] (RPDO do modułów; moduł IO BIG to „głupie” I/O)](docs/PSEUDOKOD_STEROWNIKA.md#15-wyjścia-w-rpdo-do-modułów-moduł-io-big-to-głupie-io)
- [16. Szkielet zamiennika (kolejność wywołań co 100 ms)](docs/PSEUDOKOD_STEROWNIKA.md#16-szkielet-zamiennika-kolejność-wywołań-co-100-ms)
- [17. Uzupełnienia luk parametrów (runda 92)](docs/PSEUDOKOD_STEROWNIKA.md#17-uzupełnienia-luk-parametrów-runda-92)

### `docs/AUDYT_SPOJNOSCI.md`
**audyt sprzeczności (r.89)**: rozstrzygnięcia, tezy obalone w LOGIKA, otwarte — 162 linii
- [A. Sprzeczności rozstrzygnięte i poprawione w SPEC/PSEUDO](docs/AUDYT_SPOJNOSCI.md#a-sprzeczności-rozstrzygnięte-i-poprawione-w-specpseudo)
- [B. Tezy obalone w LOGIKA (dziennik), nie korzystać](docs/AUDYT_SPOJNOSCI.md#b-tezy-obalone-w-logika-dziennik-nie-korzystać)
- [C. Otwarte kwestie z pierwszego audytu – domknięte kodem (runda 89b)](docs/AUDYT_SPOJNOSCI.md#c-otwarte-kwestie-z-pierwszego-audytu--domknięte-kodem-runda-89b)
- [D. Sprawdzone, bez sprzeczności](docs/AUDYT_SPOJNOSCI.md#d-sprawdzone-bez-sprzeczności)
- [Runda 92 – luki parametrów](docs/AUDYT_SPOJNOSCI.md#runda-92--luki-parametrów)
- [Runda 93 – korekta rundy 92](docs/AUDYT_SPOJNOSCI.md#runda-93--korekta-rundy-92)
- [Runda 94 – automat RE](docs/AUDYT_SPOJNOSCI.md#runda-94--automat-re)
- [Runda 95 – domknięcie spisu funkcji](docs/AUDYT_SPOJNOSCI.md#runda-95--domknięcie-spisu-funkcji)
- [Runda 96 – sprawdzenie treści opisów w emulatorze](docs/AUDYT_SPOJNOSCI.md#runda-96--sprawdzenie-treści-opisów-w-emulatorze)
- [Runda 97 – mieszacze, bufor, solar, kaskada, drewno](docs/AUDYT_SPOJNOSCI.md#runda-97--mieszacze-bufor-solar-kaskada-drewno)
- [Runda 98 – ramki CAN, rzadkie alarmy, harmonogramy, czyszczenie, magazyn, kocioł podrzędny](docs/AUDYT_SPOJNOSCI.md#runda-98--ramki-can-rzadkie-alarmy-harmonogramy-czyszczenie-magazyn-kocioł-podrzędny)
- [Runda 99 – domknięcie spraw możliwych bez sprzętu](docs/AUDYT_SPOJNOSCI.md#runda-99--domknięcie-spraw-możliwych-bez-sprzętu)

### `docs/ALARMY.md`
alarmy: tabela zbiorcza 72 kodów (warunek, czas, kasowanie, reakcja, adres) — 173 linii
- [Weryfikacja progów w kodzie (runda 9) – [W] = zgodne z kodem](docs/ALARMY.md#weryfikacja-progów-w-kodzie-runda-9--w--zgodne-z-kodem)
- [Weryfikacja dynamiczna alarmów (`tools/alarm_dyn.py`, runda 21)](docs/ALARMY.md#weryfikacja-dynamiczna-alarmów-toolsalarm_dynpy-runda-21)
  - [Alarmy czujników: 36 (temp. zewnętrzna), 250, 40–43 (solary) – analiza statyczna (runda 21)](docs/ALARMY.md#alarmy-czujników-36-temp-zewnętrzna-250-4043-solary--analiza-statyczna-runda-21)
  - [Alarmy 50 „Rezerwa paliwa” i 51 „Brak paliwa” (`0x08064162`, `0x08064146`) – runda 21](docs/ALARMY.md#alarmy-50-rezerwa-paliwa-i-51-brak-paliwa-0x08064162-0x08064146--runda-21)
  - [Alarmy 150, 151 (magazyn paliwa) i 115, 123 (moduły) – runda 22](docs/ALARMY.md#alarmy-150-151-magazyn-paliwa-i-115-123-moduły--runda-22)
- [Tabela zbiorcza wszystkich alarmów (runda 82)](docs/ALARMY.md#tabela-zbiorcza-wszystkich-alarmów-runda-82)

### `docs/ANALIZA_FUNKCJI.md`
pseudokod odtworzony: krzywa grzewcza CO, biblioteka pomocnicza — 614 linii
- [Biblioteka pomocnicza](docs/ANALIZA_FUNKCJI.md#biblioteka-pomocnicza)
- [Obieg CO (grzewczy) – `0x0806E3C4` (obiekt per obieg; wywoływany co tick zadania)](docs/ANALIZA_FUNKCJI.md#obieg-co-grzewczy--0x0806e3c4-obiekt-per-obieg-wywoływany-co-tick-zadania)
- [Funkcja pokojowa – `0x0806E834` (odczyt czujników temperatury pokojowej)](docs/ANALIZA_FUNKCJI.md#funkcja-pokojowa--0x0806e834-odczyt-czujników-temperatury-pokojowej)
- [Pass Ghidra #2 – sterowniki wyjść siłowych (pompy/mieszacze) (pewność: S, z dekompilacji, bez weryfikacji sprzętowej)](docs/ANALIZA_FUNKCJI.md#pass-ghidra-2--sterowniki-wyjść-siłowych-pompymieszacze-pewność-s-z-dekompilacji-bez-weryfikacji-sprzętowej)
- [Pass Ghidra #2 – obieg CWU (pewność: S)](docs/ANALIZA_FUNKCJI.md#pass-ghidra-2--obieg-cwu-pewność-s)
- [Pass Ghidra #2 – obieg solarny `0x08073798` (pewność: S)](docs/ANALIZA_FUNKCJI.md#pass-ghidra-2--obieg-solarny-0x08073798-pewność-s)
- [Korekta: mechanizm alarmów (pewność: S)](docs/ANALIZA_FUNKCJI.md#korekta-mechanizm-alarmów-pewność-s)
- [Pass Ghidra #2 – `boiler_main_tick 0x08068A68` (struktura kotła, ~100 ms) (pewność: S)](docs/ANALIZA_FUNKCJI.md#pass-ghidra-2--boiler_main_tick-0x08068a68-struktura-kotła-100-ms-pewność-s)
- [Pass Ghidra #2 – agregator źródeł/kaskady `boiler+0x8` (pewność: S)](docs/ANALIZA_FUNKCJI.md#pass-ghidra-2--agregator-źródełkaskady-boiler0x8-pewność-s)
- [Pass Ghidra #2 – regulator kaskady (pewność: S) – namierzony dzięki rozszerzonemu func_xref (scenariusz `cascade_master`)](docs/ANALIZA_FUNKCJI.md#pass-ghidra-2--regulator-kaskady-pewność-s--namierzony-dzięki-rozszerzonemu-func_xref-scenariusz-cascade_master)
- [Pass Ghidra #2 – dyspozytor kaskady `FUN_080204A4` (co 1 s) (pewność: S)](docs/ANALIZA_FUNKCJI.md#pass-ghidra-2--dyspozytor-kaskady-fun_080204a4-co-1-s-pewność-s)
- [Pass Ghidra #2 – klasyfikacja alarmów `FUN_0802503C` (pewność: S)](docs/ANALIZA_FUNKCJI.md#pass-ghidra-2--klasyfikacja-alarmów-fun_0802503c-pewność-s)
- [Pass Ghidra #2 – centralny agregator zapotrzebowania na ciepło `FUN_080267C6` (pewność: S)](docs/ANALIZA_FUNKCJI.md#pass-ghidra-2--centralny-agregator-zapotrzebowania-na-ciepło-fun_080267c6-pewność-s)
- [Pass Ghidra #2 – harmonogram tygodniowy `schedule_active 0x08069714` (pewność: S)](docs/ANALIZA_FUNKCJI.md#pass-ghidra-2--harmonogram-tygodniowy-schedule_active-0x08069714-pewność-s)
- [Pass Ghidra #2 – licznik wydajności podajnika/paliwa `FUN_08063D44`/`FUN_08063DD8` (pewność: S)](docs/ANALIZA_FUNKCJI.md#pass-ghidra-2--licznik-wydajności-podajnikapaliwa-fun_08063d44fun_08063dd8-pewność-s)
- [Pass Ghidra #2 – odbiór danych z modułu Lambda `FUN_08073E10` (pewność: S)](docs/ANALIZA_FUNKCJI.md#pass-ghidra-2--odbiór-danych-z-modułu-lambda-fun_08073e10-pewność-s)
- [Pass Ghidra #2 – mapa ID alarmów: miejsca wywołania `alarm_raise`/`alarm_deactivate`/`alarm_test` (pewność: S)](docs/ANALIZA_FUNKCJI.md#pass-ghidra-2--mapa-id-alarmów-miejsca-wywołania-alarm_raisealarm_deactivatealarm_test-pewność-s)
  - [Dynamiczne ID (nie-literałowe) — `FUN_0806e834`](docs/ANALIZA_FUNKCJI.md#dynamiczne-id-nie-literałowe--fun_0806e834)
  - [Próba dynamicznego dopasowania ID→nazwa (ekran "Historia alarmów") — NIEUDANA, udokumentowana jako otwarty wątek](docs/ANALIZA_FUNKCJI.md#próba-dynamicznego-dopasowania-idnazwa-ekran-historia-alarmów--nieudana-udokumentowana-jako-otwarty-wątek)
- [Pass Ghidra #2 – regulacja obwodu bufora (zasobnika ciepła) `FUN_080264f4`/`FUN_080266b8` (pewność: S)](docs/ANALIZA_FUNKCJI.md#pass-ghidra-2--regulacja-obwodu-bufora-zasobnika-ciepła-fun_080264f4fun_080266b8-pewność-s)
  - [Doprecyzowanie semantyki tablicy `obiekt+0x8` ("multi-source/door")](docs/ANALIZA_FUNKCJI.md#doprecyzowanie-semantyki-tablicy-obiekt0x8-multi-sourcedoor)
- [Pass Ghidra #2 – magazyn paliwa zewnętrzny (fuel storage), sterowniki silników `FUN_080756d4`/`FUN_080756ee` (pewność: S)](docs/ANALIZA_FUNKCJI.md#pass-ghidra-2--magazyn-paliwa-zewnętrzny-fuel-storage-sterowniki-silników-fun_080756d4fun_080756ee-pewność-s)
- [Pass Ghidra #2 – korekta: `FUN_08073d38` to generyczny watchdog komunikacji modułu (nie tylko solar) (pewność: S)](docs/ANALIZA_FUNKCJI.md#pass-ghidra-2--korekta-fun_08073d38-to-generyczny-watchdog-komunikacji-modułu-nie-tylko-solar-pewność-s)
- [Pass Ghidra #2 – potwierdzenie 4 instancji obwodu CH (CH1-4) wprost z adresów RAM (pewność: W)](docs/ANALIZA_FUNKCJI.md#pass-ghidra-2--potwierdzenie-4-instancji-obwodu-ch-ch1-4-wprost-z-adresów-ram-pewność-w)
- [Pass Ghidra #2 – potwierdzenie dynamiczne `ch_circuit_control 0x0806e3c4` (pewność: W)](docs/ANALIZA_FUNKCJI.md#pass-ghidra-2--potwierdzenie-dynamiczne-ch_circuit_control-0x0806e3c4-pewność-w)
- [Pass Ghidra #2 – centralny resolver obecności podsystemów `FUN_0802837c` (pewność: S)](docs/ANALIZA_FUNKCJI.md#pass-ghidra-2--centralny-resolver-obecności-podsystemów-fun_0802837c-pewność-s)
- [Pass Ghidra #2 – potwierdzenie: resolver `FUN_0802837c` bramkuje tiki obiegów (pewność: W)](docs/ANALIZA_FUNKCJI.md#pass-ghidra-2--potwierdzenie-resolver-fun_0802837c-bramkuje-tiki-obiegów-pewność-w)
- [Pass Ghidra #2 – test wyjść (Out Test) vs RPDO: wynik negatywny, ale czysty i rozstrzygający (pewność: S)](docs/ANALIZA_FUNKCJI.md#pass-ghidra-2--test-wyjść-out-test-vs-rpdo-wynik-negatywny-ale-czysty-i-rozstrzygający-pewność-s)
- [Pass Ghidra #2 – test wyjść vs RPDO: wynik negatywny potwierdzony też w stanie bezczynnym (pewność: S)](docs/ANALIZA_FUNKCJI.md#pass-ghidra-2--test-wyjść-vs-rpdo-wynik-negatywny-potwierdzony-też-w-stanie-bezczynnym-pewność-s)
- [Pass Ghidra #2 – pierwsze potwierdzenie fizycznego wyjścia: dmuchawa = PWM na TIM2 CH1 (0x40000034) (pewność: W)](docs/ANALIZA_FUNKCJI.md#pass-ghidra-2--pierwsze-potwierdzenie-fizycznego-wyjścia-dmuchawa--pwm-na-tim2-ch1-0x40000034-pewność-w)
- [Pass Ghidra #2 – rozszerzony test peryferiów (+GPIO): nadal tylko TIM2_CCR1 (pewność: S)](docs/ANALIZA_FUNKCJI.md#pass-ghidra-2--rozszerzony-test-peryferiów-gpio-nadal-tylko-tim2_ccr1-pewność-s)
- [Pass Ghidra #2 – pełnozakresowy test peryferiów (APB/AHB + bit-band): zamknięcie rundy (pewność: W – metoda; S – wniosek)](docs/ANALIZA_FUNKCJI.md#pass-ghidra-2--pełnozakresowy-test-peryferiów-apbahb--bit-band-zamknięcie-rundy-pewność-w--metoda-s--wniosek)
- [Pass Ghidra #2 – rozstrzygnięcie: `8453 "Heating configuration"` = liczba aktywnych obwodów CO (1-4), nie zwykły on/off (pewność: W)](docs/ANALIZA_FUNKCJI.md#pass-ghidra-2--rozstrzygnięcie-8453-heating-configuration--liczba-aktywnych-obwodów-co-1-4-nie-zwykły-onoff-pewność-w)
- [Pass Ghidra #2 – FUN_08020640: NIE jest ścieżką zapisu wyjścia fizycznego (negatyw)](docs/ANALIZA_FUNKCJI.md#pass-ghidra-2--fun_08020640-nie-jest-ścieżką-zapisu-wyjścia-fizycznego-negatyw)
- [Pass Ghidra #2 – Retry ID alarmu -> nazwa: potwierdzony negatyw (inna kolejność też nic nie zmienia)](docs/ANALIZA_FUNKCJI.md#pass-ghidra-2--retry-id-alarmu---nazwa-potwierdzony-negatyw-inna-kolejność-też-nic-nie-zmienia)
- [Pass Ghidra #2 – Scrollowane crawl-y BUFFER/CASCADE: porzucone (zbyt wolne, nie trafiły w gałąź)](docs/ANALIZA_FUNKCJI.md#pass-ghidra-2--scrollowane-crawl-y-buffercascade-porzucone-zbyt-wolne-nie-trafiły-w-gałąź)
- [Pass Ghidra #2 – Weryfikacja: ekrany BUFFER/CASCADE/HEATING-2/SOLAR NIE wymagają przewijania](docs/ANALIZA_FUNKCJI.md#pass-ghidra-2--weryfikacja-ekrany-buffercascadeheating-2solar-nie-wymagają-przewijania)
- [Pass Ghidra #2 – `13573` (czujnik temp. zewn.) i `13830` (IN17 config): negatyw, brak nowych ekranów](docs/ANALIZA_FUNKCJI.md#pass-ghidra-2--13573-czujnik-temp-zewn-i-13830-in17-config-negatyw-brak-nowych-ekranów)
- [Pass Ghidra #2 – `13569`/`8194`/`8212`: negatyw (bez nowych ekranów)](docs/ANALIZA_FUNKCJI.md#pass-ghidra-2--1356981948212-negatyw-bez-nowych-ekranów)
- [Pass Ghidra #2 – Próba dynamicznego namierzenia instancji obiektu "historii" (vtable 0x80a43dc): negatyw](docs/ANALIZA_FUNKCJI.md#pass-ghidra-2--próba-dynamicznego-namierzenia-instancji-obiektu-historii-vtable-0x80a43dc-negatyw)
- [Pass Ghidra #2 – uzupełnienie: dekodowanie domyślnej maski harmonogramu CO/CWU](docs/ANALIZA_FUNKCJI.md#pass-ghidra-2--uzupełnienie-dekodowanie-domyślnej-maski-harmonogramu-cocwu)
- [Pass Ghidra #2 – VideRoom PIN: ekran niedostępny bez symulacji wykrycia modułu (CAN)](docs/ANALIZA_FUNKCJI.md#pass-ghidra-2--videroom-pin-ekran-niedostępny-bez-symulacji-wykrycia-modułu-can)
- [Pass Ghidra #2 – sprostowanie: "ekran VideRoom PIN" to po prostu linia na ekranie INFO (bez detekcji modułu)](docs/ANALIZA_FUNKCJI.md#pass-ghidra-2--sprostowanie-ekran-videroom-pin-to-po-prostu-linia-na-ekranie-info-bez-detekcji-modułu)

### `docs/DRZEWO_PARAMETROW.md`
Drzewo parametrów wg funkcji (wszystkie PID-y) — 734 linii
- [CO/obiegi (205 PID, w tym RW: 143)](docs/DRZEWO_PARAMETROW.md#coobiegi-205-pid-w-tym-rw-143)
- [Inne (121 PID, w tym RW: 66)](docs/DRZEWO_PARAMETROW.md#inne-121-pid-w-tym-rw-66)
- [Palnik/dmuchawa/rozpalanie (86 PID, w tym RW: 51)](docs/DRZEWO_PARAMETROW.md#palnikdmuchawarozpalanie-86-pid-w-tym-rw-51)
- [Harmonogramy (52 PID, w tym RW: 8)](docs/DRZEWO_PARAMETROW.md#harmonogramy-52-pid-w-tym-rw-8)
- [Kocioł (37 PID, w tym RW: 23)](docs/DRZEWO_PARAMETROW.md#kocioł-37-pid-w-tym-rw-23)
- [CWU (28 PID, w tym RW: 23)](docs/DRZEWO_PARAMETROW.md#cwu-28-pid-w-tym-rw-23)
- [Magazyn paliwa (28 PID, w tym RW: 21)](docs/DRZEWO_PARAMETROW.md#magazyn-paliwa-28-pid-w-tym-rw-21)
- [Alarmy (24 PID, w tym RW: 22)](docs/DRZEWO_PARAMETROW.md#alarmy-24-pid-w-tym-rw-22)
- [Solar (17 PID, w tym RW: 9)](docs/DRZEWO_PARAMETROW.md#solar-17-pid-w-tym-rw-9)
- [Bufor (14 PID, w tym RW: 6)](docs/DRZEWO_PARAMETROW.md#bufor-14-pid-w-tym-rw-6)
- [Kaskada (13 PID, w tym RW: 10)](docs/DRZEWO_PARAMETROW.md#kaskada-13-pid-w-tym-rw-10)
- [Temperatura zewn./czujniki (12 PID, w tym RW: 6)](docs/DRZEWO_PARAMETROW.md#temperatura-zewnczujniki-12-pid-w-tym-rw-6)
- [Sieć/Internet/WiFi (8 PID, w tym RW: 6)](docs/DRZEWO_PARAMETROW.md#siećinternetwifi-8-pid-w-tym-rw-6)
- [Ekran/system (6 PID, w tym RW: 5)](docs/DRZEWO_PARAMETROW.md#ekransystem-6-pid-w-tym-rw-5)
- [Pompy (4 PID, w tym RW: 4)](docs/DRZEWO_PARAMETROW.md#pompy-4-pid-w-tym-rw-4)

### `docs/DRZEWO_USTAWIEN.md`
Drzewo ustawień i powiązanie ekranów z parametrami (PID) — 333 linii
- [Widok 1 – Ekran główny (kafle: Ogrzewanie 1/2, CWU, Kocioł; pasek dolny) (`0x803bdf0`)](docs/DRZEWO_USTAWIEN.md#widok-1--ekran-główny-kafle-ogrzewanie-12-cwu-kocioł-pasek-dolny-0x803bdf0)
- [Widok 2 – MENU (lista; pozycje warunkowe) (`0x804bf7c`)](docs/DRZEWO_USTAWIEN.md#widok-2--menu-lista-pozycje-warunkowe-0x804bf7c)
- [Widok 5 – KOCIOŁ (ciśnienie, energia, T. powrotu) (`0x804c33e`)](docs/DRZEWO_USTAWIEN.md#widok-5--kocioł-ciśnienie-energia-t-powrotu-0x804c33e)
- [Widok 8 – PALNIK (jasność, obroty, T. palnika) (`0x804cce0`)](docs/DRZEWO_USTAWIEN.md#widok-8--palnik-jasność-obroty-t-palnika-0x804cce0)
- [Widok 11 – Ogrzewanie/CWU – tryb (A) (`0x804d19c`)](docs/DRZEWO_USTAWIEN.md#widok-11--ogrzewaniecwu--tryb-a-0x804d19c)
- [Widok 14 – Ogrzewanie/CWU – tryb (B) (`0x804d5d0`)](docs/DRZEWO_USTAWIEN.md#widok-14--ogrzewaniecwu--tryb-b-0x804d5d0)
- [Widok 17 – INTERNET (zmiany zdalne, WiFi) (`0x804d8a0`)](docs/DRZEWO_USTAWIEN.md#widok-17--internet-zmiany-zdalne-wifi-0x804d8a0)
- [Widok 19 – BUFOR (`0x804de50`)](docs/DRZEWO_USTAWIEN.md#widok-19--bufor-0x804de50)
- [Widok 22 – SOLARY (`0x804e020`)](docs/DRZEWO_USTAWIEN.md#widok-22--solary-0x804e020)
- [Widok 24 – MAGAZYN PALIWA (`0x804e1bc`)](docs/DRZEWO_USTAWIEN.md#widok-24--magazyn-paliwa-0x804e1bc)
- [Widok 26 – KASKADA (`0x804e34c`)](docs/DRZEWO_USTAWIEN.md#widok-26--kaskada-0x804e34c)
- [Widok 28 – NASTAWY (histereza) (`0x804e5ac`)](docs/DRZEWO_USTAWIEN.md#widok-28--nastawy-histereza-0x804e5ac)
- [Widok 29 – HISTORIA ALARMÓW (`0x804fbe6`)](docs/DRZEWO_USTAWIEN.md#widok-29--historia-alarmów-0x804fbe6)
- [Widok 31 – INFO (`0x8050b30`)](docs/DRZEWO_USTAWIEN.md#widok-31--info-0x8050b30)
- [Widok 33 – TEST WYJŚĆ (`0x8050bc0`)](docs/DRZEWO_USTAWIEN.md#widok-33--test-wyjść-0x8050bc0)
- [Widok 34 – PROGRAM (harmonogram Pn/Wt…) (`0x8051100`)](docs/DRZEWO_USTAWIEN.md#widok-34--program-harmonogram-pnwt-0x8051100)
- [Widok 35 – PALNIK (<) (`0x80515dc`)](docs/DRZEWO_USTAWIEN.md#widok-35--palnik--0x80515dc)
- [Widok 36 – SIEĆ (`0x80516c4`)](docs/DRZEWO_USTAWIEN.md#widok-36--sieć-0x80516c4)
- [Tryb ręczny vs pogodowy obiegu CO – gdzie to wchodzi w logikę](docs/DRZEWO_USTAWIEN.md#tryb-ręczny-vs-pogodowy-obiegu-co--gdzie-to-wchodzi-w-logikę)

### `docs/EKRANY_ZASOBY.md`
Ekrany GUI ↔ zasoby (bitmapy, teksty, parametry) — 692 linii
- [Ekrany (18 unikalnych)](docs/EKRANY_ZASOBY.md#ekrany-18-unikalnych)
  - [Ekran 1: Wyłączony / Poniedziałek](docs/EKRANY_ZASOBY.md#ekran-1-wyłączony--poniedziałek)
  - [Ekran 2: Wyłączony / EKRAN GŁ. / PALNIK](docs/EKRANY_ZASOBY.md#ekran-2-wyłączony--ekran-gł--palnik)
  - [Ekran 3: Korekta powietrza [%] / Moc min [%] / Moc max [%]](docs/EKRANY_ZASOBY.md#ekran-3-korekta-powietrza---moc-min---moc-max-)
  - [Ekran 4: Paliwo / Poniedziałek / E](docs/EKRANY_ZASOBY.md#ekran-4-paliwo--poniedziałek--e)
  - [Ekran 5: MENU](docs/EKRANY_ZASOBY.md#ekran-5-menu)
  - [Ekran 6: KOCIOŁ](docs/EKRANY_ZASOBY.md#ekran-6-kocioł)
  - [Ekran 7: Wyłączony / MENU / PALNIK](docs/EKRANY_ZASOBY.md#ekran-7-wyłączony--menu--palnik)
  - [Ekran 8: OGRZEWANIE 1](docs/EKRANY_ZASOBY.md#ekran-8-ogrzewanie-1)
  - [Ekran 9: MENU / HISTORIA ALARMÓW](docs/EKRANY_ZASOBY.md#ekran-9-menu--historia-alarmów)
  - [Ekran 10: INFO](docs/EKRANY_ZASOBY.md#ekran-10-info)
  - [Ekran 11: Temperatura zadana  [°C] / Histereza załączenia [°C] / Histereza wyłączenia [°C]](docs/EKRANY_ZASOBY.md#ekran-11-temperatura-zadana--c--histereza-załączenia-c--histereza-wyłączenia-c)
  - [Ekran 12: Temperatura komfortowa [°C] / Temperatura ekonomiczna [°C] / Histereza [°C]](docs/EKRANY_ZASOBY.md#ekran-12-temperatura-komfortowa-c--temperatura-ekonomiczna-c--histereza-c)
  - [Ekran 13: Temperatura komfortowa [°C] / Temperatura ekonomiczna [°C] / Histereza [°C]](docs/EKRANY_ZASOBY.md#ekran-13-temperatura-komfortowa-c--temperatura-ekonomiczna-c--histereza-c)
  - [Ekran 14: BUFOR](docs/EKRANY_ZASOBY.md#ekran-14-bufor)
  - [Ekran 15: Temp. minimalna (góra) [°C] / Temp. maksymalna (dół) [°C]](docs/EKRANY_ZASOBY.md#ekran-15-temp-minimalna-góra-c--temp-maksymalna-dół-c)
  - [Ekran 16: KASKADA / Stopień mocy ](docs/EKRANY_ZASOBY.md#ekran-16-kaskada--stopień-mocy-)
  - [Ekran 17: Master stopień mocy / Slave 1 stopień mocy / Slave 2 stopień mocy](docs/EKRANY_ZASOBY.md#ekran-17-master-stopień-mocy--slave-1-stopień-mocy--slave-2-stopień-mocy)
  - [Ekran 18: OGRZEWANIE 2](docs/EKRANY_ZASOBY.md#ekran-18-ogrzewanie-2)
- [Bitmapa → ekrany](docs/EKRANY_ZASOBY.md#bitmapa--ekrany)

### `docs/EMULACJA_GUI.md`
Emulacja interfejsu (TouchGFX) w Unicorn — 26 linii
- [Zasada działania](docs/EMULACJA_GUI.md#zasada-działania)
- [Co to daje](docs/EMULACJA_GUI.md#co-to-daje)
- [Narzędzia](docs/EMULACJA_GUI.md#narzędzia)
- [Ograniczenia](docs/EMULACJA_GUI.md#ograniczenia)

### `docs/FLOW_GRAF.md`
graf funkcjonalny CAN RX -> logika -> TX (Mermaid, tabele, ograniczenia); generowany `tools/flow_graph.py` — 395 linii
- [1. Podsystemy: przepływ danych (RAM) i wywołań](docs/FLOW_GRAF.md#1-podsystemy-przepływ-danych-ram-i-wywołań)
- [2. Wejścia CAN → handler → zasięg](docs/FLOW_GRAF.md#2-wejścia-can--handler--zasięg)
- [3. Wyjścia TX → nadawca → podsystemy powyżej (≤4 poziomy wywołań wstecz)](docs/FLOW_GRAF.md#3-wyjścia-tx--nadawca--podsystemy-powyżej-4-poziomy-wywołań-wstecz)
- [4. Wyjścia fizyczne: parametr testowy → ramka TX → nadawca [W, emulacja]](docs/FLOW_GRAF.md#4-wyjścia-fizyczne-parametr-testowy--ramka-tx--nadawca-w-emulacja)
- [5. Podsystemy logiki → grupy TX (stos wywołań w CanSend, stan jałowy) [W]](docs/FLOW_GRAF.md#5-podsystemy-logiki--grupy-tx-stos-wywołań-w-cansend-stan-jałowy-w)
- [5b. RX → zapis RAM → konsument (dynamicznie, emulacja) [W]](docs/FLOW_GRAF.md#5b-rx--zapis-ram--konsument-dynamicznie-emulacja-w)
- [5c. Słowo ramki RX → parametr → logika (skażenie różnicowe, emulacja) [W]](docs/FLOW_GRAF.md#5c-słowo-ramki-rx--parametr--logika-skażenie-różnicowe-emulacja-w)
- [7. Strona wyjść: zaburzenie wejścia → ramka TX/bajt → wyjście fizyczne (kocioł pellet pracujący, stan 5) [W, emulacja]](docs/FLOW_GRAF.md#7-strona-wyjść-zaburzenie-wejścia--ramka-txbajt--wyjście-fizyczne-kocioł-pellet-pracujący-stan-5-w-emulacja)
- [7b. Mieszacze CO1–4 i solar: temperatura wejściowa → impulsy/bity wyjść [W, emulacja]](docs/FLOW_GRAF.md#7b-mieszacze-co14-i-solar-temperatura-wejściowa--impulsybity-wyjść-w-emulacja)
- [7c. Kaskada (master): energia bufora → stopień `0x3519` → komendy SDO do slave [W, emulacja]](docs/FLOW_GRAF.md#7c-kaskada-master-energia-bufora--stopień-0x3519--komendy-sdo-do-slave-w-emulacja)
- [6. Ograniczenia i luki grafu](docs/FLOW_GRAF.md#6-ograniczenia-i-luki-grafu)

### `docs/FUNKCJE.md`
katalog funkcji: które parametry czyta/zapisuje (z emulacji) — 76 linii

### `docs/KATALOG_EKRANOW.md`
Katalog ekranów FW2213TK (HMI igneoTOUCH) — 379 linii
- [1. Widoki (18)](docs/KATALOG_EKRANOW.md#1-widoki-18)
- [2. Warunki widoczności (sweepy; reszta konfiguracji bez wpływu na te widoki)](docs/KATALOG_EKRANOW.md#2-warunki-widoczności-sweepy-reszta-konfiguracji-bez-wpływu-na-te-widoki)
- [Drzewo menu (z crawla emulatora)](docs/KATALOG_EKRANOW.md#drzewo-menu-z-crawla-emulatora)
  - [Konfiguracja domyslna](docs/KATALOG_EKRANOW.md#konfiguracja-domyslna)
  - [Konfiguracja `buffer`: 8455 (Buffer configuration)=1](docs/KATALOG_EKRANOW.md#konfiguracja-buffer-8455-buffer-configuration1)
  - [Konfiguracja `cascade`: 8453 (Heating configuration)=1, 13580 (Is this device cascade master)=1, 13594 (Cascade slaves number)=3](docs/KATALOG_EKRANOW.md#konfiguracja-cascade-8453-heating-configuration1-13580-is-this-device-cascade-master1-13594-cascade-slaves-number3)
  - [Konfiguracja `bufcasc`: 8455 (Buffer configuration)=1, 13580 (Is this device cascade master)=1, 13594 (Cascade slaves number)=2](docs/KATALOG_EKRANOW.md#konfiguracja-bufcasc-8455-buffer-configuration1-13580-is-this-device-cascade-master1-13594-cascade-slaves-number2)
  - [Konfiguracja `ch2`: 8453 (Heating configuration)=1, 8293 (CH program)=2](docs/KATALOG_EKRANOW.md#konfiguracja-ch2-8453-heating-configuration1-8293-ch-program2)
  - [Konfiguracja `ch2b`: 8453 (Heating configuration)=2](docs/KATALOG_EKRANOW.md#konfiguracja-ch2b-8453-heating-configuration2)
  - [Konfiguracja `solar`: 8453 (Heating configuration)=1](docs/KATALOG_EKRANOW.md#konfiguracja-solar-8453-heating-configuration1)
  - [Konfiguracja `in17`: 13830 (Input IN17 config)=1](docs/KATALOG_EKRANOW.md#konfiguracja-in17-13830-input-in17-config1)
  - [Konfiguracja `outtemp1`: 13573 (Outside temperature sensor configuration)=1](docs/KATALOG_EKRANOW.md#konfiguracja-outtemp1-13573-outside-temperature-sensor-configuration1)
  - [Konfiguracja `outtemp2`: 13573 (Outside temperature sensor configuration)=2](docs/KATALOG_EKRANOW.md#konfiguracja-outtemp2-13573-outside-temperature-sensor-configuration2)
- [3b. Wyniki sondowania emulatorem (przebiegi 1–10, `tools/ekrany_skok.py`, `ekrany_stany.py`, `ekrany_popupy.py`, `ekrany_edycje.py`, `ekrany_scroll.py`, `ekrany_menu_koniec.py`)](docs/KATALOG_EKRANOW.md#3b-wyniki-sondowania-emulatorem-przebiegi-110-toolsekrany_skokpy-ekrany_stanypy-ekrany_popupypy-ekrany_edycjepy-ekrany_scrollpy-ekrany_menu_koniecpy)
  - [P1 (KOCIOŁ/PALNIK)](docs/KATALOG_EKRANOW.md#p1-kociołpalnik)
  - [P1 korekta (uwaga użytkownika): wniosek "8483 lambda dodaje wentylator i 100" był NIEPEWNY: render bazowy PALNIK złapany w trakcie rysowania (settle za krótki); ikona wentylatora i ikona wykresu obecne też w bazie; zestawy text/bitmap identyczne. -> powtórka P3 z EXTRA=3 settle.](docs/KATALOG_EKRANOW.md#p1-korekta-uwaga-użytkownika-wniosek-8483-lambda-dodaje-wentylator-i-100-był-niepewny-render-bazowy-palnik-złapany-w-trakcie-rysowania-settle-za-krótki-ikona-wentylatora-i-ikona-wykresu-obecne-też-w-bazie-zestawy-textbitmap-identyczne---powtórka-p3-z-extra3-settle)
  - [P2 (CO / CWU)](docs/KATALOG_EKRANOW.md#p2-co--cwu)
  - [P3 KOREKTA PALNIK (zweryfikowane z EXTRA=3 settle, uwaga użytkownika słuszna)](docs/KATALOG_EKRANOW.md#p3-korekta-palnik-zweryfikowane-z-extra3-settle-uwaga-użytkownika-słuszna)
  - [P4 (BUFOR/SOLARY/MAGAZYN/KASKADA – wartości dynamiczne)](docs/KATALOG_EKRANOW.md#p4-buforsolarymagazynkaskada--wartości-dynamiczne)
  - [P5 (statusy; jeden boot ekrany_stany.py)](docs/KATALOG_EKRANOW.md#p5-statusy-jeden-boot-ekrany_stanypy)
  - [P6 (TEST WYJŚĆ / HISTORIA ALARMÓW)](docs/KATALOG_EKRANOW.md#p6-test-wyjść--historia-alarmów)
  - [P7 kody alarmów (rejestr 16400+ -> tekst): 1 czujnik kotła(275), 2 przegrzanie kotła(276), 3 czujnik powrotu(362), 4 czujnik palnika/podajnika(311), 5 STB(360), 6 przegrzanie palnika/podajnika(312), 7 przerwanie obwodu bezpieczeństwa(361), 8 czujnik temp.(402); 9..32 brak tekstu (w zakresie 0-32).](docs/KATALOG_EKRANOW.md#p7-kody-alarmów-rejestr-16400---tekst-1-czujnik-kotła275-2-przegrzanie-kotła276-3-czujnik-powrotu362-4-czujnik-palnikapodajnika311-5-stb360-6-przegrzanie-palnikapodajnika312-7-przerwanie-obwodu-bezpieczeństwa361-8-czujnik-temp402-932-brak-tekstu-w-zakresie-0-32)
  - [P8 popupy edycji (ekrany_edycje.py)](docs/KATALOG_EKRANOW.md#p8-popupy-edycji-ekrany_edycjepy)
  - [P9 listy przewijane](docs/KATALOG_EKRANOW.md#p9-listy-przewijane)
  - [P10 koniec MENU](docs/KATALOG_EKRANOW.md#p10-koniec-menu)
  - [Kody alarmow (rejestr 16400+ -> tekst, widok HISTORIA ALARMOW)](docs/KATALOG_EKRANOW.md#kody-alarmow-rejestr-16400---tekst-widok-historia-alarmow)
- [3c. Pokrycie bitmap (przebieg GUI-1: `tools/ekrany_bitmapy.py`)](docs/KATALOG_EKRANOW.md#3c-pokrycie-bitmap-przebieg-gui-1-toolsekrany_bitmapypy)
- [4. Niewiadome (jawnie)](docs/KATALOG_EKRANOW.md#4-niewiadome-jawnie)
  - [Aktualizacja pokrycia bitmap (dalsze sondy, `tools/ekrany_sciezki.py`)](docs/KATALOG_EKRANOW.md#aktualizacja-pokrycia-bitmap-dalsze-sondy-toolsekrany_sciezkipy)

### `docs/LOGIKA_PALNIKA.md`
dziennik dochodzenia rund 1–89 (dowody, adresy); tezy obalone: AUDYT §B — 813 linii
- [Obiekty i adresy [W = zweryfikowane w emulatorze]](docs/LOGIKA_PALNIKA.md#obiekty-i-adresy-w--zweryfikowane-w-emulatorze)
- [Wnioski z przebiegów (`tools/burn_run.py`, `burn_trace.py`, `burn_force.py`; surowe `docs/burn_*_raw.json`)](docs/LOGIKA_PALNIKA.md#wnioski-z-przebiegów-toolsburn_runpy-burn_tracepy-burn_forcepy-surowe-docsburn__rawjson)
- [Skalowanie NTC (`tools/ntc_cal.py`, `docs/ntc_cal.json`)](docs/LOGIKA_PALNIKA.md#skalowanie-ntc-toolsntc_calpy-docsntc_caljson)
- [Otwarte (kolejne przebiegi)](docs/LOGIKA_PALNIKA.md#otwarte-kolejne-przebiegi)
- [Aktualizacja: naprawa limitu emulatora + zapisy do `obj+0x1C4` (runda 4, cel: logika zastępująca sterownik)](docs/LOGIKA_PALNIKA.md#aktualizacja-naprawa-limitu-emulatora--zapisy-do-obj0x1c4-runda-4-cel-logika-zastępująca-sterownik)
  - [Powtórzenie `tools/ignite_run.py` z naprawionym `maxins` (60000 ticków zamiast ucinanych na 22500) [W]](docs/LOGIKA_PALNIKA.md#powtórzenie-toolsignite_runpy-z-naprawionym-maxins-60000-ticków-zamiast-ucinanych-na-22500-w)
  - [Korekta ważna: `0x40024154`/`0x40024174` to tylko LUSTRO (persystencja), nie źródło [W]](docs/LOGIKA_PALNIKA.md#korekta-ważna-0x400241540x40024174-to-tylko-lustro-persystencja-nie-źródło-w)
  - [KOREKTA (ważna): błąd zakresu hooka Unicorn + prawdziwa tożsamość pól [W]](docs/LOGIKA_PALNIKA.md#korekta-ważna-błąd-zakresu-hooka-unicorn--prawdziwa-tożsamość-pól-w)
  - [POTWIERDZENIE EKSPERYMENTALNE [W] – `sm.sdo_write(10655, 1)` RZECZYWIŚCIE ustawia `BO+0x1C4`](docs/LOGIKA_PALNIKA.md#potwierdzenie-eksperymentalne-w--smsdo_write10655-1-rzeczywiście-ustawia-bo0x1c4)
  - [Kolejna bariera znaleziona: `mode` (`BO+0xF2`) jest re-derywowany co tick przez `boiler_main_tick`, nie trzyma się poke'a [W]](docs/LOGIKA_PALNIKA.md#kolejna-bariera-znaleziona-mode-bo0xf2-jest-re-derywowany-co-tick-przez-boiler_main_tick-nie-trzyma-się-pokea-w)
  - [SUKCES: naturalny start palnika z symulacją modułu CAN (`tools/burner_natural_start.py`) [W]](docs/LOGIKA_PALNIKA.md#sukces-naturalny-start-palnika-z-symulacją-modułu-can-toolsburner_natural_startpy-w)
  - [DOMKNIĘCIE: pełny cykl 0→1→2→5 potwierdzony, sterowany WYŁĄCZNIE zewnętrznym żądaniem [W]](docs/LOGIKA_PALNIKA.md#domknięcie-pełny-cykl-0125-potwierdzony-sterowany-wyłącznie-zewnętrznym-żądaniem-w)
- [Maszyna stanów palnika – wyniki eksperymentów z wymuszaniem flag (`tools/flag_sweep.py`, `flag_sweep2.py`, `state_graph.py`; surowe: `flag_sweep*_raw.json`, `state_graph_raw.json`) [W: zachowanie w emulatorze; Ś: nazwy]](docs/LOGIKA_PALNIKA.md#maszyna-stanów-palnika--wyniki-eksperymentów-z-wymuszaniem-flag-toolsflag_sweeppy-flag_sweep2py-state_graphpy-surowe-flag_sweep_rawjson-state_graph_rawjson-w-zachowanie-w-emulatorze-ś-nazwy)
- [Detektor płomienia i rozpalanie [W = emulacja/kod; Ś = interpretacja]](docs/LOGIKA_PALNIKA.md#detektor-płomienia-i-rozpalanie-w--emulacjakod-ś--interpretacja)
- [Pass Ghidra #1 – flagi i rozpalanie (źródło: docs/dekompilacja/FW2213TK_ghidra.c; pewność: S – z dekompilatora, nieweryfikowane na sprzęcie)](docs/LOGIKA_PALNIKA.md#pass-ghidra-1--flagi-i-rozpalanie-źródło-docsdekompilacjafw2213tk_ghidrac-pewność-s--z-dekompilatora-nieweryfikowane-na-sprzęcie)
- [Potwierdzenie polami parametrów (pewność: W – dopasowanie adresu RAM 1:1)](docs/LOGIKA_PALNIKA.md#potwierdzenie-polami-parametrów-pewność-w--dopasowanie-adresu-ram-11)
- [KOREKTA NAZW STANÓW + mechanizm alarmu „max continuous work time” (runda 5)](docs/LOGIKA_PALNIKA.md#korekta-nazw-stanów--mechanizm-alarmu-max-continuous-work-time-runda-5)
  - [Mechanizm alarmu (stan 10) – ZNALEZIONY [W]](docs/LOGIKA_PALNIKA.md#mechanizm-alarmu-stan-10--znaleziony-w)
- [Stan 7 „Czyszczenie” oraz stany 3/4/9 – KOREKTA: martwe etykiety, brak zapisu w kodzie [Ś]](docs/LOGIKA_PALNIKA.md#stan-7-czyszczenie-oraz-stany-349--korekta-martwe-etykiety-brak-zapisu-w-kodzie-ś)
- [Wyjście z modulacji: decyzja kotła o trybie palnika (`mode`) i sekwencja gaszenia (runda 6) [W/Ś]](docs/LOGIKA_PALNIKA.md#wyjście-z-modulacji-decyzja-kotła-o-trybie-palnika-mode-i-sekwencja-gaszenia-runda-6-wś)
- [Procenty: skąd bierze się „Burner power [%]” (0x4005 = `BO+0xF0`) (runda 7) [Ś]](docs/LOGIKA_PALNIKA.md#procenty-skąd-bierze-się-burner-power--0x4005--bo0xf0-runda-7-ś)
- [KOREKTA (runda 8): alarm po długim biegu to 140, nie „max continuous work time”; źródło zewnętrzne [Ś]](docs/LOGIKA_PALNIKA.md#korekta-runda-8-alarm-po-długim-biegu-to-140-nie-max-continuous-work-time-źródło-zewnętrzne-ś)
- [Cykl 0→1→2→5→8→0 – stan wiedzy po porównaniu z opisem zewnętrznym (runda 10)](docs/LOGIKA_PALNIKA.md#cykl-012580--stan-wiedzy-po-porównaniu-z-opisem-zewnętrznym-runda-10)
- [Zadana kotła: „Boiler program” (0x2002) i wynikowa zadana (0x2004) – potwierdzone w kodzie `0x080690BA` (runda 11) [W]](docs/LOGIKA_PALNIKA.md#zadana-kotła-boiler-program-0x2002-i-wynikowa-zadana-0x2004--potwierdzone-w-kodzie-0x080690ba-runda-11-w)
- [NATURALNY cykl z realną zadaną (65 °C, program 3) – wynik `tools/burner_real_cycle.py` (runda 12) [W emulacji]](docs/LOGIKA_PALNIKA.md#naturalny-cykl-z-realną-zadaną-65-c-program-3--wynik-toolsburner_real_cyclepy-runda-12-w-emulacji)
- [Naturalny cykl – zdarzenia z zapisem stanu (runda 13, bieg zakończony: 5000 kroków ≈ 4,2 mln ticków ≈ 70 min) [W w emulacji]](docs/LOGIKA_PALNIKA.md#naturalny-cykl--zdarzenia-z-zapisem-stanu-runda-13-bieg-zakończony-5000-kroków--42-mln-ticków--70-min-w-w-emulacji)
- [Czyszczenie rusztu siedzi W stanie 1 (Rozpalanie), nie jako osobny stan 7 (runda 14) [Ś]](docs/LOGIKA_PALNIKA.md#czyszczenie-rusztu-siedzi-w-stanie-1-rozpalanie-nie-jako-osobny-stan-7-runda-14-ś)
- [Test: zadana 50 °C (limity 45–60), spadek temperatury kotła od ~70 °C do ~8 °C (`tools/burner_cold_sweep.py`, runda 15) [W w emulacji]](docs/LOGIKA_PALNIKA.md#test-zadana-50-c-limity-4560-spadek-temperatury-kotła-od-70-c-do-8-c-toolsburner_cold_sweeppy-runda-15-w-w-emulacji)
- [Test: zadana 41 °C, limity 40–50, histereza ON/OFF = 0, wzrost temperatury po odpaleniu (`tools/burner_hyst0_rise.py`, runda 16) [W w emulacji]](docs/LOGIKA_PALNIKA.md#test-zadana-41-c-limity-4050-histereza-onoff--0-wzrost-temperatury-po-odpaleniu-toolsburner_hyst0_risepy-runda-16-w-w-emulacji)
- [PĘTLA Z ODBIORNIKIEM (AUTO + CO1 60 °C) – pełny cykl potwierdzony w emulacji (`tools/burner_auto_co.py`, runda 18) [W]](docs/LOGIKA_PALNIKA.md#pętla-z-odbiornikiem-auto--co1-60-c--pełny-cykl-potwierdzony-w-emulacji-toolsburner_auto_copy-runda-18-w)
- [Odbiornik CWU (`tools/cwu_probe.py`, runda 19) [W w emulacji]](docs/LOGIKA_PALNIKA.md#odbiornik-cwu-toolscwu_probepy-runda-19-w-w-emulacji)
- [Pompy: CWU i kotła w funkcji temperatury kotła (`tools/pump_probe.py`, runda 20) [W w emulacji, progi przybliżone do kroku 4–5 °C]](docs/LOGIKA_PALNIKA.md#pompy-cwu-i-kotła-w-funkcji-temperatury-kotła-toolspump_probepy-runda-20-w-w-emulacji-progi-przybliżone-do-kroku-45-c)
- [Runda 21 – obiekt pompy z kodu (`0x0806967C..0x08069706`)](docs/LOGIKA_PALNIKA.md#runda-21--obiekt-pompy-z-kodu-0x0806967c0x08069706)
- [Runda 22 – pompa kotła: skąd bierze się żądanie (`boiler_main_tick`, `0x08068C8E..0x08068DC0`, `tools/pump_demand.py`)](docs/LOGIKA_PALNIKA.md#runda-22--pompa-kotła-skąd-bierze-się-żądanie-boiler_main_tick-0x08068c8e0x08068dc0-toolspump_demandpy)
- [Runda 23 – pompa CWU: warunki z kodu (`0x08071EEC..0x08072002`)](docs/LOGIKA_PALNIKA.md#runda-23--pompa-cwu-warunki-z-kodu-0x08071eec0x08072002)
- [Runda 24 – obwód CO: pompa i żądanie do kotła (`0x0806E6E0..0x0806E826`) [Ś]](docs/LOGIKA_PALNIKA.md#runda-24--obwód-co-pompa-i-żądanie-do-kotła-0x0806e6e00x0806e826-ś)
- [Runda 25 – program 1 pompy kotła i zabezpieczenie 98,3 °C](docs/LOGIKA_PALNIKA.md#runda-25--program-1-pompy-kotła-i-zabezpieczenie-983-c)
- [Runda 26 – korekta: „45 °C” to parametr 0x2207 (potwierdzone w emulacji)](docs/LOGIKA_PALNIKA.md#runda-26--korekta-45-c-to-parametr-0x2207-potwierdzone-w-emulacji)
- [Runda 27 – mapowanie wartości z kodu na parametry (PID) – audyt „nieznanych” [N]](docs/LOGIKA_PALNIKA.md#runda-27--mapowanie-wartości-z-kodu-na-parametry-pid--audyt-nieznanych-n)
- [Runda 36 – parametry czasowe palnika: co zmienia czas przejścia 1→2 (`tools/timer_probe.py`) [W – drewno]](docs/LOGIKA_PALNIKA.md#runda-36--parametry-czasowe-palnika-co-zmienia-czas-przejścia-12-toolstimer_probepy-w--drewno)
- [Runda 37 – KOREKTA: stany 6 i 7 SĄ ustawiane w kodzie (`tools/state67_probe.py`) [W]](docs/LOGIKA_PALNIKA.md#runda-37--korekta-stany-6-i-7-są-ustawiane-w-kodzie-toolsstate67_probepy-w)
- [Runda 38 – sekwencja nieudanego rozpalania: 1 → 7 → 6 → 0 → ponowna próba [W/Ś]](docs/LOGIKA_PALNIKA.md#runda-38--sekwencja-nieudanego-rozpalania-1--7--6--0--ponowna-próba-wś)
- [Runda 39 – ścieżka PELLET (Burning type 0) – pełny cykl [W emulacja]](docs/LOGIKA_PALNIKA.md#runda-39--ścieżka-pellet-burning-type-0--pełny-cykl-w-emulacja)
  - [Runda 40 – wygaszanie na ścieżce pellet: normalny wyzwalacz stanu 6 [W emulacja]](docs/LOGIKA_PALNIKA.md#runda-40--wygaszanie-na-ścieżce-pellet-normalny-wyzwalacz-stanu-6-w-emulacja)
  - [Runda 41 – zamknięcie cyklu pellet: 6 → 0 [W emulacja]](docs/LOGIKA_PALNIKA.md#runda-41--zamknięcie-cyklu-pellet-6--0-w-emulacja)
- [Runda 42 – czy firmware jest „pod różne kotły”? Co wybiera typ kotła [W]](docs/LOGIKA_PALNIKA.md#runda-42--czy-firmware-jest-pod-różne-kotły-co-wybiera-typ-kotła-w)
  - [Runda 43 – Burning type 1/2 (drewno) vs 0 (pellet): porównanie cykli [W emulacja]](docs/LOGIKA_PALNIKA.md#runda-43--burning-type-12-drewno-vs-0-pellet-porównanie-cykli-w-emulacja)
  - [Runda 44 – Burning type 2 „drewno→pellet”: mechanizm przełączenia [W kod + emulacja]](docs/LOGIKA_PALNIKA.md#runda-44--burning-type-2-drewnopellet-mechanizm-przełączenia-w-kod--emulacja)
  - [Runda 45 – dokładne progi `mode` (histereza kotła) [W kod + emulacja]](docs/LOGIKA_PALNIKA.md#runda-45--dokładne-progi-mode-histereza-kotła-w-kod--emulacja)
  - [Runda 46 – drewno bez płomienia: alarm po 30 min [W emulacja]](docs/LOGIKA_PALNIKA.md#runda-46--drewno-bez-płomienia-alarm-po-30-min-w-emulacja)
- [Runda 47 – gdzie ustawić pellet/drewno i presety wg typu kotła [W/Ś]](docs/LOGIKA_PALNIKA.md#runda-47--gdzie-ustawić-pelletdrewno-i-presety-wg-typu-kotła-wś)
  - [Runda 48 – ponowny start po wygaszeniu i test z presetem 180 [W emulacja]](docs/LOGIKA_PALNIKA.md#runda-48--ponowny-start-po-wygaszeniu-i-test-z-presetem-180-w-emulacja)
  - [Runda 49 – dozowanie: zestaw 10 vs 180 [W emulacja]](docs/LOGIKA_PALNIKA.md#runda-49--dozowanie-zestaw-10-vs-180-w-emulacja)
- [Runda 52–53 – ruch rusztu w modulacji (Grate move in modulation) [W kod + emulacja]](docs/LOGIKA_PALNIKA.md#runda-5253--ruch-rusztu-w-modulacji-grate-move-in-modulation-w-kod--emulacja)
  - [Uwaga metodyczna (od użytkownika) do rund 52–53](docs/LOGIKA_PALNIKA.md#uwaga-metodyczna-od-użytkownika-do-rund-5253)
  - [Runda 54 – obiekt rusztu: funkcja żądania ruchu `0x0806424C` [W kod]](docs/LOGIKA_PALNIKA.md#runda-54--obiekt-rusztu-funkcja-żądania-ruchu-0x0806424c-w-kod)
  - [Runda 55 – co włącza ruszt: `[obj+0xA]` = parametr 0x218A [W]](docs/LOGIKA_PALNIKA.md#runda-55--co-włącza-ruszt-obj0xa--parametr-0x218a-w)
  - [Runda 56 – parametry a konfiguracje; testy wyjść serwisowych [W/N]](docs/LOGIKA_PALNIKA.md#runda-56--parametry-a-konfiguracje-testy-wyjść-serwisowych-wn)
  - [Runda 57 – krzywa pogodowa CO: korekta [W]](docs/LOGIKA_PALNIKA.md#runda-57--krzywa-pogodowa-co-korekta-w)
  - [Runda 58 – korekty: testy wyjść i krzywa CO [W/N]](docs/LOGIKA_PALNIKA.md#runda-58--korekty-testy-wyjść-i-krzywa-co-wn)
  - [Runda 61 – bufor: energia i wyjścia przy rampie temperatur [W pomiar / N interpretacja]](docs/LOGIKA_PALNIKA.md#runda-61--bufor-energia-i-wyjścia-przy-rampie-temperatur-w-pomiar--n-interpretacja)
  - [Runda 62 – bufor: progi ładowania i zadana kotła [W emulacja]](docs/LOGIKA_PALNIKA.md#runda-62--bufor-progi-ładowania-i-zadana-kotła-w-emulacja)
  - [Runda 63 – CWU: progi ładowania i zapotrzebowanie [W emulacja]](docs/LOGIKA_PALNIKA.md#runda-63--cwu-progi-ładowania-i-zapotrzebowanie-w-emulacja)
  - [Runda 64 – bufor: pełna logika, pompa ładowania, moc od energii (0x3011) [W/Ś]](docs/LOGIKA_PALNIKA.md#runda-64--bufor-pełna-logika-pompa-ładowania-moc-od-energii-0x3011-wś)
  - [Runda 65 – ślepa plamka hooków zamknięta; kaskada i tryb lato [W kod + W odczyty]](docs/LOGIKA_PALNIKA.md#runda-65--ślepa-plamka-hooków-zamknięta-kaskada-i-tryb-lato-w-kod--w-odczyty)
  - [Runda 66 – czyszczenie wymiennika (exchanger cleaner) [W/Ś]](docs/LOGIKA_PALNIKA.md#runda-66--czyszczenie-wymiennika-exchanger-cleaner-wś)
  - [Runda 67 – czujniki opcjonalne: mieszacz powrotu, ciśnienie, przegrzanie, interwał czyszczenia [W kod]](docs/LOGIKA_PALNIKA.md#runda-67--czujniki-opcjonalne-mieszacz-powrotu-ciśnienie-przegrzanie-interwał-czyszczenia-w-kod)
  - [Runda 68 – tryb kominiarza (Sweep mode 0x3750) [W emulacja + kod]](docs/LOGIKA_PALNIKA.md#runda-68--tryb-kominiarza-sweep-mode-0x3750-w-emulacja--kod)
  - [Runda 69 – testy serwisowe wyjść palnika (z modułem IO BIG obecnym) [W emulacja]](docs/LOGIKA_PALNIKA.md#runda-69--testy-serwisowe-wyjść-palnika-z-modułem-io-big-obecnym-w-emulacja)
  - [Runda 70 – typ dmuchawy 0x3712 = tabela triaka; granice zadanej; korekty [W]](docs/LOGIKA_PALNIKA.md#runda-70--typ-dmuchawy-0x3712--tabela-triaka-granice-zadanej-korekty-w)
  - [Runda 71 – pełna mapa wyjść z obecnymi wszystkimi modułami [W emulacja]](docs/LOGIKA_PALNIKA.md#runda-71--pełna-mapa-wyjść-z-obecnymi-wszystkimi-modułami-w-emulacja)
  - [Runda 72 – CWU i bufor jednocześnie [W emulacja]](docs/LOGIKA_PALNIKA.md#runda-72--cwu-i-bufor-jednocześnie-w-emulacja)
  - [Runda 73 – długie cykle z modułami dla typów spalania 0/1/2 [W emulacja]](docs/LOGIKA_PALNIKA.md#runda-73--długie-cykle-z-modułami-dla-typów-spalania-012-w-emulacja)
  - [Runda 74 – czujnik ciśnienia i węzeł 0x57 w praktyce; moduł lambda [W emulacja]](docs/LOGIKA_PALNIKA.md#runda-74--czujnik-ciśnienia-i-węzeł-0x57-w-praktyce-moduł-lambda-w-emulacja)
  - [Runda 75 – obieg CO: dokładna krzywa, korekta pokojowa, obniżenie, lato, próg pompy [W emulacja + kod]](docs/LOGIKA_PALNIKA.md#runda-75--obieg-co-dokładna-krzywa-korekta-pokojowa-obniżenie-lato-próg-pompy-w-emulacja--kod)
  - [Runda 76 – mieszacz obiegu CO: czujnik zasilania i regulacja [W emulacja]](docs/LOGIKA_PALNIKA.md#runda-76--mieszacz-obiegu-co-czujnik-zasilania-i-regulacja-w-emulacja)
  - [Runda 77 – obieg CO2 (czujnik, mieszacz) i harmonogramy [W]](docs/LOGIKA_PALNIKA.md#runda-77--obieg-co2-czujnik-mieszacz-i-harmonogramy-w)
  - [Runda 78 – utrata modułu IO BIG i awarie czujników w trakcie modulacji [W emulacja]](docs/LOGIKA_PALNIKA.md#runda-78--utrata-modułu-io-big-i-awarie-czujników-w-trakcie-modulacji-w-emulacja)
  - [Runda 79 – paliwo: zapas, rezerwa, brak, dosypywanie [W emulacja + kod]](docs/LOGIKA_PALNIKA.md#runda-79--paliwo-zapas-rezerwa-brak-dosypywanie-w-emulacja--kod)
  - [Runda 80 – CWU: pompa, cyrkulacja, antylegionella [W kod + W emulacja]](docs/LOGIKA_PALNIKA.md#runda-80--cwu-pompa-cyrkulacja-antylegionella-w-kod--w-emulacja)
  - [Runda 81 – solar: pompa, statusy, moc, czujniki [W kod + W emulacja]](docs/LOGIKA_PALNIKA.md#runda-81--solar-pompa-statusy-moc-czujniki-w-kod--w-emulacja)
  - [Runda 82 – katalog wszystkich alarmów [W kod]](docs/LOGIKA_PALNIKA.md#runda-82--katalog-wszystkich-alarmów-w-kod)
  - [Runda 83 – przegląd i przyspieszenie narzędzi; druga krzywa NTC [W]](docs/LOGIKA_PALNIKA.md#runda-83--przegląd-i-przyspieszenie-narzędzi-druga-krzywa-ntc-w)
  - [Runda 84 – pętla główna i pseudokod całości [W emulacja + synteza]](docs/LOGIKA_PALNIKA.md#runda-84--pętla-główna-i-pseudokod-całości-w-emulacja--synteza)
  - [Runda 85 – weryfikacja pseudokodu: alarm 80, alarm 1, start logiki [W]](docs/LOGIKA_PALNIKA.md#runda-85--weryfikacja-pseudokodu-alarm-80-alarm-1-start-logiki-w)
  - [Runda 86 – dodatkowy (zewnętrzny) magazyn paliwa [W kod + W emulacja]](docs/LOGIKA_PALNIKA.md#runda-86--dodatkowy-zewnętrzny-magazyn-paliwa-w-kod--w-emulacja)
  - [Runda 87 – spójność dokumentacji, statyczna mapa dostępów, korekta „martwych” parametrów [W]](docs/LOGIKA_PALNIKA.md#runda-87--spójność-dokumentacji-statyczna-mapa-dostępów-korekta-martwych-parametrów-w)

### `docs/MACIERZ_POKRYCIA.md`
macierz pokrycia RE: podsystemy × funkcje/parametry/alarmy, lista luk (generowana: `tools/coverage_matrix.py`) — 110 linii
- [1. Funkcje logiki aplikacji vs dokumentacja](docs/MACIERZ_POKRYCIA.md#1-funkcje-logiki-aplikacji-vs-dokumentacja)
- [2. Handlery palnika: parametry czytane vs opis w SPEC §3 / PSEUDOKOD §3](docs/MACIERZ_POKRYCIA.md#2-handlery-palnika-parametry-czytane-vs-opis-w-spec-3--pseudokod-3)
- [3. Parametry (655)](docs/MACIERZ_POKRYCIA.md#3-parametry-655)
  - [3a. Czytane przez logikę, nieopisane kanonicznie – lista luk](docs/MACIERZ_POKRYCIA.md#3a-czytane-przez-logikę-nieopisane-kanonicznie--lista-luk)
- [4. Alarmy (tabela zbiorcza `ALARMY.md`)](docs/MACIERZ_POKRYCIA.md#4-alarmy-tabela-zbiorcza-alarmymd)
- [5. Co zostaje (stan na rundę 99)](docs/MACIERZ_POKRYCIA.md#5-co-zostaje-stan-na-rundę-99)

### `docs/MAPA_POL_OBIEKTOW.md`
mapa pól obiektów (BO+offset → parametr/znaczenie) — 195 linii
- [Obiekt palnika BO (baza 0x20020C4C)](docs/MAPA_POL_OBIEKTOW.md#obiekt-palnika-bo-baza-0x20020c4c)
- [Obiekt kotła (baza 0x20020ED4)](docs/MAPA_POL_OBIEKTOW.md#obiekt-kotła-baza-0x20020ed4)
- [Regulator mocy (pod-obiekt) (baza 0x20020FEC)](docs/MAPA_POL_OBIEKTOW.md#regulator-mocy-pod-obiekt-baza-0x20020fec)

### `docs/MAPA_SYSTEMU.md`
mapa obiektów systemu, planista, kolejność tików — 347 linii
- [1. Rdzeń czasowy](docs/MAPA_SYSTEMU.md#1-rdzeń-czasowy)
- [2. Palnik (`docs/LOGIKA_PALNIKA.md`)](docs/MAPA_SYSTEMU.md#2-palnik-docslogika_palnikamd)
- [3. Kocioł (pojedynczy) – `boiler_main_tick 0x08068A68`](docs/MAPA_SYSTEMU.md#3-kocioł-pojedynczy--boiler_main_tick-0x08068a68)
- [4. Kaskada kotłów (nowe, pewność S)](docs/MAPA_SYSTEMU.md#4-kaskada-kotłów-nowe-pewność-s)
- [5. Obiegi grzewcze (CO) – `ch_circuit_control 0x0806E3C4`](docs/MAPA_SYSTEMU.md#5-obiegi-grzewcze-co--ch_circuit_control-0x0806e3c4)
- [6. CWU – `FUN_08071D38`](docs/MAPA_SYSTEMU.md#6-cwu--fun_08071d38)
- [6a. Bufor ciepła (zasobnik) – `buffer_tick 0x080264f4` / `buffer_update_temps 0x080266b8`](docs/MAPA_SYSTEMU.md#6a-bufor-ciepła-zasobnik--buffer_tick-0x080264f4--buffer_update_temps-0x080266b8)
- [6b. Resolver konfiguracji/obecności podsystemów – `FUN_0802837c`](docs/MAPA_SYSTEMU.md#6b-resolver-konfiguracjiobecności-podsystemów--fun_0802837c)
- [7. Solar – `FUN_08073798`](docs/MAPA_SYSTEMU.md#7-solar--fun_08073798)
- [8. Moduł Lambda (sonda tlenu) – `FUN_08073E10`](docs/MAPA_SYSTEMU.md#8-moduł-lambda-sonda-tlenu--fun_08073e10)
- [9. Generyczne sterowniki wyjść (reużywane wszędzie)](docs/MAPA_SYSTEMU.md#9-generyczne-sterowniki-wyjść-reużywane-wszędzie)
- [10. Protokół CAN / SDO / parametry](docs/MAPA_SYSTEMU.md#10-protokół-can--sdo--parametry)
- [11. GUI / interfejs](docs/MAPA_SYSTEMU.md#11-gui--interfejs)
- [12. Otwarte wątki (do kolejnych rund)](docs/MAPA_SYSTEMU.md#12-otwarte-wątki-do-kolejnych-rund)
- [16. Dodatek – runda 3: mapa menu pogłębiona (BUFFER/CASCADE/HEATING-2/SOLAR bez scrolla domknięte), seria negatywów parametrycznych](docs/MAPA_SYSTEMU.md#16-dodatek--runda-3-mapa-menu-pogłębiona-buffercascadeheating-2solar-bez-scrolla-domknięte-seria-negatywów-parametrycznych)
- [13. Dodatek – regulacja O2 (lambda), runda 4 dynamicznego mapowania](docs/MAPA_SYSTEMU.md#13-dodatek--regulacja-o2-lambda-runda-4-dynamicznego-mapowania)
- [14. Dodatek – 3 kolejne drzewa menu z crawlera (solar/CH2/broad głębszy)](docs/MAPA_SYSTEMU.md#14-dodatek--3-kolejne-drzewa-menu-z-crawlera-solarch2broad-głębszy)
- [15. Dodatek – runda 2 crawlerów: pełne potwierdzenie menu zależnego od konfiguracji](docs/MAPA_SYSTEMU.md#15-dodatek--runda-2-crawlerów-pełne-potwierdzenie-menu-zależnego-od-konfiguracji)
- [17. Dodatek – wyjścia fizyczne ROZWIĄZANE (22/22) + ramka 0x201](docs/MAPA_SYSTEMU.md#17-dodatek--wyjścia-fizyczne-rozwiązane-2222--ramka-0x201)
- [18. Klasyfikacja funkcji: biblioteka vs aplikacja (`tools/klasyfikuj_funkcje.py`)](docs/MAPA_SYSTEMU.md#18-klasyfikacja-funkcji-biblioteka-vs-aplikacja-toolsklasyfikuj_funkcjepy)
- [19. Zasoby GUI: bitmapy TouchGFX (`tools/wyciagnij_bitmapy.py` → `zasoby/`)](docs/MAPA_SYSTEMU.md#19-zasoby-gui-bitmapy-touchgfx-toolswyciagnij_bitmapypy--zasoby)
- [20. Zasoby GUI: fonty TouchGFX (`tools/wyciagnij_fonty.py` → `zasoby/fonty/`, `zasoby/fonty.tsv`)](docs/MAPA_SYSTEMU.md#20-zasoby-gui-fonty-touchgfx-toolswyciagnij_fontypy--zasobyfonty-zasobyfontytsv)
- [21. Klasyfikacja funkcji — wersja 2 (krok „doprecyzowanie”)](docs/MAPA_SYSTEMU.md#21-klasyfikacja-funkcji--wersja-2-krok-doprecyzowanie)
- [22. Ekrany GUI ↔ zasoby (krok 3): `docs/EKRANY_ZASOBY.md`](docs/MAPA_SYSTEMU.md#22-ekrany-gui--zasoby-krok-3-docsekrany_zasobymd)
- [23. Klasyfikacja v3 – propagacja (tools/klasyfikuj_v3.py)](docs/MAPA_SYSTEMU.md#23-klasyfikacja-v3--propagacja-toolsklasyfikuj_v3py)
- [24. Klasyfikacja v4 + proba Ghidry i zrodel bibliotek (tools/klasyfikuj_v4.py)](docs/MAPA_SYSTEMU.md#24-klasyfikacja-v4--proba-ghidry-i-zrodel-bibliotek-toolsklasyfikuj_v4py)

### `docs/OPIS_FUNKCJI.md`
opis ok. 390 funkcji: logika, moduły CAN, konstruktory, EEPROM, SDO, sprzęt, GUI, RTOS (rundy 94–95) — 217 linii
- [Wejścia modułów CAN](docs/OPIS_FUNKCJI.md#wejścia-modułów-can)
- [Wyjścia modułów CAN](docs/OPIS_FUNKCJI.md#wyjścia-modułów-can)
- [Palnik i kocioł](docs/OPIS_FUNKCJI.md#palnik-i-kocioł)
- [Obiegi, CWU, kaskada, pogoda](docs/OPIS_FUNKCJI.md#obiegi-cwu-kaskada-pogoda)
- [Parametry i pamięć nieulotna](docs/OPIS_FUNKCJI.md#parametry-i-pamięć-nieulotna)
- [Panel i system](docs/OPIS_FUNKCJI.md#panel-i-system)
- [Biblioteka GUI bez wpływu na logikę](docs/OPIS_FUNKCJI.md#biblioteka-gui-bez-wpływu-na-logikę)
- [Konstruktory obiektów](docs/OPIS_FUNKCJI.md#konstruktory-obiektów)
- [Parametry i modele kotłów](docs/OPIS_FUNKCJI.md#parametry-i-modele-kotłów)
- [Moduły CAN: metody](docs/OPIS_FUNKCJI.md#moduły-can-metody)
- [Uruchomienie sprzętu](docs/OPIS_FUNKCJI.md#uruchomienie-sprzętu)
- [GUI i system](docs/OPIS_FUNKCJI.md#gui-i-system)
- [To nie są funkcje](docs/OPIS_FUNKCJI.md#to-nie-są-funkcje)

### `docs/PARAMETRY.md`
tabela 655 parametrów (PID, nazwa, typ, zakres, domyślna, RAM) — 663 linii

### `docs/PARAMETRY_KONFIGURACJE.md`
które parametry działają w jakiej konfiguracji (CO/CWU/bufor/solar/moduły) — 302 linii
- [Czytane tylko w B180 (0)](docs/PARAMETRY_KONFIGURACJE.md#czytane-tylko-w-b180-0)
- [Czytane tylko w C180 (0)](docs/PARAMETRY_KONFIGURACJE.md#czytane-tylko-w-c180-0)
- [Czytane tylko w D180 (18)](docs/PARAMETRY_KONFIGURACJE.md#czytane-tylko-w-d180-18)
- [Czytane tylko w E180 (0)](docs/PARAMETRY_KONFIGURACJE.md#czytane-tylko-w-e180-0)
- [Czytane tylko w F180 (2)](docs/PARAMETRY_KONFIGURACJE.md#czytane-tylko-w-f180-2)
- [Czytane tylko w G1_180 (17)](docs/PARAMETRY_KONFIGURACJE.md#czytane-tylko-w-g1_180-17)
- [Czytane tylko w G2_180 (4)](docs/PARAMETRY_KONFIGURACJE.md#czytane-tylko-w-g2_180-4)
- [Czytane tylko w G3_180 (10)](docs/PARAMETRY_KONFIGURACJE.md#czytane-tylko-w-g3_180-10)
- [Czytane tylko w H180 (0)](docs/PARAMETRY_KONFIGURACJE.md#czytane-tylko-w-h180-0)
- [Czytane tylko w K180 (0)](docs/PARAMETRY_KONFIGURACJE.md#czytane-tylko-w-k180-0)
- [Czytane tylko w L0_180 (0)](docs/PARAMETRY_KONFIGURACJE.md#czytane-tylko-w-l0_180-0)
- [Czytane tylko w L1_180 (0)](docs/PARAMETRY_KONFIGURACJE.md#czytane-tylko-w-l1_180-0)
- [Czytane tylko w L2_180 (0)](docs/PARAMETRY_KONFIGURACJE.md#czytane-tylko-w-l2_180-0)
- [Czytane tylko w M1_180 (0)](docs/PARAMETRY_KONFIGURACJE.md#czytane-tylko-w-m1_180-0)
- [Czytane tylko w M2_180 (0)](docs/PARAMETRY_KONFIGURACJE.md#czytane-tylko-w-m2_180-0)
- [Czytane tylko w M3_180 (0)](docs/PARAMETRY_KONFIGURACJE.md#czytane-tylko-w-m3_180-0)
- [Czytane tylko w P180 (0)](docs/PARAMETRY_KONFIGURACJE.md#czytane-tylko-w-p180-0)
- [Czytane tylko w Q1_180 (6)](docs/PARAMETRY_KONFIGURACJE.md#czytane-tylko-w-q1_180-6)
- [Czytane tylko w Q2_180 (0)](docs/PARAMETRY_KONFIGURACJE.md#czytane-tylko-w-q2_180-0)
- [Czytane tylko w Q3_180 (0)](docs/PARAMETRY_KONFIGURACJE.md#czytane-tylko-w-q3_180-0)
- [Czytane tylko w S180 (0)](docs/PARAMETRY_KONFIGURACJE.md#czytane-tylko-w-s180-0)
- [Czytane tylko w W180 (1)](docs/PARAMETRY_KONFIGURACJE.md#czytane-tylko-w-w180-1)
- [Czytane tylko w X180 (0)](docs/PARAMETRY_KONFIGURACJE.md#czytane-tylko-w-x180-0)
- [Nieczytane w żadnym scenariuszu – zapisywalne (kandydaci na martwe/zależne od funkcji)](docs/PARAMETRY_KONFIGURACJE.md#nieczytane-w-żadnym-scenariuszu--zapisywalne-kandydaci-na-martwezależne-od-funkcji)

### `docs/PARAMETRY_MARTWE.md`
parametry czytane / nieczytane (hooki + analiza statyczna v2, r.88) — 753 linii
- [Zapisywalne, nieczytane w testowanych scenariuszach](docs/PARAMETRY_MARTWE.md#zapisywalne-nieczytane-w-testowanych-scenariuszach)
- [Czytane przez logikę](docs/PARAMETRY_MARTWE.md#czytane-przez-logikę)
- [Runda 88 – klasyfikacja listy „zapisywalne nieczytane” po analizie statycznej v2 (`tools/static_access.py` CFG, `tools/static_this.py`)](docs/PARAMETRY_MARTWE.md#runda-88--klasyfikacja-listy-zapisywalne-nieczytane-po-analizie-statycznej-v2-toolsstatic_accesspy-cfg-toolsstatic_thispy)
  - [Czytane statycznie (funkcja @ instrukcja)](docs/PARAMETRY_MARTWE.md#czytane-statycznie-funkcja--instrukcja)
  - [Bez odczytu (dynamicznie i statycznie)](docs/PARAMETRY_MARTWE.md#bez-odczytu-dynamicznie-i-statycznie)

### `docs/PERYFERIA.md`
statyczny katalog 1353 funkcji (rozmiar, callees, stringi, peryferia) i mapa peryferiów — 42 linii

### `docs/PINY.md`
mapa pinów MCU z konfiguracji GPIO (AF, kierunki) — 88 linii

### `docs/PLAN_TESTOW_SPRZET.md`
plan testów na sprzęcie: fazy A (podsłuch) – D (cykl zamknięty), kryteria, otwarte pytania [Ś]/[N] — 78 linii
- [0. Wymagania i decyzje (do ustalenia z Tobą)](docs/PLAN_TESTOW_SPRZET.md#0-wymagania-i-decyzje-do-ustalenia-z-tobą)
- [Faza A – podsłuch pasywny (oryginalny panel steruje, my tylko słuchamy)](docs/PLAN_TESTOW_SPRZET.md#faza-a--podsłuch-pasywny-oryginalny-panel-steruje-my-tylko-słuchamy)
- [Faza B – odczyt aktywny przez magistralę (po A, tylko SDO *read*, tylko na kotle w stanie 0 lub przy zgodzie)](docs/PLAN_TESTOW_SPRZET.md#faza-b--odczyt-aktywny-przez-magistralę-po-a-tylko-sdo-read-tylko-na-kotle-w-stanie-0-lub-przy-zgodzie)
- [Faza C – stół z zamiennikiem (dopiero po A/B; bez oryginalnego panelu; kocioł w stanie 0 lub same moduły na stole)](docs/PLAN_TESTOW_SPRZET.md#faza-c--stół-z-zamiennikiem-dopiero-po-ab-bez-oryginalnego-panelu-kocioł-w-stanie-0-lub-same-moduły-na-stole)
- [Próba osobna – ustępowanie oryginalnego panelu (E1)](docs/PLAN_TESTOW_SPRZET.md#próba-osobna--ustępowanie-oryginalnego-panelu-e1)
- [Faza D – pełny cykl zamknięty (po C, nadzór człowieka, STB sprawny)](docs/PLAN_TESTOW_SPRZET.md#faza-d--pełny-cykl-zamknięty-po-c-nadzór-człowieka-stb-sprawny)
- [Kolejność i kryteria przejścia](docs/PLAN_TESTOW_SPRZET.md#kolejność-i-kryteria-przejścia)
- [Co mogę zrobić bez sprzętu przed testami (przygotowanie)](docs/PLAN_TESTOW_SPRZET.md#co-mogę-zrobić-bez-sprzętu-przed-testami-przygotowanie)

### `docs/PRESETY_MODELI.md`
23 presety modeli kotłów (zestawy nastaw), m.in. 180 Draco Bio Compact — 21 linii
- [Typ kotła](docs/PRESETY_MODELI.md#typ-kotła)
- [Modele (numer zestawu; nazwa; moc nominalna kW)](docs/PRESETY_MODELI.md#modele-numer-zestawu-nazwa-moc-nominalna-kw)
- [Presety – pełna tabela](docs/PRESETY_MODELI.md#presety--pełna-tabela)
- [Wnioski dla RE i zamiennika [Ś]](docs/PRESETY_MODELI.md#wnioski-dla-re-i-zamiennika-ś)

### `docs/PROMPTY_GUI_PER_EKRAN.md`
osobne prompty dla Gemini na każdy ekran GUI + wspólny wstęp stylu — 129 linii
- [Wspólny wstęp (wklej przed każdym promptem)](docs/PROMPTY_GUI_PER_EKRAN.md#wspólny-wstęp-wklej-przed-każdym-promptem)
- [01_glowny – Główny](docs/PROMPTY_GUI_PER_EKRAN.md#01_glowny--główny)
- [02_menu – MENU](docs/PROMPTY_GUI_PER_EKRAN.md#02_menu--menu)
- [03_kociol – KOCIOŁ](docs/PROMPTY_GUI_PER_EKRAN.md#03_kociol--kocioł)
- [04_palnik – PALNIK](docs/PROMPTY_GUI_PER_EKRAN.md#04_palnik--palnik)
- [05_palnik_serwis – PALNIK – serwis](docs/PROMPTY_GUI_PER_EKRAN.md#05_palnik_serwis--palnik--serwis)
- [06_paliwo – Paliwo](docs/PROMPTY_GUI_PER_EKRAN.md#06_paliwo--paliwo)
- [07_ogrzewanie – OGRZEWANIE 1](docs/PROMPTY_GUI_PER_EKRAN.md#07_ogrzewanie--ogrzewanie-1)
- [08_cwu – CWU](docs/PROMPTY_GUI_PER_EKRAN.md#08_cwu--cwu)
- [09_bufor – BUFOR](docs/PROMPTY_GUI_PER_EKRAN.md#09_bufor--bufor)
- [10_solary – SOLARY](docs/PROMPTY_GUI_PER_EKRAN.md#10_solary--solary)
- [11_magazyn – MAGAZYN PALIWA](docs/PROMPTY_GUI_PER_EKRAN.md#11_magazyn--magazyn-paliwa)
- [12_kaskada – KASKADA](docs/PROMPTY_GUI_PER_EKRAN.md#12_kaskada--kaskada)
- [13_alarmy – HISTORIA ALARMÓW](docs/PROMPTY_GUI_PER_EKRAN.md#13_alarmy--historia-alarmów)
- [14_info – INFORMACJE O PROGRAMIE](docs/PROMPTY_GUI_PER_EKRAN.md#14_info--informacje-o-programie)
- [15_internet – INTERNET](docs/PROMPTY_GUI_PER_EKRAN.md#15_internet--internet)
- [16_test – TEST WYJŚĆ](docs/PROMPTY_GUI_PER_EKRAN.md#16_test--test-wyjść)
- [17_program – PROGRAM](docs/PROMPTY_GUI_PER_EKRAN.md#17_program--program)
- [18_edycja – Edycja parametru (modal)](docs/PROMPTY_GUI_PER_EKRAN.md#18_edycja--edycja-parametru-modal)
- [19_alarm – Baner alarmu](docs/PROMPTY_GUI_PER_EKRAN.md#19_alarm--baner-alarmu)
- [20_arkusz – Arkusz ikon i kolorów](docs/PROMPTY_GUI_PER_EKRAN.md#20_arkusz--arkusz-ikon-i-kolorów)

### `docs/PROTOKOL_CAN.md`
protokół CAN: SDO, PDO, moduły, mapa wejść/wyjść, heartbeat — 440 linii
- [1. Warstwa fizyczna / łącza](docs/PROTOKOL_CAN.md#1-warstwa-fizyczna--łącza)
- [2. Panel jako serwer SDO (węzeł 4) — **kluczowe dla ESP32** [W]](docs/PROTOKOL_CAN.md#2-panel-jako-serwer-sdo-węzeł-4--kluczowe-dla-esp32-w)
- [3. Ramki odbierane przez panel (fuzz 0x000–0x7FF, `docs/rx_fuzz.json`) [W: reakcja; Ś: znaczenie]](docs/PROTOKOL_CAN.md#3-ramki-odbierane-przez-panel-fuzz-0x0000x7ff-docsrx_fuzzjson-w-reakcja-ś-znaczenie)
- [4. Ramki wysyłane przez panel – pełna lista (runda 98) [W emulacja]](docs/PROTOKOL_CAN.md#4-ramki-wysyłane-przez-panel--pełna-lista-runda-98-w-emulacja)
- [5. Wnioski dla zdalnego sterowania (ESP32)](docs/PROTOKOL_CAN.md#5-wnioski-dla-zdalnego-sterowania-esp32)
- [5b. Okresowe TX panelu](docs/PROTOKOL_CAN.md#5b-okresowe-tx-panelu)
- [6. Do zrobienia (otwarte)](docs/PROTOKOL_CAN.md#6-do-zrobienia-otwarte)
- [6a. Rozstrzygnięcie: logika sterowania jest w panelu, CAN IO BIG to "dumb I/O" [Ś]](docs/PROTOKOL_CAN.md#6a-rozstrzygnięcie-logika-sterowania-jest-w-panelu-can-io-big-to-dumb-io-ś)
- [7. Mapa wyjść CAN IO BIG (eksperyment emulacyjny, pewność: NISKA–ŚREDNIA)](docs/PROTOKOL_CAN.md#7-mapa-wyjść-can-io-big-eksperyment-emulacyjny-pewność-niskaśrednia)
- [8. Wstrzykiwanie symulowanych TPDO (`tools/tpdo_inject.py`, surowe: `docs/tpdo_inject_raw.json`) [emulacja, pewność niska–średnia]](docs/PROTOKOL_CAN.md#8-wstrzykiwanie-symulowanych-tpdo-toolstpdo_injectpy-surowe-docstpdo_inject_rawjson-emulacja-pewność-niskaśrednia)
- [9. Mapa wejść TPDO → parametry (`tools/chan_sweep.py`, `docs/chan_sweep_raw.json`) [emulacja, pewność ŚREDNIA]](docs/PROTOKOL_CAN.md#9-mapa-wejść-tpdo--parametry-toolschan_sweeppy-docschan_sweep_rawjson-emulacja-pewność-średnia)
- [9a. Dodatek – niezmapowane słowa TPDO CAN IO/BIG (CAN IO 0/1 TPDO2–4, BIG TPDO1 w0–w2/TPDO4)](docs/PROTOKOL_CAN.md#9a-dodatek--niezmapowane-słowa-tpdo-can-iobig-can-io-01-tpdo24-big-tpdo1-w0w2tpdo4)
- [9b. Dodatek – jak obieg CO wybiera źródło temperatury pokojowej (pewność: Ś)](docs/PROTOKOL_CAN.md#9b-dodatek--jak-obieg-co-wybiera-źródło-temperatury-pokojowej-pewność-ś)
- [5c. Dodatek – pełny profil okresowych TX przy obecności symulowanych modułów (`docs/tx_profile2.md`)](docs/PROTOKOL_CAN.md#5c-dodatek--pełny-profil-okresowych-tx-przy-obecności-symulowanych-modułów-docstx_profile2md)
- [7a. Dodatek – ponowny test wyjść fizycznych PRZY OBECNOŚCI realistycznych modułów: negatyw potwierdzony, mocniej](docs/PROTOKOL_CAN.md#7a-dodatek--ponowny-test-wyjść-fizycznych-przy-obecności-realistycznych-modułów-negatyw-potwierdzony-mocniej)
- [3a. Dodatek – potwierdzone numery węzłów SLAVE 1-3 (kaskada) [W]](docs/PROTOKOL_CAN.md#3a-dodatek--potwierdzone-numery-węzłów-slave-1-3-kaskada-w)
- [6a-bis. NMT/SYNC: panel ich nie wysyła [Ś]](docs/PROTOKOL_CAN.md#6a-bis-nmtsync-panel-ich-nie-wysyła-ś)
- [3b. Dodatek – VideRoom: mapowanie bajtów TPDO1 (0x1E4-0x1E7) nieudane, wymaga parowania PIN](docs/PROTOKOL_CAN.md#3b-dodatek--videroom-mapowanie-bajtów-tpdo1-0x1e4-0x1e7-nieudane-wymaga-parowania-pin)
- [3c. Sprostowanie: węzły 0x48-0x4C i 0x78,0x7F to NIE "CAN IO MINI"/"CAN GATEWAY" — to czujniki radiowe i magazyn paliwa [W]](docs/PROTOKOL_CAN.md#3c-sprostowanie-węzły-0x48-0x4c-i-0x780x7f-to-nie-can-io-minican-gateway--to-czujniki-radiowe-i-magazyn-paliwa-w)
- [3d. Potwierdzenie: węzły 0x54/0x55 to Airflowmeter 1/2 (przepływomierz powietrza spalania) [W]](docs/PROTOKOL_CAN.md#3d-potwierdzenie-węzły-0x540x55-to-airflowmeter-12-przepływomierz-powietrza-spalania-w)
- [3e. Węzeł 0x57 = druga połowa CAN IO BIG [W emulacja r.99]](docs/PROTOKOL_CAN.md#3e-węzeł-0x57--druga-połowa-can-io-big-w-emulacja-r99)
- [5d. Ramka `0x201` = moc dmuchawy dla węzła 1 (RPDO) [W]](docs/PROTOKOL_CAN.md#5d-ramka-0x201--moc-dmuchawy-dla-węzła-1-rpdo-w)
- [7b. Przyczyna wcześniejszych negatywów testów wyjść: wartość 1 = „wymuś WYŁ”, nie „ZAŁ” [W]](docs/PROTOKOL_CAN.md#7b-przyczyna-wcześniejszych-negatywów-testów-wyjść-wartość-1--wymuś-wył-nie-zał-w)
- [7c. MAPA WYJŚĆ FIZYCZNYCH → bity RPDO (test = 2, wymuszone ZAŁ) [W, emulacja]](docs/PROTOKOL_CAN.md#7c-mapa-wyjść-fizycznych--bity-rpdo-test--2-wymuszone-zał-w-emulacja)
- [3f. VideRoom (0x64–0x67) i CAN IO Mini (0x78…): układ ramek z kodu [Ś, statycznie]](docs/PROTOKOL_CAN.md#3f-videroom-0x640x67-i-can-io-mini-0x78-układ-ramek-z-kodu-ś-statycznie)
- [7d. Weryfikacja mapy wyjść w NORMALNYM cyklu pellet (runda 59) [W emulacja]](docs/PROTOKOL_CAN.md#7d-weryfikacja-mapy-wyjść-w-normalnym-cyklu-pellet-runda-59-w-emulacja)
- [9b. Mapa wejść z włączonym buforem/CWU/solarem, węzły 0x40–0x47, 0x56, 0x57 (runda 60) [W emulacja]](docs/PROTOKOL_CAN.md#9b-mapa-wejść-z-włączonym-buforemcwusolarem-węzły-0x400x47-0x56-0x57-runda-60-w-emulacja)
- [7e. Uzupełnienie (runda 69): testy palnika z obecnym modułem IO BIG [W]](docs/PROTOKOL_CAN.md#7e-uzupełnienie-runda-69-testy-palnika-z-obecnym-modułem-io-big-w)
- [7f. Mapa wyjść z obecnymi wszystkimi modułami (runda 71) [W]](docs/PROTOKOL_CAN.md#7f-mapa-wyjść-z-obecnymi-wszystkimi-modułami-runda-71-w)
- [9c. Dodatkowy magazyn paliwa (runda 86) [W]](docs/PROTOKOL_CAN.md#9c-dodatkowy-magazyn-paliwa-runda-86-w)
- [10. CAN IO BIG (0x56) z prawdziwego kotła: konfiguracja PDO (skan SDO v1, TeklaPelletCANv2) [W]](docs/PROTOKOL_CAN.md#10-can-io-big-0x56-z-prawdziwego-kotła-konfiguracja-pdo-skan-sdo-v1-teklapelletcanv2-w)
- [Nazwy węzłów wg producenta (`0x0801F9B2`, runda 94) [W]](docs/PROTOKOL_CAN.md#nazwy-węzłów-wg-producenta-0x0801f9b2-runda-94-w)

### `docs/RAPORT_FW2213TK.md`
wstępny raport: baza, wektory, zegary, zadania RTOS, stringi, CRC — 91 linii
- [1. Najważniejsze wnioski](docs/RAPORT_FW2213TK.md#1-najważniejsze-wnioski)
- [2. Mapa pamięci (adresy z bazą 0x08010000)](docs/RAPORT_FW2213TK.md#2-mapa-pamięci-adresy-z-bazą-0x08010000)
- [3. Tablica wektorów (plik 0x00, adres 0x08010000)](docs/RAPORT_FW2213TK.md#3-tablica-wektorów-plik-0x00-adres-0x08010000)
- [4. Parametry sterownika (baza wiedzy o protokole/UI)](docs/RAPORT_FW2213TK.md#4-parametry-sterownika-baza-wiedzy-o-protokoleui)
  - [Moduły i modele (ciągi)](docs/RAPORT_FW2213TK.md#moduły-i-modele-ciągi)
- [5. Zadania RTOS i CAN](docs/RAPORT_FW2213TK.md#5-zadania-rtos-i-can)
- [6. Taktowanie (SystemInit 0x08074518)](docs/RAPORT_FW2213TK.md#6-taktowanie-systeminit-0x08074518)
- [7. Czego nie zrobiono / otwarte](docs/RAPORT_FW2213TK.md#7-czego-nie-zrobiono--otwarte)
- [8. Odtwarzalność](docs/RAPORT_FW2213TK.md#8-odtwarzalność)

### `docs/README.md`
ESTYMA_RE – indeks dokumentacji (CZYTAJ NAJPIERW) — 59 linii
- [Szybki start dla nowej sesji](docs/README.md#szybki-start-dla-nowej-sesji)
- [Opis obrazu i zasady od użytkownika (punkt odniesienia)](docs/README.md#opis-obrazu-i-zasady-od-użytkownika-punkt-odniesienia)
- [Mapa dokumentów](docs/README.md#mapa-dokumentów)
- [Wyniki w skrócie [wszystko z analizy statycznej + emulacji, NIE ze sprzętu]](docs/README.md#wyniki-w-skrócie-wszystko-z-analizy-statycznej--emulacji-nie-ze-sprzętu)
- [Jak odtwarzać kluczowe wyniki](docs/README.md#jak-odtwarzać-kluczowe-wyniki)
- [Zakres „do zrobienia” (pełny RE)](docs/README.md#zakres-do-zrobienia-pełny-re)
- [Poza zakresem (nie zlecone)](docs/README.md#poza-zakresem-nie-zlecone)
- [Dekompilacja Ghidra](docs/README.md#dekompilacja-ghidra)

### `docs/REGULATORY_PID.md`
regulator mocy PID: wzór, nastawy, pomiary; charakterystyki dmuchawy — 221 linii
- [Regulator mocy palnika („Pwr reg.”)](docs/REGULATORY_PID.md#regulator-mocy-palnika-pwr-reg)
- [Charakterystyki dmuchawy i wentylatora spalin (moc % → obroty %)](docs/REGULATORY_PID.md#charakterystyki-dmuchawy-i-wentylatora-spalin-moc---obroty-)
- [Dozowanie paliwa](docs/REGULATORY_PID.md#dozowanie-paliwa)
- [Regulator PID mocy – odczyt z kodu i emulacji (runda 28, `tools/pid_probe.py`)](docs/REGULATORY_PID.md#regulator-pid-mocy--odczyt-z-kodu-i-emulacji-runda-28-toolspid_probepy)
- [Odpowiedź regulatora PID na uchyb (`tools/pid_step.py`, zadana 65 °C, stan 5, domyślne nastawy)](docs/REGULATORY_PID.md#odpowiedź-regulatora-pid-na-uchyb-toolspid_steppy-zadana-65-c-stan-5-domyślne-nastawy)
- [Dokładny wzór regulatora (runda 29: biblioteka PID `0x080262B6` / `0x08026310`, stała `0x08069420 = 10000.0f`) [W]](docs/REGULATORY_PID.md#dokładny-wzór-regulatora-runda-29-biblioteka-pid-0x080262b6--0x08026310-stała-0x08069420--100000f-w)
- [Jak wyjście PID trafia do palnika (`boiler_main_tick`, `0x08068BD8..0x08068C3A`) [W co do przepływu, Ś co do nazw]](docs/REGULATORY_PID.md#jak-wyjście-pid-trafia-do-palnika-boiler_main_tick-0x08068bd80x08068c3a-w-co-do-przepływu-ś-co-do-nazw)
- [Dmuchawa w fazach palnika (runda 30, `tools/blower_probe.py`) [W – drewno]](docs/REGULATORY_PID.md#dmuchawa-w-fazach-palnika-runda-30-toolsblower_probepy-w--drewno)
- [Runda 31 – weryfikacja modelu PID, moc → dmuchawa, korekta „pułapu” (`pid_neg.py`, `pid_cap.py`)](docs/REGULATORY_PID.md#runda-31--weryfikacja-modelu-pid-moc--dmuchawa-korekta-pułapu-pid_negpy-pid_cappy)
- [Runda 32 – funkcja ustawienia mocy palnika (`0x08063E48`, vtable palnika +4; `tools/cap_probe.py`) [W]](docs/REGULATORY_PID.md#runda-32--funkcja-ustawienia-mocy-palnika-0x08063e48-vtable-palnika-4-toolscap_probepy-w)
- [Runda 33 – od mocy zadanej do dozowania paliwa (modulacja, `0x0806391C..0x08063B3A`) [W co do przepływu, Ś co do nazw]](docs/REGULATORY_PID.md#runda-33--od-mocy-zadanej-do-dozowania-paliwa-modulacja-0x0806391c0x08063b3a-w-co-do-przepływu-ś-co-do-nazw)
- [Runda 34 – weryfikacja dozowania i watchdoga płomienia w emulacji (`tools/dose_probe.py`) [W]](docs/REGULATORY_PID.md#runda-34--weryfikacja-dozowania-i-watchdoga-płomienia-w-emulacji-toolsdose_probepy-w)
- [Runda 35 – korekta nazw: pola dozowania to parametry użytkownika [W]](docs/REGULATORY_PID.md#runda-35--korekta-nazw-pola-dozowania-to-parametry-użytkownika-w)
- [Odpowiedź PID przy uchybie ujemnym (runda 50) [W emulacja]](docs/REGULATORY_PID.md#odpowiedź-pid-przy-uchybie-ujemnym-runda-50-w-emulacja)
- [Wpływ „Pwr reg. speed” (0x225A) (runda 51) [W emulacja]](docs/REGULATORY_PID.md#wpływ-pwr-reg-speed-0x225a-runda-51-w-emulacja)

### `docs/SPECYFIKACJA_STEROWANIA.md`
NIEAKTUALNY indeks z rund ≤ 30 — 63 linii
- [Uzgodnienia między źródłami](docs/SPECYFIKACJA_STEROWANIA.md#uzgodnienia-między-źródłami)
- [Najbliższe kroki](docs/SPECYFIKACJA_STEROWANIA.md#najbliższe-kroki)
- [Aktualizacja (rundy 21–24)](docs/SPECYFIKACJA_STEROWANIA.md#aktualizacja-rundy-2124)
- [Aktualizacja (rundy 25–38)](docs/SPECYFIKACJA_STEROWANIA.md#aktualizacja-rundy-2538)
- [Aktualizacja (rundy 39–44): model spalania pellet vs drewno [W emulacja]](docs/SPECYFIKACJA_STEROWANIA.md#aktualizacja-rundy-3944-model-spalania-pellet-vs-drewno-w-emulacja)

### `docs/SPEC_GUI_DLA_GEMINI.md`
brief GUI dla Gemini: ekran→widget→warunek→parametry, wytyczne wizualne, gotowy prompt — 375 linii
- [1. Parametry sprzętowe](docs/SPEC_GUI_DLA_GEMINI.md#1-parametry-sprzętowe)
- [2. Wytyczne wizualne](docs/SPEC_GUI_DLA_GEMINI.md#2-wytyczne-wizualne)
- [3. Nawigacja (graf)](docs/SPEC_GUI_DLA_GEMINI.md#3-nawigacja-graf)
- [4. Ekrany – opis widgetów i warunków](docs/SPEC_GUI_DLA_GEMINI.md#4-ekrany--opis-widgetów-i-warunków)
- [5. Tabela: ekran → widget → warunek → parametry](docs/SPEC_GUI_DLA_GEMINI.md#5-tabela-ekran--widget--warunek--parametry)
  - [Widok 1 – Ekran główny (kafle: Ogrzewanie 1/2, CWU, Kocioł; pasek dolny)](docs/SPEC_GUI_DLA_GEMINI.md#widok-1--ekran-główny-kafle-ogrzewanie-12-cwu-kocioł-pasek-dolny)
  - [Widok 2 – MENU (lista; pozycje warunkowe)](docs/SPEC_GUI_DLA_GEMINI.md#widok-2--menu-lista-pozycje-warunkowe)
  - [Widok 5 – KOCIOŁ (ciśnienie, energia, T. powrotu)](docs/SPEC_GUI_DLA_GEMINI.md#widok-5--kocioł-ciśnienie-energia-t-powrotu)
  - [Widok 8 – PALNIK (jasność, obroty, T. palnika)](docs/SPEC_GUI_DLA_GEMINI.md#widok-8--palnik-jasność-obroty-t-palnika)
  - [Widok 11 – Ogrzewanie/CWU – tryb (A)](docs/SPEC_GUI_DLA_GEMINI.md#widok-11--ogrzewaniecwu--tryb-a)
  - [Widok 14 – Ogrzewanie/CWU – tryb (B)](docs/SPEC_GUI_DLA_GEMINI.md#widok-14--ogrzewaniecwu--tryb-b)
  - [Widok 17 – INTERNET (zmiany zdalne, WiFi)](docs/SPEC_GUI_DLA_GEMINI.md#widok-17--internet-zmiany-zdalne-wifi)
  - [Widok 19 – BUFOR](docs/SPEC_GUI_DLA_GEMINI.md#widok-19--bufor)
  - [Widok 22 – SOLARY](docs/SPEC_GUI_DLA_GEMINI.md#widok-22--solary)
  - [Widok 24 – MAGAZYN PALIWA](docs/SPEC_GUI_DLA_GEMINI.md#widok-24--magazyn-paliwa)
  - [Widok 26 – KASKADA](docs/SPEC_GUI_DLA_GEMINI.md#widok-26--kaskada)
  - [Widok 28 – NASTAWY (histereza)](docs/SPEC_GUI_DLA_GEMINI.md#widok-28--nastawy-histereza)
  - [Widok 29 – HISTORIA ALARMÓW](docs/SPEC_GUI_DLA_GEMINI.md#widok-29--historia-alarmów)
  - [Widok 31 – INFO](docs/SPEC_GUI_DLA_GEMINI.md#widok-31--info)
  - [Widok 33 – TEST WYJŚĆ](docs/SPEC_GUI_DLA_GEMINI.md#widok-33--test-wyjść)
  - [Widok 34 – PROGRAM (harmonogram Pn/Wt…)](docs/SPEC_GUI_DLA_GEMINI.md#widok-34--program-harmonogram-pnwt)
  - [Widok 35 – PALNIK (<)](docs/SPEC_GUI_DLA_GEMINI.md#widok-35--palnik-)
  - [Widok 36 – SIEĆ](docs/SPEC_GUI_DLA_GEMINI.md#widok-36--sieć)
- [6. Gotowy prompt dla Gemini (wklej wraz z załączonymi zrzutami `ekran_01/02/05/06/08.png` jako referencją układu)](docs/SPEC_GUI_DLA_GEMINI.md#6-gotowy-prompt-dla-gemini-wklej-wraz-z-załączonymi-zrzutami-ekran_0102050608png-jako-referencją-układu)

### `docs/SPRZET_PANELU.md`
Sprzęt panelu igneoTOUCH (z RE FW2213TK) — wyświetlacz, dotyk, pamięć, zegary — 53 linii
- [1. MCU i zegary [W]](docs/SPRZET_PANELU.md#1-mcu-i-zegary-w)
- [2. Wyświetlacz [W]](docs/SPRZET_PANELU.md#2-wyświetlacz-w)
- [3. Pamięć zewnętrzna [W]](docs/SPRZET_PANELU.md#3-pamięć-zewnętrzna-w)
- [4. Dotyk [W]](docs/SPRZET_PANELU.md#4-dotyk-w)
- [5. Inne piny/peryferia (znane / nieznane)](docs/SPRZET_PANELU.md#5-inne-pinyperyferia-znane--nieznane)
- [6. Wnioski: wymiana panelu / dotyku](docs/SPRZET_PANELU.md#6-wnioski-wymiana-panelu--dotyku)

### `docs/STEROWANIE_ZDALNE.md`
Sterowanie zdalne / zastąpienie panelu — specyfikacja dla ESP32 (z RE FW2213TK) — 63 linii
- [0. Dwa tryby użycia](docs/STEROWANIE_ZDALNE.md#0-dwa-tryby-użycia)
- [1. Warstwa fizyczna [W/Ś]](docs/STEROWANIE_ZDALNE.md#1-warstwa-fizyczna-wś)
- [2. Tryb A — SDO do panelu (węzeł 4) [W] (§2)](docs/STEROWANIE_ZDALNE.md#2-tryb-a--sdo-do-panelu-węzeł-4-w-2)
- [3. Tryb B — co panel nadaje do modułów [W/Ś]](docs/STEROWANIE_ZDALNE.md#3-tryb-b--co-panel-nadaje-do-modułów-wś)
  - [3.1 Mapa wyjść (RPDO → fizyczne) [W, §7c]](docs/STEROWANIE_ZDALNE.md#31-mapa-wyjść-rpdo--fizyczne-w-7c)
  - [3.2 Wejścia (TPDO → panel) [W/Ś] (§3, §9)](docs/STEROWANIE_ZDALNE.md#32-wejścia-tpdo--panel-wś-3-9)
- [4. Czego brakuje / ryzyka](docs/STEROWANIE_ZDALNE.md#4-czego-brakuje--ryzyka)

### `docs/WARIANTY_MODULOW.md`
które wyjście i czujnik siedzi w której ramce, zależnie od wariantu modułów (generowany) — 134 linii
- [Moduły wymagane i alarm przy braku](docs/WARIANTY_MODULOW.md#moduły-wymagane-i-alarm-przy-braku)
- [Wyjścia: bity po wymuszeniu testu (1 = WYŁ / 2 = ZAŁ)](docs/WARIANTY_MODULOW.md#wyjścia-bity-po-wymuszeniu-testu-1--wył--2--zał)
- [Wejścia: słowo ramki TPDO → parametr](docs/WARIANTY_MODULOW.md#wejścia-słowo-ramki-tpdo--parametr)

### `docs/WERYFIKACJA_EMULACJA.md`
sprawdzenie treści opisów w emulatorze (r.96): teza, wartość oczekiwana, zmierzona, wynik — 526 linii

### `docs/auto/AUDYT_W.md`
generowane: sprawdzenie wpisów [W] z kodem — 15 linii
- [Potwierdzone ręcznie (automat ich nie widzi)](docs/auto/AUDYT_W.md#potwierdzone-ręcznie-automat-ich-nie-widzi)

### `docs/auto/KARTY_FUNKCJI.md`
generowane: karta każdej funkcji logiki — 2588 linii
  - [0x080101AC FUN_080101ac](docs/auto/KARTY_FUNKCJI.md#0x080101ac-fun_080101ac)
  - [0x08010E34 FUN_08010e34](docs/auto/KARTY_FUNKCJI.md#0x08010e34-fun_08010e34)
  - [0x08010E38 FUN_08010e38](docs/auto/KARTY_FUNKCJI.md#0x08010e38-fun_08010e38)
  - [0x08011A64 FUN_08011a64](docs/auto/KARTY_FUNKCJI.md#0x08011a64-fun_08011a64)
  - [0x08011AD2 LUKA_08011ad2](docs/auto/KARTY_FUNKCJI.md#0x08011ad2-luka_08011ad2)
  - [0x08011AE4 FUN_08011ae4](docs/auto/KARTY_FUNKCJI.md#0x08011ae4-fun_08011ae4)
  - [0x08011C00 FUN_08011c00](docs/auto/KARTY_FUNKCJI.md#0x08011c00-fun_08011c00)
  - [0x08011C28 LUKA_08011c28](docs/auto/KARTY_FUNKCJI.md#0x08011c28-luka_08011c28)
  - [0x08011CE8 LUKA_08011ce8](docs/auto/KARTY_FUNKCJI.md#0x08011ce8-luka_08011ce8)
  - [0x0801D92C FUN_0801d92c](docs/auto/KARTY_FUNKCJI.md#0x0801d92c-fun_0801d92c)
  - [0x0801D93A FUN_0801d93a](docs/auto/KARTY_FUNKCJI.md#0x0801d93a-fun_0801d93a)
  - [0x0801D9AC FUN_0801d9ac](docs/auto/KARTY_FUNKCJI.md#0x0801d9ac-fun_0801d9ac)
  - [0x0801D9CE LUKA_0801d9ce](docs/auto/KARTY_FUNKCJI.md#0x0801d9ce-luka_0801d9ce)
  - [0x0801D9EE FUN_0801d9ee](docs/auto/KARTY_FUNKCJI.md#0x0801d9ee-fun_0801d9ee)
  - [0x0801DABA FUN_0801daba](docs/auto/KARTY_FUNKCJI.md#0x0801daba-fun_0801daba)
  - [0x0801DB30 FUN_0801db30](docs/auto/KARTY_FUNKCJI.md#0x0801db30-fun_0801db30)
  - [0x0801DB78 FUN_0801db78](docs/auto/KARTY_FUNKCJI.md#0x0801db78-fun_0801db78)
  - [0x0801DBD2 FUN_0801dbd2](docs/auto/KARTY_FUNKCJI.md#0x0801dbd2-fun_0801dbd2)
  - [0x0801DC44 FUN_0801dc44](docs/auto/KARTY_FUNKCJI.md#0x0801dc44-fun_0801dc44)
  - [0x0801DC6C FUN_0801dc6c](docs/auto/KARTY_FUNKCJI.md#0x0801dc6c-fun_0801dc6c)
  - [0x0801DC9C FUN_0801dc9c](docs/auto/KARTY_FUNKCJI.md#0x0801dc9c-fun_0801dc9c)
  - [0x0801DD22 FUN_0801dd22](docs/auto/KARTY_FUNKCJI.md#0x0801dd22-fun_0801dd22)
  - [0x0801DD2C FUN_0801dd2c](docs/auto/KARTY_FUNKCJI.md#0x0801dd2c-fun_0801dd2c)
  - [0x0801DD4C FUN_0801dd4c](docs/auto/KARTY_FUNKCJI.md#0x0801dd4c-fun_0801dd4c)
  - [0x0801DD6C FUN_0801dd6c](docs/auto/KARTY_FUNKCJI.md#0x0801dd6c-fun_0801dd6c)
  - [0x0801DD98 FUN_0801dd98](docs/auto/KARTY_FUNKCJI.md#0x0801dd98-fun_0801dd98)
  - [0x0801DDC0 FUN_0801ddc0](docs/auto/KARTY_FUNKCJI.md#0x0801ddc0-fun_0801ddc0)
  - [0x0801DDE4 FUN_0801dde4](docs/auto/KARTY_FUNKCJI.md#0x0801dde4-fun_0801dde4)
  - [0x0801DE44 FUN_0801de44](docs/auto/KARTY_FUNKCJI.md#0x0801de44-fun_0801de44)
  - [0x0801DF64 FUN_0801df64](docs/auto/KARTY_FUNKCJI.md#0x0801df64-fun_0801df64)
  - [0x0801DF82 LUKA_0801df82](docs/auto/KARTY_FUNKCJI.md#0x0801df82-luka_0801df82)
  - [0x0801DFC6 FUN_0801dfc6](docs/auto/KARTY_FUNKCJI.md#0x0801dfc6-fun_0801dfc6)
  - [0x0801E042 FUN_0801e042](docs/auto/KARTY_FUNKCJI.md#0x0801e042-fun_0801e042)
  - [0x0801E07A FUN_0801e07a](docs/auto/KARTY_FUNKCJI.md#0x0801e07a-fun_0801e07a)
  - [0x0801E0D0 FUN_0801e0d0](docs/auto/KARTY_FUNKCJI.md#0x0801e0d0-fun_0801e0d0)
  - [0x0801E11A FUN_0801e11a](docs/auto/KARTY_FUNKCJI.md#0x0801e11a-fun_0801e11a)
  - [0x0801E152 FUN_0801e152](docs/auto/KARTY_FUNKCJI.md#0x0801e152-fun_0801e152)
  - [0x0801E178 FUN_0801e178](docs/auto/KARTY_FUNKCJI.md#0x0801e178-fun_0801e178)
  - [0x0801E1B6 FUN_0801e1b6](docs/auto/KARTY_FUNKCJI.md#0x0801e1b6-fun_0801e1b6)
  - [0x0801E1C4 FUN_0801e1c4](docs/auto/KARTY_FUNKCJI.md#0x0801e1c4-fun_0801e1c4)
  - [0x0801E1E8 FUN_0801e1e8](docs/auto/KARTY_FUNKCJI.md#0x0801e1e8-fun_0801e1e8)
  - [0x0801E2D2 FUN_0801e2d2](docs/auto/KARTY_FUNKCJI.md#0x0801e2d2-fun_0801e2d2)
  - [0x0801E4CC FUN_0801e4cc](docs/auto/KARTY_FUNKCJI.md#0x0801e4cc-fun_0801e4cc)
  - [0x0801E508 FUN_0801e508](docs/auto/KARTY_FUNKCJI.md#0x0801e508-fun_0801e508)
  - [0x0801E58A FUN_0801e58a](docs/auto/KARTY_FUNKCJI.md#0x0801e58a-fun_0801e58a)
  - [0x0801E5C2 FUN_0801e5c2](docs/auto/KARTY_FUNKCJI.md#0x0801e5c2-fun_0801e5c2)
  - [0x0801E5FC FUN_0801e5fc](docs/auto/KARTY_FUNKCJI.md#0x0801e5fc-fun_0801e5fc)
  - [0x0801E7B0 FUN_0801e7b0](docs/auto/KARTY_FUNKCJI.md#0x0801e7b0-fun_0801e7b0)
  - [0x0801E7D0 FUN_0801e7d0](docs/auto/KARTY_FUNKCJI.md#0x0801e7d0-fun_0801e7d0)
  - [0x0801E85A FUN_0801e85a](docs/auto/KARTY_FUNKCJI.md#0x0801e85a-fun_0801e85a)
  - [0x0801E878 FUN_0801e878](docs/auto/KARTY_FUNKCJI.md#0x0801e878-fun_0801e878)
  - [0x0801EAB8 FUN_0801eab8](docs/auto/KARTY_FUNKCJI.md#0x0801eab8-fun_0801eab8)
  - [0x0801EB04 FUN_0801eb04](docs/auto/KARTY_FUNKCJI.md#0x0801eb04-fun_0801eb04)
  - [0x0801EB48 FUN_0801eb48](docs/auto/KARTY_FUNKCJI.md#0x0801eb48-fun_0801eb48)
  - [0x0801EB68 FUN_0801eb68](docs/auto/KARTY_FUNKCJI.md#0x0801eb68-fun_0801eb68)
  - [0x0801EBA0 FUN_0801eba0](docs/auto/KARTY_FUNKCJI.md#0x0801eba0-fun_0801eba0)
  - [0x0801EBB2 FUN_0801ebb2](docs/auto/KARTY_FUNKCJI.md#0x0801ebb2-fun_0801ebb2)
  - [0x0801EBC4 FUN_0801ebc4](docs/auto/KARTY_FUNKCJI.md#0x0801ebc4-fun_0801ebc4)
  - [0x0801EC6E FUN_0801ec6e](docs/auto/KARTY_FUNKCJI.md#0x0801ec6e-fun_0801ec6e)
  - [0x0801EC90 FUN_0801ec90](docs/auto/KARTY_FUNKCJI.md#0x0801ec90-fun_0801ec90)
  - [0x0801ECB8 FUN_0801ecb8](docs/auto/KARTY_FUNKCJI.md#0x0801ecb8-fun_0801ecb8)
  - [0x0801ECE4 FUN_0801ece4](docs/auto/KARTY_FUNKCJI.md#0x0801ece4-fun_0801ece4)
  - [0x0801ED10 FUN_0801ed10](docs/auto/KARTY_FUNKCJI.md#0x0801ed10-fun_0801ed10)
  - [0x0801ED86 FUN_0801ed86](docs/auto/KARTY_FUNKCJI.md#0x0801ed86-fun_0801ed86)
  - [0x0801EDA8 FUN_0801eda8](docs/auto/KARTY_FUNKCJI.md#0x0801eda8-fun_0801eda8)
  - [0x0801EDD0 FUN_0801edd0](docs/auto/KARTY_FUNKCJI.md#0x0801edd0-fun_0801edd0)
  - [0x0801EDE0 FUN_0801ede0](docs/auto/KARTY_FUNKCJI.md#0x0801ede0-fun_0801ede0)
  - [0x0801EE12 FUN_0801ee12](docs/auto/KARTY_FUNKCJI.md#0x0801ee12-fun_0801ee12)
  - [0x0801EE34 FUN_0801ee34](docs/auto/KARTY_FUNKCJI.md#0x0801ee34-fun_0801ee34)
  - [0x0801EE60 FUN_0801ee60](docs/auto/KARTY_FUNKCJI.md#0x0801ee60-fun_0801ee60)
  - [0x0801EE7E FUN_0801ee7e](docs/auto/KARTY_FUNKCJI.md#0x0801ee7e-fun_0801ee7e)
  - [0x0801EE9C FUN_0801ee9c](docs/auto/KARTY_FUNKCJI.md#0x0801ee9c-fun_0801ee9c)
  - [0x0801EEC8 FUN_0801eec8](docs/auto/KARTY_FUNKCJI.md#0x0801eec8-fun_0801eec8)
  - [0x0801EEEE FUN_0801eeee](docs/auto/KARTY_FUNKCJI.md#0x0801eeee-fun_0801eeee)
  - [0x0801EF04 FUN_0801ef04](docs/auto/KARTY_FUNKCJI.md#0x0801ef04-fun_0801ef04)
  - [0x0801EF3E FUN_0801ef3e](docs/auto/KARTY_FUNKCJI.md#0x0801ef3e-fun_0801ef3e)
  - [0x0801EF4E FUN_0801ef4e](docs/auto/KARTY_FUNKCJI.md#0x0801ef4e-fun_0801ef4e)
  - [0x0801EFE0 FUN_0801efe0](docs/auto/KARTY_FUNKCJI.md#0x0801efe0-fun_0801efe0)
  - [0x0801F042 FUN_0801f042](docs/auto/KARTY_FUNKCJI.md#0x0801f042-fun_0801f042)
  - [0x0801F04E FUN_0801f04e](docs/auto/KARTY_FUNKCJI.md#0x0801f04e-fun_0801f04e)
  - [0x0801F056 FUN_0801f056](docs/auto/KARTY_FUNKCJI.md#0x0801f056-fun_0801f056)
  - [0x0801F06A FUN_0801f06a](docs/auto/KARTY_FUNKCJI.md#0x0801f06a-fun_0801f06a)
  - [0x0801F0D0 FUN_0801f0d0](docs/auto/KARTY_FUNKCJI.md#0x0801f0d0-fun_0801f0d0)
  - [0x0801F150 FUN_0801f150](docs/auto/KARTY_FUNKCJI.md#0x0801f150-fun_0801f150)
  - [0x0801F184 FUN_0801f184](docs/auto/KARTY_FUNKCJI.md#0x0801f184-fun_0801f184)
  - [0x0801F1A6 FUN_0801f1a6](docs/auto/KARTY_FUNKCJI.md#0x0801f1a6-fun_0801f1a6)
  - [0x0801F1A8 FUN_0801f1a8](docs/auto/KARTY_FUNKCJI.md#0x0801f1a8-fun_0801f1a8)
  - [0x0801F1CA FUN_0801f1ca](docs/auto/KARTY_FUNKCJI.md#0x0801f1ca-fun_0801f1ca)
  - [0x0801F1DC FUN_0801f1dc](docs/auto/KARTY_FUNKCJI.md#0x0801f1dc-fun_0801f1dc)
  - [0x0801F224 FUN_0801f224](docs/auto/KARTY_FUNKCJI.md#0x0801f224-fun_0801f224)
  - [0x0801F246 FUN_0801f246](docs/auto/KARTY_FUNKCJI.md#0x0801f246-fun_0801f246)
  - [0x0801F27C FUN_0801f27c](docs/auto/KARTY_FUNKCJI.md#0x0801f27c-fun_0801f27c)
  - [0x0801F288 FUN_0801f288](docs/auto/KARTY_FUNKCJI.md#0x0801f288-fun_0801f288)
  - [0x0801F310 FUN_0801f310](docs/auto/KARTY_FUNKCJI.md#0x0801f310-fun_0801f310)
  - [0x0801F36C FUN_0801f36c](docs/auto/KARTY_FUNKCJI.md#0x0801f36c-fun_0801f36c)
  - [0x0801F3DC FUN_0801f3dc](docs/auto/KARTY_FUNKCJI.md#0x0801f3dc-fun_0801f3dc)
  - [0x0801F424 FUN_0801f424](docs/auto/KARTY_FUNKCJI.md#0x0801f424-fun_0801f424)
  - [0x0801F556 FUN_0801f556](docs/auto/KARTY_FUNKCJI.md#0x0801f556-fun_0801f556)
  - [0x0801F5E2 FUN_0801f5e2](docs/auto/KARTY_FUNKCJI.md#0x0801f5e2-fun_0801f5e2)
  - [0x0801F648 FUN_0801f648](docs/auto/KARTY_FUNKCJI.md#0x0801f648-fun_0801f648)
  - [0x0801F738 FUN_0801f738](docs/auto/KARTY_FUNKCJI.md#0x0801f738-fun_0801f738)
  - [0x0801F78E LUKA_0801f78e](docs/auto/KARTY_FUNKCJI.md#0x0801f78e-luka_0801f78e)
  - [0x0801F7B0 FUN_0801f7b0](docs/auto/KARTY_FUNKCJI.md#0x0801f7b0-fun_0801f7b0)
  - [0x0801F7BE FUN_0801f7be](docs/auto/KARTY_FUNKCJI.md#0x0801f7be-fun_0801f7be)
  - [0x0801F7DA FUN_0801f7da](docs/auto/KARTY_FUNKCJI.md#0x0801f7da-fun_0801f7da)
  - [0x0801F7F8 FUN_0801f7f8](docs/auto/KARTY_FUNKCJI.md#0x0801f7f8-fun_0801f7f8)
  - [0x0801F83E FUN_0801f83e](docs/auto/KARTY_FUNKCJI.md#0x0801f83e-fun_0801f83e)
  - [0x0801F848 FUN_0801f848](docs/auto/KARTY_FUNKCJI.md#0x0801f848-fun_0801f848)
  - [0x0801F868 FUN_0801f868](docs/auto/KARTY_FUNKCJI.md#0x0801f868-fun_0801f868)
  - [0x0801F894 FUN_0801f894](docs/auto/KARTY_FUNKCJI.md#0x0801f894-fun_0801f894)
  - [0x0801F8CA FUN_0801f8ca](docs/auto/KARTY_FUNKCJI.md#0x0801f8ca-fun_0801f8ca)
  - [0x0801F958 FUN_0801f958](docs/auto/KARTY_FUNKCJI.md#0x0801f958-fun_0801f958)
  - [0x0801F9B2 FUN_0801f9b2](docs/auto/KARTY_FUNKCJI.md#0x0801f9b2-fun_0801f9b2)
  - [0x0801FD78 FUN_0801fd78](docs/auto/KARTY_FUNKCJI.md#0x0801fd78-fun_0801fd78)
  - [0x0801FD98 FUN_0801fd98](docs/auto/KARTY_FUNKCJI.md#0x0801fd98-fun_0801fd98)
  - [0x0801FDC8 FUN_0801fdc8](docs/auto/KARTY_FUNKCJI.md#0x0801fdc8-fun_0801fdc8)
  - [0x0801FDE8 FUN_0801fde8](docs/auto/KARTY_FUNKCJI.md#0x0801fde8-fun_0801fde8)
  - [0x0801FE10 FUN_0801fe10](docs/auto/KARTY_FUNKCJI.md#0x0801fe10-fun_0801fe10)
  - [0x0801FE2C FUN_0801fe2c](docs/auto/KARTY_FUNKCJI.md#0x0801fe2c-fun_0801fe2c)
  - [0x0801FE50 FUN_0801fe50](docs/auto/KARTY_FUNKCJI.md#0x0801fe50-fun_0801fe50)
  - [0x0801FE68 FUN_0801fe68](docs/auto/KARTY_FUNKCJI.md#0x0801fe68-fun_0801fe68)
  - [0x0801FEA4 FUN_0801fea4](docs/auto/KARTY_FUNKCJI.md#0x0801fea4-fun_0801fea4)
  - [0x0801FEB4 FUN_0801feb4](docs/auto/KARTY_FUNKCJI.md#0x0801feb4-fun_0801feb4)
  - [0x0801FF24 FUN_0801ff24](docs/auto/KARTY_FUNKCJI.md#0x0801ff24-fun_0801ff24)
  - [0x0801FF3A FUN_0801ff3a](docs/auto/KARTY_FUNKCJI.md#0x0801ff3a-fun_0801ff3a)
  - [0x0801FF44 FUN_0801ff44](docs/auto/KARTY_FUNKCJI.md#0x0801ff44-fun_0801ff44)
  - [0x0801FF50 sdo_server_handler](docs/auto/KARTY_FUNKCJI.md#0x0801ff50-sdo_server_handler)
  - [0x0801FF70 FUN_0801ff70](docs/auto/KARTY_FUNKCJI.md#0x0801ff70-fun_0801ff70)
  - [0x080200D0 FUN_080200d0](docs/auto/KARTY_FUNKCJI.md#0x080200d0-fun_080200d0)
  - [0x080203EC FUN_080203ec](docs/auto/KARTY_FUNKCJI.md#0x080203ec-fun_080203ec)
  - [0x08020418 FUN_08020418](docs/auto/KARTY_FUNKCJI.md#0x08020418-fun_08020418)
  - [0x0802044C FUN_0802044c](docs/auto/KARTY_FUNKCJI.md#0x0802044c-fun_0802044c)
  - [0x08020468 FUN_08020468](docs/auto/KARTY_FUNKCJI.md#0x08020468-fun_08020468)
  - [0x080204A4 FUN_080204a4](docs/auto/KARTY_FUNKCJI.md#0x080204a4-fun_080204a4)
  - [0x08020530 FUN_08020530](docs/auto/KARTY_FUNKCJI.md#0x08020530-fun_08020530)
  - [0x08020604 FUN_08020604](docs/auto/KARTY_FUNKCJI.md#0x08020604-fun_08020604)
  - [0x08020640 FUN_08020640](docs/auto/KARTY_FUNKCJI.md#0x08020640-fun_08020640)
  - [0x08020648 FUN_08020648](docs/auto/KARTY_FUNKCJI.md#0x08020648-fun_08020648)
  - [0x0802065A LUKA_0802065a](docs/auto/KARTY_FUNKCJI.md#0x0802065a-luka_0802065a)
  - [0x0802066C FUN_0802066c](docs/auto/KARTY_FUNKCJI.md#0x0802066c-fun_0802066c)
  - [0x08020690 FUN_08020690](docs/auto/KARTY_FUNKCJI.md#0x08020690-fun_08020690)
  - [0x0802070A FUN_0802070a](docs/auto/KARTY_FUNKCJI.md#0x0802070a-fun_0802070a)
  - [0x0802075E FUN_0802075e](docs/auto/KARTY_FUNKCJI.md#0x0802075e-fun_0802075e)
  - [0x0802078C FUN_0802078c](docs/auto/KARTY_FUNKCJI.md#0x0802078c-fun_0802078c)
  - [0x080207E0 LUKA_080207e0](docs/auto/KARTY_FUNKCJI.md#0x080207e0-luka_080207e0)
  - [0x0802089C FUN_0802089c](docs/auto/KARTY_FUNKCJI.md#0x0802089c-fun_0802089c)
  - [0x080208A4 FUN_080208a4](docs/auto/KARTY_FUNKCJI.md#0x080208a4-fun_080208a4)
  - [0x080208AC FUN_080208ac](docs/auto/KARTY_FUNKCJI.md#0x080208ac-fun_080208ac)
  - [0x080208C4 FUN_080208c4](docs/auto/KARTY_FUNKCJI.md#0x080208c4-fun_080208c4)
  - [0x080208E8 FUN_080208e8](docs/auto/KARTY_FUNKCJI.md#0x080208e8-fun_080208e8)
  - [0x08020924 flame_detector_update](docs/auto/KARTY_FUNKCJI.md#0x08020924-flame_detector_update)
  - [0x08020966 FUN_08020966](docs/auto/KARTY_FUNKCJI.md#0x08020966-fun_08020966)
  - [0x08020974 FUN_08020974](docs/auto/KARTY_FUNKCJI.md#0x08020974-fun_08020974)
  - [0x080209BE FUN_080209be](docs/auto/KARTY_FUNKCJI.md#0x080209be-fun_080209be)
  - [0x08020A44 FUN_08020a44](docs/auto/KARTY_FUNKCJI.md#0x08020a44-fun_08020a44)
  - [0x08020A48 FUN_08020a48](docs/auto/KARTY_FUNKCJI.md#0x08020a48-fun_08020a48)
  - [0x08020A9A FUN_08020a9a](docs/auto/KARTY_FUNKCJI.md#0x08020a9a-fun_08020a9a)
  - [0x08020AD6 FUN_08020ad6](docs/auto/KARTY_FUNKCJI.md#0x08020ad6-fun_08020ad6)
  - [0x08020ADC FUN_08020adc](docs/auto/KARTY_FUNKCJI.md#0x08020adc-fun_08020adc)
  - [0x08020B10 FUN_08020b10](docs/auto/KARTY_FUNKCJI.md#0x08020b10-fun_08020b10)
  - [0x08020B6A FUN_08020b6a](docs/auto/KARTY_FUNKCJI.md#0x08020b6a-fun_08020b6a)
  - [0x08020B6E FUN_08020b6e](docs/auto/KARTY_FUNKCJI.md#0x08020b6e-fun_08020b6e)
  - [0x08020B74 FUN_08020b74](docs/auto/KARTY_FUNKCJI.md#0x08020b74-fun_08020b74)
  - [0x08020B9C FUN_08020b9c](docs/auto/KARTY_FUNKCJI.md#0x08020b9c-fun_08020b9c)
  - [0x08020BCE FUN_08020bce](docs/auto/KARTY_FUNKCJI.md#0x08020bce-fun_08020bce)
  - [0x08020BD4 FUN_08020bd4](docs/auto/KARTY_FUNKCJI.md#0x08020bd4-fun_08020bd4)
  - [0x08020BFC FUN_08020bfc](docs/auto/KARTY_FUNKCJI.md#0x08020bfc-fun_08020bfc)
  - [0x08020CB4 FUN_08020cb4](docs/auto/KARTY_FUNKCJI.md#0x08020cb4-fun_08020cb4)
  - [0x08020CD2 FUN_08020cd2](docs/auto/KARTY_FUNKCJI.md#0x08020cd2-fun_08020cd2)
  - [0x08020D50 FUN_08020d50](docs/auto/KARTY_FUNKCJI.md#0x08020d50-fun_08020d50)
  - [0x08020D74 FUN_08020d74](docs/auto/KARTY_FUNKCJI.md#0x08020d74-fun_08020d74)
  - [0x08020DD2 FUN_08020dd2](docs/auto/KARTY_FUNKCJI.md#0x08020dd2-fun_08020dd2)
  - [0x08020DEC FUN_08020dec](docs/auto/KARTY_FUNKCJI.md#0x08020dec-fun_08020dec)
  - [0x08020E06 FUN_08020e06](docs/auto/KARTY_FUNKCJI.md#0x08020e06-fun_08020e06)
  - [0x08020E20 FUN_08020e20](docs/auto/KARTY_FUNKCJI.md#0x08020e20-fun_08020e20)
  - [0x08020E44 FUN_08020e44](docs/auto/KARTY_FUNKCJI.md#0x08020e44-fun_08020e44)
  - [0x08020E54 FUN_08020e54](docs/auto/KARTY_FUNKCJI.md#0x08020e54-fun_08020e54)
  - [0x08020E7C FUN_08020e7c](docs/auto/KARTY_FUNKCJI.md#0x08020e7c-fun_08020e7c)
  - [0x08020EAA FUN_08020eaa](docs/auto/KARTY_FUNKCJI.md#0x08020eaa-fun_08020eaa)
  - [0x08020F30 FUN_08020f30](docs/auto/KARTY_FUNKCJI.md#0x08020f30-fun_08020f30)
  - [0x08020F4A FUN_08020f4a](docs/auto/KARTY_FUNKCJI.md#0x08020f4a-fun_08020f4a)
  - [0x08020FC2 FUN_08020fc2](docs/auto/KARTY_FUNKCJI.md#0x08020fc2-fun_08020fc2)
  - [0x08020FCC FUN_08020fcc](docs/auto/KARTY_FUNKCJI.md#0x08020fcc-fun_08020fcc)
  - [0x08020FCE FUN_08020fce](docs/auto/KARTY_FUNKCJI.md#0x08020fce-fun_08020fce)
  - [0x0802100C FUN_0802100c](docs/auto/KARTY_FUNKCJI.md#0x0802100c-fun_0802100c)
  - [0x0802113A FUN_0802113a](docs/auto/KARTY_FUNKCJI.md#0x0802113a-fun_0802113a)
  - [0x0802117C param_push_changed](docs/auto/KARTY_FUNKCJI.md#0x0802117c-param_push_changed)
  - [0x080212A6 param_resync](docs/auto/KARTY_FUNKCJI.md#0x080212a6-param_resync)
  - [0x08021368 FUN_08021368](docs/auto/KARTY_FUNKCJI.md#0x08021368-fun_08021368)
  - [0x0802143C param_register](docs/auto/KARTY_FUNKCJI.md#0x0802143c-param_register)
  - [0x0802155A FUN_0802155a](docs/auto/KARTY_FUNKCJI.md#0x0802155a-fun_0802155a)
  - [0x080215BC FUN_080215bc](docs/auto/KARTY_FUNKCJI.md#0x080215bc-fun_080215bc)
  - [0x080215F6 param_lookup](docs/auto/KARTY_FUNKCJI.md#0x080215f6-param_lookup)
  - [0x08021748 FUN_08021748](docs/auto/KARTY_FUNKCJI.md#0x08021748-fun_08021748)
  - [0x080217B4 FUN_080217b4](docs/auto/KARTY_FUNKCJI.md#0x080217b4-fun_080217b4)
  - [0x08021812 param_setter](docs/auto/KARTY_FUNKCJI.md#0x08021812-param_setter)
  - [0x08021A1A FUN_08021a1a](docs/auto/KARTY_FUNKCJI.md#0x08021a1a-fun_08021a1a)
  - [0x08021A20 FUN_08021a20](docs/auto/KARTY_FUNKCJI.md#0x08021a20-fun_08021a20)
  - [0x0802417C FUN_0802417c](docs/auto/KARTY_FUNKCJI.md#0x0802417c-fun_0802417c)
  - [0x080243DE FUN_080243de](docs/auto/KARTY_FUNKCJI.md#0x080243de-fun_080243de)
  - [0x08024416 FUN_08024416](docs/auto/KARTY_FUNKCJI.md#0x08024416-fun_08024416)
  - [0x0802443E FUN_0802443e](docs/auto/KARTY_FUNKCJI.md#0x0802443e-fun_0802443e)
  - [0x0802446C FUN_0802446c](docs/auto/KARTY_FUNKCJI.md#0x0802446c-fun_0802446c)
  - [0x08024494 FUN_08024494](docs/auto/KARTY_FUNKCJI.md#0x08024494-fun_08024494)
  - [0x08024534 FUN_08024534](docs/auto/KARTY_FUNKCJI.md#0x08024534-fun_08024534)
  - [0x08024700 FUN_08024700](docs/auto/KARTY_FUNKCJI.md#0x08024700-fun_08024700)
  - [0x08024708 FUN_08024708](docs/auto/KARTY_FUNKCJI.md#0x08024708-fun_08024708)
  - [0x08024710 FUN_08024710](docs/auto/KARTY_FUNKCJI.md#0x08024710-fun_08024710)
  - [0x08024718 FUN_08024718](docs/auto/KARTY_FUNKCJI.md#0x08024718-fun_08024718)
  - [0x08024720 FUN_08024720](docs/auto/KARTY_FUNKCJI.md#0x08024720-fun_08024720)
  - [0x08024764 FUN_08024764](docs/auto/KARTY_FUNKCJI.md#0x08024764-fun_08024764)
  - [0x0802478C FUN_0802478c](docs/auto/KARTY_FUNKCJI.md#0x0802478c-fun_0802478c)
  - [0x080247C8 FUN_080247c8](docs/auto/KARTY_FUNKCJI.md#0x080247c8-fun_080247c8)
  - [0x08024824 FUN_08024824](docs/auto/KARTY_FUNKCJI.md#0x08024824-fun_08024824)
  - [0x08024850 thunk_FUN_08027e28](docs/auto/KARTY_FUNKCJI.md#0x08024850-thunk_fun_08027e28)
  - [0x08024A70 FUN_08024a70](docs/auto/KARTY_FUNKCJI.md#0x08024a70-fun_08024a70)
  - [0x08024BBA FUN_08024bba](docs/auto/KARTY_FUNKCJI.md#0x08024bba-fun_08024bba)
  - [0x08024C14 FUN_08024c14](docs/auto/KARTY_FUNKCJI.md#0x08024c14-fun_08024c14)
  - [0x08024C2E FUN_08024c2e](docs/auto/KARTY_FUNKCJI.md#0x08024c2e-fun_08024c2e)
  - [0x08024C58 FUN_08024c58](docs/auto/KARTY_FUNKCJI.md#0x08024c58-fun_08024c58)
  - [0x08024CC0 FUN_08024cc0](docs/auto/KARTY_FUNKCJI.md#0x08024cc0-fun_08024cc0)
  - [0x08024D9C FUN_08024d9c](docs/auto/KARTY_FUNKCJI.md#0x08024d9c-fun_08024d9c)
  - [0x08024DB8 FUN_08024db8](docs/auto/KARTY_FUNKCJI.md#0x08024db8-fun_08024db8)
  - [0x08024DD0 FUN_08024dd0](docs/auto/KARTY_FUNKCJI.md#0x08024dd0-fun_08024dd0)
  - [0x08024E4C FUN_08024e4c](docs/auto/KARTY_FUNKCJI.md#0x08024e4c-fun_08024e4c)
  - [0x08024E6C FUN_08024e6c](docs/auto/KARTY_FUNKCJI.md#0x08024e6c-fun_08024e6c)
  - [0x08024F98 FUN_08024f98](docs/auto/KARTY_FUNKCJI.md#0x08024f98-fun_08024f98)
  - [0x08024FBE FUN_08024fbe](docs/auto/KARTY_FUNKCJI.md#0x08024fbe-fun_08024fbe)
  - [0x0802503C FUN_0802503c](docs/auto/KARTY_FUNKCJI.md#0x0802503c-fun_0802503c)
  - [0x08025104 alarm_deactivate](docs/auto/KARTY_FUNKCJI.md#0x08025104-alarm_deactivate)
  - [0x08025134 FUN_08025134](docs/auto/KARTY_FUNKCJI.md#0x08025134-fun_08025134)
  - [0x0802516C alarm_test](docs/auto/KARTY_FUNKCJI.md#0x0802516c-alarm_test)
  - [0x08025198 alarm_raise](docs/auto/KARTY_FUNKCJI.md#0x08025198-alarm_raise)
  - [0x080252D6 map_linear](docs/auto/KARTY_FUNKCJI.md#0x080252d6-map_linear)
  - [0x08025328 FUN_08025328](docs/auto/KARTY_FUNKCJI.md#0x08025328-fun_08025328)
  - [0x0802534C FUN_0802534c](docs/auto/KARTY_FUNKCJI.md#0x0802534c-fun_0802534c)
  - [0x08025358 FUN_08025358](docs/auto/KARTY_FUNKCJI.md#0x08025358-fun_08025358)
  - [0x0802536A FUN_0802536a](docs/auto/KARTY_FUNKCJI.md#0x0802536a-fun_0802536a)
  - [0x08025374 FUN_08025374](docs/auto/KARTY_FUNKCJI.md#0x08025374-fun_08025374)
  - [0x080253F4 LUKA_080253f4](docs/auto/KARTY_FUNKCJI.md#0x080253f4-luka_080253f4)
  - [0x08025704 FUN_08025704](docs/auto/KARTY_FUNKCJI.md#0x08025704-fun_08025704)
  - [0x0802578A FUN_0802578a](docs/auto/KARTY_FUNKCJI.md#0x0802578a-fun_0802578a)
  - [0x080257A0 FUN_080257a0](docs/auto/KARTY_FUNKCJI.md#0x080257a0-fun_080257a0)
  - [0x080257B8 FUN_080257b8](docs/auto/KARTY_FUNKCJI.md#0x080257b8-fun_080257b8)
  - [0x080257D8 FUN_080257d8](docs/auto/KARTY_FUNKCJI.md#0x080257d8-fun_080257d8)
  - [0x08025820 FUN_08025820](docs/auto/KARTY_FUNKCJI.md#0x08025820-fun_08025820)
  - [0x08025874 FUN_08025874](docs/auto/KARTY_FUNKCJI.md#0x08025874-fun_08025874)
  - [0x080258D8 blower_output_ramp](docs/auto/KARTY_FUNKCJI.md#0x080258d8-blower_output_ramp)
  - [0x08025A0A FUN_08025a0a](docs/auto/KARTY_FUNKCJI.md#0x08025a0a-fun_08025a0a)
  - [0x08025A46 FUN_08025a46](docs/auto/KARTY_FUNKCJI.md#0x08025a46-fun_08025a46)
  - [0x0802617C FUN_0802617c](docs/auto/KARTY_FUNKCJI.md#0x0802617c-fun_0802617c)
  - [0x0802625C FUN_0802625c](docs/auto/KARTY_FUNKCJI.md#0x0802625c-fun_0802625c)
  - [0x080262B6 FUN_080262b6](docs/auto/KARTY_FUNKCJI.md#0x080262b6-fun_080262b6)
  - [0x08026310 FUN_08026310](docs/auto/KARTY_FUNKCJI.md#0x08026310-fun_08026310)
  - [0x08026376 FUN_08026376](docs/auto/KARTY_FUNKCJI.md#0x08026376-fun_08026376)
  - [0x0802637C FUN_0802637c](docs/auto/KARTY_FUNKCJI.md#0x0802637c-fun_0802637c)
  - [0x08026384 FUN_08026384](docs/auto/KARTY_FUNKCJI.md#0x08026384-fun_08026384)
  - [0x080263F8 FUN_080263f8](docs/auto/KARTY_FUNKCJI.md#0x080263f8-fun_080263f8)
  - [0x0802640A FUN_0802640a](docs/auto/KARTY_FUNKCJI.md#0x0802640a-fun_0802640a)
  - [0x08026430 FUN_08026430](docs/auto/KARTY_FUNKCJI.md#0x08026430-fun_08026430)
  - [0x0802647A FUN_0802647a](docs/auto/KARTY_FUNKCJI.md#0x0802647a-fun_0802647a)
  - [0x0802649C FUN_0802649c](docs/auto/KARTY_FUNKCJI.md#0x0802649c-fun_0802649c)
  - [0x080264E0 FUN_080264e0](docs/auto/KARTY_FUNKCJI.md#0x080264e0-fun_080264e0)
  - [0x080264F4 buffer_tick](docs/auto/KARTY_FUNKCJI.md#0x080264f4-buffer_tick)
  - [0x080266B8 buffer_update_temps](docs/auto/KARTY_FUNKCJI.md#0x080266b8-buffer_update_temps)
  - [0x080267C6 FUN_080267c6](docs/auto/KARTY_FUNKCJI.md#0x080267c6-fun_080267c6)
  - [0x08026836 FUN_08026836](docs/auto/KARTY_FUNKCJI.md#0x08026836-fun_08026836)
  - [0x0802683C FUN_0802683c](docs/auto/KARTY_FUNKCJI.md#0x0802683c-fun_0802683c)
  - [0x08026842 FUN_08026842](docs/auto/KARTY_FUNKCJI.md#0x08026842-fun_08026842)
  - [0x080268B4 FUN_080268b4](docs/auto/KARTY_FUNKCJI.md#0x080268b4-fun_080268b4)
  - [0x080268BA thunk_FUN_0802880e](docs/auto/KARTY_FUNKCJI.md#0x080268ba-thunk_fun_0802880e)
  - [0x080268E0 FUN_080268e0](docs/auto/KARTY_FUNKCJI.md#0x080268e0-fun_080268e0)
  - [0x08026912 FUN_08026912](docs/auto/KARTY_FUNKCJI.md#0x08026912-fun_08026912)
  - [0x08026CB8 FUN_08026cb8](docs/auto/KARTY_FUNKCJI.md#0x08026cb8-fun_08026cb8)
  - [0x080275E0 FUN_080275e0](docs/auto/KARTY_FUNKCJI.md#0x080275e0-fun_080275e0)
  - [0x0802789A FUN_0802789a](docs/auto/KARTY_FUNKCJI.md#0x0802789a-fun_0802789a)
  - [0x08027DB8 FUN_08027db8](docs/auto/KARTY_FUNKCJI.md#0x08027db8-fun_08027db8)
  - [0x08027DC4 FUN_08027dc4](docs/auto/KARTY_FUNKCJI.md#0x08027dc4-fun_08027dc4)
  - [0x08027DCE FUN_08027dce](docs/auto/KARTY_FUNKCJI.md#0x08027dce-fun_08027dce)
  - [0x08027DD8 FUN_08027dd8](docs/auto/KARTY_FUNKCJI.md#0x08027dd8-fun_08027dd8)
  - [0x08027DE8 FUN_08027de8](docs/auto/KARTY_FUNKCJI.md#0x08027de8-fun_08027de8)
  - [0x08027DF6 FUN_08027df6](docs/auto/KARTY_FUNKCJI.md#0x08027df6-fun_08027df6)
  - [0x08027E28 FUN_08027e28](docs/auto/KARTY_FUNKCJI.md#0x08027e28-fun_08027e28)
  - [0x08027E94 FUN_08027e94](docs/auto/KARTY_FUNKCJI.md#0x08027e94-fun_08027e94)
  - [0x08027EEA FUN_08027eea](docs/auto/KARTY_FUNKCJI.md#0x08027eea-fun_08027eea)
  - [0x08027FDC FUN_08027fdc](docs/auto/KARTY_FUNKCJI.md#0x08027fdc-fun_08027fdc)
  - [0x08028042 FUN_08028042](docs/auto/KARTY_FUNKCJI.md#0x08028042-fun_08028042)
  - [0x08028094 FUN_08028094](docs/auto/KARTY_FUNKCJI.md#0x08028094-fun_08028094)
  - [0x080280C4 FUN_080280c4](docs/auto/KARTY_FUNKCJI.md#0x080280c4-fun_080280c4)
  - [0x080280FC FUN_080280fc](docs/auto/KARTY_FUNKCJI.md#0x080280fc-fun_080280fc)
  - [0x08028130 FUN_08028130](docs/auto/KARTY_FUNKCJI.md#0x08028130-fun_08028130)
  - [0x08028138 FUN_08028138](docs/auto/KARTY_FUNKCJI.md#0x08028138-fun_08028138)
  - [0x0802813C FUN_0802813c](docs/auto/KARTY_FUNKCJI.md#0x0802813c-fun_0802813c)
  - [0x08028140 FUN_08028140](docs/auto/KARTY_FUNKCJI.md#0x08028140-fun_08028140)
  - [0x08028148 FUN_08028148](docs/auto/KARTY_FUNKCJI.md#0x08028148-fun_08028148)
  - [0x080281E0 FUN_080281e0](docs/auto/KARTY_FUNKCJI.md#0x080281e0-fun_080281e0)
  - [0x080281E4 FUN_080281e4](docs/auto/KARTY_FUNKCJI.md#0x080281e4-fun_080281e4)
  - [0x080281E8 FUN_080281e8](docs/auto/KARTY_FUNKCJI.md#0x080281e8-fun_080281e8)
  - [0x080281EC FUN_080281ec](docs/auto/KARTY_FUNKCJI.md#0x080281ec-fun_080281ec)
  - [0x080282A4 FUN_080282a4](docs/auto/KARTY_FUNKCJI.md#0x080282a4-fun_080282a4)
  - [0x0802837C FUN_0802837c](docs/auto/KARTY_FUNKCJI.md#0x0802837c-fun_0802837c)
  - [0x0802847C FUN_0802847c](docs/auto/KARTY_FUNKCJI.md#0x0802847c-fun_0802847c)
  - [0x080285AC FUN_080285ac](docs/auto/KARTY_FUNKCJI.md#0x080285ac-fun_080285ac)
  - [0x08028634 FUN_08028634](docs/auto/KARTY_FUNKCJI.md#0x08028634-fun_08028634)
  - [0x08028684 FUN_08028684](docs/auto/KARTY_FUNKCJI.md#0x08028684-fun_08028684)
  - [0x080286AE FUN_080286ae](docs/auto/KARTY_FUNKCJI.md#0x080286ae-fun_080286ae)
  - [0x08028768 FUN_08028768](docs/auto/KARTY_FUNKCJI.md#0x08028768-fun_08028768)
  - [0x080287D4 FUN_080287d4](docs/auto/KARTY_FUNKCJI.md#0x080287d4-fun_080287d4)
  - [0x080287DC FUN_080287dc](docs/auto/KARTY_FUNKCJI.md#0x080287dc-fun_080287dc)
  - [0x08028814 FUN_08028814](docs/auto/KARTY_FUNKCJI.md#0x08028814-fun_08028814)
  - [0x08028840 FUN_08028840](docs/auto/KARTY_FUNKCJI.md#0x08028840-fun_08028840)
  - [0x08028D24 FUN_08028d24](docs/auto/KARTY_FUNKCJI.md#0x08028d24-fun_08028d24)
  - [0x08028D32 FUN_08028d32](docs/auto/KARTY_FUNKCJI.md#0x08028d32-fun_08028d32)
  - [0x08028D42 FUN_08028d42](docs/auto/KARTY_FUNKCJI.md#0x08028d42-fun_08028d42)
  - [0x08028D52 FUN_08028d52](docs/auto/KARTY_FUNKCJI.md#0x08028d52-fun_08028d52)
  - [0x08028D94 FUN_08028d94](docs/auto/KARTY_FUNKCJI.md#0x08028d94-fun_08028d94)
  - [0x0802906E FUN_0802906e](docs/auto/KARTY_FUNKCJI.md#0x0802906e-fun_0802906e)
  - [0x080290C4 FUN_080290c4](docs/auto/KARTY_FUNKCJI.md#0x080290c4-fun_080290c4)
  - [0x080290E4 FUN_080290e4](docs/auto/KARTY_FUNKCJI.md#0x080290e4-fun_080290e4)
  - [0x080290FC FUN_080290fc](docs/auto/KARTY_FUNKCJI.md#0x080290fc-fun_080290fc)
  - [0x08029106 FUN_08029106](docs/auto/KARTY_FUNKCJI.md#0x08029106-fun_08029106)
  - [0x08029120 FUN_08029120](docs/auto/KARTY_FUNKCJI.md#0x08029120-fun_08029120)
  - [0x08029194 FUN_08029194](docs/auto/KARTY_FUNKCJI.md#0x08029194-fun_08029194)
  - [0x080291BC thunk_FUN_0802880e](docs/auto/KARTY_FUNKCJI.md#0x080291bc-thunk_fun_0802880e)
  - [0x080291C0 FUN_080291c0](docs/auto/KARTY_FUNKCJI.md#0x080291c0-fun_080291c0)
  - [0x0802926E FUN_0802926e](docs/auto/KARTY_FUNKCJI.md#0x0802926e-fun_0802926e)
  - [0x0802927A FUN_0802927a](docs/auto/KARTY_FUNKCJI.md#0x0802927a-fun_0802927a)
  - [0x080292EC FUN_080292ec](docs/auto/KARTY_FUNKCJI.md#0x080292ec-fun_080292ec)
  - [0x080293B4 thunk_FUN_080293b6](docs/auto/KARTY_FUNKCJI.md#0x080293b4-thunk_fun_080293b6)
  - [0x080293B6 FUN_080293b6](docs/auto/KARTY_FUNKCJI.md#0x080293b6-fun_080293b6)
  - [0x080293C4 FUN_080293c4](docs/auto/KARTY_FUNKCJI.md#0x080293c4-fun_080293c4)
  - [0x080293EC FUN_080293ec](docs/auto/KARTY_FUNKCJI.md#0x080293ec-fun_080293ec)
  - [0x08029442 FUN_08029442](docs/auto/KARTY_FUNKCJI.md#0x08029442-fun_08029442)
  - [0x0802944E FUN_0802944e](docs/auto/KARTY_FUNKCJI.md#0x0802944e-fun_0802944e)
  - [0x08029462 FUN_08029462](docs/auto/KARTY_FUNKCJI.md#0x08029462-fun_08029462)
  - [0x08061518 FUN_08061518](docs/auto/KARTY_FUNKCJI.md#0x08061518-fun_08061518)
  - [0x080617FE FUN_080617fe](docs/auto/KARTY_FUNKCJI.md#0x080617fe-fun_080617fe)
  - [0x08061C68 FUN_08061c68](docs/auto/KARTY_FUNKCJI.md#0x08061c68-fun_08061c68)
  - [0x08061C98 FUN_08061c98](docs/auto/KARTY_FUNKCJI.md#0x08061c98-fun_08061c98)
  - [0x08061D58 FUN_08061d58](docs/auto/KARTY_FUNKCJI.md#0x08061d58-fun_08061d58)
  - [0x08061D88 FUN_08061d88](docs/auto/KARTY_FUNKCJI.md#0x08061d88-fun_08061d88)
  - [0x08061DB8 FUN_08061db8](docs/auto/KARTY_FUNKCJI.md#0x08061db8-fun_08061db8)
  - [0x08061E18 FUN_08061e18](docs/auto/KARTY_FUNKCJI.md#0x08061e18-fun_08061e18)
  - [0x08061E48 FUN_08061e48](docs/auto/KARTY_FUNKCJI.md#0x08061e48-fun_08061e48)
  - [0x08061E78 FUN_08061e78](docs/auto/KARTY_FUNKCJI.md#0x08061e78-fun_08061e78)
  - [0x08061F24 FUN_08061f24](docs/auto/KARTY_FUNKCJI.md#0x08061f24-fun_08061f24)
  - [0x0806212E FUN_0806212e](docs/auto/KARTY_FUNKCJI.md#0x0806212e-fun_0806212e)
  - [0x0806216A FUN_0806216a](docs/auto/KARTY_FUNKCJI.md#0x0806216a-fun_0806216a)
  - [0x080621D4 FUN_080621d4](docs/auto/KARTY_FUNKCJI.md#0x080621d4-fun_080621d4)
  - [0x080623D4 FUN_080623d4](docs/auto/KARTY_FUNKCJI.md#0x080623d4-fun_080623d4)
  - [0x08062674 FUN_08062674](docs/auto/KARTY_FUNKCJI.md#0x08062674-fun_08062674)
  - [0x080628A2 FUN_080628a2](docs/auto/KARTY_FUNKCJI.md#0x080628a2-fun_080628a2)
  - [0x080628D2 FUN_080628d2](docs/auto/KARTY_FUNKCJI.md#0x080628d2-fun_080628d2)
  - [0x0806291A FUN_0806291a](docs/auto/KARTY_FUNKCJI.md#0x0806291a-fun_0806291a)
  - [0x08062A86 FUN_08062a86](docs/auto/KARTY_FUNKCJI.md#0x08062a86-fun_08062a86)
  - [0x08062B0C burner_tick](docs/auto/KARTY_FUNKCJI.md#0x08062b0c-burner_tick)
  - [0x08062DB2 FUN_08062db2](docs/auto/KARTY_FUNKCJI.md#0x08062db2-fun_08062db2)
  - [0x08062E36 FUN_08062e36](docs/auto/KARTY_FUNKCJI.md#0x08062e36-fun_08062e36)
  - [0x08062E76 FUN_08062e76](docs/auto/KARTY_FUNKCJI.md#0x08062e76-fun_08062e76)
  - [0x08062F20 burner_state_transition](docs/auto/KARTY_FUNKCJI.md#0x08062f20-burner_state_transition)
  - [0x08063026 FUN_08063026](docs/auto/KARTY_FUNKCJI.md#0x08063026-fun_08063026)
  - [0x080630D4 FUN_080630d4](docs/auto/KARTY_FUNKCJI.md#0x080630d4-fun_080630d4)
  - [0x08063174 FUN_08063174](docs/auto/KARTY_FUNKCJI.md#0x08063174-fun_08063174)
  - [0x080631C6 FUN_080631c6](docs/auto/KARTY_FUNKCJI.md#0x080631c6-fun_080631c6)
  - [0x08063240 burner_state_action](docs/auto/KARTY_FUNKCJI.md#0x08063240-burner_state_action)
  - [0x080633C6 FUN_080633c6](docs/auto/KARTY_FUNKCJI.md#0x080633c6-fun_080633c6)
  - [0x080634FE burner_fireup](docs/auto/KARTY_FUNKCJI.md#0x080634fe-burner_fireup)
  - [0x0806367A LUKA_0806367a](docs/auto/KARTY_FUNKCJI.md#0x0806367a-luka_0806367a)
  - [0x08063690 FUN_08063690](docs/auto/KARTY_FUNKCJI.md#0x08063690-fun_08063690)
  - [0x080636D2 FUN_080636d2](docs/auto/KARTY_FUNKCJI.md#0x080636d2-fun_080636d2)
  - [0x08063804 FUN_08063804](docs/auto/KARTY_FUNKCJI.md#0x08063804-fun_08063804)
  - [0x08063840 FUN_08063840](docs/auto/KARTY_FUNKCJI.md#0x08063840-fun_08063840)
  - [0x0806391C FUN_0806391c](docs/auto/KARTY_FUNKCJI.md#0x0806391c-fun_0806391c)
  - [0x08063B42 FUN_08063b42](docs/auto/KARTY_FUNKCJI.md#0x08063b42-fun_08063b42)
  - [0x08063C04 burner_work_cycle](docs/auto/KARTY_FUNKCJI.md#0x08063c04-burner_work_cycle)
  - [0x08063CCA burner_outputs_reset](docs/auto/KARTY_FUNKCJI.md#0x08063cca-burner_outputs_reset)
  - [0x08063D0E FUN_08063d0e](docs/auto/KARTY_FUNKCJI.md#0x08063d0e-fun_08063d0e)
  - [0x08063D44 FUN_08063d44](docs/auto/KARTY_FUNKCJI.md#0x08063d44-fun_08063d44)
  - [0x08063DD8 FUN_08063dd8](docs/auto/KARTY_FUNKCJI.md#0x08063dd8-fun_08063dd8)
  - [0x08063E48 FUN_08063e48](docs/auto/KARTY_FUNKCJI.md#0x08063e48-fun_08063e48)
  - [0x08063E5C FUN_08063e5c](docs/auto/KARTY_FUNKCJI.md#0x08063e5c-fun_08063e5c)
  - [0x08063ED4 FUN_08063ed4](docs/auto/KARTY_FUNKCJI.md#0x08063ed4-fun_08063ed4)
  - [0x08063F24 FUN_08063f24](docs/auto/KARTY_FUNKCJI.md#0x08063f24-fun_08063f24)
  - [0x08063F6C LUKA_08063f6c](docs/auto/KARTY_FUNKCJI.md#0x08063f6c-luka_08063f6c)
  - [0x08063F88 burner_state_save_load](docs/auto/KARTY_FUNKCJI.md#0x08063f88-burner_state_save_load)
  - [0x08063FC2 FUN_08063fc2](docs/auto/KARTY_FUNKCJI.md#0x08063fc2-fun_08063fc2)
  - [0x08063FFC LUKA_08063ffc](docs/auto/KARTY_FUNKCJI.md#0x08063ffc-luka_08063ffc)
  - [0x080640DE FUN_080640de](docs/auto/KARTY_FUNKCJI.md#0x080640de-fun_080640de)
  - [0x08064104 FUN_08064104](docs/auto/KARTY_FUNKCJI.md#0x08064104-fun_08064104)
  - [0x08064146 FUN_08064146](docs/auto/KARTY_FUNKCJI.md#0x08064146-fun_08064146)
  - [0x08064162 FUN_08064162](docs/auto/KARTY_FUNKCJI.md#0x08064162-fun_08064162)
  - [0x080641AC FUN_080641ac](docs/auto/KARTY_FUNKCJI.md#0x080641ac-fun_080641ac)
  - [0x08064216 LUKA_08064216](docs/auto/KARTY_FUNKCJI.md#0x08064216-luka_08064216)
  - [0x08064232 FUN_08064232](docs/auto/KARTY_FUNKCJI.md#0x08064232-fun_08064232)
  - [0x0806424C FUN_0806424c](docs/auto/KARTY_FUNKCJI.md#0x0806424c-fun_0806424c)
  - [0x0806426C FUN_0806426c](docs/auto/KARTY_FUNKCJI.md#0x0806426c-fun_0806426c)
  - [0x0806441E FUN_0806441e](docs/auto/KARTY_FUNKCJI.md#0x0806441e-fun_0806441e)
  - [0x08064444 FUN_08064444](docs/auto/KARTY_FUNKCJI.md#0x08064444-fun_08064444)
  - [0x0806444A FUN_0806444a](docs/auto/KARTY_FUNKCJI.md#0x0806444a-fun_0806444a)
  - [0x080666EE FUN_080666ee](docs/auto/KARTY_FUNKCJI.md#0x080666ee-fun_080666ee)
  - [0x08066896 FUN_08066896](docs/auto/KARTY_FUNKCJI.md#0x08066896-fun_08066896)
  - [0x08066A04 FUN_08066a04](docs/auto/KARTY_FUNKCJI.md#0x08066a04-fun_08066a04)
  - [0x08066A3A FUN_08066a3a](docs/auto/KARTY_FUNKCJI.md#0x08066a3a-fun_08066a3a)
  - [0x08066A48 FUN_08066a48](docs/auto/KARTY_FUNKCJI.md#0x08066a48-fun_08066a48)
  - [0x08066ACE FUN_08066ace](docs/auto/KARTY_FUNKCJI.md#0x08066ace-fun_08066ace)
  - [0x08066EA2 FUN_08066ea2](docs/auto/KARTY_FUNKCJI.md#0x08066ea2-fun_08066ea2)
  - [0x08066EEC FUN_08066eec](docs/auto/KARTY_FUNKCJI.md#0x08066eec-fun_08066eec)
  - [0x08066F8C FUN_08066f8c](docs/auto/KARTY_FUNKCJI.md#0x08066f8c-fun_08066f8c)
  - [0x08066FD2 FUN_08066fd2](docs/auto/KARTY_FUNKCJI.md#0x08066fd2-fun_08066fd2)
  - [0x08066FD4 FUN_08066fd4](docs/auto/KARTY_FUNKCJI.md#0x08066fd4-fun_08066fd4)
  - [0x08066FD6 LUKA_08066fd6](docs/auto/KARTY_FUNKCJI.md#0x08066fd6-luka_08066fd6)
  - [0x080670A4 FUN_080670a4](docs/auto/KARTY_FUNKCJI.md#0x080670a4-fun_080670a4)
  - [0x080671A4 xQueueGenericCreate](docs/auto/KARTY_FUNKCJI.md#0x080671a4-xqueuegenericcreate)
  - [0x08067224 xQueueGenericSend](docs/auto/KARTY_FUNKCJI.md#0x08067224-xqueuegenericsend)
  - [0x0806732A xQueueSendFromISR](docs/auto/KARTY_FUNKCJI.md#0x0806732a-xqueuesendfromisr)
  - [0x080673B4 xQueueGenericReceive](docs/auto/KARTY_FUNKCJI.md#0x080673b4-xqueuegenericreceive)
  - [0x08067630 xTaskCreate](docs/auto/KARTY_FUNKCJI.md#0x08067630-xtaskcreate)
  - [0x080677C2 vTaskDelayUntil](docs/auto/KARTY_FUNKCJI.md#0x080677c2-vtaskdelayuntil)
  - [0x0806781E FUN_0806781e](docs/auto/KARTY_FUNKCJI.md#0x0806781e-fun_0806781e)
  - [0x0806785A FUN_0806785a](docs/auto/KARTY_FUNKCJI.md#0x0806785a-fun_0806785a)
  - [0x080678A4 FUN_080678a4](docs/auto/KARTY_FUNKCJI.md#0x080678a4-fun_080678a4)
  - [0x080678B0 FUN_080678b0](docs/auto/KARTY_FUNKCJI.md#0x080678b0-fun_080678b0)
  - [0x08067952 FUN_08067952](docs/auto/KARTY_FUNKCJI.md#0x08067952-fun_08067952)
  - [0x0806796C FUN_0806796c](docs/auto/KARTY_FUNKCJI.md#0x0806796c-fun_0806796c)
  - [0x08067B10 FUN_08067b10](docs/auto/KARTY_FUNKCJI.md#0x08067b10-fun_08067b10)
  - [0x08067B4E FUN_08067b4e](docs/auto/KARTY_FUNKCJI.md#0x08067b4e-fun_08067b4e)
  - [0x08067BA6 FUN_08067ba6](docs/auto/KARTY_FUNKCJI.md#0x08067ba6-fun_08067ba6)
  - [0x08067BBC FUN_08067bbc](docs/auto/KARTY_FUNKCJI.md#0x08067bbc-fun_08067bbc)
  - [0x08067C12 FUN_08067c12](docs/auto/KARTY_FUNKCJI.md#0x08067c12-fun_08067c12)
  - [0x08067C78 FUN_08067c78](docs/auto/KARTY_FUNKCJI.md#0x08067c78-fun_08067c78)
  - [0x08067CAA FUN_08067caa](docs/auto/KARTY_FUNKCJI.md#0x08067caa-fun_08067caa)
  - [0x08067CB0 FUN_08067cb0](docs/auto/KARTY_FUNKCJI.md#0x08067cb0-fun_08067cb0)
  - [0x08067D0A FUN_08067d0a](docs/auto/KARTY_FUNKCJI.md#0x08067d0a-fun_08067d0a)
  - [0x08067D48 LUKA_08067d48](docs/auto/KARTY_FUNKCJI.md#0x08067d48-luka_08067d48)
  - [0x08067D70 GPIO_Init](docs/auto/KARTY_FUNKCJI.md#0x08067d70-gpio_init)
  - [0x08067DE2 FUN_08067de2](docs/auto/KARTY_FUNKCJI.md#0x08067de2-fun_08067de2)
  - [0x08067DE6 FUN_08067de6](docs/auto/KARTY_FUNKCJI.md#0x08067de6-fun_08067de6)
  - [0x08067DEA FUN_08067dea](docs/auto/KARTY_FUNKCJI.md#0x08067dea-fun_08067dea)
  - [0x08067DF4 GPIO_PinAFConfig](docs/auto/KARTY_FUNKCJI.md#0x08067df4-gpio_pinafconfig)
  - [0x08067E1C FUN_08067e1c](docs/auto/KARTY_FUNKCJI.md#0x08067e1c-fun_08067e1c)
  - [0x08067ECC FUN_08067ecc](docs/auto/KARTY_FUNKCJI.md#0x08067ecc-fun_08067ecc)
  - [0x08067F08 FUN_08067f08](docs/auto/KARTY_FUNKCJI.md#0x08067f08-fun_08067f08)
  - [0x08068088 FUN_08068088](docs/auto/KARTY_FUNKCJI.md#0x08068088-fun_08068088)
  - [0x080680A2 FUN_080680a2](docs/auto/KARTY_FUNKCJI.md#0x080680a2-fun_080680a2)
  - [0x08068A68 boiler_main_tick](docs/auto/KARTY_FUNKCJI.md#0x08068a68-boiler_main_tick)
  - [0x08068FE4 FUN_08068fe4](docs/auto/KARTY_FUNKCJI.md#0x08068fe4-fun_08068fe4)
  - [0x080690BA FUN_080690ba](docs/auto/KARTY_FUNKCJI.md#0x080690ba-fun_080690ba)
  - [0x08069158 FUN_08069158](docs/auto/KARTY_FUNKCJI.md#0x08069158-fun_08069158)
  - [0x080691AA FUN_080691aa](docs/auto/KARTY_FUNKCJI.md#0x080691aa-fun_080691aa)
  - [0x080691DE FUN_080691de](docs/auto/KARTY_FUNKCJI.md#0x080691de-fun_080691de)
  - [0x08069256 FUN_08069256](docs/auto/KARTY_FUNKCJI.md#0x08069256-fun_08069256)
  - [0x08069258 FUN_08069258](docs/auto/KARTY_FUNKCJI.md#0x08069258-fun_08069258)
  - [0x08069264 FUN_08069264](docs/auto/KARTY_FUNKCJI.md#0x08069264-fun_08069264)
  - [0x0806926C FUN_0806926c](docs/auto/KARTY_FUNKCJI.md#0x0806926c-fun_0806926c)
  - [0x08069428 FUN_08069428](docs/auto/KARTY_FUNKCJI.md#0x08069428-fun_08069428)
  - [0x08069554 FUN_08069554](docs/auto/KARTY_FUNKCJI.md#0x08069554-fun_08069554)
  - [0x0806955A FUN_0806955a](docs/auto/KARTY_FUNKCJI.md#0x0806955a-fun_0806955a)
  - [0x0806955E FUN_0806955e](docs/auto/KARTY_FUNKCJI.md#0x0806955e-fun_0806955e)
  - [0x0806967C FUN_0806967c](docs/auto/KARTY_FUNKCJI.md#0x0806967c-fun_0806967c)
  - [0x080696CA FUN_080696ca](docs/auto/KARTY_FUNKCJI.md#0x080696ca-fun_080696ca)
  - [0x080696CE FUN_080696ce](docs/auto/KARTY_FUNKCJI.md#0x080696ce-fun_080696ce)
  - [0x08069710 get_time_struct](docs/auto/KARTY_FUNKCJI.md#0x08069710-get_time_struct)
  - [0x08069714 schedule_active](docs/auto/KARTY_FUNKCJI.md#0x08069714-schedule_active)
  - [0x080697A0 LUKA_080697a0](docs/auto/KARTY_FUNKCJI.md#0x080697a0-luka_080697a0)
  - [0x0806E3C4 ch_circuit_control](docs/auto/KARTY_FUNKCJI.md#0x0806e3c4-ch_circuit_control)
  - [0x0806E834 room_sensor_read](docs/auto/KARTY_FUNKCJI.md#0x0806e834-room_sensor_read)
  - [0x0806EA24 FUN_0806ea24](docs/auto/KARTY_FUNKCJI.md#0x0806ea24-fun_0806ea24)
  - [0x0806EA62 FUN_0806ea62](docs/auto/KARTY_FUNKCJI.md#0x0806ea62-fun_0806ea62)
  - [0x0806EA96 FUN_0806ea96](docs/auto/KARTY_FUNKCJI.md#0x0806ea96-fun_0806ea96)
  - [0x0806EAC8 LUKA_0806eac8](docs/auto/KARTY_FUNKCJI.md#0x0806eac8-luka_0806eac8)
  - [0x0806FB68 FUN_0806fb68](docs/auto/KARTY_FUNKCJI.md#0x0806fb68-fun_0806fb68)
  - [0x0806FD2A FUN_0806fd2a](docs/auto/KARTY_FUNKCJI.md#0x0806fd2a-fun_0806fd2a)
  - [0x0806FD78 FUN_0806fd78](docs/auto/KARTY_FUNKCJI.md#0x0806fd78-fun_0806fd78)
  - [0x0806FF78 FUN_0806ff78](docs/auto/KARTY_FUNKCJI.md#0x0806ff78-fun_0806ff78)
  - [0x0806FFBC FUN_0806ffbc](docs/auto/KARTY_FUNKCJI.md#0x0806ffbc-fun_0806ffbc)
  - [0x0806FFBE FUN_0806ffbe](docs/auto/KARTY_FUNKCJI.md#0x0806ffbe-fun_0806ffbe)
  - [0x0806FFC8 FUN_0806ffc8](docs/auto/KARTY_FUNKCJI.md#0x0806ffc8-fun_0806ffc8)
  - [0x0806FFD8 FUN_0806ffd8](docs/auto/KARTY_FUNKCJI.md#0x0806ffd8-fun_0806ffd8)
  - [0x08070174 FUN_08070174](docs/auto/KARTY_FUNKCJI.md#0x08070174-fun_08070174)
  - [0x08070228 LUKA_08070228](docs/auto/KARTY_FUNKCJI.md#0x08070228-luka_08070228)
  - [0x0807024C FUN_0807024c](docs/auto/KARTY_FUNKCJI.md#0x0807024c-fun_0807024c)
  - [0x080702B4 LUKA_080702b4](docs/auto/KARTY_FUNKCJI.md#0x080702b4-luka_080702b4)
  - [0x080702CC FUN_080702cc](docs/auto/KARTY_FUNKCJI.md#0x080702cc-fun_080702cc)
  - [0x08070518 FUN_08070518](docs/auto/KARTY_FUNKCJI.md#0x08070518-fun_08070518)
  - [0x08070960 FUN_08070960](docs/auto/KARTY_FUNKCJI.md#0x08070960-fun_08070960)
  - [0x08070A5C thunk_FUN_08027eea](docs/auto/KARTY_FUNKCJI.md#0x08070a5c-thunk_fun_08027eea)
  - [0x08070A60 FUN_08070a60](docs/auto/KARTY_FUNKCJI.md#0x08070a60-fun_08070a60)
  - [0x08070AC4 FUN_08070ac4](docs/auto/KARTY_FUNKCJI.md#0x08070ac4-fun_08070ac4)
  - [0x08070AFC FUN_08070afc](docs/auto/KARTY_FUNKCJI.md#0x08070afc-fun_08070afc)
  - [0x08070CB0 FUN_08070cb0](docs/auto/KARTY_FUNKCJI.md#0x08070cb0-fun_08070cb0)
  - [0x08070CCA FUN_08070cca](docs/auto/KARTY_FUNKCJI.md#0x08070cca-fun_08070cca)
  - [0x08070D26 FUN_08070d26](docs/auto/KARTY_FUNKCJI.md#0x08070d26-fun_08070d26)
  - [0x08070FD4 FUN_08070fd4](docs/auto/KARTY_FUNKCJI.md#0x08070fd4-fun_08070fd4)
  - [0x08071014 FUN_08071014](docs/auto/KARTY_FUNKCJI.md#0x08071014-fun_08071014)
  - [0x08071020 FUN_08071020](docs/auto/KARTY_FUNKCJI.md#0x08071020-fun_08071020)
  - [0x080712BC FUN_080712bc](docs/auto/KARTY_FUNKCJI.md#0x080712bc-fun_080712bc)
  - [0x080712D0 FUN_080712d0](docs/auto/KARTY_FUNKCJI.md#0x080712d0-fun_080712d0)
  - [0x0807144A FUN_0807144a](docs/auto/KARTY_FUNKCJI.md#0x0807144a-fun_0807144a)
  - [0x08071454 FUN_08071454](docs/auto/KARTY_FUNKCJI.md#0x08071454-fun_08071454)
  - [0x08071584 CAN_Init](docs/auto/KARTY_FUNKCJI.md#0x08071584-can_init)
  - [0x08071662 CAN_FilterInit](docs/auto/KARTY_FUNKCJI.md#0x08071662-can_filterinit)
  - [0x08071714 FUN_08071714](docs/auto/KARTY_FUNKCJI.md#0x08071714-fun_08071714)
  - [0x08071734 CAN_Transmit](docs/auto/KARTY_FUNKCJI.md#0x08071734-can_transmit)
  - [0x080717DC CAN_Receive](docs/auto/KARTY_FUNKCJI.md#0x080717dc-can_receive)
  - [0x08071874 FUN_08071874](docs/auto/KARTY_FUNKCJI.md#0x08071874-fun_08071874)
  - [0x08071896 thunk_FUN_08071898](docs/auto/KARTY_FUNKCJI.md#0x08071896-thunk_fun_08071898)
  - [0x08071898 FUN_08071898](docs/auto/KARTY_FUNKCJI.md#0x08071898-fun_08071898)
  - [0x080718A0 FUN_080718a0](docs/auto/KARTY_FUNKCJI.md#0x080718a0-fun_080718a0)
  - [0x08071930 FUN_08071930](docs/auto/KARTY_FUNKCJI.md#0x08071930-fun_08071930)
  - [0x08071942 FUN_08071942](docs/auto/KARTY_FUNKCJI.md#0x08071942-fun_08071942)
  - [0x08071D38 FUN_08071d38](docs/auto/KARTY_FUNKCJI.md#0x08071d38-fun_08071d38)
  - [0x08071DD4 FUN_08071dd4](docs/auto/KARTY_FUNKCJI.md#0x08071dd4-fun_08071dd4)
  - [0x08071EEC FUN_08071eec](docs/auto/KARTY_FUNKCJI.md#0x08071eec-fun_08071eec)
  - [0x08072004 FUN_08072004](docs/auto/KARTY_FUNKCJI.md#0x08072004-fun_08072004)
  - [0x08072066 FUN_08072066](docs/auto/KARTY_FUNKCJI.md#0x08072066-fun_08072066)
  - [0x08072638 FUN_08072638](docs/auto/KARTY_FUNKCJI.md#0x08072638-fun_08072638)
  - [0x08072920 FUN_08072920](docs/auto/KARTY_FUNKCJI.md#0x08072920-fun_08072920)
  - [0x080729FC FUN_080729fc](docs/auto/KARTY_FUNKCJI.md#0x080729fc-fun_080729fc)
  - [0x08072A90 sdo_client_handler](docs/auto/KARTY_FUNKCJI.md#0x08072a90-sdo_client_handler)
  - [0x08072AE4 FUN_08072ae4](docs/auto/KARTY_FUNKCJI.md#0x08072ae4-fun_08072ae4)
  - [0x08072B22 FUN_08072b22](docs/auto/KARTY_FUNKCJI.md#0x08072b22-fun_08072b22)
  - [0x08072C78 FUN_08072c78](docs/auto/KARTY_FUNKCJI.md#0x08072c78-fun_08072c78)
  - [0x08072C8A GUITask](docs/auto/KARTY_FUNKCJI.md#0x08072c8a-guitask)
  - [0x08072C94 EstymaTask](docs/auto/KARTY_FUNKCJI.md#0x08072c94-estymatask)
  - [0x08072D82 main](docs/auto/KARTY_FUNKCJI.md#0x08072d82-main)
  - [0x08072EE8 FUN_08072ee8](docs/auto/KARTY_FUNKCJI.md#0x08072ee8-fun_08072ee8)
  - [0x08072F18 FUN_08072f18](docs/auto/KARTY_FUNKCJI.md#0x08072f18-fun_08072f18)
  - [0x0807306C FUN_0807306c](docs/auto/KARTY_FUNKCJI.md#0x0807306c-fun_0807306c)
  - [0x0807307C FUN_0807307c](docs/auto/KARTY_FUNKCJI.md#0x0807307c-fun_0807307c)
  - [0x08073096 FUN_08073096](docs/auto/KARTY_FUNKCJI.md#0x08073096-fun_08073096)
  - [0x080730D4 FUN_080730d4](docs/auto/KARTY_FUNKCJI.md#0x080730d4-fun_080730d4)
  - [0x0807318A FUN_0807318a](docs/auto/KARTY_FUNKCJI.md#0x0807318a-fun_0807318a)
  - [0x080731A8 FUN_080731a8](docs/auto/KARTY_FUNKCJI.md#0x080731a8-fun_080731a8)
  - [0x080731AA FUN_080731aa](docs/auto/KARTY_FUNKCJI.md#0x080731aa-fun_080731aa)
  - [0x080732D4 FUN_080732d4](docs/auto/KARTY_FUNKCJI.md#0x080732d4-fun_080732d4)
  - [0x08073590 FUN_08073590](docs/auto/KARTY_FUNKCJI.md#0x08073590-fun_08073590)
  - [0x08073592 slave_poll](docs/auto/KARTY_FUNKCJI.md#0x08073592-slave_poll)
  - [0x0807369E FUN_0807369e](docs/auto/KARTY_FUNKCJI.md#0x0807369e-fun_0807369e)
  - [0x08073726 FUN_08073726](docs/auto/KARTY_FUNKCJI.md#0x08073726-fun_08073726)
  - [0x0807372C LUKA_0807372c](docs/auto/KARTY_FUNKCJI.md#0x0807372c-luka_0807372c)
  - [0x08073798 FUN_08073798](docs/auto/KARTY_FUNKCJI.md#0x08073798-fun_08073798)
  - [0x08073898 FUN_08073898](docs/auto/KARTY_FUNKCJI.md#0x08073898-fun_08073898)
  - [0x0807399E FUN_0807399e](docs/auto/KARTY_FUNKCJI.md#0x0807399e-fun_0807399e)
  - [0x08073B80 can_rx_dispatch](docs/auto/KARTY_FUNKCJI.md#0x08073b80-can_rx_dispatch)
  - [0x08073CA6 LUKA_08073ca6](docs/auto/KARTY_FUNKCJI.md#0x08073ca6-luka_08073ca6)
  - [0x08073D38 FUN_08073d38](docs/auto/KARTY_FUNKCJI.md#0x08073d38-fun_08073d38)
  - [0x08073E10 FUN_08073e10](docs/auto/KARTY_FUNKCJI.md#0x08073e10-fun_08073e10)
  - [0x08073ECC FUN_08073ecc](docs/auto/KARTY_FUNKCJI.md#0x08073ecc-fun_08073ecc)
  - [0x08073F30 FUN_08073f30](docs/auto/KARTY_FUNKCJI.md#0x08073f30-fun_08073f30)
  - [0x08073F9E FUN_08073f9e](docs/auto/KARTY_FUNKCJI.md#0x08073f9e-fun_08073f9e)
  - [0x08073FBA FUN_08073fba](docs/auto/KARTY_FUNKCJI.md#0x08073fba-fun_08073fba)
  - [0x08073FD0 FUN_08073fd0](docs/auto/KARTY_FUNKCJI.md#0x08073fd0-fun_08073fd0)
  - [0x08074008 FUN_08074008](docs/auto/KARTY_FUNKCJI.md#0x08074008-fun_08074008)
  - [0x0807423C FUN_0807423c](docs/auto/KARTY_FUNKCJI.md#0x0807423c-fun_0807423c)
  - [0x08074372 LUKA_08074372](docs/auto/KARTY_FUNKCJI.md#0x08074372-luka_08074372)
  - [0x08074386 FUN_08074386](docs/auto/KARTY_FUNKCJI.md#0x08074386-fun_08074386)
  - [0x0807439C FUN_0807439c](docs/auto/KARTY_FUNKCJI.md#0x0807439c-fun_0807439c)
  - [0x080743C2 FUN_080743c2](docs/auto/KARTY_FUNKCJI.md#0x080743c2-fun_080743c2)
  - [0x08074518 SystemInit](docs/auto/KARTY_FUNKCJI.md#0x08074518-systeminit)
  - [0x0807499A FUN_0807499a](docs/auto/KARTY_FUNKCJI.md#0x0807499a-fun_0807499a)
  - [0x080749EA FUN_080749ea](docs/auto/KARTY_FUNKCJI.md#0x080749ea-fun_080749ea)
  - [0x08075630 FUN_08075630](docs/auto/KARTY_FUNKCJI.md#0x08075630-fun_08075630)
  - [0x080756C0 FUN_080756c0](docs/auto/KARTY_FUNKCJI.md#0x080756c0-fun_080756c0)
  - [0x080756D4 FUN_080756d4](docs/auto/KARTY_FUNKCJI.md#0x080756d4-fun_080756d4)
  - [0x080756EE FUN_080756ee](docs/auto/KARTY_FUNKCJI.md#0x080756ee-fun_080756ee)
  - [0x0807572C FUN_0807572c](docs/auto/KARTY_FUNKCJI.md#0x0807572c-fun_0807572c)
  - [0x08075D50 FUN_08075d50](docs/auto/KARTY_FUNKCJI.md#0x08075d50-fun_08075d50)
  - [0x08075DD6 FUN_08075dd6](docs/auto/KARTY_FUNKCJI.md#0x08075dd6-fun_08075dd6)
  - [0x0807DE58 FUN_0807de58](docs/auto/KARTY_FUNKCJI.md#0x0807de58-fun_0807de58)
  - [0x0807E59C CanSend](docs/auto/KARTY_FUNKCJI.md#0x0807e59c-cansend)
  - [0x080A58D6 FUN_080a58d6](docs/auto/KARTY_FUNKCJI.md#0x080a58d6-fun_080a58d6)

### `docs/auto/KOLEJKA.md`
generowane: funkcje bez opisu wg wagi — 16 linii
- [Tylko kod startowy](docs/auto/KOLEJKA.md#tylko-kod-startowy)
- [Bez dowodu użycia](docs/auto/KOLEJKA.md#bez-dowodu-użycia)

### `docs/auto/WSTECZ.md`
generowane: wyjścia i alarmy → logika → parametry → źródła danych — 328 linii
- [Wyjścia fizyczne](docs/auto/WSTECZ.md#wyjścia-fizyczne)
  - [Pompa CO1 (test `0x229D`)](docs/auto/WSTECZ.md#pompa-co1-test-0x229d)
  - [Pompa CO2 (test `0x229E`)](docs/auto/WSTECZ.md#pompa-co2-test-0x229e)
  - [Pompa CO3 (test `0x229F`)](docs/auto/WSTECZ.md#pompa-co3-test-0x229f)
  - [Pompa CO4 (test `0x22A0`)](docs/auto/WSTECZ.md#pompa-co4-test-0x22a0)
  - [Mieszacz CO1 (test `0x214A`)](docs/auto/WSTECZ.md#mieszacz-co1-test-0x214a)
  - [Mieszacz CO2 (test `0x214B`)](docs/auto/WSTECZ.md#mieszacz-co2-test-0x214b)
  - [Mieszacz CO3 (test `0x214C`)](docs/auto/WSTECZ.md#mieszacz-co3-test-0x214c)
  - [Mieszacz CO4 (test `0x214D`)](docs/auto/WSTECZ.md#mieszacz-co4-test-0x214d)
  - [Mieszacz powrotu (test `0x216D`)](docs/auto/WSTECZ.md#mieszacz-powrotu-test-0x216d)
  - [Pompa CWU (test `0x2296`)](docs/auto/WSTECZ.md#pompa-cwu-test-0x2296)
  - [Pompa cyrkulacji CWU (test `0x374A`)](docs/auto/WSTECZ.md#pompa-cyrkulacji-cwu-test-0x374a)
  - [Pompa kotła (test `0x2286`)](docs/auto/WSTECZ.md#pompa-kotła-test-0x2286)
  - [Pompa solarna (test `0x311F`)](docs/auto/WSTECZ.md#pompa-solarna-test-0x311f)
  - [Ruszt (test `0x2279`)](docs/auto/WSTECZ.md#ruszt-test-0x2279)
  - [Zapalarka (test `0x2284`)](docs/auto/WSTECZ.md#zapalarka-test-0x2284)
  - [Dmuchawa (test `0x2283`)](docs/auto/WSTECZ.md#dmuchawa-test-0x2283)
  - [Wentylator spalin (test `0x2293`)](docs/auto/WSTECZ.md#wentylator-spalin-test-0x2293)
  - [Podajnik palnika (test `0x2295`)](docs/auto/WSTECZ.md#podajnik-palnika-test-0x2295)
  - [Podajnik zasobnika (test `0x2259`)](docs/auto/WSTECZ.md#podajnik-zasobnika-test-0x2259)
  - [Czyszczenie wymiennika (test `0x2285`)](docs/auto/WSTECZ.md#czyszczenie-wymiennika-test-0x2285)
  - [Magazyn: silnik 1 (test `0x351E`)](docs/auto/WSTECZ.md#magazyn-silnik-1-test-0x351e)
  - [Magazyn: silnik 2 (test `0x351F`)](docs/auto/WSTECZ.md#magazyn-silnik-2-test-0x351f)
- [Kanał wejściowy → parametr](docs/auto/WSTECZ.md#kanał-wejściowy--parametr)
- [Alarmy](docs/auto/WSTECZ.md#alarmy)
  - [Alarm 1 Uszkodzenie czujnika kotła](docs/auto/WSTECZ.md#alarm-1-uszkodzenie-czujnika-kotła)
  - [Alarm 2 Przegrzanie kotła](docs/auto/WSTECZ.md#alarm-2-przegrzanie-kotła)
  - [Alarm 3 Uszkodzenie czujnika powrotu](docs/auto/WSTECZ.md#alarm-3-uszkodzenie-czujnika-powrotu)
  - [Alarm 4 Uszkodzenie czujnika palnika/podajnika](docs/auto/WSTECZ.md#alarm-4-uszkodzenie-czujnika-palnikapodajnika)
  - [Alarm 5 STB](docs/auto/WSTECZ.md#alarm-5-stb)
  - [Alarm 6 Przegrzanie palnika/podajnika](docs/auto/WSTECZ.md#alarm-6-przegrzanie-palnikapodajnika)
  - [Alarm 30 Uszkodzenie czujnika CWU](docs/auto/WSTECZ.md#alarm-30-uszkodzenie-czujnika-cwu)
  - [Alarm 31 Uszkodzenie czujnika buffora góra](docs/auto/WSTECZ.md#alarm-31-uszkodzenie-czujnika-buffora-góra)
  - [Alarm 32 Uszkodzenie czujnika buffora dół](docs/auto/WSTECZ.md#alarm-32-uszkodzenie-czujnika-buffora-dół)
  - [Alarm 36 Uszkodzenie czujnika temp. zewnętrznej](docs/auto/WSTECZ.md#alarm-36-uszkodzenie-czujnika-temp-zewnętrznej)
  - [Alarm 40 Uszkodzenie czujnika kolektora solarnego](docs/auto/WSTECZ.md#alarm-40-uszkodzenie-czujnika-kolektora-solarnego)
  - [Alarm 41 Uszkodzenie czujnika zbiornika solarnego](docs/auto/WSTECZ.md#alarm-41-uszkodzenie-czujnika-zbiornika-solarnego)
  - [Alarm 42 Uszkodzenie czujnika powrotu solarów](docs/auto/WSTECZ.md#alarm-42-uszkodzenie-czujnika-powrotu-solarów)
  - [Alarm 50 Rezerwa paliwa](docs/auto/WSTECZ.md#alarm-50-rezerwa-paliwa)
  - [Alarm 51 Brak paliwa](docs/auto/WSTECZ.md#alarm-51-brak-paliwa)
  - [Alarm 52 Zalecany coroczny przegląd](docs/auto/WSTECZ.md#alarm-52-zalecany-coroczny-przegląd)
  - [Alarm 53 Ciśnienie kotła](docs/auto/WSTECZ.md#alarm-53-ciśnienie-kotła)
  - [Alarm 115 Komunikacja z modułem Lambda](docs/auto/WSTECZ.md#alarm-115-komunikacja-z-modułem-lambda)
  - [Alarm 131 Błąd wygaszania](docs/auto/WSTECZ.md#alarm-131-błąd-wygaszania)
  - [Alarm 139 Nieudane rozpalanie](docs/auto/WSTECZ.md#alarm-139-nieudane-rozpalanie)
  - [Alarm 140 Brak ognia/opału](docs/auto/WSTECZ.md#alarm-140-brak-ogniaopału)
  - [Alarm 150 Magazyn paliwa: brak paliwa / czujnik maks.](docs/auto/WSTECZ.md#alarm-150-magazyn-paliwa-brak-paliwa--czujnik-maks)
  - [Alarm 151 Rezerwa paliwa (magazyn)](docs/auto/WSTECZ.md#alarm-151-rezerwa-paliwa-magazyn)
  - [Alarm 160 Wyczyść wymiennik](docs/auto/WSTECZ.md#alarm-160-wyczyść-wymiennik)
  - [Alarm 161 Wyczyść palnik](docs/auto/WSTECZ.md#alarm-161-wyczyść-palnik)
  - [Alarm 201 Uszkodzenie dmuchawy palnika](docs/auto/WSTECZ.md#alarm-201-uszkodzenie-dmuchawy-palnika)
  - [Alarm 203 Poziom tlenu bardzo niski](docs/auto/WSTECZ.md#alarm-203-poziom-tlenu-bardzo-niski)

### `docs/kociol_real/POROWNANIE.md`
realny kocioł vs domyślne vs preset 180 (`real_compare.py`) — 217 linii
- [Rozne od presetu 180 (25)](docs/kociol_real/POROWNANIE.md#rozne-od-presetu-180-25)
- [Rozne od domyslnej, preset nie nadpisuje (159)](docs/kociol_real/POROWNANIE.md#rozne-od-domyslnej-preset-nie-nadpisuje-159)
- [Rozklad (flags, writable): podane vs niepodane](docs/kociol_real/POROWNANIE.md#rozklad-flags-writable-podane-vs-niepodane)
- [Niepodane przez panel (206)](docs/kociol_real/POROWNANIE.md#niepodane-przez-panel-206)

### `docs/kociol_real/ZRODLA_TEKLAPELLET.md`
co wzięto z TeklaPellet/HA: FW 2213, jednostki, PDO BIG, statystyki — 64 linii
- [1. Źródła](docs/kociol_real/ZRODLA_TEKLAPELLET.md#1-źródła)
- [2. Ustalenia [W = pomiar na prawdziwym kotle]](docs/kociol_real/ZRODLA_TEKLAPELLET.md#2-ustalenia-w--pomiar-na-prawdziwym-kotle)
- [3. CAN IO BIG (węzeł 86 = 0x56): konfiguracja PDO z prawdziwego modułu [W]](docs/kociol_real/ZRODLA_TEKLAPELLET.md#3-can-io-big-węzeł-86--0x56-konfiguracja-pdo-z-prawdziwego-modułu-w)
- [4. Odczyt u8 jako 256 + wartość: cecha starego firmware 2118 [Ś]](docs/kociol_real/ZRODLA_TEKLAPELLET.md#4-odczyt-u8-jako-256--wartość-cecha-starego-firmware-2118-ś)
- [5. Uzupełnienie z v2, commit 1b0e62a (runda 100)](docs/kociol_real/ZRODLA_TEKLAPELLET.md#5-uzupełnienie-z-v2-commit-1b0e62a-runda-100)

### `docs/tx_profile.md`
okresowy profil TX panelu — 68 linii

### `docs/tx_profile2.md`
Profil ramek TX panelu (symulacja EstymaTask, 62000 ms, z symulowanymi modulami: heartbeat+TPDO1-4 ze wszystkich znanych wezlow) — 192 linii

### `docs/zewnetrzne_teklapellet/README.md`
kopia materiałów TeklaPelletCANv2 (commity 4335420 i 1b0e62a; repo tylko do czytania, bez zmian w nim) — 14 linii

### `docs/zewnetrzne_teklapellet/re_docs/RE_ALARMY_WARUNKI_2026-12-14.md`
RE: warunki wyzwalania alarmów (z kodu binarki FW2213TK) — 58 linii
- [Klucz do adresów (ważne, bo to myli)](docs/zewnetrzne_teklapellet/re_docs/RE_ALARMY_WARUNKI_2026-12-14.md#klucz-do-adresów-ważne-bo-to-myli)
- [Alarmy paliwa (wcześniej OPEN: „progi alarmów paliwa 0x32/0x33”) — HARD](docs/zewnetrzne_teklapellet/re_docs/RE_ALARMY_WARUNKI_2026-12-14.md#alarmy-paliwa-wcześniej-open-progi-alarmów-paliwa-0x320x33--hard)
- [Alarmy czujników palnika/podajnika — `FUN_08052e76` (HARD, pola struktury INFERENCE)](docs/zewnetrzne_teklapellet/re_docs/RE_ALARMY_WARUNKI_2026-12-14.md#alarmy-czujników-palnikapodajnika--fun_08052e76-hard-pola-struktury-inference)
- [Alarm 52 „Zalecany coroczny przegląd” — `FUN_08018768` (HARD, znaczenie pól INFERENCE)](docs/zewnetrzne_teklapellet/re_docs/RE_ALARMY_WARUNKI_2026-12-14.md#alarm-52-zalecany-coroczny-przegląd--fun_08018768-hard-znaczenie-pól-inference)
- [Alarm 36 „Uszkodzenie czujnika temp. zewnętrznej” i 250 „Słaba bateria w czujniku zewnętrznym” — `FUN_080186ae` (HARD, szczegóły INFERENCE)](docs/zewnetrzne_teklapellet/re_docs/RE_ALARMY_WARUNKI_2026-12-14.md#alarm-36-uszkodzenie-czujnika-temp-zewnętrznej-i-250-słaba-bateria-w-czujniku-zewnętrznym--fun_080186ae-hard-szczegóły-inference)
- [Alarmy magazynu paliwa 150/151 — `FUN_0806423c` (HARD)](docs/zewnetrzne_teklapellet/re_docs/RE_ALARMY_WARUNKI_2026-12-14.md#alarmy-magazynu-paliwa-150151--fun_0806423c-hard)
- [Pozostałe stałe kody w kodzie (niezanalizowane)](docs/zewnetrzne_teklapellet/re_docs/RE_ALARMY_WARUNKI_2026-12-14.md#pozostałe-stałe-kody-w-kodzie-niezanalizowane)
- [Dezasemblacja (bez Ghidry): kolejne alarmy — HARD z kodu, nazwy pól i PID INFERENCE](docs/zewnetrzne_teklapellet/re_docs/RE_ALARMY_WARUNKI_2026-12-14.md#dezasemblacja-bez-ghidry-kolejne-alarmy--hard-z-kodu-nazwy-pól-i-pid-inference)
- [Alarmy rozpalania i wygaszania (maszyna stanów palnika, `0x8053240`..`0x8054160`) — HARD z kodu, jednostki i PID INFERENCE/OPEN](docs/zewnetrzne_teklapellet/re_docs/RE_ALARMY_WARUNKI_2026-12-14.md#alarmy-rozpalania-i-wygaszania-maszyna-stanów-palnika-0x80532400x8054160--hard-z-kodu-jednostki-i-pid-inferenceopen)
- [Stan palnika w kodzie i alarmy dmuchawy/tlenu (dezasemblacja, HARD; mapowanie pól INFERENCE)](docs/zewnetrzne_teklapellet/re_docs/RE_ALARMY_WARUNKI_2026-12-14.md#stan-palnika-w-kodzie-i-alarmy-dmuchawytlenu-dezasemblacja-hard-mapowanie-pól-inference)

### `docs/zewnetrzne_teklapellet/re_docs/RE_CAN_PANEL_PARAMETRY_2026-12-08.md`
RE: ustawienia CAN panelu Estyma (FW2213TK) a nasz modul (2026-12-08) — 97 linii
- [1. Przepustowosc: bxCAN panelu](docs/zewnetrzne_teklapellet/re_docs/RE_CAN_PANEL_PARAMETRY_2026-12-08.md#1-przepustowosc-bxcan-panelu)
  - [Zegar (SystemInit/SetSysClock, 0x8074518..0x80745FE)](docs/zewnetrzne_teklapellet/re_docs/RE_CAN_PANEL_PARAMETRY_2026-12-08.md#zegar-systeminitsetsysclock-0x80745180x80745fe)
  - [Konfiguracja CAN (funkcja 0x8070B6C, jedyne wywolanie 0x806FDB0 z `movs r0,#0x7d`; inny argument niz 125 kbit/s => zwraca 0 i nie inicjuje)](docs/zewnetrzne_teklapellet/re_docs/RE_CAN_PANEL_PARAMETRY_2026-12-08.md#konfiguracja-can-funkcja-0x8070b6c-jedyne-wywolanie-0x806fdb0-z-movs-r00x7d-inny-argument-niz-125-kbits--zwraca-0-i-nie-inicjuje)
- [2. Filtry, ID, timeouty, bledy](docs/zewnetrzne_teklapellet/re_docs/RE_CAN_PANEL_PARAMETRY_2026-12-08.md#2-filtry-id-timeouty-bledy)
- [3. Porownanie z naszym modulem (MCP2515)](docs/zewnetrzne_teklapellet/re_docs/RE_CAN_PANEL_PARAMETRY_2026-12-08.md#3-porownanie-z-naszym-modulem-mcp2515)
  - [Rekomendacje dla modulu (NIE wdrozone)](docs/zewnetrzne_teklapellet/re_docs/RE_CAN_PANEL_PARAMETRY_2026-12-08.md#rekomendacje-dla-modulu-nie-wdrozone)
- [4. Okresowe ramki panelu a nasz modul; wykrywanie konfliktu wezla (C8)](docs/zewnetrzne_teklapellet/re_docs/RE_CAN_PANEL_PARAMETRY_2026-12-08.md#4-okresowe-ramki-panelu-a-nasz-modul-wykrywanie-konfliktu-wezla-c8)
- [5. Zgodnosc z dokumentem producenta (`vendor_sdo_scada.json`, STRONG, zrodlo zewnetrzne)](docs/zewnetrzne_teklapellet/re_docs/RE_CAN_PANEL_PARAMETRY_2026-12-08.md#5-zgodnosc-z-dokumentem-producenta-vendor_sdo_scadajson-strong-zrodlo-zewnetrzne)
- [OPEN](docs/zewnetrzne_teklapellet/re_docs/RE_CAN_PANEL_PARAMETRY_2026-12-08.md#open)
- [Uzupelnienie 2026-12-10: rola panelu i modulu "BIG" (pomiar przez HA na kotle wlasciciela)](docs/zewnetrzne_teklapellet/re_docs/RE_CAN_PANEL_PARAMETRY_2026-12-08.md#uzupelnienie-2026-12-10-rola-panelu-i-modulu-big-pomiar-przez-ha-na-kotle-wlasciciela)

### `docs/zewnetrzne_teklapellet/re_docs/RE_UZUPELNIENIA_EDYTORY_PROGI_2026-12-08.md`
RE: edytory tekstu, progi i reguly (uzupelnienie 2026-12-08) — 74 linii
- [1. Edytory tekstu](docs/zewnetrzne_teklapellet/re_docs/RE_UZUPELNIENIA_EDYTORY_PROGI_2026-12-08.md#1-edytory-tekstu)
  - [1.1 Wspolny widget klawiatury rolkowej (STRONG + MEASURED)](docs/zewnetrzne_teklapellet/re_docs/RE_UZUPELNIENIA_EDYTORY_PROGI_2026-12-08.md#11-wspolny-widget-klawiatury-rolkowej-strong--measured)
  - [1.2 Okno "Nazwa" obwodu CO (MEASURED + STRONG)](docs/zewnetrzne_teklapellet/re_docs/RE_UZUPELNIENIA_EDYTORY_PROGI_2026-12-08.md#12-okno-nazwa-obwodu-co-measured--strong)
  - [1.3 Ekran INTERNET: SSID i haslo (MEASURED + STRONG)](docs/zewnetrzne_teklapellet/re_docs/RE_UZUPELNIENIA_EDYTORY_PROGI_2026-12-08.md#13-ekran-internet-ssid-i-haslo-measured--strong)
- [2. Progi i reguly](docs/zewnetrzne_teklapellet/re_docs/RE_UZUPELNIENIA_EDYTORY_PROGI_2026-12-08.md#2-progi-i-reguly)
- [3. Propozycja zmian (opis, bez edycji plikow)](docs/zewnetrzne_teklapellet/re_docs/RE_UZUPELNIENIA_EDYTORY_PROGI_2026-12-08.md#3-propozycja-zmian-opis-bez-edycji-plikow)
- [4. Krok weryfikacji](docs/zewnetrzne_teklapellet/re_docs/RE_UZUPELNIENIA_EDYTORY_PROGI_2026-12-08.md#4-krok-weryfikacji)
- [5. Czego nie udalo sie ustalic (konkretnie)](docs/zewnetrzne_teklapellet/re_docs/RE_UZUPELNIENIA_EDYTORY_PROGI_2026-12-08.md#5-czego-nie-udalo-sie-ustalic-konkretnie)
- [Dodatek 2026-12-10: rezerwa paliwa `0x3602` i przegląd rejestrów „live”](docs/zewnetrzne_teklapellet/re_docs/RE_UZUPELNIENIA_EDYTORY_PROGI_2026-12-08.md#dodatek-2026-12-10-rezerwa-paliwa-0x3602-i-przegląd-rejestrów-live)

### `docs/zewnetrzne_teklapellet/re_docs/RE_UZUPELNIENIA_KASKADA_MAGAZYN_INFO_BUFOR_2026-12-08.md`
RE: Kaskada, Magazyn, Info (linie 2-3), Bufor T1-T3 (uzupelnienie 2026-12-08) — 71 linii
- [1. INFO (Informacje o programie) - widok vptr 0x0808F638, konstruktor RUNTIME 0x0806F458](docs/zewnetrzne_teklapellet/re_docs/RE_UZUPELNIENIA_KASKADA_MAGAZYN_INFO_BUFOR_2026-12-08.md#1-info-informacje-o-programie---widok-vptr-0x0808f638-konstruktor-runtime-0x0806f458)
- [2. BUFOR (wiersz 8, widok 0x0808EDB0, ctor 0x08055A8C, update 0x0804DF78)](docs/zewnetrzne_teklapellet/re_docs/RE_UZUPELNIENIA_KASKADA_MAGAZYN_INFO_BUFOR_2026-12-08.md#2-bufor-wiersz-8-widok-0x0808edb0-ctor-0x08055a8c-update-0x0804df78)
- [3. KASKADA (wiersz 9, widok 0x0808EE18)](docs/zewnetrzne_teklapellet/re_docs/RE_UZUPELNIENIA_KASKADA_MAGAZYN_INFO_BUFOR_2026-12-08.md#3-kaskada-wiersz-9-widok-0x0808ee18)
- [4. MAGAZYN (wiersz 10, widok 0x0808EB74)](docs/zewnetrzne_teklapellet/re_docs/RE_UZUPELNIENIA_KASKADA_MAGAZYN_INFO_BUFOR_2026-12-08.md#4-magazyn-wiersz-10-widok-0x0808eb74)
- [5. Propozycja zmian (opis, bez edycji plikow produktowych)](docs/zewnetrzne_teklapellet/re_docs/RE_UZUPELNIENIA_KASKADA_MAGAZYN_INFO_BUFOR_2026-12-08.md#5-propozycja-zmian-opis-bez-edycji-plikow-produktowych)
- [6. Weryfikacja na emulatorze / zrzucie oryginalu](docs/zewnetrzne_teklapellet/re_docs/RE_UZUPELNIENIA_KASKADA_MAGAZYN_INFO_BUFOR_2026-12-08.md#6-weryfikacja-na-emulatorze--zrzucie-oryginalu)
- [7. Co dalej OPEN (z powodem)](docs/zewnetrzne_teklapellet/re_docs/RE_UZUPELNIENIA_KASKADA_MAGAZYN_INFO_BUFOR_2026-12-08.md#7-co-dalej-open-z-powodem)

### `docs/zewnetrzne_teklapellet/ui_model/coverage_matrix_agent.md`
Pokrycie wizualne (agent UI, E3) — 36 linii

### `docs/zewnetrzne_teklapellet/ui_model/menu_tree.md`
Drzewo menu (szkielet, PASS 65) — 175 linii
- [HOME](docs/zewnetrzne_teklapellet/ui_model/menu_tree.md#home)
- [MENU (21 wierszy)](docs/zewnetrzne_teklapellet/ui_model/menu_tree.md#menu-21-wierszy)
- [Krawedzie zmierzone (poziom 0)](docs/zewnetrzne_teklapellet/ui_model/menu_tree.md#krawedzie-zmierzone-poziom-0)
- [Listy NASTAWY: liczba pozycji wg poziomu 0/1/2/3](docs/zewnetrzne_teklapellet/ui_model/menu_tree.md#listy-nastawy-liczba-pozycji-wg-poziomu-0123)
- [OPEN](docs/zewnetrzne_teklapellet/ui_model/menu_tree.md#open)

### `esp32/estyma_gateway/README.md`
Estyma gateway (ESP32) – brama CAN do panelu igneoTOUCH — 8 linii

### `graphify-out/2026-12-17/GRAPH_REPORT.md`
Graph Report - estyma_re  (2026-12-17) — 785 linii
- [Corpus Check](graphify-out/2026-12-17/GRAPH_REPORT.md#corpus-check)
- [Summary](graphify-out/2026-12-17/GRAPH_REPORT.md#summary)
- [Graph Freshness](graphify-out/2026-12-17/GRAPH_REPORT.md#graph-freshness)
- [Community Hubs (Navigation)](graphify-out/2026-12-17/GRAPH_REPORT.md#community-hubs-navigation)
- [God Nodes (most connected - your core abstractions)](graphify-out/2026-12-17/GRAPH_REPORT.md#god-nodes-most-connected---your-core-abstractions)
- [Surprising Connections (you probably didn't know these)](graphify-out/2026-12-17/GRAPH_REPORT.md#surprising-connections-you-probably-didnt-know-these)
- [Import Cycles](graphify-out/2026-12-17/GRAPH_REPORT.md#import-cycles)
- [Communities (168 total, 30 thin omitted)](graphify-out/2026-12-17/GRAPH_REPORT.md#communities-168-total-30-thin-omitted)
  - [Community 1 - "FUN_08041134"](graphify-out/2026-12-17/GRAPH_REPORT.md#community-1---fun_08041134)
  - [Community 2 - "undefined4"](graphify-out/2026-12-17/GRAPH_REPORT.md#community-2---undefined4)
  - [Community 3 - "uint"](graphify-out/2026-12-17/GRAPH_REPORT.md#community-3---uint)
  - [Community 4 - "burner_full_cycle.py"](graphify-out/2026-12-17/GRAPH_REPORT.md#community-4---burner_full_cyclepy)
  - [Community 5 - "undefined8"](graphify-out/2026-12-17/GRAPH_REPORT.md#community-5---undefined8)
  - [Community 6 - "struct"](graphify-out/2026-12-17/GRAPH_REPORT.md#community-6---struct)
  - [Community 7 - "FUN_08068160"](graphify-out/2026-12-17/GRAPH_REPORT.md#community-7---fun_08068160)
  - [Community 8 - "FUN_080414ba"](graphify-out/2026-12-17/GRAPH_REPORT.md#community-8---fun_080414ba)
  - [Community 9 - "FUN_08024824"](graphify-out/2026-12-17/GRAPH_REPORT.md#community-9---fun_08024824)
  - [Community 10 - "re"](graphify-out/2026-12-17/GRAPH_REPORT.md#community-10---re)
  - [Community 11 - "FUN_08025260"](graphify-out/2026-12-17/GRAPH_REPORT.md#community-11---fun_08025260)
  - [Community 12 - "collections"](graphify-out/2026-12-17/GRAPH_REPORT.md#community-12---collections)
  - [Community 13 - "FUN_080407bc"](graphify-out/2026-12-17/GRAPH_REPORT.md#community-13---fun_080407bc)
  - [Community 14 - "FUN_0806fd78"](graphify-out/2026-12-17/GRAPH_REPORT.md#community-14---fun_0806fd78)
  - [Community 15 - "csv"](graphify-out/2026-12-17/GRAPH_REPORT.md#community-15---csv)
  - [Community 17 - "FUN_08057604"](graphify-out/2026-12-17/GRAPH_REPORT.md#community-17---fun_08057604)
  - [Community 18 - "FUN_080413a4"](graphify-out/2026-12-17/GRAPH_REPORT.md#community-18---fun_080413a4)
  - [Community 19 - "FUN_0801dcfc"](graphify-out/2026-12-17/GRAPH_REPORT.md#community-19---fun_0801dcfc)
  - [Community 20 - "longlong"](graphify-out/2026-12-17/GRAPH_REPORT.md#community-20---longlong)
  - [Community 21 - "FUN_0803df08"](graphify-out/2026-12-17/GRAPH_REPORT.md#community-21---fun_0803df08)
  - [Community 22 - "Logika palnika / kotła – ustalenia z emulacji (stan: w toku)"](graphify-out/2026-12-17/GRAPH_REPORT.md#community-22---logika-palnika--kotła--ustalenia-z-emulacji-stan-w-toku)
  - [Community 23 - "byte"](graphify-out/2026-12-17/GRAPH_REPORT.md#community-23---byte)
  - [Community 24 - "FUN_0802880e"](graphify-out/2026-12-17/GRAPH_REPORT.md#community-24---fun_0802880e)
  - [Community 25 - "FUN_080414ba"](graphify-out/2026-12-17/GRAPH_REPORT.md#community-25---fun_080414ba)
  - [Community 26 - "Analiza funkcji (pseudokod odtworzony z dezasemblacji)"](graphify-out/2026-12-17/GRAPH_REPORT.md#community-26---analiza-funkcji-pseudokod-odtworzony-z-dezasemblacji)
  - [Community 27 - "FUN_08047212"](graphify-out/2026-12-17/GRAPH_REPORT.md#community-27---fun_08047212)
  - [Community 28 - "alarm_clear"](graphify-out/2026-12-17/GRAPH_REPORT.md#community-28---alarm_clear)
  - [Community 29 - "burner_state_action"](graphify-out/2026-12-17/GRAPH_REPORT.md#community-29---burner_state_action)
  - [Community 30 - "EstymaTask"](graphify-out/2026-12-17/GRAPH_REPORT.md#community-30---estymatask)
  - [Community 31 - "FUN_0803eade"](graphify-out/2026-12-17/GRAPH_REPORT.md#community-31---fun_0803eade)
  - [Community 32 - "1. Dokumenty – spis sekcji"](graphify-out/2026-12-17/GRAPH_REPORT.md#community-32---1-dokumenty--spis-sekcji)
  - [Community 33 - "3b. Wyniki sondowania emulatorem (przebiegi 1–10, `tools/ekrany_skok.py`, `ekrany_stany.py`, `ekrany_popupy.py`, `ekrany_edycje.py`, `ekrany_scroll.py`, `ekrany_menu_koniec.py`)"](graphify-out/2026-12-17/GRAPH_REPORT.md#community-33---3b-wyniki-sondowania-emulatorem-przebiegi-110-toolsekrany_skokpy-ekrany_stanypy-ekrany_popupypy-ekrany_edycjepy-ekrany_scrollpy-ekrany_menu_koniecpy)
  - [Community 34 - "Protokół CAN panelu igneoTOUCH (FW2213TK) — wyniki RE"](graphify-out/2026-12-17/GRAPH_REPORT.md#community-34---protokół-can-panelu-igneotouch-fw2213tk--wyniki-re)
  - [Community 35 - "schedule_active"](graphify-out/2026-12-17/GRAPH_REPORT.md#community-35---schedule_active)
  - [Community 36 - "Runda 52–53 – ruch rusztu w modulacji (Grate move in modulation) [W kod + emulacja]"](graphify-out/2026-12-17/GRAPH_REPORT.md#community-36---runda-5253--ruch-rusztu-w-modulacji-grate-move-in-modulation-w-kod--emulacja)
  - [Community 37 - "Probe"](graphify-out/2026-12-17/GRAPH_REPORT.md#community-37---probe)
  - [Community 38 - "FUN_0803dd4c"](graphify-out/2026-12-17/GRAPH_REPORT.md#community-38---fun_0803dd4c)
  - [Community 39 - "Mapa systemu sterowania (stan po rundach RE – aktualizowana na bieżąco)"](graphify-out/2026-12-17/GRAPH_REPORT.md#community-39---mapa-systemu-sterowania-stan-po-rundach-re--aktualizowana-na-bieżąco)
  - [Community 40 - "Parametry a konfiguracje – które czyta logika (hook odczytu RAM, `tools/param_reads.py`)"](graphify-out/2026-12-17/GRAPH_REPORT.md#community-40---parametry-a-konfiguracje--które-czyta-logika-hook-odczytu-ram-toolsparam_readspy)
  - [Community 41 - "sched"](graphify-out/2026-12-17/GRAPH_REPORT.md#community-41---sched)
  - [Community 42 - "FUN_080464d0"](graphify-out/2026-12-17/GRAPH_REPORT.md#community-42---fun_080464d0)
  - [Community 43 - "FUN_0805272c"](graphify-out/2026-12-17/GRAPH_REPORT.md#community-43---fun_0805272c)
  - [Community 44 - "FUN_0803e716"](graphify-out/2026-12-17/GRAPH_REPORT.md#community-44---fun_0803e716)
  - [Community 45 - "FUN_080470c0"](graphify-out/2026-12-17/GRAPH_REPORT.md#community-45---fun_080470c0)
  - [Community 46 - "Pseudokod całego sterownika (FW2213TK) – opis spójny (runda 84, audyt runda 89: `AUDYT_SPOJNOSCI.md`)"](graphify-out/2026-12-17/GRAPH_REPORT.md#community-46---pseudokod-całego-sterownika-fw2213tk--opis-spójny-runda-84-audyt-runda-89-audyt_spojnoscimd)
  - [Community 47 - "Specyfikacja algorytmów do zamiennika sterownika (FW2213TK, igneoTOUCH) – wersja zbiorcza"](graphify-out/2026-12-17/GRAPH_REPORT.md#community-47---specyfikacja-algorytmów-do-zamiennika-sterownika-fw2213tk-igneotouch--wersja-zbiorcza)
  - [Community 48 - "Gui"](graphify-out/2026-12-17/GRAPH_REPORT.md#community-48---gui)
  - [Community 49 - "boiler_main_tick"](graphify-out/2026-12-17/GRAPH_REPORT.md#community-49---boiler_main_tick)
  - [Community 50 - "FUN_08024728"](graphify-out/2026-12-17/GRAPH_REPORT.md#community-50---fun_08024728)
  - [Community 51 - "undefined2"](graphify-out/2026-12-17/GRAPH_REPORT.md#community-51---undefined2)
  - [Community 52 - "FUN_08027f10"](graphify-out/2026-12-17/GRAPH_REPORT.md#community-52---fun_08027f10)
  - [Community 53 - "FUN_080619d4"](graphify-out/2026-12-17/GRAPH_REPORT.md#community-53---fun_080619d4)
  - [Community 54 - "Ekrany (18 unikalnych)"](graphify-out/2026-12-17/GRAPH_REPORT.md#community-54---ekrany-18-unikalnych)
  - [Community 55 - "Emu"](graphify-out/2026-12-17/GRAPH_REPORT.md#community-55---emu)
  - [Community 57 - "FUN_08040708"](graphify-out/2026-12-17/GRAPH_REPORT.md#community-57---fun_08040708)
  - [Community 58 - "Drzewo ustawień i powiązanie ekranów z parametrami (PID)"](graphify-out/2026-12-17/GRAPH_REPORT.md#community-58---drzewo-ustawień-i-powiązanie-ekranów-z-parametrami-pid)
  - [Community 59 - "sdo_proto.h"](graphify-out/2026-12-17/GRAPH_REPORT.md#community-59---sdo_protoh)
  - [Community 60 - "ushort"](graphify-out/2026-12-17/GRAPH_REPORT.md#community-60---ushort)
  - [Community 61 - "FUN_0802927a"](graphify-out/2026-12-17/GRAPH_REPORT.md#community-61---fun_0802927a)
  - [Community 62 - "FUN_08049090"](graphify-out/2026-12-17/GRAPH_REPORT.md#community-62---fun_08049090)
  - [Community 63 - "sdo_client.cpp"](graphify-out/2026-12-17/GRAPH_REPORT.md#community-63---sdo_clientcpp)
  - [Community 64 - "FUN_0801dd22"](graphify-out/2026-12-17/GRAPH_REPORT.md#community-64---fun_0801dd22)
  - [Community 65 - "FUN_08041ccc"](graphify-out/2026-12-17/GRAPH_REPORT.md#community-65---fun_08041ccc)
  - [Community 66 - "FUN_08028a66"](graphify-out/2026-12-17/GRAPH_REPORT.md#community-66---fun_08028a66)
  - [Community 67 - "Drzewo parametrów wg funkcji (wszystkie PID-y)"](graphify-out/2026-12-17/GRAPH_REPORT.md#community-67---drzewo-parametrów-wg-funkcji-wszystkie-pid-y)
  - [Community 68 - "Regulatory (PID) i charakterystyki wentylatora – wykaz parametrów"](graphify-out/2026-12-17/GRAPH_REPORT.md#community-68---regulatory-pid-i-charakterystyki-wentylatora--wykaz-parametrów)
  - [Community 69 - "FUN_08045786"](graphify-out/2026-12-17/GRAPH_REPORT.md#community-69---fun_08045786)
  - [Community 70 - "FUN_08070afc"](graphify-out/2026-12-17/GRAPH_REPORT.md#community-70---fun_08070afc)
  - [Community 71 - "main.cpp"](graphify-out/2026-12-17/GRAPH_REPORT.md#community-71---maincpp)
  - [Community 72 - "can_bus.h"](graphify-out/2026-12-17/GRAPH_REPORT.md#community-72---can_bush)
  - [Community 73 - "FUN_080248f2"](graphify-out/2026-12-17/GRAPH_REPORT.md#community-73---fun_080248f2)
  - [Community 74 - "FUN_080615e0"](graphify-out/2026-12-17/GRAPH_REPORT.md#community-74---fun_080615e0)
  - [Community 75 - "can_bus.cpp"](graphify-out/2026-12-17/GRAPH_REPORT.md#community-75---can_buscpp)
  - [Community 76 - "FUN_08043a7e"](graphify-out/2026-12-17/GRAPH_REPORT.md#community-76---fun_08043a7e)
  - [Community 77 - "FUN_0806ffd8"](graphify-out/2026-12-17/GRAPH_REPORT.md#community-77---fun_0806ffd8)
  - [Community 78 - "ulonglong"](graphify-out/2026-12-17/GRAPH_REPORT.md#community-78---ulonglong)
  - [Community 79 - "FUN_0804193a"](graphify-out/2026-12-17/GRAPH_REPORT.md#community-79---fun_0804193a)
  - [Community 80 - "RE: warunki wyzwalania alarmów (z kodu binarki FW2213TK)"](graphify-out/2026-12-17/GRAPH_REPORT.md#community-80---re-warunki-wyzwalania-alarmów-z-kodu-binarki-fw2213tk)
  - [Community 81 - "fwlib.py"](graphify-out/2026-12-17/GRAPH_REPORT.md#community-81---fwlibpy)
  - [Community 82 - "RE: edytory tekstu, progi i reguly (uzupelnienie 2026-12-08)"](graphify-out/2026-12-17/GRAPH_REPORT.md#community-82---re-edytory-tekstu-progi-i-reguly-uzupelnienie-2026-12-08)
  - [Community 83 - "probe_base.py"](graphify-out/2026-12-17/GRAPH_REPORT.md#community-83---probe_basepy)
  - [Community 84 - "undefined1"](graphify-out/2026-12-17/GRAPH_REPORT.md#community-84---undefined1)
  - [Community 85 - "FUN_080423be"](graphify-out/2026-12-17/GRAPH_REPORT.md#community-85---fun_080423be)
  - [Community 86 - "Result"](graphify-out/2026-12-17/GRAPH_REPORT.md#community-86---result)
  - [Community 87 - "alarm_test"](graphify-out/2026-12-17/GRAPH_REPORT.md#community-87---alarm_test)
  - [Community 88 - "FUN_08046ff2"](graphify-out/2026-12-17/GRAPH_REPORT.md#community-88---fun_08046ff2)
  - [Community 89 - "Sterowanie zdalne / zastąpienie panelu — specyfikacja dla ESP32 (z RE FW2213TK)"](graphify-out/2026-12-17/GRAPH_REPORT.md#community-89---sterowanie-zdalne--zastąpienie-panelu--specyfikacja-dla-esp32-z-re-fw2213tk)
  - [Community 90 - "RE: Kaskada, Magazyn, Info (linie 2-3), Bufor T1-T3 (uzupelnienie 2026-12-08)"](graphify-out/2026-12-17/GRAPH_REPORT.md#community-90---re-kaskada-magazyn-info-linie-2-3-bufor-t1-t3-uzupelnienie-2026-12-08)
  - [Community 91 - "2. Wszystkie pliki (katalog → plik → adnotacja)"](graphify-out/2026-12-17/GRAPH_REPORT.md#community-91---2-wszystkie-pliki-katalog--plik--adnotacja)
  - [Community 92 - "FUN_08046dae"](graphify-out/2026-12-17/GRAPH_REPORT.md#community-92---fun_08046dae)
  - [Community 93 - "FUN_08028840"](graphify-out/2026-12-17/GRAPH_REPORT.md#community-93---fun_08028840)
  - [Community 94 - "FUN_08057c1a"](graphify-out/2026-12-17/GRAPH_REPORT.md#community-94---fun_08057c1a)
  - [Community 95 - "Sprzęt panelu igneoTOUCH (z RE FW2213TK) — wyświetlacz, dotyk, pamięć, zegary"](graphify-out/2026-12-17/GRAPH_REPORT.md#community-95---sprzęt-panelu-igneotouch-z-re-fw2213tk--wyświetlacz-dotyk-pamięć-zegary)
  - [Community 97 - "Audyt spójności dokumentacji (runda 89, 2026-12-16)"](graphify-out/2026-12-17/GRAPH_REPORT.md#community-97---audyt-spójności-dokumentacji-runda-89-2026-12-16)
  - [Community 98 - "FUN_0802534c"](graphify-out/2026-12-17/GRAPH_REPORT.md#community-98---fun_0802534c)
  - [Community 99 - "FUN_08072b22"](graphify-out/2026-12-17/GRAPH_REPORT.md#community-99---fun_08072b22)
  - [Community 100 - "FUN_08026384"](graphify-out/2026-12-17/GRAPH_REPORT.md#community-100---fun_08026384)
  - [Community 101 - "FUN_080280ac"](graphify-out/2026-12-17/GRAPH_REPORT.md#community-101---fun_080280ac)
  - [Community 102 - "FUN_08072166"](graphify-out/2026-12-17/GRAPH_REPORT.md#community-102---fun_08072166)
  - [Community 103 - "FUN_08066818"](graphify-out/2026-12-17/GRAPH_REPORT.md#community-103---fun_08066818)
  - [Community 104 - "FUN_080661f4"](graphify-out/2026-12-17/GRAPH_REPORT.md#community-104---fun_080661f4)
  - [Community 105 - "FUN_08070790"](graphify-out/2026-12-17/GRAPH_REPORT.md#community-105---fun_08070790)
  - [Community 106 - "Kociol uzytkownika: realne nastawy vs domyslne vs preset 180"](graphify-out/2026-12-17/GRAPH_REPORT.md#community-106---kociol-uzytkownika-realne-nastawy-vs-domyslne-vs-preset-180)
  - [Community 107 - "Parametry czytane / nieczytane przez logikę (hook odczytu RAM)"](graphify-out/2026-12-17/GRAPH_REPORT.md#community-107---parametry-czytane--nieczytane-przez-logikę-hook-odczytu-ram)
  - [Community 108 - "Drzewo menu (z crawla emulatora)"](graphify-out/2026-12-17/GRAPH_REPORT.md#community-108---drzewo-menu-z-crawla-emulatora)
  - [Community 109 - "Drzewo menu (szkielet, PASS 65)"](graphify-out/2026-12-17/GRAPH_REPORT.md#community-109---drzewo-menu-szkielet-pass-65)
  - [Community 110 - "LogEntry"](graphify-out/2026-12-17/GRAPH_REPORT.md#community-110---logentry)
  - [Community 112 - "static_access.py"](graphify-out/2026-12-17/GRAPH_REPORT.md#community-112---static_accesspy)
  - [Community 113 - "`./`"](graphify-out/2026-12-17/GRAPH_REPORT.md#community-113---)
  - [Community 114 - "FUN_08010e34"](graphify-out/2026-12-17/GRAPH_REPORT.md#community-114---fun_08010e34)
  - [Community 115 - "FUN_080415c8"](graphify-out/2026-12-17/GRAPH_REPORT.md#community-115---fun_080415c8)
  - [Community 116 - "param_setter"](graphify-out/2026-12-17/GRAPH_REPORT.md#community-116---param_setter)
  - [Community 117 - "FUN_0807089e"](graphify-out/2026-12-17/GRAPH_REPORT.md#community-117---fun_0807089e)
  - [Community 118 - "FUN_0806fbb2"](graphify-out/2026-12-17/GRAPH_REPORT.md#community-118---fun_0806fbb2)
  - [Community 119 - "Macierz pokrycia RE (runda 89; liczona: `python3 tools/coverage_matrix.py`)"](graphify-out/2026-12-17/GRAPH_REPORT.md#community-119---macierz-pokrycia-re-runda-89-liczona-python3-toolscoverage_matrixpy)
  - [Community 120 - "FUN_0804dda2"](graphify-out/2026-12-17/GRAPH_REPORT.md#community-120---fun_0804dda2)
  - [Community 121 - "FUN_0804dcc6"](graphify-out/2026-12-17/GRAPH_REPORT.md#community-121---fun_0804dcc6)
  - [Community 122 - "FUN_0806252c"](graphify-out/2026-12-17/GRAPH_REPORT.md#community-122---fun_0806252c)
  - [Community 123 - "FUN_0805c392"](graphify-out/2026-12-17/GRAPH_REPORT.md#community-123---fun_0805c392)
  - [Community 124 - "FUN_08067a74"](graphify-out/2026-12-17/GRAPH_REPORT.md#community-124---fun_08067a74)
  - [Community 125 - "Typ kotła i presety modeli (23 zestawy) – dane od użytkownika (źródło: jego analiza tabeli 23)"](graphify-out/2026-12-17/GRAPH_REPORT.md#community-125---typ-kotła-i-presety-modeli-23-zestawy--dane-od-użytkownika-źródło-jego-analiza-tabeli-23)
  - [Community 127 - "FUN_080455a0"](graphify-out/2026-12-17/GRAPH_REPORT.md#community-127---fun_080455a0)
  - [Community 128 - "FUN_080711cc"](graphify-out/2026-12-17/GRAPH_REPORT.md#community-128---fun_080711cc)
  - [Community 129 - "FUN_08020530"](graphify-out/2026-12-17/GRAPH_REPORT.md#community-129---fun_08020530)
  - [Community 130 - "FUN_0804d37c"](graphify-out/2026-12-17/GRAPH_REPORT.md#community-130---fun_0804d37c)
  - [Community 131 - "FUN_08024e6c"](graphify-out/2026-12-17/GRAPH_REPORT.md#community-131---fun_08024e6c)
  - [Community 132 - "FUN_08065ddc"](graphify-out/2026-12-17/GRAPH_REPORT.md#community-132---fun_08065ddc)
  - [Community 134 - "FUN_0801f868"](graphify-out/2026-12-17/GRAPH_REPORT.md#community-134---fun_0801f868)
  - [Community 135 - "FUN_080209be"](graphify-out/2026-12-17/GRAPH_REPORT.md#community-135---fun_080209be)
  - [Community 136 - "FUN_08020b9c"](graphify-out/2026-12-17/GRAPH_REPORT.md#community-136---fun_08020b9c)
  - [Community 137 - "FUN_0803d2f4"](graphify-out/2026-12-17/GRAPH_REPORT.md#community-137---fun_0803d2f4)
  - [Community 139 - "FUN_080667c6"](graphify-out/2026-12-17/GRAPH_REPORT.md#community-139---fun_080667c6)
  - [Community 140 - "FUN_0807572c"](graphify-out/2026-12-17/GRAPH_REPORT.md#community-140---fun_0807572c)
  - [Community 164 - "FUN_0802617c"](graphify-out/2026-12-17/GRAPH_REPORT.md#community-164---fun_0802617c)
  - [Community 165 - "FUN_0807f6b4"](graphify-out/2026-12-17/GRAPH_REPORT.md#community-165---fun_0807f6b4)
  - [Community 166 - "FUN_0804cb2c"](graphify-out/2026-12-17/GRAPH_REPORT.md#community-166---fun_0804cb2c)
  - [Community 175 - "FUN_0803fe78"](graphify-out/2026-12-17/GRAPH_REPORT.md#community-175---fun_0803fe78)
  - [Community 176 - "FUN_080798c4"](graphify-out/2026-12-17/GRAPH_REPORT.md#community-176---fun_080798c4)
- [Knowledge Gaps](graphify-out/2026-12-17/GRAPH_REPORT.md#knowledge-gaps)
- [Suggested Questions](graphify-out/2026-12-17/GRAPH_REPORT.md#suggested-questions)

### `graphify-out/2026-12-21/GRAPH_REPORT.md`
Graph Report - estyma_re  (2026-12-21) — 838 linii
- [Corpus Check](graphify-out/2026-12-21/GRAPH_REPORT.md#corpus-check)
- [Summary](graphify-out/2026-12-21/GRAPH_REPORT.md#summary)
- [Graph Freshness](graphify-out/2026-12-21/GRAPH_REPORT.md#graph-freshness)
- [Community Hubs (Navigation)](graphify-out/2026-12-21/GRAPH_REPORT.md#community-hubs-navigation)
- [God Nodes (most connected - your core abstractions)](graphify-out/2026-12-21/GRAPH_REPORT.md#god-nodes-most-connected---your-core-abstractions)
- [Surprising Connections (you probably didn't know these)](graphify-out/2026-12-21/GRAPH_REPORT.md#surprising-connections-you-probably-didnt-know-these)
- [Import Cycles](graphify-out/2026-12-21/GRAPH_REPORT.md#import-cycles)
- [Communities (187 total, 41 thin omitted)](graphify-out/2026-12-21/GRAPH_REPORT.md#communities-187-total-41-thin-omitted)
  - [Community 0 - "FW2213TK_ghidra.c"](graphify-out/2026-12-21/GRAPH_REPORT.md#community-0---fw2213tk_ghidrac)
  - [Community 1 - "FUN_08041134"](graphify-out/2026-12-21/GRAPH_REPORT.md#community-1---fun_08041134)
  - [Community 2 - "undefined4"](graphify-out/2026-12-21/GRAPH_REPORT.md#community-2---undefined4)
  - [Community 3 - "uint"](graphify-out/2026-12-21/GRAPH_REPORT.md#community-3---uint)
  - [Community 4 - "burner_full_cycle.py"](graphify-out/2026-12-21/GRAPH_REPORT.md#community-4---burner_full_cyclepy)
  - [Community 5 - "undefined8"](graphify-out/2026-12-21/GRAPH_REPORT.md#community-5---undefined8)
  - [Community 6 - "struct"](graphify-out/2026-12-21/GRAPH_REPORT.md#community-6---struct)
  - [Community 7 - "FUN_08068160"](graphify-out/2026-12-21/GRAPH_REPORT.md#community-7---fun_08068160)
  - [Community 8 - "FUN_080414ba"](graphify-out/2026-12-21/GRAPH_REPORT.md#community-8---fun_080414ba)
  - [Community 9 - "FUN_08024824"](graphify-out/2026-12-21/GRAPH_REPORT.md#community-9---fun_08024824)
  - [Community 10 - "bisect"](graphify-out/2026-12-21/GRAPH_REPORT.md#community-10---bisect)
  - [Community 11 - "FUN_08025260"](graphify-out/2026-12-21/GRAPH_REPORT.md#community-11---fun_08025260)
  - [Community 12 - "csv"](graphify-out/2026-12-21/GRAPH_REPORT.md#community-12---csv)
  - [Community 13 - "FUN_080407bc"](graphify-out/2026-12-21/GRAPH_REPORT.md#community-13---fun_080407bc)
  - [Community 14 - "FUN_0806fd78"](graphify-out/2026-12-21/GRAPH_REPORT.md#community-14---fun_0806fd78)
  - [Community 15 - "csv"](graphify-out/2026-12-21/GRAPH_REPORT.md#community-15---csv)
  - [Community 17 - "EstymaTask"](graphify-out/2026-12-21/GRAPH_REPORT.md#community-17---estymatask)
  - [Community 18 - "FUN_080413a4"](graphify-out/2026-12-21/GRAPH_REPORT.md#community-18---fun_080413a4)
  - [Community 19 - "FUN_0801dcfc"](graphify-out/2026-12-21/GRAPH_REPORT.md#community-19---fun_0801dcfc)
  - [Community 20 - "FUN_08040d24"](graphify-out/2026-12-21/GRAPH_REPORT.md#community-20---fun_08040d24)
  - [Community 21 - "FUN_0803df08"](graphify-out/2026-12-21/GRAPH_REPORT.md#community-21---fun_0803df08)
  - [Community 22 - "Logika palnika / kotła – ustalenia z emulacji (stan: w toku)"](graphify-out/2026-12-21/GRAPH_REPORT.md#community-22---logika-palnika--kotła--ustalenia-z-emulacji-stan-w-toku)
  - [Community 23 - "byte"](graphify-out/2026-12-21/GRAPH_REPORT.md#community-23---byte)
  - [Community 24 - "FUN_08028840"](graphify-out/2026-12-21/GRAPH_REPORT.md#community-24---fun_08028840)
  - [Community 25 - "FUN_080414ba"](graphify-out/2026-12-21/GRAPH_REPORT.md#community-25---fun_080414ba)
  - [Community 26 - "Analiza funkcji (pseudokod odtworzony z dezasemblacji)"](graphify-out/2026-12-21/GRAPH_REPORT.md#community-26---analiza-funkcji-pseudokod-odtworzony-z-dezasemblacji)
  - [Community 27 - "FUN_08047212"](graphify-out/2026-12-21/GRAPH_REPORT.md#community-27---fun_08047212)
  - [Community 28 - "alarm_clear"](graphify-out/2026-12-21/GRAPH_REPORT.md#community-28---alarm_clear)
  - [Community 29 - "burner_state_action"](graphify-out/2026-12-21/GRAPH_REPORT.md#community-29---burner_state_action)
  - [Community 30 - "5. Tabela: ekran → widget → warunek → parametry"](graphify-out/2026-12-21/GRAPH_REPORT.md#community-30---5-tabela-ekran--widget--warunek--parametry)
  - [Community 31 - "FUN_08046ff2"](graphify-out/2026-12-21/GRAPH_REPORT.md#community-31---fun_08046ff2)
  - [Community 32 - "1. Dokumenty – spis sekcji"](graphify-out/2026-12-21/GRAPH_REPORT.md#community-32---1-dokumenty--spis-sekcji)
  - [Community 33 - "3b. Wyniki sondowania emulatorem (przebiegi 1–10, `tools/ekrany_skok.py`, `ekrany_stany.py`, `ekrany_popupy.py`, `ekrany_edycje.py`, `ekrany_scroll.py`, `ekrany_menu_koniec.py`)"](graphify-out/2026-12-21/GRAPH_REPORT.md#community-33---3b-wyniki-sondowania-emulatorem-przebiegi-110-toolsekrany_skokpy-ekrany_stanypy-ekrany_popupypy-ekrany_edycjepy-ekrany_scrollpy-ekrany_menu_koniecpy)
  - [Community 34 - "Protokół CAN panelu igneoTOUCH (FW2213TK) — wyniki RE"](graphify-out/2026-12-21/GRAPH_REPORT.md#community-34---protokół-can-panelu-igneotouch-fw2213tk--wyniki-re)
  - [Community 35 - "ch_circuit_control"](graphify-out/2026-12-21/GRAPH_REPORT.md#community-35---ch_circuit_control)
  - [Community 36 - "Runda 52–53 – ruch rusztu w modulacji (Grate move in modulation) [W kod + emulacja]"](graphify-out/2026-12-21/GRAPH_REPORT.md#community-36---runda-5253--ruch-rusztu-w-modulacji-grate-move-in-modulation-w-kod--emulacja)
  - [Community 37 - "Probe"](graphify-out/2026-12-21/GRAPH_REPORT.md#community-37---probe)
  - [Community 38 - "FUN_0803e716"](graphify-out/2026-12-21/GRAPH_REPORT.md#community-38---fun_0803e716)
  - [Community 39 - "Mapa systemu sterowania (stan po rundach RE – aktualizowana na bieżąco)"](graphify-out/2026-12-21/GRAPH_REPORT.md#community-39---mapa-systemu-sterowania-stan-po-rundach-re--aktualizowana-na-bieżąco)
  - [Community 40 - "Parametry a konfiguracje – które czyta logika (hook odczytu RAM, `tools/param_reads.py`)"](graphify-out/2026-12-21/GRAPH_REPORT.md#community-40---parametry-a-konfiguracje--które-czyta-logika-hook-odczytu-ram-toolsparam_readspy)
  - [Community 41 - "Prompty GUI per ekran (Gemini)"](graphify-out/2026-12-21/GRAPH_REPORT.md#community-41---prompty-gui-per-ekran-gemini)
  - [Community 42 - "FUN_0803ddca"](graphify-out/2026-12-21/GRAPH_REPORT.md#community-42---fun_0803ddca)
  - [Community 43 - "FUN_080413a4"](graphify-out/2026-12-21/GRAPH_REPORT.md#community-43---fun_080413a4)
  - [Community 44 - "Graf funkcjonalny FW2213TK (CAN RX → logika → TX)"](graphify-out/2026-12-21/GRAPH_REPORT.md#community-44---graf-funkcjonalny-fw2213tk-can-rx--logika--tx)
  - [Community 45 - "sched"](graphify-out/2026-12-21/GRAPH_REPORT.md#community-45---sched)
  - [Community 46 - "Pseudokod całego sterownika (FW2213TK) – opis spójny (runda 84, audyt runda 89: `AUDYT_SPOJNOSCI.md`)"](graphify-out/2026-12-21/GRAPH_REPORT.md#community-46---pseudokod-całego-sterownika-fw2213tk--opis-spójny-runda-84-audyt-runda-89-audyt_spojnoscimd)
  - [Community 47 - "Specyfikacja algorytmów do zamiennika sterownika (FW2213TK, igneoTOUCH) – wersja zbiorcza"](graphify-out/2026-12-21/GRAPH_REPORT.md#community-47---specyfikacja-algorytmów-do-zamiennika-sterownika-fw2213tk-igneotouch--wersja-zbiorcza)
  - [Community 48 - "Gui"](graphify-out/2026-12-21/GRAPH_REPORT.md#community-48---gui)
  - [Community 49 - "boiler_main_tick"](graphify-out/2026-12-21/GRAPH_REPORT.md#community-49---boiler_main_tick)
  - [Community 50 - "FUN_08024728"](graphify-out/2026-12-21/GRAPH_REPORT.md#community-50---fun_08024728)
  - [Community 51 - "undefined2"](graphify-out/2026-12-21/GRAPH_REPORT.md#community-51---undefined2)
  - [Community 52 - "FUN_08027f10"](graphify-out/2026-12-21/GRAPH_REPORT.md#community-52---fun_08027f10)
  - [Community 53 - "FUN_080619d4"](graphify-out/2026-12-21/GRAPH_REPORT.md#community-53---fun_080619d4)
  - [Community 54 - "Ekrany (18 unikalnych)"](graphify-out/2026-12-21/GRAPH_REPORT.md#community-54---ekrany-18-unikalnych)
  - [Community 55 - "Emu"](graphify-out/2026-12-21/GRAPH_REPORT.md#community-55---emu)
  - [Community 56 - "tx_taint2.py"](graphify-out/2026-12-21/GRAPH_REPORT.md#community-56---tx_taint2py)
  - [Community 57 - "FUN_08040708"](graphify-out/2026-12-21/GRAPH_REPORT.md#community-57---fun_08040708)
  - [Community 58 - "Drzewo ustawień i powiązanie ekranów z parametrami (PID)"](graphify-out/2026-12-21/GRAPH_REPORT.md#community-58---drzewo-ustawień-i-powiązanie-ekranów-z-parametrami-pid)
  - [Community 59 - "sdo_proto.h"](graphify-out/2026-12-21/GRAPH_REPORT.md#community-59---sdo_protoh)
  - [Community 60 - "ushort"](graphify-out/2026-12-21/GRAPH_REPORT.md#community-60---ushort)
  - [Community 61 - "flow_graph.py"](graphify-out/2026-12-21/GRAPH_REPORT.md#community-61---flow_graphpy)
  - [Community 62 - "FUN_08049090"](graphify-out/2026-12-21/GRAPH_REPORT.md#community-62---fun_08049090)
  - [Community 63 - "sdo_client.cpp"](graphify-out/2026-12-21/GRAPH_REPORT.md#community-63---sdo_clientcpp)
  - [Community 64 - "FUN_0807024c"](graphify-out/2026-12-21/GRAPH_REPORT.md#community-64---fun_0807024c)
  - [Community 65 - "FUN_08041ccc"](graphify-out/2026-12-21/GRAPH_REPORT.md#community-65---fun_08041ccc)
  - [Community 66 - "Specyfikacja sterowania kotła (do wymiany sterownika) – indeks i stan RE"](graphify-out/2026-12-21/GRAPH_REPORT.md#community-66---specyfikacja-sterowania-kotła-do-wymiany-sterownika--indeks-i-stan-re)
  - [Community 67 - "Drzewo parametrów wg funkcji (wszystkie PID-y)"](graphify-out/2026-12-21/GRAPH_REPORT.md#community-67---drzewo-parametrów-wg-funkcji-wszystkie-pid-y)
  - [Community 68 - "Regulatory (PID) i charakterystyki wentylatora – wykaz parametrów"](graphify-out/2026-12-21/GRAPH_REPORT.md#community-68---regulatory-pid-i-charakterystyki-wentylatora--wykaz-parametrów)
  - [Community 69 - "FUN_080458d8"](graphify-out/2026-12-21/GRAPH_REPORT.md#community-69---fun_080458d8)
  - [Community 70 - "FUN_08070afc"](graphify-out/2026-12-21/GRAPH_REPORT.md#community-70---fun_08070afc)
  - [Community 71 - "main.cpp"](graphify-out/2026-12-21/GRAPH_REPORT.md#community-71---maincpp)
  - [Community 72 - "can_bus.h"](graphify-out/2026-12-21/GRAPH_REPORT.md#community-72---can_bush)
  - [Community 73 - "Plan testów na sprzęcie (realny kocioł + moduły CAN)"](graphify-out/2026-12-21/GRAPH_REPORT.md#community-73---plan-testów-na-sprzęcie-realny-kocioł--moduły-can)
  - [Community 74 - "FUN_080414ba"](graphify-out/2026-12-21/GRAPH_REPORT.md#community-74---fun_080414ba)
  - [Community 75 - "can_bus.cpp"](graphify-out/2026-12-21/GRAPH_REPORT.md#community-75---can_buscpp)
  - [Community 76 - "FUN_080248f2"](graphify-out/2026-12-21/GRAPH_REPORT.md#community-76---fun_080248f2)
  - [Community 77 - "FUN_0806ffd8"](graphify-out/2026-12-21/GRAPH_REPORT.md#community-77---fun_0806ffd8)
  - [Community 78 - "ulonglong"](graphify-out/2026-12-21/GRAPH_REPORT.md#community-78---ulonglong)
  - [Community 79 - "FUN_0804193a"](graphify-out/2026-12-21/GRAPH_REPORT.md#community-79---fun_0804193a)
  - [Community 80 - "RE: warunki wyzwalania alarmów (z kodu binarki FW2213TK)"](graphify-out/2026-12-21/GRAPH_REPORT.md#community-80---re-warunki-wyzwalania-alarmów-z-kodu-binarki-fw2213tk)
  - [Community 81 - "fwlib.py"](graphify-out/2026-12-21/GRAPH_REPORT.md#community-81---fwlibpy)
  - [Community 82 - "RE: edytory tekstu, progi i reguly (uzupelnienie 2026-12-08)"](graphify-out/2026-12-21/GRAPH_REPORT.md#community-82---re-edytory-tekstu-progi-i-reguly-uzupelnienie-2026-12-08)
  - [Community 83 - "FUN_080455a0"](graphify-out/2026-12-21/GRAPH_REPORT.md#community-83---fun_080455a0)
  - [Community 84 - "undefined1"](graphify-out/2026-12-21/GRAPH_REPORT.md#community-84---undefined1)
  - [Community 85 - "FUN_0804d37c"](graphify-out/2026-12-21/GRAPH_REPORT.md#community-85---fun_0804d37c)
  - [Community 86 - "Result"](graphify-out/2026-12-21/GRAPH_REPORT.md#community-86---result)
  - [Community 87 - "alarm_test"](graphify-out/2026-12-21/GRAPH_REPORT.md#community-87---alarm_test)
  - [Community 88 - "FUN_0802617c"](graphify-out/2026-12-21/GRAPH_REPORT.md#community-88---fun_0802617c)
  - [Community 89 - "Sterowanie zdalne / zastąpienie panelu — specyfikacja dla ESP32 (z RE FW2213TK)"](graphify-out/2026-12-21/GRAPH_REPORT.md#community-89---sterowanie-zdalne--zastąpienie-panelu--specyfikacja-dla-esp32-z-re-fw2213tk)
  - [Community 90 - "RE: Kaskada, Magazyn, Info (linie 2-3), Bufor T1-T3 (uzupelnienie 2026-12-08)"](graphify-out/2026-12-21/GRAPH_REPORT.md#community-90---re-kaskada-magazyn-info-linie-2-3-bufor-t1-t3-uzupelnienie-2026-12-08)
  - [Community 91 - "2. Wszystkie pliki (katalog → plik → adnotacja)"](graphify-out/2026-12-21/GRAPH_REPORT.md#community-91---2-wszystkie-pliki-katalog--plik--adnotacja)
  - [Community 92 - "FUN_08046ff2"](graphify-out/2026-12-21/GRAPH_REPORT.md#community-92---fun_08046ff2)
  - [Community 93 - "pokrycie.py"](graphify-out/2026-12-21/GRAPH_REPORT.md#community-93---pokryciepy)
  - [Community 94 - "FUN_08057c1a"](graphify-out/2026-12-21/GRAPH_REPORT.md#community-94---fun_08057c1a)
  - [Community 95 - "Sprzęt panelu igneoTOUCH (z RE FW2213TK) — wyświetlacz, dotyk, pamięć, zegary"](graphify-out/2026-12-21/GRAPH_REPORT.md#community-95---sprzęt-panelu-igneotouch-z-re-fw2213tk--wyświetlacz-dotyk-pamięć-zegary)
  - [Community 97 - "longlong"](graphify-out/2026-12-21/GRAPH_REPORT.md#community-97---longlong)
  - [Community 98 - "FUN_0802534c"](graphify-out/2026-12-21/GRAPH_REPORT.md#community-98---fun_0802534c)
  - [Community 99 - "Audyt spójności dokumentacji (runda 89, 2026-12-16)"](graphify-out/2026-12-21/GRAPH_REPORT.md#community-99---audyt-spójności-dokumentacji-runda-89-2026-12-16)
  - [Community 100 - "FUN_08026384"](graphify-out/2026-12-21/GRAPH_REPORT.md#community-100---fun_08026384)
  - [Community 101 - "FUN_080280ac"](graphify-out/2026-12-21/GRAPH_REPORT.md#community-101---fun_080280ac)
  - [Community 102 - "FUN_080423be"](graphify-out/2026-12-21/GRAPH_REPORT.md#community-102---fun_080423be)
  - [Community 103 - "FUN_08066818"](graphify-out/2026-12-21/GRAPH_REPORT.md#community-103---fun_08066818)
  - [Community 104 - "FUN_080661f4"](graphify-out/2026-12-21/GRAPH_REPORT.md#community-104---fun_080661f4)
  - [Community 105 - "FUN_08070790"](graphify-out/2026-12-21/GRAPH_REPORT.md#community-105---fun_08070790)
  - [Community 106 - "Kociol uzytkownika: realne nastawy vs domyslne vs preset 180"](graphify-out/2026-12-21/GRAPH_REPORT.md#community-106---kociol-uzytkownika-realne-nastawy-vs-domyslne-vs-preset-180)
  - [Community 107 - "FUN_0807f6b4"](graphify-out/2026-12-21/GRAPH_REPORT.md#community-107---fun_0807f6b4)
  - [Community 109 - "FUN_0804dcc6"](graphify-out/2026-12-21/GRAPH_REPORT.md#community-109---fun_0804dcc6)
  - [Community 110 - "LogEntry"](graphify-out/2026-12-21/GRAPH_REPORT.md#community-110---logentry)
  - [Community 112 - "re"](graphify-out/2026-12-21/GRAPH_REPORT.md#community-112---re)
  - [Community 113 - "`./`"](graphify-out/2026-12-21/GRAPH_REPORT.md#community-113---)
  - [Community 114 - "FUN_08010e34"](graphify-out/2026-12-21/GRAPH_REPORT.md#community-114---fun_08010e34)
  - [Community 115 - "blower_output_ramp"](graphify-out/2026-12-21/GRAPH_REPORT.md#community-115---blower_output_ramp)
  - [Community 116 - "Dane z prawdziwego kotła: zrzut z HA i projekt TeklaPelletCANv2"](graphify-out/2026-12-21/GRAPH_REPORT.md#community-116---dane-z-prawdziwego-kotła-zrzut-z-ha-i-projekt-teklapelletcanv2)
  - [Community 117 - "FUN_08051564"](graphify-out/2026-12-21/GRAPH_REPORT.md#community-117---fun_08051564)
  - [Community 118 - "FUN_08046dae"](graphify-out/2026-12-21/GRAPH_REPORT.md#community-118---fun_08046dae)
  - [Community 119 - "Macierz pokrycia RE (runda 89; liczona: `python3 tools/coverage_matrix.py`)"](graphify-out/2026-12-21/GRAPH_REPORT.md#community-119---macierz-pokrycia-re-runda-89-liczona-python3-toolscoverage_matrixpy)
  - [Community 120 - "FUN_0804dda2"](graphify-out/2026-12-21/GRAPH_REPORT.md#community-120---fun_0804dda2)
  - [Community 121 - "FUN_08072b22"](graphify-out/2026-12-21/GRAPH_REPORT.md#community-121---fun_08072b22)
  - [Community 122 - "FUN_08021748"](graphify-out/2026-12-21/GRAPH_REPORT.md#community-122---fun_08021748)
  - [Community 123 - "FUN_0805c392"](graphify-out/2026-12-21/GRAPH_REPORT.md#community-123---fun_0805c392)
  - [Community 124 - "FUN_08067a74"](graphify-out/2026-12-21/GRAPH_REPORT.md#community-124---fun_08067a74)
  - [Community 125 - "Typ kotła i presety modeli (23 zestawy) – dane od użytkownika (źródło: jego analiza tabeli 23)"](graphify-out/2026-12-21/GRAPH_REPORT.md#community-125---typ-kotła-i-presety-modeli-23-zestawy--dane-od-użytkownika-źródło-jego-analiza-tabeli-23)
  - [Community 126 - "Specyfikacja GUI panelu kotła – brief dla Gemini (model obrazów „banana”)"](graphify-out/2026-12-21/GRAPH_REPORT.md#community-126---specyfikacja-gui-panelu-kotła--brief-dla-gemini-model-obrazów-banana)
  - [Community 127 - "FUN_0804279c"](graphify-out/2026-12-21/GRAPH_REPORT.md#community-127---fun_0804279c)
  - [Community 128 - "FUN_0803fe78"](graphify-out/2026-12-21/GRAPH_REPORT.md#community-128---fun_0803fe78)
  - [Community 129 - "FUN_08020530"](graphify-out/2026-12-21/GRAPH_REPORT.md#community-129---fun_08020530)
  - [Community 130 - "FUN_080507dc"](graphify-out/2026-12-21/GRAPH_REPORT.md#community-130---fun_080507dc)
  - [Community 131 - "FUN_08024e6c"](graphify-out/2026-12-21/GRAPH_REPORT.md#community-131---fun_08024e6c)
  - [Community 132 - "FUN_08065ddc"](graphify-out/2026-12-21/GRAPH_REPORT.md#community-132---fun_08065ddc)
  - [Community 133 - "Parametry czytane / nieczytane przez logikę (hook odczytu RAM)"](graphify-out/2026-12-21/GRAPH_REPORT.md#community-133---parametry-czytane--nieczytane-przez-logikę-hook-odczytu-ram)
  - [Community 134 - "FUN_0801f868"](graphify-out/2026-12-21/GRAPH_REPORT.md#community-134---fun_0801f868)
  - [Community 135 - "FUN_080209be"](graphify-out/2026-12-21/GRAPH_REPORT.md#community-135---fun_080209be)
  - [Community 136 - "FUN_08020b9c"](graphify-out/2026-12-21/GRAPH_REPORT.md#community-136---fun_08020b9c)
  - [Community 137 - "FUN_0803d2f4"](graphify-out/2026-12-21/GRAPH_REPORT.md#community-137---fun_0803d2f4)
  - [Community 139 - "FUN_080667c6"](graphify-out/2026-12-21/GRAPH_REPORT.md#community-139---fun_080667c6)
  - [Community 140 - "FUN_0807572c"](graphify-out/2026-12-21/GRAPH_REPORT.md#community-140---fun_0807572c)
  - [Community 141 - "FUN_080798c4"](graphify-out/2026-12-21/GRAPH_REPORT.md#community-141---fun_080798c4)
  - [Community 143 - "FUN_08050fc2"](graphify-out/2026-12-21/GRAPH_REPORT.md#community-143---fun_08050fc2)
  - [Community 144 - "FUN_08070fd4"](graphify-out/2026-12-21/GRAPH_REPORT.md#community-144---fun_08070fd4)
  - [Community 145 - "FUN_0801f3dc"](graphify-out/2026-12-21/GRAPH_REPORT.md#community-145---fun_0801f3dc)
  - [Community 146 - "FUN_0803d044"](graphify-out/2026-12-21/GRAPH_REPORT.md#community-146---fun_0803d044)
  - [Community 149 - "FUN_08045248"](graphify-out/2026-12-21/GRAPH_REPORT.md#community-149---fun_08045248)
  - [Community 164 - "FUN_0801f288"](graphify-out/2026-12-21/GRAPH_REPORT.md#community-164---fun_0801f288)
  - [Community 165 - "FUN_0805842c"](graphify-out/2026-12-21/GRAPH_REPORT.md#community-165---fun_0805842c)
  - [Community 169 - "FUN_0804371c"](graphify-out/2026-12-21/GRAPH_REPORT.md#community-169---fun_0804371c)
  - [Community 170 - "TOC – pełny spis treści repozytorium ESTYMA_RE (z adnotacjami)"](graphify-out/2026-12-21/GRAPH_REPORT.md#community-170---toc--pełny-spis-treści-repozytorium-estyma_re-z-adnotacjami)
- [Knowledge Gaps](graphify-out/2026-12-21/GRAPH_REPORT.md#knowledge-gaps)
- [Suggested Questions](graphify-out/2026-12-21/GRAPH_REPORT.md#suggested-questions)

### `graphify-out/2026-12-22/GRAPH_REPORT.md`
Graph Report - estyma_re  (2026-12-22) — 714 linii
- [Corpus Check](graphify-out/2026-12-22/GRAPH_REPORT.md#corpus-check)
- [Summary](graphify-out/2026-12-22/GRAPH_REPORT.md#summary)
- [Graph Freshness](graphify-out/2026-12-22/GRAPH_REPORT.md#graph-freshness)
- [Community Hubs (Navigation)](graphify-out/2026-12-22/GRAPH_REPORT.md#community-hubs-navigation)
- [God Nodes (most connected - your core abstractions)](graphify-out/2026-12-22/GRAPH_REPORT.md#god-nodes-most-connected---your-core-abstractions)
- [Surprising Connections (you probably didn't know these)](graphify-out/2026-12-22/GRAPH_REPORT.md#surprising-connections-you-probably-didnt-know-these)
- [Import Cycles](graphify-out/2026-12-22/GRAPH_REPORT.md#import-cycles)
- [Communities (143 total, 17 thin omitted)](graphify-out/2026-12-22/GRAPH_REPORT.md#communities-143-total-17-thin-omitted)
  - [Community 0 - "FW2213TK_ghidra.c"](graphify-out/2026-12-22/GRAPH_REPORT.md#community-0---fw2213tk_ghidrac)
  - [Community 1 - "FUN_08041134"](graphify-out/2026-12-22/GRAPH_REPORT.md#community-1---fun_08041134)
  - [Community 2 - "undefined4"](graphify-out/2026-12-22/GRAPH_REPORT.md#community-2---undefined4)
  - [Community 3 - "uint"](graphify-out/2026-12-22/GRAPH_REPORT.md#community-3---uint)
  - [Community 4 - "burner_full_cycle.py"](graphify-out/2026-12-22/GRAPH_REPORT.md#community-4---burner_full_cyclepy)
  - [Community 5 - "undefined8"](graphify-out/2026-12-22/GRAPH_REPORT.md#community-5---undefined8)
  - [Community 6 - "struct"](graphify-out/2026-12-22/GRAPH_REPORT.md#community-6---struct)
  - [Community 7 - "FUN_08068160"](graphify-out/2026-12-22/GRAPH_REPORT.md#community-7---fun_08068160)
  - [Community 8 - "Karty funkcji (automat `tools/re_auto.py`)"](graphify-out/2026-12-22/GRAPH_REPORT.md#community-8---karty-funkcji-automat-toolsre_autopy)
  - [Community 9 - "FUN_08024824"](graphify-out/2026-12-22/GRAPH_REPORT.md#community-9---fun_08024824)
  - [Community 10 - "bisect"](graphify-out/2026-12-22/GRAPH_REPORT.md#community-10---bisect)
  - [Community 11 - "FUN_08025260"](graphify-out/2026-12-22/GRAPH_REPORT.md#community-11---fun_08025260)
  - [Community 12 - "csv"](graphify-out/2026-12-22/GRAPH_REPORT.md#community-12---csv)
  - [Community 13 - "FUN_080413a4"](graphify-out/2026-12-22/GRAPH_REPORT.md#community-13---fun_080413a4)
  - [Community 14 - "FUN_0806fd78"](graphify-out/2026-12-22/GRAPH_REPORT.md#community-14---fun_0806fd78)
  - [Community 15 - "csv"](graphify-out/2026-12-22/GRAPH_REPORT.md#community-15---csv)
  - [Community 16 - "sys"](graphify-out/2026-12-22/GRAPH_REPORT.md#community-16---sys)
  - [Community 17 - "EstymaTask"](graphify-out/2026-12-22/GRAPH_REPORT.md#community-17---estymatask)
  - [Community 18 - "FUN_080413a4"](graphify-out/2026-12-22/GRAPH_REPORT.md#community-18---fun_080413a4)
  - [Community 19 - "FUN_0801dcfc"](graphify-out/2026-12-22/GRAPH_REPORT.md#community-19---fun_0801dcfc)
  - [Community 20 - "longlong"](graphify-out/2026-12-22/GRAPH_REPORT.md#community-20---longlong)
  - [Community 21 - "FUN_0803df08"](graphify-out/2026-12-22/GRAPH_REPORT.md#community-21---fun_0803df08)
  - [Community 22 - "Logika palnika / kotła – ustalenia z emulacji (stan: w toku)"](graphify-out/2026-12-22/GRAPH_REPORT.md#community-22---logika-palnika--kotła--ustalenia-z-emulacji-stan-w-toku)
  - [Community 23 - "byte"](graphify-out/2026-12-22/GRAPH_REPORT.md#community-23---byte)
  - [Community 24 - "FUN_08028840"](graphify-out/2026-12-22/GRAPH_REPORT.md#community-24---fun_08028840)
  - [Community 25 - "FUN_080414ba"](graphify-out/2026-12-22/GRAPH_REPORT.md#community-25---fun_080414ba)
  - [Community 26 - "Analiza funkcji (pseudokod odtworzony z dezasemblacji)"](graphify-out/2026-12-22/GRAPH_REPORT.md#community-26---analiza-funkcji-pseudokod-odtworzony-z-dezasemblacji)
  - [Community 27 - "FUN_08047212"](graphify-out/2026-12-22/GRAPH_REPORT.md#community-27---fun_08047212)
  - [Community 28 - "alarm_clear"](graphify-out/2026-12-22/GRAPH_REPORT.md#community-28---alarm_clear)
  - [Community 29 - "burner_state_action"](graphify-out/2026-12-22/GRAPH_REPORT.md#community-29---burner_state_action)
  - [Community 30 - "5. Tabela: ekran → widget → warunek → parametry"](graphify-out/2026-12-22/GRAPH_REPORT.md#community-30---5-tabela-ekran--widget--warunek--parametry)
  - [Community 31 - "FUN_0803eade"](graphify-out/2026-12-22/GRAPH_REPORT.md#community-31---fun_0803eade)
  - [Community 32 - "1. Dokumenty – spis sekcji"](graphify-out/2026-12-22/GRAPH_REPORT.md#community-32---1-dokumenty--spis-sekcji)
  - [Community 33 - "3b. Wyniki sondowania emulatorem (przebiegi 1–10, `tools/ekrany_skok.py`, `ekrany_stany.py`, `ekrany_popupy.py`, `ekrany_edycje.py`, `ekrany_scroll.py`, `ekrany_menu_koniec.py`)"](graphify-out/2026-12-22/GRAPH_REPORT.md#community-33---3b-wyniki-sondowania-emulatorem-przebiegi-110-toolsekrany_skokpy-ekrany_stanypy-ekrany_popupypy-ekrany_edycjepy-ekrany_scrollpy-ekrany_menu_koniecpy)
  - [Community 34 - "Protokół CAN panelu igneoTOUCH (FW2213TK) — wyniki RE"](graphify-out/2026-12-22/GRAPH_REPORT.md#community-34---protokół-can-panelu-igneotouch-fw2213tk--wyniki-re)
  - [Community 35 - "ch_circuit_control"](graphify-out/2026-12-22/GRAPH_REPORT.md#community-35---ch_circuit_control)
  - [Community 36 - "Runda 52–53 – ruch rusztu w modulacji (Grate move in modulation) [W kod + emulacja]"](graphify-out/2026-12-22/GRAPH_REPORT.md#community-36---runda-5253--ruch-rusztu-w-modulacji-grate-move-in-modulation-w-kod--emulacja)
  - [Community 37 - "Probe"](graphify-out/2026-12-22/GRAPH_REPORT.md#community-37---probe)
  - [Community 38 - "FUN_0803e716"](graphify-out/2026-12-22/GRAPH_REPORT.md#community-38---fun_0803e716)
  - [Community 39 - "Mapa systemu sterowania (stan po rundach RE – aktualizowana na bieżąco)"](graphify-out/2026-12-22/GRAPH_REPORT.md#community-39---mapa-systemu-sterowania-stan-po-rundach-re--aktualizowana-na-bieżąco)
  - [Community 40 - "Parametry a konfiguracje – które czyta logika (hook odczytu RAM, `tools/param_reads.py`)"](graphify-out/2026-12-22/GRAPH_REPORT.md#community-40---parametry-a-konfiguracje--które-czyta-logika-hook-odczytu-ram-toolsparam_readspy)
  - [Community 41 - "Prompty GUI per ekran (Gemini)"](graphify-out/2026-12-22/GRAPH_REPORT.md#community-41---prompty-gui-per-ekran-gemini)
  - [Community 42 - "FUN_0803ddca"](graphify-out/2026-12-22/GRAPH_REPORT.md#community-42---fun_0803ddca)
  - [Community 43 - "FUN_080529a8"](graphify-out/2026-12-22/GRAPH_REPORT.md#community-43---fun_080529a8)
  - [Community 44 - "Graf funkcjonalny FW2213TK (CAN RX → logika → TX)"](graphify-out/2026-12-22/GRAPH_REPORT.md#community-44---graf-funkcjonalny-fw2213tk-can-rx--logika--tx)
  - [Community 45 - "sched"](graphify-out/2026-12-22/GRAPH_REPORT.md#community-45---sched)
  - [Community 46 - "Pseudokod całego sterownika (FW2213TK) – opis spójny (runda 84, audyt runda 89: `AUDYT_SPOJNOSCI.md`)"](graphify-out/2026-12-22/GRAPH_REPORT.md#community-46---pseudokod-całego-sterownika-fw2213tk--opis-spójny-runda-84-audyt-runda-89-audyt_spojnoscimd)
  - [Community 47 - "Specyfikacja algorytmów do zamiennika sterownika (FW2213TK, igneoTOUCH) – wersja zbiorcza"](graphify-out/2026-12-22/GRAPH_REPORT.md#community-47---specyfikacja-algorytmów-do-zamiennika-sterownika-fw2213tk-igneotouch--wersja-zbiorcza)
  - [Community 48 - "Gui"](graphify-out/2026-12-22/GRAPH_REPORT.md#community-48---gui)
  - [Community 49 - "boiler_main_tick"](graphify-out/2026-12-22/GRAPH_REPORT.md#community-49---boiler_main_tick)
  - [Community 50 - "FUN_08024728"](graphify-out/2026-12-22/GRAPH_REPORT.md#community-50---fun_08024728)
  - [Community 51 - "undefined2"](graphify-out/2026-12-22/GRAPH_REPORT.md#community-51---undefined2)
  - [Community 52 - "FUN_08027f10"](graphify-out/2026-12-22/GRAPH_REPORT.md#community-52---fun_08027f10)
  - [Community 53 - "FUN_080619d4"](graphify-out/2026-12-22/GRAPH_REPORT.md#community-53---fun_080619d4)
  - [Community 54 - "Ekrany (18 unikalnych)"](graphify-out/2026-12-22/GRAPH_REPORT.md#community-54---ekrany-18-unikalnych)
  - [Community 55 - "Emu"](graphify-out/2026-12-22/GRAPH_REPORT.md#community-55---emu)
  - [Community 56 - "tx_taint2.py"](graphify-out/2026-12-22/GRAPH_REPORT.md#community-56---tx_taint2py)
  - [Community 57 - "collections"](graphify-out/2026-12-22/GRAPH_REPORT.md#community-57---collections)
  - [Community 58 - "Drzewo ustawień i powiązanie ekranów z parametrami (PID)"](graphify-out/2026-12-22/GRAPH_REPORT.md#community-58---drzewo-ustawień-i-powiązanie-ekranów-z-parametrami-pid)
  - [Community 59 - "sdo_proto.h"](graphify-out/2026-12-22/GRAPH_REPORT.md#community-59---sdo_protoh)
  - [Community 60 - "ushort"](graphify-out/2026-12-22/GRAPH_REPORT.md#community-60---ushort)
  - [Community 61 - "re_auto.py"](graphify-out/2026-12-22/GRAPH_REPORT.md#community-61---re_autopy)
  - [Community 62 - "FUN_08049090"](graphify-out/2026-12-22/GRAPH_REPORT.md#community-62---fun_08049090)
  - [Community 63 - "sdo_client.cpp"](graphify-out/2026-12-22/GRAPH_REPORT.md#community-63---sdo_clientcpp)
  - [Community 64 - "FUN_0801dd22"](graphify-out/2026-12-22/GRAPH_REPORT.md#community-64---fun_0801dd22)
  - [Community 65 - "FUN_0803d238"](graphify-out/2026-12-22/GRAPH_REPORT.md#community-65---fun_0803d238)
  - [Community 66 - "Specyfikacja sterowania kotła (do wymiany sterownika) – indeks i stan RE"](graphify-out/2026-12-22/GRAPH_REPORT.md#community-66---specyfikacja-sterowania-kotła-do-wymiany-sterownika--indeks-i-stan-re)
  - [Community 67 - "Drzewo parametrów wg funkcji (wszystkie PID-y)"](graphify-out/2026-12-22/GRAPH_REPORT.md#community-67---drzewo-parametrów-wg-funkcji-wszystkie-pid-y)
  - [Community 68 - "Regulatory (PID) i charakterystyki wentylatora – wykaz parametrów"](graphify-out/2026-12-22/GRAPH_REPORT.md#community-68---regulatory-pid-i-charakterystyki-wentylatora--wykaz-parametrów)
  - [Community 69 - "FUN_080458d8"](graphify-out/2026-12-22/GRAPH_REPORT.md#community-69---fun_080458d8)
  - [Community 70 - "Alarmy"](graphify-out/2026-12-22/GRAPH_REPORT.md#community-70---alarmy)
  - [Community 71 - "main.cpp"](graphify-out/2026-12-22/GRAPH_REPORT.md#community-71---maincpp)
  - [Community 72 - "can_bus.h"](graphify-out/2026-12-22/GRAPH_REPORT.md#community-72---can_bush)
  - [Community 73 - "Plan testów na sprzęcie (realny kocioł + moduły CAN)"](graphify-out/2026-12-22/GRAPH_REPORT.md#community-73---plan-testów-na-sprzęcie-realny-kocioł--moduły-can)
  - [Community 74 - "FUN_080414ba"](graphify-out/2026-12-22/GRAPH_REPORT.md#community-74---fun_080414ba)
  - [Community 75 - "can_bus.cpp"](graphify-out/2026-12-22/GRAPH_REPORT.md#community-75---can_buscpp)
  - [Community 76 - "FUN_080248f2"](graphify-out/2026-12-22/GRAPH_REPORT.md#community-76---fun_080248f2)
  - [Community 77 - "FUN_0806ffd8"](graphify-out/2026-12-22/GRAPH_REPORT.md#community-77---fun_0806ffd8)
  - [Community 78 - "ulonglong"](graphify-out/2026-12-22/GRAPH_REPORT.md#community-78---ulonglong)
  - [Community 79 - "Wyjścia fizyczne"](graphify-out/2026-12-22/GRAPH_REPORT.md#community-79---wyjścia-fizyczne)
  - [Community 80 - "RE: warunki wyzwalania alarmów (z kodu binarki FW2213TK)"](graphify-out/2026-12-22/GRAPH_REPORT.md#community-80---re-warunki-wyzwalania-alarmów-z-kodu-binarki-fw2213tk)
  - [Community 81 - "fwlib.py"](graphify-out/2026-12-22/GRAPH_REPORT.md#community-81---fwlibpy)
  - [Community 82 - "RE: edytory tekstu, progi i reguly (uzupelnienie 2026-12-08)"](graphify-out/2026-12-22/GRAPH_REPORT.md#community-82---re-edytory-tekstu-progi-i-reguly-uzupelnienie-2026-12-08)
  - [Community 83 - "FUN_08047d00"](graphify-out/2026-12-22/GRAPH_REPORT.md#community-83---fun_08047d00)
  - [Community 84 - "undefined1"](graphify-out/2026-12-22/GRAPH_REPORT.md#community-84---undefined1)
  - [Community 85 - "FUN_08043070"](graphify-out/2026-12-22/GRAPH_REPORT.md#community-85---fun_08043070)
  - [Community 86 - "Result"](graphify-out/2026-12-22/GRAPH_REPORT.md#community-86---result)
  - [Community 87 - "alarm_test"](graphify-out/2026-12-22/GRAPH_REPORT.md#community-87---alarm_test)
  - [Community 88 - "dyn_cov.py"](graphify-out/2026-12-22/GRAPH_REPORT.md#community-88---dyn_covpy)
  - [Community 89 - "Sterowanie zdalne / zastąpienie panelu — specyfikacja dla ESP32 (z RE FW2213TK)"](graphify-out/2026-12-22/GRAPH_REPORT.md#community-89---sterowanie-zdalne--zastąpienie-panelu--specyfikacja-dla-esp32-z-re-fw2213tk)
  - [Community 90 - "RE: Kaskada, Magazyn, Info (linie 2-3), Bufor T1-T3 (uzupelnienie 2026-12-08)"](graphify-out/2026-12-22/GRAPH_REPORT.md#community-90---re-kaskada-magazyn-info-linie-2-3-bufor-t1-t3-uzupelnienie-2026-12-08)
  - [Community 91 - "2. Wszystkie pliki (katalog → plik → adnotacja)"](graphify-out/2026-12-22/GRAPH_REPORT.md#community-91---2-wszystkie-pliki-katalog--plik--adnotacja)
  - [Community 92 - "FUN_08046ff2"](graphify-out/2026-12-22/GRAPH_REPORT.md#community-92---fun_08046ff2)
  - [Community 93 - "FUN_08047f5c"](graphify-out/2026-12-22/GRAPH_REPORT.md#community-93---fun_08047f5c)
  - [Community 94 - "Opis funkcji z kolejki automatu (runda 94)"](graphify-out/2026-12-22/GRAPH_REPORT.md#community-94---opis-funkcji-z-kolejki-automatu-runda-94)
  - [Community 95 - "Sprzęt panelu igneoTOUCH (z RE FW2213TK) — wyświetlacz, dotyk, pamięć, zegary"](graphify-out/2026-12-22/GRAPH_REPORT.md#community-95---sprzęt-panelu-igneotouch-z-re-fw2213tk--wyświetlacz-dotyk-pamięć-zegary)
  - [Community 97 - "FUN_08057c1a"](graphify-out/2026-12-22/GRAPH_REPORT.md#community-97---fun_08057c1a)
  - [Community 98 - "FUN_0802534c"](graphify-out/2026-12-22/GRAPH_REPORT.md#community-98---fun_0802534c)
  - [Community 99 - "Audyt spójności dokumentacji (runda 89, 2026-12-16)"](graphify-out/2026-12-22/GRAPH_REPORT.md#community-99---audyt-spójności-dokumentacji-runda-89-2026-12-16)
  - [Community 100 - "FUN_08026384"](graphify-out/2026-12-22/GRAPH_REPORT.md#community-100---fun_08026384)
  - [Community 101 - "FUN_080280ac"](graphify-out/2026-12-22/GRAPH_REPORT.md#community-101---fun_080280ac)
  - [Community 102 - "FUN_080423be"](graphify-out/2026-12-22/GRAPH_REPORT.md#community-102---fun_080423be)
  - [Community 103 - "FUN_08066818"](graphify-out/2026-12-22/GRAPH_REPORT.md#community-103---fun_08066818)
  - [Community 104 - "FUN_080661f4"](graphify-out/2026-12-22/GRAPH_REPORT.md#community-104---fun_080661f4)
  - [Community 105 - "Aktualizacja: naprawa limitu emulatora + zapisy do `obj+0x1C4` (runda 4, cel: logika zastępująca sterownik)"](graphify-out/2026-12-22/GRAPH_REPORT.md#community-105---aktualizacja-naprawa-limitu-emulatora--zapisy-do-obj0x1c4-runda-4-cel-logika-zastępująca-sterownik)
  - [Community 106 - "Kociol uzytkownika: realne nastawy vs domyslne vs preset 180"](graphify-out/2026-12-22/GRAPH_REPORT.md#community-106---kociol-uzytkownika-realne-nastawy-vs-domyslne-vs-preset-180)
  - [Community 107 - "Drzewo menu (szkielet, PASS 65)"](graphify-out/2026-12-22/GRAPH_REPORT.md#community-107---drzewo-menu-szkielet-pass-65)
  - [Community 109 - "probe_base.py"](graphify-out/2026-12-22/GRAPH_REPORT.md#community-109---probe_basepy)
  - [Community 110 - "LogEntry"](graphify-out/2026-12-22/GRAPH_REPORT.md#community-110---logentry)
  - [Community 112 - "static_access.py"](graphify-out/2026-12-22/GRAPH_REPORT.md#community-112---static_accesspy)
  - [Community 113 - "`./`"](graphify-out/2026-12-22/GRAPH_REPORT.md#community-113---)
  - [Community 114 - "FUN_08010e34"](graphify-out/2026-12-22/GRAPH_REPORT.md#community-114---fun_08010e34)
  - [Community 115 - "FUN_0805153a"](graphify-out/2026-12-22/GRAPH_REPORT.md#community-115---fun_0805153a)
  - [Community 116 - "Dane z prawdziwego kotła: zrzut z HA i projekt TeklaPelletCANv2"](graphify-out/2026-12-22/GRAPH_REPORT.md#community-116---dane-z-prawdziwego-kotła-zrzut-z-ha-i-projekt-teklapelletcanv2)
  - [Community 117 - "Mapa pól obiektów: palnik (BO) i kocioł → parametry (PID)"](graphify-out/2026-12-22/GRAPH_REPORT.md#community-117---mapa-pól-obiektów-palnik-bo-i-kocioł--parametry-pid)
  - [Community 118 - "FUN_08046dae"](graphify-out/2026-12-22/GRAPH_REPORT.md#community-118---fun_08046dae)
  - [Community 119 - "Macierz pokrycia RE (runda 89; liczona: `python3 tools/coverage_matrix.py`)"](graphify-out/2026-12-22/GRAPH_REPORT.md#community-119---macierz-pokrycia-re-runda-89-liczona-python3-toolscoverage_matrixpy)
  - [Community 121 - "FUN_08072b22"](graphify-out/2026-12-22/GRAPH_REPORT.md#community-121---fun_08072b22)
  - [Community 122 - "FUN_08021748"](graphify-out/2026-12-22/GRAPH_REPORT.md#community-122---fun_08021748)
  - [Community 124 - "FUN_08067a74"](graphify-out/2026-12-22/GRAPH_REPORT.md#community-124---fun_08067a74)
  - [Community 126 - "Specyfikacja GUI panelu kotła – brief dla Gemini (model obrazów „banana”)"](graphify-out/2026-12-22/GRAPH_REPORT.md#community-126---specyfikacja-gui-panelu-kotła--brief-dla-gemini-model-obrazów-banana)
  - [Community 127 - "FUN_08043434"](graphify-out/2026-12-22/GRAPH_REPORT.md#community-127---fun_08043434)
  - [Community 131 - "FUN_080731aa"](graphify-out/2026-12-22/GRAPH_REPORT.md#community-131---fun_080731aa)
  - [Community 133 - "Parametry czytane / nieczytane przez logikę (hook odczytu RAM)"](graphify-out/2026-12-22/GRAPH_REPORT.md#community-133---parametry-czytane--nieczytane-przez-logikę-hook-odczytu-ram)
  - [Community 143 - "FUN_08045786"](graphify-out/2026-12-22/GRAPH_REPORT.md#community-143---fun_08045786)
  - [Community 170 - "TOC – pełny spis treści repozytorium ESTYMA_RE (z adnotacjami)"](graphify-out/2026-12-22/GRAPH_REPORT.md#community-170---toc--pełny-spis-treści-repozytorium-estyma_re-z-adnotacjami)
- [Knowledge Gaps](graphify-out/2026-12-22/GRAPH_REPORT.md#knowledge-gaps)
- [Suggested Questions](graphify-out/2026-12-22/GRAPH_REPORT.md#suggested-questions)

### `graphify-out/GRAPH_REPORT.md`
Graph Report - estyma_re  (2026-12-22) — 712 linii
- [Corpus Check](graphify-out/GRAPH_REPORT.md#corpus-check)
- [Summary](graphify-out/GRAPH_REPORT.md#summary)
- [Graph Freshness](graphify-out/GRAPH_REPORT.md#graph-freshness)
- [Community Hubs (Navigation)](graphify-out/GRAPH_REPORT.md#community-hubs-navigation)
- [God Nodes (most connected - your core abstractions)](graphify-out/GRAPH_REPORT.md#god-nodes-most-connected---your-core-abstractions)
- [Surprising Connections (you probably didn't know these)](graphify-out/GRAPH_REPORT.md#surprising-connections-you-probably-didnt-know-these)
- [Import Cycles](graphify-out/GRAPH_REPORT.md#import-cycles)
- [Communities (143 total, 17 thin omitted)](graphify-out/GRAPH_REPORT.md#communities-143-total-17-thin-omitted)
  - [Community 0 - "FW2213TK_ghidra.c"](graphify-out/GRAPH_REPORT.md#community-0---fw2213tk_ghidrac)
  - [Community 1 - "FUN_08041134"](graphify-out/GRAPH_REPORT.md#community-1---fun_08041134)
  - [Community 2 - "undefined4"](graphify-out/GRAPH_REPORT.md#community-2---undefined4)
  - [Community 3 - "uint"](graphify-out/GRAPH_REPORT.md#community-3---uint)
  - [Community 4 - "burner_full_cycle.py"](graphify-out/GRAPH_REPORT.md#community-4---burner_full_cyclepy)
  - [Community 5 - "undefined8"](graphify-out/GRAPH_REPORT.md#community-5---undefined8)
  - [Community 6 - "struct"](graphify-out/GRAPH_REPORT.md#community-6---struct)
  - [Community 7 - "FUN_08068160"](graphify-out/GRAPH_REPORT.md#community-7---fun_08068160)
  - [Community 8 - "Karty funkcji (automat `tools/re_auto.py`)"](graphify-out/GRAPH_REPORT.md#community-8---karty-funkcji-automat-toolsre_autopy)
  - [Community 9 - "FUN_08024824"](graphify-out/GRAPH_REPORT.md#community-9---fun_08024824)
  - [Community 10 - "bisect"](graphify-out/GRAPH_REPORT.md#community-10---bisect)
  - [Community 11 - "FUN_08025260"](graphify-out/GRAPH_REPORT.md#community-11---fun_08025260)
  - [Community 12 - "csv"](graphify-out/GRAPH_REPORT.md#community-12---csv)
  - [Community 13 - "FUN_080413a4"](graphify-out/GRAPH_REPORT.md#community-13---fun_080413a4)
  - [Community 14 - "FUN_0806fd78"](graphify-out/GRAPH_REPORT.md#community-14---fun_0806fd78)
  - [Community 15 - "csv"](graphify-out/GRAPH_REPORT.md#community-15---csv)
  - [Community 16 - "sys"](graphify-out/GRAPH_REPORT.md#community-16---sys)
  - [Community 17 - "EstymaTask"](graphify-out/GRAPH_REPORT.md#community-17---estymatask)
  - [Community 18 - "FUN_080413a4"](graphify-out/GRAPH_REPORT.md#community-18---fun_080413a4)
  - [Community 19 - "FUN_0801dcfc"](graphify-out/GRAPH_REPORT.md#community-19---fun_0801dcfc)
  - [Community 20 - "longlong"](graphify-out/GRAPH_REPORT.md#community-20---longlong)
  - [Community 21 - "FUN_0803df08"](graphify-out/GRAPH_REPORT.md#community-21---fun_0803df08)
  - [Community 22 - "Logika palnika / kotła – ustalenia z emulacji (stan: w toku)"](graphify-out/GRAPH_REPORT.md#community-22---logika-palnika--kotła--ustalenia-z-emulacji-stan-w-toku)
  - [Community 23 - "byte"](graphify-out/GRAPH_REPORT.md#community-23---byte)
  - [Community 24 - "FUN_08028840"](graphify-out/GRAPH_REPORT.md#community-24---fun_08028840)
  - [Community 25 - "FUN_080414ba"](graphify-out/GRAPH_REPORT.md#community-25---fun_080414ba)
  - [Community 26 - "Analiza funkcji (pseudokod odtworzony z dezasemblacji)"](graphify-out/GRAPH_REPORT.md#community-26---analiza-funkcji-pseudokod-odtworzony-z-dezasemblacji)
  - [Community 27 - "FUN_08047212"](graphify-out/GRAPH_REPORT.md#community-27---fun_08047212)
  - [Community 28 - "alarm_clear"](graphify-out/GRAPH_REPORT.md#community-28---alarm_clear)
  - [Community 29 - "burner_state_action"](graphify-out/GRAPH_REPORT.md#community-29---burner_state_action)
  - [Community 30 - "5. Tabela: ekran → widget → warunek → parametry"](graphify-out/GRAPH_REPORT.md#community-30---5-tabela-ekran--widget--warunek--parametry)
  - [Community 31 - "FUN_0803eade"](graphify-out/GRAPH_REPORT.md#community-31---fun_0803eade)
  - [Community 32 - "1. Dokumenty – spis sekcji"](graphify-out/GRAPH_REPORT.md#community-32---1-dokumenty--spis-sekcji)
  - [Community 33 - "3b. Wyniki sondowania emulatorem (przebiegi 1–10, `tools/ekrany_skok.py`, `ekrany_stany.py`, `ekrany_popupy.py`, `ekrany_edycje.py`, `ekrany_scroll.py`, `ekrany_menu_koniec.py`)"](graphify-out/GRAPH_REPORT.md#community-33---3b-wyniki-sondowania-emulatorem-przebiegi-110-toolsekrany_skokpy-ekrany_stanypy-ekrany_popupypy-ekrany_edycjepy-ekrany_scrollpy-ekrany_menu_koniecpy)
  - [Community 34 - "Protokół CAN panelu igneoTOUCH (FW2213TK) — wyniki RE"](graphify-out/GRAPH_REPORT.md#community-34---protokół-can-panelu-igneotouch-fw2213tk--wyniki-re)
  - [Community 35 - "ch_circuit_control"](graphify-out/GRAPH_REPORT.md#community-35---ch_circuit_control)
  - [Community 36 - "Runda 52–53 – ruch rusztu w modulacji (Grate move in modulation) [W kod + emulacja]"](graphify-out/GRAPH_REPORT.md#community-36---runda-5253--ruch-rusztu-w-modulacji-grate-move-in-modulation-w-kod--emulacja)
  - [Community 37 - "Probe"](graphify-out/GRAPH_REPORT.md#community-37---probe)
  - [Community 38 - "FUN_0803e716"](graphify-out/GRAPH_REPORT.md#community-38---fun_0803e716)
  - [Community 39 - "Mapa systemu sterowania (stan po rundach RE – aktualizowana na bieżąco)"](graphify-out/GRAPH_REPORT.md#community-39---mapa-systemu-sterowania-stan-po-rundach-re--aktualizowana-na-bieżąco)
  - [Community 40 - "Parametry a konfiguracje – które czyta logika (hook odczytu RAM, `tools/param_reads.py`)"](graphify-out/GRAPH_REPORT.md#community-40---parametry-a-konfiguracje--które-czyta-logika-hook-odczytu-ram-toolsparam_readspy)
  - [Community 41 - "Prompty GUI per ekran (Gemini)"](graphify-out/GRAPH_REPORT.md#community-41---prompty-gui-per-ekran-gemini)
  - [Community 42 - "FUN_0803ddca"](graphify-out/GRAPH_REPORT.md#community-42---fun_0803ddca)
  - [Community 43 - "FUN_080529a8"](graphify-out/GRAPH_REPORT.md#community-43---fun_080529a8)
  - [Community 44 - "Graf funkcjonalny FW2213TK (CAN RX → logika → TX)"](graphify-out/GRAPH_REPORT.md#community-44---graf-funkcjonalny-fw2213tk-can-rx--logika--tx)
  - [Community 45 - "sched"](graphify-out/GRAPH_REPORT.md#community-45---sched)
  - [Community 46 - "Pseudokod całego sterownika (FW2213TK) – opis spójny (runda 84, audyt runda 89: `AUDYT_SPOJNOSCI.md`)"](graphify-out/GRAPH_REPORT.md#community-46---pseudokod-całego-sterownika-fw2213tk--opis-spójny-runda-84-audyt-runda-89-audyt_spojnoscimd)
  - [Community 47 - "Specyfikacja algorytmów do zamiennika sterownika (FW2213TK, igneoTOUCH) – wersja zbiorcza"](graphify-out/GRAPH_REPORT.md#community-47---specyfikacja-algorytmów-do-zamiennika-sterownika-fw2213tk-igneotouch--wersja-zbiorcza)
  - [Community 48 - "Gui"](graphify-out/GRAPH_REPORT.md#community-48---gui)
  - [Community 49 - "boiler_main_tick"](graphify-out/GRAPH_REPORT.md#community-49---boiler_main_tick)
  - [Community 50 - "FUN_08024728"](graphify-out/GRAPH_REPORT.md#community-50---fun_08024728)
  - [Community 51 - "undefined2"](graphify-out/GRAPH_REPORT.md#community-51---undefined2)
  - [Community 52 - "FUN_08027f10"](graphify-out/GRAPH_REPORT.md#community-52---fun_08027f10)
  - [Community 53 - "FUN_080619d4"](graphify-out/GRAPH_REPORT.md#community-53---fun_080619d4)
  - [Community 54 - "Ekrany (18 unikalnych)"](graphify-out/GRAPH_REPORT.md#community-54---ekrany-18-unikalnych)
  - [Community 55 - "Emu"](graphify-out/GRAPH_REPORT.md#community-55---emu)
  - [Community 56 - "tx_taint2.py"](graphify-out/GRAPH_REPORT.md#community-56---tx_taint2py)
  - [Community 57 - "collections"](graphify-out/GRAPH_REPORT.md#community-57---collections)
  - [Community 58 - "Drzewo ustawień i powiązanie ekranów z parametrami (PID)"](graphify-out/GRAPH_REPORT.md#community-58---drzewo-ustawień-i-powiązanie-ekranów-z-parametrami-pid)
  - [Community 59 - "sdo_proto.h"](graphify-out/GRAPH_REPORT.md#community-59---sdo_protoh)
  - [Community 60 - "ushort"](graphify-out/GRAPH_REPORT.md#community-60---ushort)
  - [Community 61 - "re_auto.py"](graphify-out/GRAPH_REPORT.md#community-61---re_autopy)
  - [Community 62 - "FUN_08049090"](graphify-out/GRAPH_REPORT.md#community-62---fun_08049090)
  - [Community 63 - "sdo_client.cpp"](graphify-out/GRAPH_REPORT.md#community-63---sdo_clientcpp)
  - [Community 64 - "FUN_0801dd22"](graphify-out/GRAPH_REPORT.md#community-64---fun_0801dd22)
  - [Community 65 - "FUN_0803d238"](graphify-out/GRAPH_REPORT.md#community-65---fun_0803d238)
  - [Community 66 - "Specyfikacja sterowania kotła (do wymiany sterownika) – indeks i stan RE"](graphify-out/GRAPH_REPORT.md#community-66---specyfikacja-sterowania-kotła-do-wymiany-sterownika--indeks-i-stan-re)
  - [Community 67 - "Drzewo parametrów wg funkcji (wszystkie PID-y)"](graphify-out/GRAPH_REPORT.md#community-67---drzewo-parametrów-wg-funkcji-wszystkie-pid-y)
  - [Community 68 - "Regulatory (PID) i charakterystyki wentylatora – wykaz parametrów"](graphify-out/GRAPH_REPORT.md#community-68---regulatory-pid-i-charakterystyki-wentylatora--wykaz-parametrów)
  - [Community 69 - "FUN_080458d8"](graphify-out/GRAPH_REPORT.md#community-69---fun_080458d8)
  - [Community 70 - "Alarmy"](graphify-out/GRAPH_REPORT.md#community-70---alarmy)
  - [Community 71 - "main.cpp"](graphify-out/GRAPH_REPORT.md#community-71---maincpp)
  - [Community 72 - "can_bus.h"](graphify-out/GRAPH_REPORT.md#community-72---can_bush)
  - [Community 73 - "Plan testów na sprzęcie (realny kocioł + moduły CAN)"](graphify-out/GRAPH_REPORT.md#community-73---plan-testów-na-sprzęcie-realny-kocioł--moduły-can)
  - [Community 74 - "FUN_080414ba"](graphify-out/GRAPH_REPORT.md#community-74---fun_080414ba)
  - [Community 75 - "can_bus.cpp"](graphify-out/GRAPH_REPORT.md#community-75---can_buscpp)
  - [Community 76 - "FUN_080248f2"](graphify-out/GRAPH_REPORT.md#community-76---fun_080248f2)
  - [Community 77 - "FUN_0806ffd8"](graphify-out/GRAPH_REPORT.md#community-77---fun_0806ffd8)
  - [Community 78 - "ulonglong"](graphify-out/GRAPH_REPORT.md#community-78---ulonglong)
  - [Community 79 - "Wyjścia fizyczne"](graphify-out/GRAPH_REPORT.md#community-79---wyjścia-fizyczne)
  - [Community 80 - "RE: warunki wyzwalania alarmów (z kodu binarki FW2213TK)"](graphify-out/GRAPH_REPORT.md#community-80---re-warunki-wyzwalania-alarmów-z-kodu-binarki-fw2213tk)
  - [Community 81 - "fwlib.py"](graphify-out/GRAPH_REPORT.md#community-81---fwlibpy)
  - [Community 82 - "RE: edytory tekstu, progi i reguly (uzupelnienie 2026-12-08)"](graphify-out/GRAPH_REPORT.md#community-82---re-edytory-tekstu-progi-i-reguly-uzupelnienie-2026-12-08)
  - [Community 83 - "FUN_08047d00"](graphify-out/GRAPH_REPORT.md#community-83---fun_08047d00)
  - [Community 84 - "undefined1"](graphify-out/GRAPH_REPORT.md#community-84---undefined1)
  - [Community 85 - "FUN_08043070"](graphify-out/GRAPH_REPORT.md#community-85---fun_08043070)
  - [Community 86 - "Result"](graphify-out/GRAPH_REPORT.md#community-86---result)
  - [Community 87 - "alarm_test"](graphify-out/GRAPH_REPORT.md#community-87---alarm_test)
  - [Community 88 - "dyn_cov.py"](graphify-out/GRAPH_REPORT.md#community-88---dyn_covpy)
  - [Community 89 - "Sterowanie zdalne / zastąpienie panelu — specyfikacja dla ESP32 (z RE FW2213TK)"](graphify-out/GRAPH_REPORT.md#community-89---sterowanie-zdalne--zastąpienie-panelu--specyfikacja-dla-esp32-z-re-fw2213tk)
  - [Community 90 - "RE: Kaskada, Magazyn, Info (linie 2-3), Bufor T1-T3 (uzupelnienie 2026-12-08)"](graphify-out/GRAPH_REPORT.md#community-90---re-kaskada-magazyn-info-linie-2-3-bufor-t1-t3-uzupelnienie-2026-12-08)
  - [Community 91 - "2. Wszystkie pliki (katalog → plik → adnotacja)"](graphify-out/GRAPH_REPORT.md#community-91---2-wszystkie-pliki-katalog--plik--adnotacja)
  - [Community 92 - "FUN_08046ff2"](graphify-out/GRAPH_REPORT.md#community-92---fun_08046ff2)
  - [Community 93 - "FUN_08047f5c"](graphify-out/GRAPH_REPORT.md#community-93---fun_08047f5c)
  - [Community 94 - "Opis funkcji z kolejki automatu (runda 94)"](graphify-out/GRAPH_REPORT.md#community-94---opis-funkcji-z-kolejki-automatu-runda-94)
  - [Community 95 - "Sprzęt panelu igneoTOUCH (z RE FW2213TK) — wyświetlacz, dotyk, pamięć, zegary"](graphify-out/GRAPH_REPORT.md#community-95---sprzęt-panelu-igneotouch-z-re-fw2213tk--wyświetlacz-dotyk-pamięć-zegary)
  - [Community 97 - "FUN_08057c1a"](graphify-out/GRAPH_REPORT.md#community-97---fun_08057c1a)
  - [Community 98 - "FUN_0802534c"](graphify-out/GRAPH_REPORT.md#community-98---fun_0802534c)
  - [Community 99 - "Audyt spójności dokumentacji (runda 89, 2026-12-16)"](graphify-out/GRAPH_REPORT.md#community-99---audyt-spójności-dokumentacji-runda-89-2026-12-16)
  - [Community 100 - "FUN_08026384"](graphify-out/GRAPH_REPORT.md#community-100---fun_08026384)
  - [Community 101 - "FUN_080280ac"](graphify-out/GRAPH_REPORT.md#community-101---fun_080280ac)
  - [Community 102 - "FUN_080423be"](graphify-out/GRAPH_REPORT.md#community-102---fun_080423be)
  - [Community 103 - "FUN_08066818"](graphify-out/GRAPH_REPORT.md#community-103---fun_08066818)
  - [Community 104 - "FUN_080661f4"](graphify-out/GRAPH_REPORT.md#community-104---fun_080661f4)
  - [Community 105 - "Aktualizacja: naprawa limitu emulatora + zapisy do `obj+0x1C4` (runda 4, cel: logika zastępująca sterownik)"](graphify-out/GRAPH_REPORT.md#community-105---aktualizacja-naprawa-limitu-emulatora--zapisy-do-obj0x1c4-runda-4-cel-logika-zastępująca-sterownik)
  - [Community 106 - "Kociol uzytkownika: realne nastawy vs domyslne vs preset 180"](graphify-out/GRAPH_REPORT.md#community-106---kociol-uzytkownika-realne-nastawy-vs-domyslne-vs-preset-180)
  - [Community 107 - "Drzewo menu (szkielet, PASS 65)"](graphify-out/GRAPH_REPORT.md#community-107---drzewo-menu-szkielet-pass-65)
  - [Community 109 - "probe_base.py"](graphify-out/GRAPH_REPORT.md#community-109---probe_basepy)
  - [Community 110 - "LogEntry"](graphify-out/GRAPH_REPORT.md#community-110---logentry)
  - [Community 112 - "static_access.py"](graphify-out/GRAPH_REPORT.md#community-112---static_accesspy)
  - [Community 113 - "`./`"](graphify-out/GRAPH_REPORT.md#community-113---)
  - [Community 114 - "FUN_08010e34"](graphify-out/GRAPH_REPORT.md#community-114---fun_08010e34)
  - [Community 115 - "FUN_0805153a"](graphify-out/GRAPH_REPORT.md#community-115---fun_0805153a)
  - [Community 116 - "Dane z prawdziwego kotła: zrzut z HA i projekt TeklaPelletCANv2"](graphify-out/GRAPH_REPORT.md#community-116---dane-z-prawdziwego-kotła-zrzut-z-ha-i-projekt-teklapelletcanv2)
  - [Community 117 - "Mapa pól obiektów: palnik (BO) i kocioł → parametry (PID)"](graphify-out/GRAPH_REPORT.md#community-117---mapa-pól-obiektów-palnik-bo-i-kocioł--parametry-pid)
  - [Community 118 - "FUN_08046dae"](graphify-out/GRAPH_REPORT.md#community-118---fun_08046dae)
  - [Community 119 - "Macierz pokrycia RE (runda 89; liczona: `python3 tools/coverage_matrix.py`)"](graphify-out/GRAPH_REPORT.md#community-119---macierz-pokrycia-re-runda-89-liczona-python3-toolscoverage_matrixpy)
  - [Community 121 - "FUN_08072b22"](graphify-out/GRAPH_REPORT.md#community-121---fun_08072b22)
  - [Community 122 - "FUN_08021748"](graphify-out/GRAPH_REPORT.md#community-122---fun_08021748)
  - [Community 124 - "FUN_08067a74"](graphify-out/GRAPH_REPORT.md#community-124---fun_08067a74)
  - [Community 126 - "Specyfikacja GUI panelu kotła – brief dla Gemini (model obrazów „banana”)"](graphify-out/GRAPH_REPORT.md#community-126---specyfikacja-gui-panelu-kotła--brief-dla-gemini-model-obrazów-banana)
  - [Community 127 - "FUN_08043434"](graphify-out/GRAPH_REPORT.md#community-127---fun_08043434)
  - [Community 131 - "FUN_080731aa"](graphify-out/GRAPH_REPORT.md#community-131---fun_080731aa)
  - [Community 133 - "Parametry czytane / nieczytane przez logikę (hook odczytu RAM)"](graphify-out/GRAPH_REPORT.md#community-133---parametry-czytane--nieczytane-przez-logikę-hook-odczytu-ram)
  - [Community 143 - "FUN_08045786"](graphify-out/GRAPH_REPORT.md#community-143---fun_08045786)
  - [Community 170 - "TOC – pełny spis treści repozytorium ESTYMA_RE (z adnotacjami)"](graphify-out/GRAPH_REPORT.md#community-170---toc--pełny-spis-treści-repozytorium-estyma_re-z-adnotacjami)
- [Knowledge Gaps](graphify-out/GRAPH_REPORT.md#knowledge-gaps)
- [Suggested Questions](graphify-out/GRAPH_REPORT.md#suggested-questions)

### `tools/README.md`
Narzędzia (tools/) – indeks — 187 linii
- [Rdzeń emulatora i bazy](tools/README.md#rdzeń-emulatora-i-bazy)
  - [Zmienne środowiska emulatora (runda 83)](tools/README.md#zmienne-środowiska-emulatora-runda-83)
- [Pozostałe skrypty](tools/README.md#pozostałe-skrypty)
- [Dodane po indeksie (rundy 86–87)](tools/README.md#dodane-po-indeksie-rundy-8687)

### `tools/ghidra/README.md`
Dekompilacja w Ghidrze (headless) — 4 linii

### `tools/gui_spec_head.md`
część ręczna briefu GUI (wytyczne, ekrany) — 43 linii
- [1. Parametry sprzętowe](tools/gui_spec_head.md#1-parametry-sprzętowe)
- [2. Wytyczne wizualne](tools/gui_spec_head.md#2-wytyczne-wizualne)
- [3. Nawigacja (graf)](tools/gui_spec_head.md#3-nawigacja-graf)
- [4. Ekrany – opis widgetów i warunków](tools/gui_spec_head.md#4-ekrany--opis-widgetów-i-warunków)

### `tools/gui_spec_tail.md`
prompt dla Gemini (część ręczna) — 21 linii
- [6. Gotowy prompt dla Gemini (wklej wraz z załączonymi zrzutami `ekran_01/02/05/06/08.png` jako referencją układu)](tools/gui_spec_tail.md#6-gotowy-prompt-dla-gemini-wklej-wraz-z-załączonymi-zrzutami-ekran_0102050608png-jako-referencją-układu)

## 2. Wszystkie pliki (katalog → plik → adnotacja)

Dla plików danych: **tworzy/czyta** = skrypty w `tools/`, **cytowany w** = dokumenty.

### `./`
| plik | adnotacja | tworzy/czyta | cytowany w |
|---|---|---|---|
| `.gitignore` | ignorowane: cache, build |  |  |
| `.graphifyignore` | wykluczenia dla graphify (bitmapy, binarki, zrzuty) |  |  |
| `TOC.md` | TEN PLIK – pełny spis treści z adnotacjami (generowany: `tools/gen_toc.py`) |  |  |

### `analiza/`
| plik | adnotacja | tworzy/czyta | cytowany w |
|---|---|---|---|
| `FW2213TK_kopia.bin` | **ORYGINAŁ firmware – tylko do odczytu** | fwlib.py, verify_crc.py | docs/RAPORT_FW2213TK.md, docs/README.md, docs/zewnetrzne_teklapellet/re_docs/RE_ALARMY_WARUNKI_2026-12-14.md, docs/zewnetrzne_teklapellet/re_docs/RE_CAN_PANEL_PARAMETRY_2026-12-08.md … |

### `docs/`
| plik | adnotacja | tworzy/czyta | cytowany w |
|---|---|---|---|
| `ALARMY.md` | alarmy: tabela zbiorcza 72 kodów (warunek, czas, kasowanie, reakcja, adres) |  |  |
| `ANALIZA_FUNKCJI.md` | pseudokod odtworzony: krzywa grzewcza CO, biblioteka pomocnicza |  |  |
| `AUDYT_SPOJNOSCI.md` | **audyt sprzeczności (r.89)**: rozstrzygnięcia, tezy obalone w LOGIKA, otwarte |  |  |
| `DRZEWO_PARAMETROW.md` | Drzewo parametrów wg funkcji (wszystkie PID-y) |  |  |
| `DRZEWO_USTAWIEN.md` | Drzewo ustawień i powiązanie ekranów z parametrami (PID) |  |  |
| `EKRANY_ZASOBY.md` | Ekrany GUI ↔ zasoby (bitmapy, teksty, parametry) |  |  |
| `EMULACJA_GUI.md` | Emulacja interfejsu (TouchGFX) w Unicorn |  |  |
| `FLOW_GRAF.md` | graf funkcjonalny CAN RX -> logika -> TX (Mermaid, tabele, ograniczenia); generowany `tools/flow_graph.py` |  |  |
| `FUNKCJE.md` | katalog funkcji: które parametry czyta/zapisuje (z emulacji) |  |  |
| `FW2213TK.bin` | kopia robocza obrazu firmware (baza 0x08010000, sha256 w docs/README.md) | ekrany_statyczne.py, klasyfikuj_funkcje.py, klasyfikuj_v3.py, klasyfikuj_v4.py … | docs/README.md, tools/ghidra/README.md |
| `KATALOG_EKRANOW.md` | Katalog ekranów FW2213TK (HMI igneoTOUCH) |  |  |
| `KATALOG_FUNKCJI.tsv` | statyczny katalog 1353 funkcji (rozmiar, callees, stringi, peryferia) | catalog.py, klasyfikuj_funkcje.py | docs/PERYFERIA.md, docs/README.md |
| `LOGIKA_PALNIKA.md` | dziennik dochodzenia rund 1–89 (dowody, adresy); tezy obalone: AUDYT §B |  |  |
| `MACIERZ_POKRYCIA.md` | macierz pokrycia RE: podsystemy × funkcje/parametry/alarmy, lista luk (generowana: `tools/coverage_matrix.py`) |  |  |
| `MAPA_POL_OBIEKTOW.md` | mapa pól obiektów (BO+offset → parametr/znaczenie) |  |  |
| `MAPA_SYSTEMU.md` | mapa obiektów systemu, planista, kolejność tików |  |  |
| `OPIS_FUNKCJI.md` | opis ok. 390 funkcji: logika, moduły CAN, konstruktory, EEPROM, SDO, sprzęt, GUI, RTOS (rundy 94–95) |  |  |
| `PARAMETRY.md` | tabela 655 parametrów (PID, nazwa, typ, zakres, domyślna, RAM) |  |  |
| `PARAMETRY_KONFIGURACJE.md` | które parametry działają w jakiej konfiguracji (CO/CWU/bufor/solar/moduły) |  |  |
| `PARAMETRY_MARTWE.md` | parametry czytane / nieczytane (hooki + analiza statyczna v2, r.88) |  |  |
| `PERYFERIA.md` | statyczny katalog 1353 funkcji (rozmiar, callees, stringi, peryferia) i mapa peryferiów |  |  |
| `PINY.md` | mapa pinów MCU z konfiguracji GPIO (AF, kierunki) |  |  |
| `PLAN_TESTOW_SPRZET.md` | plan testów na sprzęcie: fazy A (podsłuch) – D (cykl zamknięty), kryteria, otwarte pytania [Ś]/[N] |  |  |
| `PRESETY_MODELI.md` | 23 presety modeli kotłów (zestawy nastaw), m.in. 180 Draco Bio Compact |  |  |
| `PROMPTY_GUI_PER_EKRAN.md` | osobne prompty dla Gemini na każdy ekran GUI + wspólny wstęp stylu |  |  |
| `PROTOKOL_CAN.md` | protokół CAN: SDO, PDO, moduły, mapa wejść/wyjść, heartbeat |  |  |
| `PSEUDOKOD_STEROWNIKA.md` | **ŹRÓDŁO PRAWDY nr 2** – pseudokod całości w kolejności pętli 10 Hz |  |  |
| `RAPORT_FW2213TK.md` | wstępny raport: baza, wektory, zegary, zadania RTOS, stringi, CRC |  |  |
| `README.md` | ESTYMA_RE – indeks dokumentacji (CZYTAJ NAJPIERW) |  |  |
| `REGULATORY_PID.md` | regulator mocy PID: wzór, nastawy, pomiary; charakterystyki dmuchawy |  |  |
| `SPECYFIKACJA_STEROWANIA.md` | NIEAKTUALNY indeks z rund ≤ 30 |  |  |
| `SPECYFIKACJA_ZAMIENNIKA.md` | **ŹRÓDŁO PRAWDY nr 1** – zwarta specyfikacja algorytmów zamiennika (wartości, progi, stany) |  |  |
| `SPEC_GUI_DLA_GEMINI.md` | brief GUI dla Gemini: ekran→widget→warunek→parametry, wytyczne wizualne, gotowy prompt |  |  |
| `SPRZET_PANELU.md` | Sprzęt panelu igneoTOUCH (z RE FW2213TK) — wyświetlacz, dotyk, pamięć, zegary |  |  |
| `STEROWANIE_ZDALNE.md` | Sterowanie zdalne / zastąpienie panelu — specyfikacja dla ESP32 (z RE FW2213TK) |  |  |
| `TEKSTY_UI.tsv` | teksty GUI (id → PL/EN/…) | ekrany_doc.py, tekstyUI.py | docs/ALARMY.md, docs/ANALIZA_FUNKCJI.md, docs/EMULACJA_GUI.md, docs/MAPA_SYSTEMU.md … |
| `WARIANTY_MODULOW.md` | które wyjście i czujnik siedzi w której ramce, zależnie od wariantu modułów (generowany) |  |  |
| `WERYFIKACJA_EMULACJA.md` | sprawdzenie treści opisów w emulatorze (r.96): teza, wartość oczekiwana, zmierzona, wynik |  |  |
| `alarm_raise_clear_sites.csv` | miejsca zgłoszenia/kasowania alarmów w kodzie: rodzaj, adres, kod, tekst PL (`alarm_scan.py`) |  | docs/ALARMY.md, docs/zewnetrzne_teklapellet/re_docs/RE_ALARMY_WARUNKI_2026-12-14.md |
| `bitmapy_pokrycie.json` | które bitmapy firmware zostały zobaczone w emulacji GUI, a które nie |  | docs/KATALOG_EKRANOW.md |
| `bitmapy_wyzwalacze.json` | bitmapa → warunek/parametr, który ją pokazuje (ikony stanu) |  | docs/KATALOG_EKRANOW.md |
| `bm_trigger.json` | wcześniejsza wersja bitmapy_wyzwalacze.json (duplikat) |  |  |
| `bright_sweep_raw.json` | wynik `bright_sweep.py`: Szukanie zrodla 'Burner brightness' (0x2250): skan slow TPDO1-4 modulow CAN IO (0x40,0x41,0x56) wartosciami testowymi. — JSON lista, 16 elementów | bright_sweep.py | docs/LOGIKA_PALNIKA.md |
| `burn_force2_raw.json` | wynik `burn_force2.py`: Wymuszenie pol obiektu palnika (lista poke: offset->wartosc), 4 procesy. Obserwacja stanu 0x11c + parametrow + RPDO. — JSON obiekt, 4 kluczy (np. T100, T150, T200, T150+mode2) | burn_force2.py |  |
| `burn_force_raw.json` | wynik `burn_force.py`: Wymuszenie trybu palnika (obj 0x20020c4c +0x1c4 = 0x20020e10) i obserwacja maszyny stanow + RPDO. 4 procesy. — JSON obiekt, 4 kluczy (np. mode1_cold, mode2_cold, mode1_warm, mode1_hot) | burn_force.py |  |
| `burn_run_raw.json` | wynik `burn_run.py`: Dlugi przebieg z realistycznymi temperaturami: os czasu zmian RPDO i stanu palnika 0x2007. — JSON obiekt, 4 kluczy (np. cold300, cold150, warm600, hot850) | burn_run.py |  |
| `burn_trace_raw.json` | wynik `burn_trace.py`: Trace stanu palnika: co 500 ticków odczyt parametrow wyjsc/stanu + zmiany RPDO. 4 scenariusze rownolegle. — JSON obiekt, 4 kluczy (np. cold, cold_prog1, cold_prog3, hot) | burn_trace.py |  |
| `ch_curve_full.json` | wynik `ch_curve_full.py`: Pelna krzywa grzewcza CO1 (tryb pogodowy): temp. zewn. wstrzykiwana TPDO2 w3 CAN IO BIG przez kalibracje NTC (raw()), surowe ADC 1000..4095. — JSON lista, 45 elementów | ch_curve_full.py |  |
| `ch_curve_raw.json` | wynik `ch_curve.py`: Weryfikacja krzywej grzewczej CO w emulatorze: zmienia temp. zewnetrzna (TPDO2 w3 CAN IO BIG) i czyta 0x22AD/0x22F5/0x2166. 4 procesy po zak — JSON lista, 25 elementów | ch_curve.py | docs/ANALIZA_FUNKCJI.md, docs/LOGIKA_PALNIKA.md |
| `chan_sweep_buf_raw.json` | wynik `chan_sweep_buf.py`: Sweep kanalow TPDO z wlaczonym buforem+CWU+solar: baza 2500 na wszystkich, jeden word=300; diff parametrow (SDO) i RPDO vs baza. — JSON lista, 160 elementów | chan_sweep_buf.py | docs/PROTOKOL_CAN.md |
| `chan_sweep_raw.json` | wynik `chan_sweep.py`: Sweep kanalow TPDO: baza 2500 na wszystkich, jeden word=300; diff parametrow (SDO) i RPDO vs baza. — JSON lista, 48 elementów | chan_sweep.py | docs/PROTOKOL_CAN.md |
| `dmuchawa_triak_tabele.csv` | tabele opóźnienia triaka dmuchawy wg typu 0x3712 |  | docs/LOGIKA_PALNIKA.md, docs/README.md, docs/SPECYFIKACJA_ZAMIENNIKA.md |
| `ekrany_statyczne.json` | wynik `ekrany_bitmapy.py`: Dla widoku (instancja idx0): baseline + kazdy parametr z ekrany_wiazania.json ustawiany na kilka wartosci -> nowe bitmapy (odczyt tablicy Bi — JSON lista, 37 elementów | ekrany_bitmapy.py, ekrany_edycje.py, ekrany_hooki.py, ekrany_menu_koniec.py … | tools/README.md |
| `ekrany_wiazania.json` | wynik `ekrany_bitmapy.py`: Dla widoku (instancja idx0): baseline + kazdy parametr z ekrany_wiazania.json ustawiany na kilka wartosci -> nowe bitmapy (odczyt tablicy Bi — JSON obiekt, 18 kluczy (np. 1, 2, 5, 8) | ekrany_bitmapy.py, ekrany_wiazania.py | docs/DRZEWO_USTAWIEN.md, docs/KATALOG_EKRANOW.md, docs/LOGIKA_PALNIKA.md, tools/README.md |
| `ekrany_zasoby.json` | wynik `ekrany_doc.py`: Scala /tmp/cr/ekr_*.json (tools/ekrany_zasoby.py) -> docs/ekrany_zasoby.json, docs/EKRANY_ZASOBY.md, zasoby/ekrany/*.png — JSON lista, 18 elementów | ekrany_doc.py | docs/MAPA_SYSTEMU.md, tools/README.md |
| `flag_sweep2_raw.json` | wynik `flag_sweep2.py`: Sweep flag bloku zdarzen palnika obj+0x1c7..0x1f0: wymusza po kolei kazda =1 (scenariusz zimny kociol), notuje stany/wyjscia. 4 procesy. — JSON lista, 43 elementów | flag_sweep2.py |  |
| `flag_sweep_raw.json` | wynik `flag_sweep.py`: Sweep flag bloku zdarzen palnika obj+0x1c7..0x1f0: wymusza po kolei kazda =1 (scenariusz zimny kociol), notuje stany/wyjscia. 4 procesy. — JSON lista, 43 elementów | flag_sweep.py |  |
| `flame_run_raw.json` | wynik `flame_run.py`: Rozpalanie z jasnoscia plomienia (Burner brightness 0x2250 vs Brightness threshold 0x226a, debounce 51 probek, detektor @0x08020924). — JSON obiekt, 4 kluczy (np. bright100_cold, bright100_warm, bright0_cold, brig) | flame_run.py |  |
| `func_param_xref.json` | dynamiczne (emulacja) odczyty/zapisy parametrów per funkcja | func_xref.py, func_xref2.py, func_xref3.py, func_xref4.py … | docs/ANALIZA_FUNKCJI.md, docs/LOGIKA_PALNIKA.md, docs/README.md, tools/README.md |
| `gateway_sweep_raw.json` | surowe wyniki testu bramy SDO w emulatorze (3 scenariusze) |  |  |
| `ignite_run_raw.json` | wynik `ignite_run.py`: Pelny przebieg rozpalania w emulatorze z symulowanym plomieniem (CAN IO BIG 0x4D6 w3: jasnosc = clamp((4420-raw)/10,0..100)). — JSON obiekt, 4 kluczy (np. flame_at_9000, flame_never, flame_immediately, fla) | ignite_run.py | docs/LOGIKA_PALNIKA.md |
| `insn_param_map.json` | instrukcja → parametr (hook emulatora) | annot.py, func_xref.py, func_xref2.py, func_xref3.py … |  |
| `io_map_raw.json` | wynik `io_map_par.py`: Rownolegle (4 procesy) mapowanie wyjsc: dla kazdego testu osobny emulator; porownanie zbiorow payloadow RPDO z przebiegiem kontrolnym. — JSON obiekt, 2 kluczy (np. ctrl, tests) | io_map_par.py | docs/PROTOKOL_CAN.md |
| `klasyfikacja_funkcji.tsv` | klasyfikacja funkcji firmware (GUI/logika/biblioteka) – kolejne wersje klasyfikatora `klasyfikuj_*.py` (2361 wierszy; kolumny: addr	size	klasa	nazwa	osiagalna_z	n_wywolujacych	ram	mmio	uzasadnienie) | ekrany_statyczne.py, klasyfikuj_funkcje.py, klasyfikuj_v3.py | docs/MAPA_SYSTEMU.md |
| `klasyfikacja_funkcji_v3.tsv` | klasyfikacja funkcji firmware (GUI/logika/biblioteka) – kolejne wersje klasyfikatora `klasyfikuj_*.py` (2361 wierszy; kolumny: addr	size	klasa	nazwa	osiagalna_z	n_wywolujacych	ram	mmio	uzasadnienie	klasa_v3	powod_v3) | klasyfikuj_v3.py, klasyfikuj_v4.py | docs/MAPA_SYSTEMU.md |
| `klasyfikacja_funkcji_v4.tsv` | klasyfikacja funkcji firmware (GUI/logika/biblioteka) – kolejne wersje klasyfikatora `klasyfikuj_*.py` (2361 wierszy; kolumny: addr	size	klasa	nazwa	osiagalna_z	n_wywolujacych	ram	mmio	uzasadnienie	klasa_v3	powod_v3	k) | coverage_matrix.py, fn_list.py, klasyfikuj_v4.py, rx_readers.py … | docs/MACIERZ_POKRYCIA.md |
| `menu_tree_broad.json` | drzewo menu z crawlera GUI w emulacji dla danej konfiguracji – `docs/EMULACJA_GUI.md`, `docs/DRZEWO_USTAWIEN.md` (JSON obiekt, 10 kluczy (np. (6, 213), (6, 38, 41, 336, 338, 343, 344, 345), (1)) |  | docs/ANALIZA_FUNKCJI.md, docs/LOGIKA_PALNIKA.md, docs/MAPA_SYSTEMU.md |
| `menu_tree_broad_d5.json` | drzewo menu z crawlera GUI w emulacji dla danej konfiguracji – `docs/EMULACJA_GUI.md`, `docs/DRZEWO_USTAWIEN.md` (JSON obiekt, 13 kluczy (np. (6, 213), (6, 38, 41, 336, 338, 343, 344, 345), (1)) |  | docs/MAPA_SYSTEMU.md |
| `menu_tree_broad_deeper.json` | drzewo menu z crawlera GUI w emulacji dla danej konfiguracji – `docs/EMULACJA_GUI.md`, `docs/DRZEWO_USTAWIEN.md` (JSON obiekt, 13 kluczy (np. (6, 213), (6, 38, 41, 336, 338, 343, 344, 345), (1)) | katalog_drzewo.py | docs/KATALOG_EKRANOW.md, docs/MAPA_SYSTEMU.md |
| `menu_tree_bufcasc.json` | drzewo menu z crawlera GUI w emulacji dla danej konfiguracji – `docs/EMULACJA_GUI.md`, `docs/DRZEWO_USTAWIEN.md` (JSON obiekt, 14 kluczy (np. (6, 213), (6, 38, 41, 336, 338, 343, 344, 345), (1)) |  | docs/ANALIZA_FUNKCJI.md, docs/MAPA_SYSTEMU.md |
| `menu_tree_buffer.json` | drzewo menu z crawlera GUI w emulacji dla danej konfiguracji – `docs/EMULACJA_GUI.md`, `docs/DRZEWO_USTAWIEN.md` (JSON obiekt, 13 kluczy (np. (6, 213), (6, 38, 41, 336, 338, 343, 344, 345), (1)) |  | docs/MAPA_SYSTEMU.md |
| `menu_tree_cascade.json` | drzewo menu z crawlera GUI w emulacji dla danej konfiguracji – `docs/EMULACJA_GUI.md`, `docs/DRZEWO_USTAWIEN.md` (JSON obiekt, 13 kluczy (np. (6, 213), (6, 38, 41, 336, 338, 343, 344, 345), (1)) |  | docs/MAPA_SYSTEMU.md |
| `menu_tree_ch2.json` | drzewo menu z crawlera GUI w emulacji dla danej konfiguracji – `docs/EMULACJA_GUI.md`, `docs/DRZEWO_USTAWIEN.md` (JSON obiekt, 12 kluczy (np. (6, 213), (6, 38, 41, 336, 338, 343, 344, 345), (1)) |  | docs/MAPA_SYSTEMU.md |
| `menu_tree_ch2b.json` | drzewo menu z crawlera GUI w emulacji dla danej konfiguracji – `docs/EMULACJA_GUI.md`, `docs/DRZEWO_USTAWIEN.md` (JSON obiekt, 13 kluczy (np. (6, 213), (6, 38, 41, 336, 338, 343, 344, 345), (1)) |  | docs/ANALIZA_FUNKCJI.md, docs/MAPA_SYSTEMU.md |
| `menu_tree_in17.json` | drzewo menu z crawlera GUI w emulacji dla danej konfiguracji – `docs/EMULACJA_GUI.md`, `docs/DRZEWO_USTAWIEN.md` (JSON obiekt, 13 kluczy (np. (6, 213), (6, 38, 41, 336, 338, 343, 344, 345), (1)) |  |  |
| `menu_tree_outtemp1.json` | drzewo menu z crawlera GUI w emulacji dla danej konfiguracji – `docs/EMULACJA_GUI.md`, `docs/DRZEWO_USTAWIEN.md` (JSON obiekt, 13 kluczy (np. (6, 213), (6, 38, 41, 336, 338, 343, 344, 345), (1)) |  |  |
| `menu_tree_outtemp2.json` | drzewo menu z crawlera GUI w emulacji dla danej konfiguracji – `docs/EMULACJA_GUI.md`, `docs/DRZEWO_USTAWIEN.md` (JSON obiekt, 13 kluczy (np. (6, 213), (6, 38, 41, 336, 338, 343, 344, 345), (1)) |  |  |
| `menu_tree_solar.json` | drzewo menu z crawlera GUI w emulacji dla danej konfiguracji – `docs/EMULACJA_GUI.md`, `docs/DRZEWO_USTAWIEN.md` (JSON obiekt, 13 kluczy (np. (6, 213), (6, 38, 41, 336, 338, 343, 344, 345), (1)) |  | docs/ANALIZA_FUNKCJI.md, docs/MAPA_SYSTEMU.md |
| `napisy.tsv` | 962 stringi z adresami | gen_strings.py | docs/MAPA_SYSTEMU.md, docs/RAPORT_FW2213TK.md, docs/README.md |
| `nazwy_funkcji.tsv` | nadane nazwy funkcji (adres → nazwa) – używane w dekompilacji Ghidry | ApplyNames.py, klasyfikuj_funkcje.py, re_auto.py | docs/ANALIZA_FUNKCJI.md, docs/README.md, tools/ghidra/README.md |
| `ntc2_cal.json` | krzywa NTC czujników CWU/bufora/solara/CO (−30..150 °C) | ntc2_cal.py, probe_base.py, verify_dyn.py | docs/AUDYT_SPOJNOSCI.md, docs/LOGIKA_PALNIKA.md, docs/PLAN_TESTOW_SPRZET.md, docs/PSEUDOKOD_STEROWNIKA.md … |
| `ntc_cal.json` | krzywa NTC czujników kotła/podajnika (raw → °C) | burn_force.py, burn_force2.py, burn_run.py, burn_trace.py … | docs/AUDYT_SPOJNOSCI.md, docs/LOGIKA_PALNIKA.md, docs/PSEUDOKOD_STEROWNIKA.md, docs/README.md … |
| `outtest_force_on_raw.json` | wynik `outtest_force_on.py`: Test wyjsc z wartoscia 2 (= wymuszone ZAL w 3-stanowym wzorcu 0=auto/1=wyl/2=zal) -- wczesniejsze — JSON obiekt, 22 kluczy (np. CH mixer test (0x214a), CH mixer test (0x214b), CH) | outtest_force_on.py | docs/PROTOKOL_CAN.md |
| `outtest_gpio_raw.json` | wynik `outtest_gpio.py`: Sledzi zapisy do calej przestrzeni peryferiow APB1/APB2/AHB1/AHB2 (0x40000000-0x50061000) — JSON obiekt, 6 kluczy (np. none, igniter, blower, storage_feeder) | outtest_gpio.py |  |
| `outtest_idle_raw.json` | wynik `outtest_idle.py`: Odwrotny eksperyment do outtest_working.py: palnik w stanie 0/6 (wylaczony/bezczynny), — JSON obiekt, 2 kluczy (np. 0, 6) | outtest_idle.py |  |
| `outtest_working_raw.json` | wynik `outtest_working.py`: Test wyjsc fizycznych (RPDO) z palnikiem realnie w stanie 2 (praca/modulacja), nie bezczynnym. — JSON obiekt, 6 kluczy (np. none, igniter, blower, storage_feeder) | outtest_working.py |  |
| `parametry.csv` | rejestr 655 parametrów: id_hex,id,name,type,min,max,default,flags,writable,ram – baza dla narzędzi | annot.py, chan_sweep.py, chan_sweep_buf.py, coverage_matrix.py … | docs/ANALIZA_FUNKCJI.md, docs/AUDYT_SPOJNOSCI.md, docs/DRZEWO_PARAMETROW.md, docs/DRZEWO_USTAWIEN.md … |
| `parametry_pelne.csv` | parametry z dodatkowymi kolumnami (opis, ekrany) | fuzz_rx.py, params_full.py |  |
| `parametry_rejestracja.csv` | surowa tabela rejestracji parametrów z konstruktora (0x08011xxx–0x08018xxx) |  | docs/RAPORT_FW2213TK.md |
| `pokrycie_dynamiczne.json` | wynik `klasyfikuj_funkcje.py`: Klasyfikacja funkcji FW2213TK: biblioteka (TouchGFX / FreeRTOS / HAL STM32 / runtime IAR) vs aplikacja Estymy — JSON obiekt, 4 kluczy (np. BOOT, LOGIKA, CAN, GUI) | klasyfikuj_funkcje.py, pokrycie.py | docs/MAPA_SYSTEMU.md |
| `pokrycie_ekranow.json` | wynik `klasyfikuj_funkcje.py`: Klasyfikacja funkcji FW2213TK: biblioteka (TouchGFX / FreeRTOS / HAL STM32 / runtime IAR) vs aplikacja Estymy — JSON obiekt, 18 kluczy (np. [35, 98, 99], [93, 94, 97, 107, 109, 172], [93, 94) | klasyfikuj_funkcje.py | docs/MAPA_SYSTEMU.md |
| `presety_modeli.csv` | wartości 23 presetów (kolumna = numer zestawu) – `pellet_cycle.py PRESET=` | doc_consistency.py, dose_probe.py, out_cycle.py, param_reads.py … | docs/LOGIKA_PALNIKA.md, docs/PRESETY_MODELI.md, docs/SPECYFIKACJA_ZAMIENNIKA.md |
| `real_cycle_events.json` | wynik `burner_real_cycle.py`: Naturalny pelny cykl palnika z realna zadana kotla (Boiler program=3 manual, zadana 65 C) i modelem temperatury. — JSON lista, 14 elementów | burner_real_cycle.py |  |
| `rx_fuzz.json` | surowe wyniki eksperymentów (patrz skrypty o tej samej nazwie w `tools/`) | fuzz_all.py | docs/PROTOKOL_CAN.md, docs/README.md, graphify-out/2026-12-17/GRAPH_REPORT.md, graphify-out/2026-12-21/GRAPH_REPORT.md … |
| `sdo_scan.csv` | surowe wyniki eksperymentów (patrz skrypty o tej samej nazwie w `tools/`) | coverage_matrix.py, sdo_scan.py | docs/MACIERZ_POKRYCIA.md, docs/PROTOKOL_CAN.md, docs/README.md, tools/README.md |
| `skok_buffer.json` | sweep struktury ekranów GUI przy zmianie konfiguracji (porównanie z bazą) – `docs/KATALOG_EKRANOW.md` (JSON lista, 37 elementów) |  |  |
| `skok_cascade.json` | sweep struktury ekranów GUI przy zmianie konfiguracji (porównanie z bazą) – `docs/KATALOG_EKRANOW.md` (JSON lista, 37 elementów) |  |  |
| `skok_ch2.json` | sweep struktury ekranów GUI przy zmianie konfiguracji (porównanie z bazą) – `docs/KATALOG_EKRANOW.md` (JSON lista, 37 elementów) |  |  |
| `skok_chexp1.json` | sweep struktury ekranów GUI przy zmianie konfiguracji (porównanie z bazą) – `docs/KATALOG_EKRANOW.md` (JSON lista, 37 elementów) |  |  |
| `skok_fuel1.json` | sweep struktury ekranów GUI przy zmianie konfiguracji (porównanie z bazą) – `docs/KATALOG_EKRANOW.md` (JSON lista, 37 elementów) |  |  |
| `skok_hw1.json` | sweep struktury ekranów GUI przy zmianie konfiguracji (porównanie z bazą) – `docs/KATALOG_EKRANOW.md` (JSON lista, 37 elementów) |  |  |
| `skok_mainmod1.json` | sweep struktury ekranów GUI przy zmianie konfiguracji (porównanie z bazą) – `docs/KATALOG_EKRANOW.md` (JSON lista, 37 elementów) |  |  |
| `skok_solar.json` | sweep struktury ekranów GUI przy zmianie konfiguracji (porównanie z bazą) – `docs/KATALOG_EKRANOW.md` (JSON lista, 37 elementów) |  |  |
| `skok_solar2.json` | sweep struktury ekranów GUI przy zmianie konfiguracji (porównanie z bazą) – `docs/KATALOG_EKRANOW.md` (JSON lista, 37 elementów) |  |  |
| `state_graph_raw.json` | wynik `state_graph.py`: Graf przejsc maszyny stanow palnika: dla kazdego stanu S (0..10) i flagi k (obj+0x1c6..0x1f0) wymusza stan S + flage=1, — JSON lista, 484 elementów | state_graph.py | docs/LOGIKA_PALNIKA.md, graphify-out/2026-12-17/GRAPH_REPORT.md, graphify-out/2026-12-21/GRAPH_REPORT.md, graphify-out/2026-12-22/GRAPH_REPORT.md … |
| `static_param_access.json` | statyczne dostępy do parametrów: PID → [funkcja, instrukcja, mnem, R/W] (`static_this.py`, r.88) | coverage_matrix.py, flow_graph.py, re_auto.py, static_this.py | docs/FLOW_GRAF.md, docs/LOGIKA_PALNIKA.md, docs/PARAMETRY_MARTWE.md, tools/README.md |
| `tpdo_inject_raw.json` | wynik `tpdo_inject.py`: Wstrzykiwanie symulowanych TPDO/heartbeat modulow i obserwacja RPDO (4 procesy). — JSON lista, 4 elementów | tpdo_inject.py | docs/PROTOKOL_CAN.md |
| `tx_profile.md` | okresowy profil TX panelu |  |  |
| `tx_profile2.md` | Profil ramek TX panelu (symulacja EstymaTask, 62000 ms, z symulowanymi modulami: heartbeat+TPDO1-4 ze wszystkich znanych wezlow) |  |  |
| `docs/bm_*.json` (18 plików) | opis bitmap per ekran (id bitmapy → plik, rozmiar, użycie) – `docs/EKRANY_ZASOBY.md` | | |

### `docs/auto/`
| plik | adnotacja | tworzy/czyta | cytowany w |
|---|---|---|---|
| `AUDYT_W.md` | generowane: sprawdzenie wpisów [W] z kodem |  |  |
| `KARTY_FUNKCJI.md` | generowane: karta każdej funkcji logiki |  |  |
| `KOLEJKA.md` | generowane: funkcje bez opisu wg wagi |  |  |
| `WSTECZ.md` | generowane: wyjścia i alarmy → logika → parametry → źródła danych |  |  |
| `dyn_cov.json` | wynik tools/dyn_cov.py | dyn_cov.py, re_auto.py |  |
| `karty.json` | dane kart | re_auto.py | docs/auto/KARTY_FUNKCJI.md |
| `ram.bin.gz` | zrzut RAM z emulatora (Wi-Fi i PIN wyzerowane) |  |  |
| `stan.json` | liczniki postępu | re_auto.py |  |
| `weryfikacja_emulacja.json` | surowe wyniki `tools/verify_dyn.py` | verify_dyn.py, verify_dyn2.py, verify_dyn3.py |  |

### `docs/auto/warianty/`
| plik | adnotacja | tworzy/czyta | cytowany w |
|---|---|---|---|
| `0_0_1.json` | JSON obiekt, 8 kluczy (np. baza, czujniki, potrzebne, uzup) |  |  |
| `0_0_2.json` | JSON obiekt, 8 kluczy (np. baza, czujniki, potrzebne, uzup) |  |  |
| `0_0_3.json` | JSON obiekt, 8 kluczy (np. baza, czujniki, potrzebne, uzup) |  |  |
| `0_1_1.json` | JSON obiekt, 8 kluczy (np. baza, czujniki, potrzebne, uzup) |  |  |
| `0_1_2.json` | JSON obiekt, 8 kluczy (np. baza, czujniki, potrzebne, uzup) |  |  |
| `0_1_3.json` | JSON obiekt, 8 kluczy (np. baza, czujniki, potrzebne, uzup) |  |  |
| `1_0_1.json` | JSON obiekt, 8 kluczy (np. baza, czujniki, potrzebne, uzup) |  |  |
| `1_0_2.json` | JSON obiekt, 8 kluczy (np. baza, czujniki, potrzebne, uzup) |  |  |
| `1_0_3.json` | JSON obiekt, 8 kluczy (np. baza, czujniki, potrzebne, uzup) |  |  |
| `1_1_1.json` | JSON obiekt, 8 kluczy (np. baza, czujniki, potrzebne, uzup) |  |  |
| `1_1_2.json` | JSON obiekt, 8 kluczy (np. baza, czujniki, potrzebne, uzup) |  |  |
| `1_1_3.json` | JSON obiekt, 8 kluczy (np. baza, czujniki, potrzebne, uzup) |  |  |
| `alarmy.csv` | wynik `variant_map.py`: mapa wejść i wyjść dla wariantów 0x3500/0x3502/0x350B ustawionych przy starcie (r.99) — 49 wierszy; kolumny: p3500,p3502,p350B,obiegi_CO,alarmy | variant_map.py |  |

### `docs/dekompilacja/`
| plik | adnotacja | tworzy/czyta | cytowany w |
|---|---|---|---|
| `FW2213TK_ghidra.c` | pełna dekompilacja Ghidra (85 tys. linii) z nadanymi nazwami; graf wywołań: `graphify callers/callees <nazwa>` | fn_list.py, klasyfikuj_funkcje.py, re_auto.py | docs/LOGIKA_PALNIKA.md, docs/README.md, docs/auto/KARTY_FUNKCJI.md, graphify-out/2026-12-17/GRAPH_REPORT.md … |

### `docs/flow/`
| plik | adnotacja | tworzy/czyta | cytowany w |
|---|---|---|---|
| `cascade.json` | wynik tools/cascade.py | cascade.py, flow_graph.py | docs/FLOW_GRAF.md, docs/MAPA_SYSTEMU.md, docs/PLAN_TESTOW_SPRZET.md, docs/PSEUDOKOD_STEROWNIKA.md |
| `flow_graph.json` | dane grafu funkcjonalnego (przeplyw podsystemow, RX, TX, testy wyjsc) | flow_graph.py | docs/FLOW_GRAF.md |
| `mix_solar.json` | wynik tools/mix_solar.py (przebiegi 0x240/0x256/0x445 + sonda parametrów) | flow_graph.py, mix_solar.py | docs/FLOW_GRAF.md |
| `rx_readers.json` | odczyty adresow zapisanych przez RX per funkcja (normalna praca, 6 s) | flow_graph.py, rx_readers.py |  |
| `rx_taint.json` | wezel CAN -> parametry zalezne od jego TPDO (skazenie roznicowe) | rx_taint.py |  |
| `rx_taint_fine.json` | wezel/COB/slowo TPDO -> parametry zmienione (skazenie roznicowe, dokladnosc do slowa) | flow_graph.py, rx_taint.py | docs/FLOW_GRAF.md |
| `rx_writes.json` | zapisy RAM per COB-ID RX (funkcja, adres, stara/nowa wartosc) | flow_graph.py, rx_readers.py, rx_trace.py |  |
| `tx_callers.json` | kto (funkcja) wywoluje CanSend dla kazdego COB-ID TX (emulacja, tools/tx_callers.py) | flow_graph.py, tx_callers.py | docs/FLOW_GRAF.md |
| `tx_chains.json` | lancuchy wywolan do CanSend per COB-ID (stan jalowy, skan stosu) | flow_graph.py, tx_callers.py |  |
| `tx_chains_tests.json` | parametr testowy wyjscia -> zmieniona ramka TX -> nadawca (tools/tx_chains_tests.py) | flow_graph.py, tx_chains_tests.py |  |
| `tx_taint2_bufor_all.json` | jak tx_taint2_*, scenariusz z buforem (modul 0x45 + 0x2107=1): zaburzenia TPDO/SDO -> ramki TX |  |  |
| `tx_taint2_co4_all.json` | jak tx_taint2_*, scenariusz CO1-4 (0x2105=4, 0x3502=1, programy=3): zaburzenia TPDO/SDO -> ramki TX |  |  |
| `tx_taint2_sdo.json` | zapisy SDO (min/max) parametrow -> zmienione ramki TX/bajty (kociol pracuje) |  |  |
| `tx_taint2_tpdo.json` | zaburzenia slow TPDO 0x56 -> zmienione ramki TX/bajty (kociol pracuje) |  |  |

### `docs/kociol_real/`
| plik | adnotacja | tworzy/czyta | cytowany w |
|---|---|---|---|
| `POROWNANIE.md` | realny kocioł vs domyślne vs preset 180 (`real_compare.py`) |  |  |
| `ZRODLA_TEKLAPELLET.md` | co wzięto z TeklaPellet/HA: FW 2213, jednostki, PDO BIG, statystyki |  |  |
| `params_2026-12-16.json` | **realny kocioł użytkownika**: 449 parametrów (FW 2213; PIN/SSID/KEY usunięte) | real_compare.py | docs/kociol_real/POROWNANIE.md, docs/kociol_real/ZRODLA_TEKLAPELLET.md |
| `skale_wyswietlania.csv` | skale wyświetlania 655 PID (z device_model TeklaPellet) | real_compare.py | docs/kociol_real/POROWNANIE.md, docs/kociol_real/ZRODLA_TEKLAPELLET.md, docs/zewnetrzne_teklapellet/README.md |

### `docs/menu_shots/`
| plik | adnotacja | tworzy/czyta | cytowany w |
|---|---|---|---|
| `docs/menu_shots/` (23 plików) | zrzuty ekranów menu z emulacji GUI (`tools/ekrany_*.py`, opis `docs/EMULACJA_GUI.md`) | | |

### `docs/param_reads/`
| plik | adnotacja | tworzy/czyta | cytowany w |
|---|---|---|---|
| `docs/param_reads/` (26 plików) | surowe odczyty parametrów per scenariusz (`tools/param_reads.py`, wynik w `docs/PARAMETRY_MARTWE.md`) | | |

### `docs/zewnetrzne_teklapellet/`
| plik | adnotacja | tworzy/czyta | cytowany w |
|---|---|---|---|
| `README.md` | kopia materiałów TeklaPelletCANv2 (commity 4335420 i 1b0e62a; repo tylko do czytania, bez zmian w nim) |  |  |

### `docs/zewnetrzne_teklapellet/re_docs/`
| plik | adnotacja | tworzy/czyta | cytowany w |
|---|---|---|---|
| `RE_ALARMY_WARUNKI_2026-12-14.md` | RE: warunki wyzwalania alarmów (z kodu binarki FW2213TK) |  |  |
| `RE_CAN_PANEL_PARAMETRY_2026-12-08.md` | RE: ustawienia CAN panelu Estyma (FW2213TK) a nasz modul (2026-12-08) |  |  |
| `RE_UZUPELNIENIA_EDYTORY_PROGI_2026-12-08.md` | RE: edytory tekstu, progi i reguly (uzupelnienie 2026-12-08) |  |  |
| `RE_UZUPELNIENIA_KASKADA_MAGAZYN_INFO_BUFOR_2026-12-08.md` | RE: Kaskada, Magazyn, Info (linie 2-3), Bufor T1-T3 (uzupelnienie 2026-12-08) |  |  |

### `docs/zewnetrzne_teklapellet/rejestry_v1/`
| plik | adnotacja | tworzy/czyta | cytowany w |
|---|---|---|---|
| `alarmy-kody.csv` | materiał zewnętrzny TeklaPelletCANv2 (kopia; model UI/rejestrów) (55 wierszy; kolumny: ﻿kod,kod hex,"opis (firmware, bez polskich znaków)",opis (karta),zrodlo) |  |  |
| `katalog-rejestrow.csv` | materiał zewnętrzny TeklaPelletCANv2 (kopia; model UI/rejestrów) (694 wierszy; kolumny: ﻿wezel,index,sub,nazwa,status,opis / za co odpowiada,typ,zakres min,zakres max,skala / kod) |  | docs/kociol_real/ZRODLA_TEKLAPELLET.md |
| `snap-197-baseline-2026-11-06.csv` | materiał zewnętrzny TeklaPelletCANv2 (kopia; model UI/rejestrów) (198 wierszy; kolumny: index;id_panelu;nazwa_w_katalogu;wartosc_surowa_2026-11-06_13:18) |  |  |

### `docs/zewnetrzne_teklapellet/tabele_producenta/`
| plik | adnotacja | tworzy/czyta | cytowany w |
|---|---|---|---|
| `tabele_nastaw.json` | materiał zewnętrzny TeklaPelletCANv2 (kopia; model UI/rejestrów) (JSON obiekt, 4 kluczy (np. zrodlo, procedura, kody_kotla, grupy)) |  | docs/kociol_real/ZRODLA_TEKLAPELLET.md |

### `docs/zewnetrzne_teklapellet/ui_model/`
| plik | adnotacja | tworzy/czyta | cytowany w |
|---|---|---|---|
| `alarm_codes_verified.json` | materiał zewnętrzny TeklaPelletCANv2 (kopia; model UI/rejestrów) (JSON obiekt, 5 kluczy (np. schema_version, evidence, method, summary)) |  |  |
| `alarms.json` | materiał zewnętrzny TeklaPelletCANv2 (kopia; model UI/rejestrów) (JSON obiekt, 9 kluczy (np. schema_version, evidence, history_ring, screen)) |  |  |
| `coverage_matrix_agent.md` | Pokrycie wizualne (agent UI, E3) |  |  |
| `device_model.json` | materiał zewnętrzny TeklaPelletCANv2 (kopia; model UI/rejestrów) (JSON obiekt, 19 kluczy (np. schema_version, firmware_sha256, evidence, pids)) | real_compare.py | docs/kociol_real/POROWNANIE.md, docs/kociol_real/ZRODLA_TEKLAPELLET.md, docs/zewnetrzne_teklapellet/README.md, docs/zewnetrzne_teklapellet/re_docs/RE_UZUPELNIENIA_EDYTORY_PROGI_2026-12-08.md … |
| `enum_labels.json` | materiał zewnętrzny TeklaPelletCANv2 (kopia; model UI/rejestrów) (JSON obiekt, 4 kluczy (np. schema_version, evidence, lists, text_enums)) |  |  |
| `home_config.json` | materiał zewnętrzny TeklaPelletCANv2 (kopia; model UI/rejestrów) (JSON obiekt, 5 kluczy (np. schema_version, evidence, rules, not_affecting_hom)) |  |  |
| `home_indicators.json` | materiał zewnętrzny TeklaPelletCANv2 (kopia; model UI/rejestrów) (JSON obiekt, 11 kluczy (np. schema_version, evidence, tiles, fuel_tile)) |  | docs/zewnetrzne_teklapellet/re_docs/RE_UZUPELNIENIA_EDYTORY_PROGI_2026-12-08.md |
| `levels_widget_deltas.csv` | materiał zewnętrzny TeklaPelletCANv2 (kopia; model UI/rejestrów) (39 wierszy; kolumny: node,n_L0,n_L1,n_L2,n_L3,only_L0_vs_L2,missing_L0_vs_L2,only_L1_vs_L2,missing_L1_vs_L2,onl) |  | docs/zewnetrzne_teklapellet/README.md |
| `list_dialogs.json` | materiał zewnętrzny TeklaPelletCANv2 (kopia; model UI/rejestrów) (JSON obiekt, 4 kluczy (np. schema_version, evidence, summary, lists)) |  | docs/zewnetrzne_teklapellet/re_docs/RE_UZUPELNIENIA_KASKADA_MAGAZYN_INFO_BUFOR_2026-12-08.md |
| `list_labels_pl.json` | materiał zewnętrzny TeklaPelletCANv2 (kopia; model UI/rejestrów) (JSON obiekt, 3 kluczy (np. schema_version, evidence, lists)) |  | docs/zewnetrzne_teklapellet/re_docs/RE_UZUPELNIENIA_KASKADA_MAGAZYN_INFO_BUFOR_2026-12-08.md |
| `list_scales.json` | materiał zewnętrzny TeklaPelletCANv2 (kopia; model UI/rejestrów) (JSON obiekt, 6 kluczy (np. schema_version, evidence, lists, summary)) |  | docs/zewnetrzne_teklapellet/re_docs/RE_UZUPELNIENIA_KASKADA_MAGAZYN_INFO_BUFOR_2026-12-08.md |
| `lists.json` | materiał zewnętrzny TeklaPelletCANv2 (kopia; model UI/rejestrów) (JSON obiekt, 4 kluczy (np. schema_version, evidence, meta, lists)) |  | docs/zewnetrzne_teklapellet/re_docs/RE_UZUPELNIENIA_KASKADA_MAGAZYN_INFO_BUFOR_2026-12-08.md |
| `live_sources.json` | materiał zewnętrzny TeklaPelletCANv2 (kopia; model UI/rejestrów) (JSON obiekt, 10 kluczy (np. schema_version, evidence, transport, ntc_curve)) |  | docs/zewnetrzne_teklapellet/re_docs/RE_CAN_PANEL_PARAMETRY_2026-12-08.md |
| `menu_sweep.json` | materiał zewnętrzny TeklaPelletCANv2 (kopia; model UI/rejestrów) (JSON obiekt, 32 kluczy (np. schema_version, evidence, FULL\|L0, DEFAULT\|L1)) |  |  |
| `menu_tree.json` | materiał zewnętrzny TeklaPelletCANv2 (kopia; model UI/rejestrów) (JSON obiekt, 8 kluczy (np. schema_version, evidence, meta, nodes)) |  | docs/zewnetrzne_teklapellet/re_docs/RE_UZUPELNIENIA_KASKADA_MAGAZYN_INFO_BUFOR_2026-12-08.md, docs/zewnetrzne_teklapellet/ui_model/menu_tree.md |
| `menu_tree.md` | Drzewo menu (szkielet, PASS 65) |  |  |
| `outputs_test.json` | materiał zewnętrzny TeklaPelletCANv2 (kopia; model UI/rejestrów) (JSON obiekt, 6 kluczy (np. schema_version, evidence, screen, rows)) |  |  |
| `pid_to_point.json` | materiał zewnętrzny TeklaPelletCANv2 (kopia; model UI/rejestrów) (JSON obiekt, 3 kluczy (np. schema_version, evidence, pids)) |  |  |
| `presenter_widget_map.json` | materiał zewnętrzny TeklaPelletCANv2 (kopia; model UI/rejestrów) (JSON obiekt, 3 kluczy (np. schema_version, evidence, ekrany)) |  |  |
| `real_panel_screens.json` | materiał zewnętrzny TeklaPelletCANv2 (kopia; model UI/rejestrów) (JSON obiekt, 10 kluczy (np. schema_version, evidence, screens, bottom_row_icon)) |  | docs/zewnetrzne_teklapellet/re_docs/RE_ALARMY_WARUNKI_2026-12-14.md, docs/zewnetrzne_teklapellet/re_docs/RE_UZUPELNIENIA_KASKADA_MAGAZYN_INFO_BUFOR_2026-12-08.md |
| `screens_config.json` | materiał zewnętrzny TeklaPelletCANv2 (kopia; model UI/rejestrów) (JSON obiekt, 5 kluczy (np. schema_version, evidence, summary, details)) |  |  |
| `siec_modules.json` | materiał zewnętrzny TeklaPelletCANv2 (kopia; model UI/rejestrów) (JSON obiekt, 9 kluczy (np. schema_version, evidence, row_format, unknown_fall)) |  |  |
| `uzupelnienia_edytory_progi.json` | materiał zewnętrzny TeklaPelletCANv2 (kopia; model UI/rejestrów) (JSON obiekt, 15 kluczy (np. schema_version, date, evidence, evidence_labels)) |  | docs/zewnetrzne_teklapellet/re_docs/RE_UZUPELNIENIA_EDYTORY_PROGI_2026-12-08.md |
| `uzupelnienia_kaskada_magazyn_info_bufor.json` | materiał zewnętrzny TeklaPelletCANv2 (kopia; model UI/rejestrów) (JSON obiekt, 11 kluczy (np. schema_version, date, evidence, evidence_labels)) |  | docs/zewnetrzne_teklapellet/re_docs/RE_UZUPELNIENIA_KASKADA_MAGAZYN_INFO_BUFOR_2026-12-08.md |
| `vendor_sdo_scada.json` | materiał zewnętrzny TeklaPelletCANv2 (kopia; model UI/rejestrów) (JSON obiekt, 7 kluczy (np. schema_version, evidence, transport, parameters)) |  | docs/zewnetrzne_teklapellet/README.md, docs/zewnetrzne_teklapellet/re_docs/RE_CAN_PANEL_PARAMETRY_2026-12-08.md |
| `write_frames.json` | materiał zewnętrzny TeklaPelletCANv2 (kopia; model UI/rejestrów) (JSON obiekt, 6 kluczy (np. schema_version, evidence, description, frame_forma)) |  |  |

### `esp32/estyma_gateway/`
| plik | adnotacja | tworzy/czyta | cytowany w |
|---|---|---|---|
| `README.md` | Estyma gateway (ESP32) – brama CAN do panelu igneoTOUCH |  |  |
| `platformio.ini` | ESP32 brama CAN/TWAI 125 kbit/s, SDO węzeł 4 (wcześniejsza praca; „nie budujemy softu”) |  |  |

### `esp32/estyma_gateway/src/`
| plik | adnotacja | tworzy/czyta | cytowany w |
|---|---|---|---|
| `can_bus.cpp` | warstwa TWAI: RX z cache ramek, TX, log, tryb listen-only |  |  |
| `can_bus.h` | API warstwy TWAI |  |  |
| `config.h` | piny transceivera CAN i konfiguracja bramy |  |  |
| `main.cpp` | brama: konsola szeregowa + HTTP, odczyt/zapis parametrów |  |  |
| `params_gen.h` | tabela parametrów generowana z docs/parametry.csv (`gen_esp32_params.py`) |  |  |
| `sdo_client.cpp` | klient SDO: kolejka, ponowienia, cache (też push 0x584) |  |  |
| `sdo_client.h` | API klienta SDO |  |  |
| `sdo_proto.h` | czysta logika ramek SDO panelu (0x604/0x584), testowalna na hoście |  |  |

### `esp32/estyma_gateway/test/`
| plik | adnotacja | tworzy/czyta | cytowany w |
|---|---|---|---|
| `test_proto.cpp` | test hostowy protokołu SDO (wektory zgodne z tools/sdo_client.py) |  |  |

### `esp32/panel_bridge/`
| plik | adnotacja | tworzy/czyta | cytowany w |
|---|---|---|---|
| `panel_bridge.ino` | prosty mostek ESP32: R/W parametru przez SDO z konsoli (wersja wcześniejsza) |  |  |

### `graphify-out/`
| plik | adnotacja | tworzy/czyta | cytowany w |
|---|---|---|---|
| `.graphify_analysis.json` | JSON obiekt, 5 kluczy (np. communities, cohesion, gods, surprises) |  |  |
| `.graphify_build_state.json` | JSON obiekt, 15 kluczy (np. ambiguous_scale, code_only, epoch, excludes) |  |  |
| `.graphify_labels.json` | JSON obiekt, 143 kluczy (np. 0, 1, 2, 3) |  |  |
| `.graphify_labels.json.sig` | – |  |  |
| `.graphify_labels.pending.json` | JSON obiekt, 31 kluczy (np. 8, 13, 19, 20) |  |  |
| `.graphify_root` | – |  |  |
| `GRAPH_REPORT.md` | Graph Report - estyma_re  (2026-12-22) |  |  |
| `graph.json` | wynik `flow_graph.py`: generator grafu funkcjonalnego FW (RX->logika->TX) -> docs/FLOW_GRAF.md — JSON obiekt, 7 kluczy (np. directed, multigraph, graph, nodes) | flow_graph.py | docs/FLOW_GRAF.md |
| `manifest.json` | JSON obiekt, 355 kluczy (np. docs/bitmapy_pokrycie.json, docs/bitmapy_wyzwalacz) |  |  |

### `graphify-out/2026-12-17/`
| plik | adnotacja | tworzy/czyta | cytowany w |
|---|---|---|---|
| `.graphify_analysis.json` | JSON obiekt, 5 kluczy (np. communities, cohesion, gods, surprises) |  |  |
| `.graphify_labels.json` | JSON obiekt, 128 kluczy (np. 0, 1, 2, 3) |  |  |
| `GRAPH_REPORT.md` | Graph Report - estyma_re  (2026-12-17) |  |  |
| `graph.json` | wynik `flow_graph.py`: generator grafu funkcjonalnego FW (RX->logika->TX) -> docs/FLOW_GRAF.md — JSON obiekt, 7 kluczy (np. directed, multigraph, graph, nodes) | flow_graph.py | docs/FLOW_GRAF.md |
| `manifest.json` | JSON obiekt, 313 kluczy (np. docs/bitmapy_pokrycie.json, docs/bitmapy_wyzwalacz) |  |  |

### `graphify-out/2026-12-21/`
| plik | adnotacja | tworzy/czyta | cytowany w |
|---|---|---|---|
| `.graphify_analysis.json` | JSON obiekt, 5 kluczy (np. communities, cohesion, gods, surprises) |  |  |
| `.graphify_labels.json` | JSON obiekt, 145 kluczy (np. 0, 1, 2, 3) |  |  |
| `GRAPH_REPORT.md` | Graph Report - estyma_re  (2026-12-21) |  |  |
| `graph.json` | wynik `flow_graph.py`: generator grafu funkcjonalnego FW (RX->logika->TX) -> docs/FLOW_GRAF.md — JSON obiekt, 7 kluczy (np. directed, multigraph, graph, nodes) | flow_graph.py | docs/FLOW_GRAF.md |
| `manifest.json` | JSON obiekt, 344 kluczy (np. docs/bitmapy_pokrycie.json, docs/bitmapy_wyzwalacz) |  |  |

### `graphify-out/2026-12-22/`
| plik | adnotacja | tworzy/czyta | cytowany w |
|---|---|---|---|
| `.graphify_analysis.json` | JSON obiekt, 5 kluczy (np. communities, cohesion, gods, surprises) |  |  |
| `.graphify_labels.json` | JSON obiekt, 112 kluczy (np. 0, 1, 2, 3) |  |  |
| `GRAPH_REPORT.md` | Graph Report - estyma_re  (2026-12-22) |  |  |
| `graph.json` | wynik `flow_graph.py`: generator grafu funkcjonalnego FW (RX->logika->TX) -> docs/FLOW_GRAF.md — JSON obiekt, 7 kluczy (np. directed, multigraph, graph, nodes) | flow_graph.py | docs/FLOW_GRAF.md |
| `manifest.json` | JSON obiekt, 355 kluczy (np. docs/bitmapy_pokrycie.json, docs/bitmapy_wyzwalacz) |  |  |

### `tools/`
| plik | adnotacja | tworzy/czyta | cytowany w |
|---|---|---|---|
| `README.md` | Narzędzia (tools/) – indeks |  |  |
| `alarm_dyn.py` | Dynamiczny test alarmow: log zgloszen/skasowan (0x8025198 / 0x8025104) z czasem. Faza A: normalnie, B: brak CAN (alarm 110 ...), C: czujniki poza zakr |  |  |
| `alarm_scan.py` | Skan statyczny: wszystkie miejsca wywolania alarm_raise/alarm_deactivate/alarm_test |  |  |
| `alarmnames.py` | Dynamiczne dopasowanie ID alarmu -> ID tekstu (ekran Historia alarmow). |  |  |
| `annot.py` | Adnotowany dezasemblacja funkcji: python3 tools/annot.py <adres_funkcji_hex> [maxlinii]. Komentarze: parametry, ktore instrukcja czytala/zapisywala w |  |  |
| `blower_probe.py` | Pelny cykl palnika: log co 20 s: stan, dmuchawa % (0x4007), RPM (0x299c), PID % (0x4006), moc BO+0xF0, zapalarka/podajnik (BO), plus czytniki tabeli b |  |  |
| `boot.py` | boot firmware w emulatorze (SP, VTOR, reset) – używany przez emu/sched |  |  |
| `bright_sweep.py` | Szukanie zrodla 'Burner brightness' (0x2250): skan slow TPDO1-4 modulow CAN IO (0x40,0x41,0x56) wartosciami testowymi. |  |  |
| `bt2_fallback.py` | r.44: Burning type 2 → pellet po fladze błędu BO+0x15A |  |  |
| `bt2_probe.py` | r.44: porównanie Burning type 1/2 |  |  |
| `buffer_hold.py` | r.61–62: bufor – utrzymanie temperatury góry, czasy ładowania |  |  |
| `buffer_hyst.py` | Histereza bufora: wstrzykniecie temperatur bufora (CAN IO 0x45: TPDO2 w0 T1, w1 top, w2 bottom; TPDO3 w0 T2; TPDO4 w1 T3) - rampa gora/dol. |  |  |
| `buffer_out.py` | Wyjscie pompy/zaworu bufora: kociol goracy, bufor zimny vs goracy; porownanie wszystkich RPDO 0x200-0x5FF i parametrow pomp. |  |  |
| `buffer_pump.py` | Runda 64: pompa ladowania bufora i ograniczenie mocy od energii bufora (0x3011). |  |  |
| `buffer_thresh.py` | r.62: progi ładowania bufora (0x2114/0x2115) |  |  |
| `burn_force.py` | Wymuszenie trybu palnika (obj 0x20020c4c +0x1c4 = 0x20020e10) i obserwacja maszyny stanow + RPDO. 4 procesy. |  |  |
| `burn_force2.py` | Wymuszenie pol obiektu palnika (lista poke: offset->wartosc), 4 procesy. Obserwacja stanu 0x11c + parametrow + RPDO. |  |  |
| `burn_run.py` | Dlugi przebieg z realistycznymi temperaturami: os czasu zmian RPDO i stanu palnika 0x2007. |  |  |
| `burn_trace.py` | Trace stanu palnika: co 500 ticków odczyt parametrow wyjsc/stanu + zmiany RPDO. 4 scenariusze rownolegle. |  |  |
| `burner_after_shutdown.py` | Co dzieje sie PO zniesieniu zadania: stany 5 -> ? (8 Podtrzymanie / 0). Haki zapisu na BO+0x11C (adres+wartosc). |  |  |
| `burner_auto_co.py` | Pelna petla z odbiornikiem: kociol program 2 (AUTO), CO1 program 3 zada 60 C. |  |  |
| `burner_cold_sweep.py` | Zadana 50 C (limity 45..60, reczna, program 3). Temperatura kotla spada od 58 do 0 C; czy palnik sie odpali i przy jakiej temperaturze. |  |  |
| `burner_full_cycle.py` | Pelny, potwierdzony cykl palnika: zimny start -> Rozpalanie(1) -> Rozzarzanie(2) -> Modulacja(5), |  |  |
| `burner_gate_probe.py` | Sonda łańcucha bram uruchamiajacych palnik: SDO write "Burning type" (10655) -> BO+0x1C4, |  |  |
| `burner_hyst0_rise.py` | Zadana 41 C (limity 40..50), histereza ON/OFF=0. Spadek temperatury do odpalenia, po stanie 5 wzrost temperatury ponad 50 C i dalej: co robi palnik (g |  |  |
| `burner_mode_probe.py` | Sonda logiki trybu palnika w boiler_main_tick (0x8068f44..0x8068fb0): rejestry w momencie decyzji. |  |  |
| `burner_natural_start.py` | Naturalny start palnika: symulacja obecnosci modulu CAN IO BIG (heartbeat 0x756 + TPDO |  |  |
| `burner_percent_probe.py` | Procenty w stanie 5: moc palnika %, dmuchawa %, podajniki % w funkcji temperatury i czasu. |  |  |
| `burner_real_cycle.py` | Naturalny pelny cykl palnika z realna zadana kotla (Boiler program=3 manual, zadana 65 C) i modelem temperatury. |  |  |
| `burner_shutdown_seq.py` | Sekwencja gaszenia: stan 5, temperatura przekracza zadana (mode->1). Loguje zapisy stanu (PC), dmuchawe, plomien. |  |  |
| `burner_temp_sweep.py` | Sweep temperatury kotla w stanie 5: sprawdza mode(BO+0xF2) i stan palnika. Weryfikuje logike 0x8068f44 (histereza zadana +/-). |  |  |
| `burnoff_probe.py` | Stan 6 Wygaszanie z gaśnięciem płomienia, weryfikacja 0x226B |  |  |
| `burntype_probe.py` | Pelny cykl palnika: log co 20 s: stan, dmuchawa % (0x4007), RPM (0x299c), PID % (0x4006), moc BO+0xF0, zapalarka/podajnik (BO), plus czytniki tabeli b |  |  |
| `canlog.py` | Podsluch ramek CAN w emulatorze: hak na CanSend (0x0807e59c): r1 = {u16 id; u8 dlc; u8 data[8]}. |  |  |
| `cap_probe.py` | Argumenty SetPower (0x08063E48) w stanie 5: r1=PID, r2=Min, r3=pulap; odbiornik wirtualny 0x300F = argv[1]. Log rozkladu wywolan i BO+0x276. |  |  |
| `cascade.py` | kaskada master: energia bufora → stopień 0x3519 → zapisy SDO 0x3004:01 do slave (fork) → docs/flow/cascade.json |  |  |
| `catalog.py` | Katalog funkcji firmware (statyczny): granice funkcji (push ... lr), rozmiar, wywolywane funkcje (bl), liczba wywolujacych, |  |  |
| `cg.py` | Graf wywolan: linearny disasm (skipdata) calego zakresu kodu 0x08010000-0x080A6000. bl/b.w + literal-pool xref. |  |  |
| `ch_curve.py` | Weryfikacja krzywej grzewczej CO w emulatorze: zmienia temp. zewnetrzna (TPDO2 w3 CAN IO BIG) i czyta 0x22AD/0x22F5/0x2166. 4 procesy po zakresie. |  |  |
| `ch_curve3.py` | Runda 75: obieg CO1 – krzywa pogodowa, korekta pokojowa, lato, obnizenie. Temperatura zewn. wymuszana hookiem |  |  |
| `ch_curve_full.py` | Pelna krzywa grzewcza CO1 (tryb pogodowy): temp. zewn. wstrzykiwana TPDO2 w3 CAN IO BIG przez kalibracje NTC (raw()), surowe ADC 1000..4095. Wynik doc |  |  |
| `ch_curve_probe2.py` | Krzywa pogodowa CO obwod 1: temp zewn. (0x215F, dC) -> CH temp calc (0x22AD). tryb pogodowy 0x2142=1, program 2065 argv. |  |  |
| `ch_mixer.py` | Runda 76: mieszacz obiegu CO1 – kiedy pracuje, skad temperatura zasilania. Hook odczytu 0x22B5 (0x2002095E). |  |  |
| `chan_sweep.py` | Sweep kanalow TPDO: baza 2500 na wszystkich, jeden word=300; diff parametrow (SDO) i RPDO vs baza. |  |  |
| `chan_sweep_buf.py` | Sweep kanalow TPDO z wlaczonym buforem+CWU+solar: baza 2500 na wszystkich, jeden word=300; diff parametrow (SDO) i RPDO vs baza. |  |  |
| `co_overtemp.py` | Runda 85: czas alarmu 80+n (przekroczenie temp. maks. obiegu CO) - 120 s czy 20 min? |  |  |
| `coverage_matrix.py` | generator `docs/MACIERZ_POKRYCIA.md` (funkcje logiki vs opis w dokumentach, parametry czytane vs opisane, luki) |  |  |
| `crawl_bitmapy.py` | Crawl menu (menucrawl) z hookiem odczytu BitmapData: gdzie (sciezka dotkniec) pojawia sie kazda bitmapa. Uzycie: crawl_bitmapy.py <out.json> <cfg.json |  |  |
| `cwu_buf.py` | Runda 72: CWU i bufor skonfigurowane jednoczesnie - ktore wyjscie dostaje pompa CWU, a ktore pompa bufora. |  |  |
| `cwu_extra.py` | Runda 80: cyrkulacja CWU (0x374B/0x374C) i antylegionella (0x2297) - weryfikacja dynamiczna |  |  |
| `cwu_probe.py` | Odbiornik CWU: zadanie/flaga/temperatura w funkcji temperatury zasobnika (komfort 45, histereza 5). Sweep w dol i w gore. |  |  |
| `dead_params.py` | Ktore parametry sa czytane przez logike (poza tabela 0x08021664 / GUI): hook odczytu na RAM kazdego parametru. argv: BT kroki |  |  |
| `doc_consistency.py` | Wartości `0xNNNN = V` w dokumentach vs parametry.csv / presety 10 i 180 |  |  |
| `dose_probe.py` | Stan 5: log BO+0xEE,0xF0,0x276,0x270,0xFA,0x114 i czasow ON/OFF (BO+0x10/+0x30). argv: feederRate(0x2272) flame(1/0) temp |  |  |
| `dyn_cov.py` | emulator: które funkcje się wykonują i z jakimi argumentami (15 scenariuszy, ok. 3 min) → docs/auto/dyn_cov.json |  |  |
| `ekrany_bitmapy.py` | Dla widoku (instancja idx0): baseline + kazdy parametr z ekrany_wiazania.json ustawiany na kilka wartosci -> nowe bitmapy (odczyt tablicy BitmapData). |  |  |
| `ekrany_doc.py` | Scala /tmp/cr/ekr_*.json (tools/ekrany_zasoby.py) -> docs/ekrany_zasoby.json, docs/EKRANY_ZASOBY.md, zasoby/ekrany/*.png |  |  |
| `ekrany_edycje.py` | Po jump-renderze widoku tapuje CAND; gdy tap otwiera okno (nowe teksty bez zmiany widoku) wykonuje edit() (+/-/OK) i zapisuje |  |  |
| `ekrany_hooki.py` | Mapuje znane stany GUI (z /tmp/cr/ekr_*.json) na widoki: hooki CODE na konstruktorach widokow i funkcjach goto (docs/ekrany_statyczne.json). |  |  |
| `ekrany_menu_koniec.py` | crawler GUI: domknięcie gałęzi menu (ekrany_statyczne.json) |  |  |
| `ekrany_popupy.py` | Dla instancji (jump) tapuje siatke CAND; raportuje otwarte okna/popupy (nowe teksty) + zmiany parametrow. Zapis: /tmp/cr/o/pop_<idx>.json + png. |  |  |
| `ekrany_sciezki.py` | Celowane sciezki: jump do widoku idx0, potem kroki [['tap',x,y],['swipe',n],['run']] z hookiem BitmapData po kazdym kroku. |  |  |
| `ekrany_scroll.py` | Jump do widoku, potem kolejne swipe w gore; zapis tekstow na kazdym offsecie az hash FB sie nie zmieni. Uzycie: ekrany_scroll.py <cfgjson> <idx0...> |  |  |
| `ekrany_skok.py` | Render ekranu przez bezposrednie wywolanie goto...Impl (r0=FrontendApplication 0x20020784) zamiast sekwencji dotkniec. |  |  |
| `ekrany_stany.py` | Jeden boot; dla param pid i listy wartosci -> teksty ekranu (instancja idx). Uzycie: ekrany_stany.py <pid> <idx0> v1,v2,... [pid2=val,...baza] |  |  |
| `ekrany_statyczne.py` | Statyczny spis ekranow TouchGFX: instancje makeTransition<View,Presenter,Transition> (asercje 'Presenter/Transition allocation' + MVPApplication.hpp), |  |  |
| `ekrany_wiazania.py` | Dla kazdego z 18 widokow (jump-render goto) zbiera ID parametrow czytanych przez GUI w oknie rysowania (hook odczytu RAM parametrow). |  |  |
| `ekrany_zasoby.py` | Powiazanie ekranow GUI z zasobami: dla kazdego wezla z docs/menu_tree_<n>.json odtwarza ekran (sciezka dotkniec od main, |  |  |
| `emu.py` | Emulator Unicorn dla FW2213TK (STM32F4, Cortex-M4). Mapuje flash 0x08010000, RAM, CCM, peryferia jako RAM |  |  |
| `exch_probe.py` | Runda 66: czyszczenie wymiennika (obiekt 0x20024650) – kiedy startuje (0x08075DD6), ile trwa (0x3121), jakie wyjscie. |  |  |
| `flag_sweep.py` | Sweep flag bloku zdarzen palnika obj+0x1c7..0x1f0: wymusza po kolei kazda =1 (scenariusz zimny kociol), notuje stany/wyjscia. 4 procesy. |  |  |
| `flag_sweep2.py` | Sweep flag bloku zdarzen palnika obj+0x1c7..0x1f0: wymusza po kolei kazda =1 (scenariusz zimny kociol), notuje stany/wyjscia. 4 procesy. |  |  |
| `flame_run.py` | Rozpalanie z jasnoscia plomienia (Burner brightness 0x2250 vs Brightness threshold 0x226a, debounce 51 probek, detektor @0x08020924). |  |  |
| `flow_graph.py` | generator grafu funkcjonalnego FW (RX->logika->TX) -> docs/FLOW_GRAF.md |  |  |
| `fn_list.py` | pełny spis funkcji: klasyfikacja v4 + 507 funkcji ukrytych w blokach danych |  |  |
| `fuel_probe.py` | Runda 80: rachunek paliwa – ubytek 0x3601, licznik 0x3507/0x2294, zuzycie 0x3710, rezerwa 0x3603 (alarm 50), brak 0x3604 (alarm 51), dosypywanie 0x226 |  |  |
| `fuelstore_probe.py` | Dodatkowy magazyn paliwa: cykl silników, czujnik pełnego 0x7F, alarm 150 |  |  |
| `func_xref.py` | Mapa funkcja -> parametry: sledzenie dynamiczne (hook kodu, wyliczanie adresu efektywnego instrukcji ldr/str). |  |  |
| `func_xref2.py` | Rozszerzona mapa funkcja<->parametry: dodatkowe scenariusze (CO aktywne z zimna temp. zewn., CWU, solar, kaskada mistrz). |  |  |
| `func_xref2_shared.py` | wspólne: mapa RAM → parametr dla xref funkcji |  |  |
| `func_xref3.py` | Trzecia runda mapowania funkcja<->parametr: bufor, kaskada (dluzszy czas), alarmy (test wszystkich 0..999 ID). |  |  |
| `func_xref4.py` | Czwarta runda mapowania funkcja<->parametr: regulacja O2 (lambda), z symulacja ramek CAN |  |  |
| `fuzz_all.py` | Pelny fuzz odbioru: ID 0..0x7FF x wzorce danych -> zmiany RAM (adres, stare, nowe) + ramki TX. Wynik: docs/rx_fuzz.json |  |  |
| `fuzz_rx.py` | Fuzz odbioru CAN w emulatorze: dla kazdego ID 11-bit wstrzykuje ramke do dyspozytora 0x08073b80 |  |  |
| `fwlib.py` | Wspolna biblioteka: wczytanie obrazu (baza 0x08000000), wyszukiwanie wskaznikow, disasm. |  |  |
| `gen_esp32_params.py` | Generuje esp32/estyma_gateway/src/params_gen.h z docs/parametry.csv (655 parametrow z rejestru firmware). |  |  |
| `gen_funkcje.py` | Generuje docs/FUNKCJE.md z docs/func_param_xref.json (funkcje firmware i parametry ktore czytaja/zapisuja; zrodlo: emulacja, tools/func_xref.py). |  |  |
| `gen_gui_prompts.py` | generator docs/PROMPTY_GUI_PER_EKRAN.md |  |  |
| `gen_gui_spec.py` | generator docs/SPEC_GUI_DLA_GEMINI.md (źródło: DRZEWO_USTAWIEN.md, tools/gui_spec_head.md, gui_spec_tail.md) |  |  |
| `gen_konf.py` | generator PARAMETRY_KONFIGURACJE.md z docs/param_reads/*.json |  |  |
| `gen_martwe.py` | generator PARAMETRY_MARTWE.md (część dynamiczna) |  |  |
| `gen_strings.py` | Katalog napisow ASCII (>=5 znakow, NUL-terminated) z adresami w mapie flash (baza 0x08010000). |  |  |
| `gen_toc.py` | generator TOC.md |  |  |
| `grate_rd.py` | r.52–55: kto czyta pola rusztu BO+0x14A/0x14C/0x14E/0xBC/0x146 |  |  |
| `gui_spec_head.md` | część ręczna briefu GUI (wytyczne, ekrany) |  |  |
| `gui_spec_tail.md` | prompt dla Gemini (część ręczna) |  |  |
| `gui_try.py` | eksperyment GUI (wczesny): ślad zdarzeń dotyku |  |  |
| `gui_try2.py` | eksperyment GUI: kolejka zdarzeń |  |  |
| `gui_try3.py` | eksperyment GUI: log kolejki |  |  |
| `gui_try4.py` | eksperyment GUI: log operacji |  |  |
| `gui_try5.py` | eksperyment GUI: lista operacji ekranu |  |  |
| `guisim.py` | Emulacja GUI (TouchGFX) FW2213TK: GUITask w Unicorn, HLE kolejki DMA (blit/fill) i kolejek FreeRTOS; zrzut ramki LTDC do PNG. |  |  |
| `hall_probe.py` | 0x299D HALL Activated: regulacja obrotów dmuchawy i alarm 201 |  |  |
| `hw_thresh.py` | r.63: progi ładowania CWU (0x2212, program 0x2014) |  |  |
| `ignite_run.py` | Pelny przebieg rozpalania w emulatorze z symulowanym plomieniem (CAN IO BIG 0x4D6 w3: jasnosc = clamp((4420-raw)/10,0..100)). |  |  |
| `io_map.py` | Mapowanie wyjsc metoda czarnej skrzynki: wlacz test urzadzenia (parametr *test) i porownaj ostatnie payloady RPDO do modulow. |  |  |
| `io_map_par.py` | Rownolegle (4 procesy) mapowanie wyjsc: dla kazdego testu osobny emulator; porownanie zbiorow payloadow RPDO z przebiegiem kontrolnym. |  |  |
| `katalog_drzewo.py` | Generuje sekcje 'drzewo menu' do docs/KATALOG_EKRANOW.md z docs/menu_tree_*.json. |  |  |
| `klasyfikuj_funkcje.py` | Klasyfikacja funkcji FW2213TK: biblioteka (TouchGFX / FreeRTOS / HAL STM32 / runtime IAR) vs aplikacja Estymy |  |  |
| `klasyfikuj_v3.py` | Klasyfikacja v3: propagacja klas na NIEOSIAGALNA / INNE? (bez Ghidry z sygnaturami) – glosowanie po grafie wywolan |  |  |
| `klasyfikuj_v4.py` | v4 = v3 + dowody z napisow: (a) funkcje odwolujace sie do sciezek zrodel TouchGFX (assert .hpp: MVPApplication/TypedText/Bitmap/...) -> TOUCHGFX (W); |  |  |
| `loss_probe.py` | Runda 78: reakcja palnika i wyjsc na utrate modulu IO BIG oraz na awarie czujnikow w trakcie modulacji (stan 5). |  |  |
| `menucrawl.py` | Crawler menu panelu igneoTouch w emulatorze GUI. DFS po ekranach (snapshot/restore), dla kazdego ekranu: taps na siatce, |  |  |
| `mix_solar.py` | dynamika mieszaczy CO1-4 i solara: temperatura wejściowa → bity TX (fork z rozgrzanego kotła) → docs/flow/mix_solar.json |  |  |
| `movwscan.py` | Skan movw/movt: znajduje instrukcje budujace stala z zakresu (lo,hi). Uzycie: movwscan.py lo hi |  |  |
| `ntc2_cal.py` | Kalibracja krzywej NTC, wspolnej dla wszystkich czujnikow (r.96). |  |  |
| `ntc_cal.py` | Kalibracja: surowe u16 w TPDO2 w0 CAN IO BIG (0x2D6) -> 0x2001 [dC]. |  |  |
| `objmap.py` | Mapa obiektow urzadzen CAN z dyspozytora 0x08073b80 (adres obiektu, handler, bajty +8..+0x1b po inicjalizacji w emulatorze). |  |  |
| `out_cycle.py` | Weryfikacja mapy wyjsc CAN (PROTOKOL_CAN §7c) w NORMALNYM cyklu pellet: dekoduje ostatnie RPDO 0x256/0x356/0x456/0x201 i porownuje ze stanem palnika i |  |  |
| `outtest_force_on.py` | Test wyjsc z wartoscia 2 (= wymuszone ZAL w 3-stanowym wzorcu 0=auto/1=wyl/2=zal) -- wczesniejsze |  |  |
| `outtest_gpio.py` | Sledzi zapisy do calej przestrzeni peryferiow APB1/APB2/AHB1/AHB2 (0x40000000-0x50061000) |  |  |
| `outtest_idle.py` | Odwrotny eksperyment do outtest_working.py: palnik w stanie 0/6 (wylaczony/bezczynny), |  |  |
| `outtest_working.py` | Test wyjsc fizycznych (RPDO) z palnikiem realnie w stanie 2 (praca/modulacja), nie bezczynnym. |  |  |
| `param_reads.py` | Jeden przebieg: ktore parametry czyta logika (hook odczytu na 6 zakresach RAM parametrow, filtr: pomijamy czytnik tabeli 0x08021600-0x08021700). |  |  |
| `paramram.py` | Odczyt wartosci parametrow z RAM emulatora wg docs/parametry.csv |  |  |
| `params_full.py` | Pelna ekstrakcja rejestru parametrow: dla kazdego bl AddParam(0x0802143c) odczyt id, adresu RAM, typu, min, max, nazwy. |  |  |
| `params_live.py` | Rejestr parametrow z zywego RAM po rozruchu w emulatorze (rejestr @0x20008d84, 0x294 wpisow x 0x2c B, start +8). |  |  |
| `pellet_cycle.py` | harness cyklu pellet (env SETP, PRESET, BT, FREL, FOFF, TMAX, TSTEP, TDN, HOFF) |  |  |
| `pellet_stop_probe.py` | Runda 87: PELLET (0x299F=0) - wyjscie ze stanu 5 przy osiagnieciu zadanej: mode 1/2 -> stan 6 czy 8? |  |  |
| `pid_cap.py` | Odpowiedz regulatora PID mocy na uchyb: po wejsciu w stan 5 trzymamy temperature kotla na stalych poziomach (zadana 65), log co 60 s: PV, rampa+0x24, |  |  |
| `pid_neg.py` | Odpowiedz regulatora PID mocy na uchyb: po wejsciu w stan 5 trzymamy temperature kotla na stalych poziomach (zadana 65), log co 60 s: PV, rampa+0x24, |  |  |
| `pid_probe.py` | Kto czyta/pisze parametry regulatora mocy (Pwr reg Kp/Ki/Kd, 0x20020FF2..0x20021003) w pelnym cyklu palnika. |  |  |
| `pid_step.py` | Odpowiedz regulatora PID mocy na uchyb: po wejsciu w stan 5 trzymamy temperature kotla na stalych poziomach (zadana 65), log co 60 s: PV, rampa+0x24, |  |  |
| `pinmap.py` | Mapa pinow: hooki kodu na GPIO_Init (0x08067D70) i GPIO_PinAFConfig (0x08067DF4) podczas bootu+kilku ticków; wynik docs/PINY.md |  |  |
| `pokrycie.py` | Pokrycie dynamiczne kodu wg fazy (BOOT / LOGIKA / CAN / GUI): ktore bloki bazowe wykonuja sie w emulatorze. |  |  |
| `pokrycie_ekranow.py` | Pokrycie kodu per ekran GUI: dla kazdego unikalnego ekranu (z /tmp/cr/ekr_<drzewo>.json) odtwarza sciezke i zapisuje bloki wykonane |  |  |
| `pressure_probe.py` | Runda 74: czujnik cisnienia (0x350D=1) i wezel 0x57 – skala 0x3333, alarm 53, wplyw na palnik; rezerwa paliwa (0x3607). |  |  |
| `probe_base.py` | Wspolna baza skryptow testowych (runda 83) - zamiast kopiowania tego samego kodu w kazdym *_probe.py. |  |  |
| `pump_demand.py` | Kto pisze zadanie pompy (+0x15) w obiektach pomp: lista obiektow z 0x080696D6 i PC zapisow. |  |  |
| `pump_probe.py` | Pompy CWU/kociola: stan w funkcji temperatury kotla przy stalym zadaniu CWU (zasobnik zimny). Sweep kotla w gore i w dol. |  |  |
| `pump_probe_tmin.py` | Pompy CWU/kociola: stan w funkcji temperatury kotla przy stalym zadaniu CWU (zasobnik zimny). Sweep kotla w gore i w dol. |  |  |
| `re_auto.py` | automat RE: karty funkcji, kolejka luk, drzewa od wyjścia wstecz, audyt [W]; `--wszystko` odświeża też macierz, graf i TOC |  |  |
| `real_compare.py` | porównanie realny kocioł / domyślne / preset 180 → docs/kociol_real/POROWNANIE.md |  |  |
| `regparams.py` | Wyciaga rejestracje parametrow: bl 0x0802143c z movw r1,#ID oraz nazwa z literalu (ldr rX,[pc,#i]). |  |  |
| `rx_readers.py` | emulacja: kto czyta adresy RAM zapisane przez handlery RX -> docs/flow/rx_readers.json |  |  |
| `rx_taint.py` | emulacja (fork): skazenie roznicowe - zmiana slowa TPDO i porownanie 655 parametrow -> docs/flow/rx_taint*.json |  |  |
| `rx_trace.py` | emulacja: zapisy RAM przy obsludze kazdej ramki RX (hook MEM_WRITE w inject) -> docs/flow/rx_writes.json |  |  |
| `sched.py` | Mini-HLE FreeRTOS: uruchamia petle zadania aplikacji (EstymaTask 0x08072C94) w emulatorze. |  |  |
| `sdo_client.py` | Klient SDO panelu igneoTOUCH (wezel 4): odczyt/zapis parametrow po CAN (0x604 -> 0x584). |  |  |
| `sdo_scan.py` | Skan serwera SDO panelu (wezel 4) w emulatorze: odczyt kazdego ID z rejestru + proba zapisu. Wynik: docs/sdo_scan.csv |  |  |
| `selector_probe.py` | Kto czyta/zapisuje 0x370A Boiler image selector (RAM 0x20021fa6). |  |  |
| `service_tests.py` | Runda 69: testy serwisowe wyjść palnika z modułem IO BIG obecnym; kocioł wyłączony (0x2005=0) i włączony. |  |  |
| `solar_probe.py` | Runda 81: solar - pompa, statusy 0x3120, moc 0x2101, alarmy czujnikow 40-42 |  |  |
| `state67_probe.py` | 5) offset_flagi(hex) ; po osiagnieciu stanu ustawia BO+offset=1 i loguje st |  |  |
| `state_graph.py` | Graf przejsc maszyny stanow palnika: dla kazdego stanu S (0..10) i flagi k (obj+0x1c6..0x1f0) wymusza stan S + flage=1, |  |  |
| `static_access.py` | statyczny tracker dostępów v2 (CFG, IT, tbb) → acc/calls |  |  |
| `static_this.py` | ustala „this” funkcji (planista + propagacja) → docs/static_param_access.json |  |  |
| `structmap.py` | Mapa pol struktury na parametry: python3 tools/structmap.py <id_param_hex> <offset_pola_hex_tego_param> [od] [do] |  |  |
| `sweep_probe.py` | Runda 67: tryb kominiarza 0x3750 – zachowanie zadanej, mocy, pomp, czas trwania (pole 0x20021108). |  |  |
| `symexec.py` | Mini-interpreter liniowy (z podazaniem za bezwarunkowym b) do odczytu argumentow wywolan. |  |  |
| `tekstyUI.py` | Wyciaga tablice tekstow UI (TouchGFX): 8 jezykow x 495 tekstow, tablica wskaznikow @0x080697B8 (UTF-16LE). Zapis docs/TEKSTY_UI.tsv |  |  |
| `test_outputs.py` | Testy wyjsc serwisowe: ustaw parametr testu i obserwuj wyjscia. Palnik wylaczony (Boiler on/off=0). |  |  |
| `timer_probe.py` | Czasy przejsc stanow palnika (s) w zaleznosci od parametru: argv = PID_dec wartosc [PID_dec wartosc ...]. Zadanie 10655=1 trzymane, plomien 3000. |  |  |
| `tpdo_inject.py` | Wstrzykiwanie symulowanych TPDO/heartbeat modulow i obserwacja RPDO (4 procesy). |  |  |
| `tx_callers.py` | emulacja: hook CanSend, LR i lancuch stosu per COB-ID -> docs/flow/tx_callers.json, tx_chains.json |  |  |
| `tx_chains_tests.py` | emulacja: wymuszenie kazdego wyjscia testowego (=2) i rejestracja zmienionej ramki TX oraz nadawcy |  |  |
| `tx_profile.py` | Profil okresowych ramek TX panelu: symulacja EstymaTask przez N ms; wynik docs/tx_profile.md |  |  |
| `tx_profile2.py` | Profil okresowych ramek TX panelu PRZY OBECNOSCI modulow (heartbeat + TPDO1-4 ze wszystkich |  |  |
| `tx_taint2.py` | emulacja (fork): skazenie roznicowe wejscie (TPDO/SDO) -> ramki TX w scenariuszu pracujacego kotla pellet (stan 5) -> docs/flow/tx_taint2_*.json |  |  |
| `variant_map.py` | mapa wejść i wyjść dla wariantów 0x3500/0x3502/0x350B ustawionych przy starcie (r.99) |  |  |
| `verify_crc.py` | Weryfikacja trailera: STM32 HW CRC (poly 0x04C11DB7, init 0xFFFFFFFF, slowa LE, bez odbicia) |  |  |
| `verify_dyn.py` | sprawdza progi, czasy i warunki z PSEUDOKOD w emulatorze (po 3 procesy, ok. 9 min całość; z nazwą testu szybciej) |  |  |
| `verify_dyn2.py` | druga część: mieszacze, bufor, solar, kaskada, drewno (dopisuje wyniki do tego samego raportu, ok. 6 min) |  |  |
| `verify_dyn3.py` | trzecia część: ramki CAN, kocioł podrzędny, rzadkie alarmy, harmonogramy, czyszczenie, magazyn (ok. 4 min) |  |  |
| `verify_dyn4.py` | czwarta część (r.99): warianty modułów od startu, 0x57, Wi-Fi, bramka nadawania, korekta pokojowa, alarmy 1/36/201/250, cisza rusztu (ok. 3,5 min) |  |  |
| `vt_probe.py` | odczyt vtable obiektu palnika (BO+0/4/8) |  |  |
| `wyciagnij_bitmapy.py` | Eksport bitmap TouchGFX z FW2213TK: tablica BitmapData @0x08064450 (188 wpisow x 20 B): |  |  |
| `wyciagnij_fonty.py` | Eksport fontow TouchGFX (ConstFont) z FW2213TK. |  |  |
| `xref_find.py` | Generyczny skan: wszystkie bl/blx do podanych adresow docelowych, z adresem wywolania |  |  |

### `tools/ghidra/`
| plik | adnotacja | tworzy/czyta | cytowany w |
|---|---|---|---|
| `ApplyNames.py` | -*- coding: utf-8 -*- |  |  |
| `README.md` | Dekompilacja w Ghidrze (headless) |  |  |
| `Seed2.py` | -*- coding: utf-8 -*- |  |  |
| `SeedAndDecompile.py` | -*- coding: utf-8 -*- |  |  |
| `seeds.txt` | adresy startowe funkcji dla skryptów Ghidry |  |  |

### `zasoby/`
| plik | adnotacja | tworzy/czyta | cytowany w |
|---|---|---|---|
| `arkusz_bitmap.png` | arkusz poglądowy wszystkich bitmap |  |  |
| `bitmapy.tsv` | wynik `ekrany_doc.py`: Scala /tmp/cr/ekr_*.json (tools/ekrany_zasoby.py) -> docs/ekrany_zasoby.json, docs/EKRANY_ZASOBY.md, zasoby/ekrany/*.png — 189 wierszy; kolumny: id	data	extra	szer	wys	alfa	piksele_B	wspolne_z | ekrany_doc.py, wyciagnij_bitmapy.py | docs/MAPA_SYSTEMU.md |
| `fonty.tsv` | wynik `wyciagnij_fonty.py`: Eksport fontow TouchGFX (ConstFont) z FW2213TK. — 483 wierszy; kolumny: font	unicode	znak	szer	wys	top	left	advance	offset	bajty | wyciagnij_fonty.py | docs/MAPA_SYSTEMU.md |

### `zasoby/bitmapy/`
| plik | adnotacja | tworzy/czyta | cytowany w |
|---|---|---|---|
| `zasoby/bitmapy/` (188 plików) | bitmapy wyciągnięte z firmware (PNG), opis i wyzwalacze: `docs/EKRANY_ZASOBY.md`, `docs/bitmapy_*.json` | | |

### `zasoby/ekrany/`
| plik | adnotacja | tworzy/czyta | cytowany w |
|---|---|---|---|
| `zasoby/ekrany/` (21 plików) | wyrenderowane ekrany GUI (PNG) – `docs/KATALOG_EKRANOW.md` | | |

### `zasoby/fonty/`
| plik | adnotacja | tworzy/czyta | cytowany w |
|---|---|---|---|
| `zasoby/fonty/` (6 plików) | fonty TouchGFX wyciągnięte z firmware | | |

## 3. Graphify (graf kodu)

- Instalacja (kontener jest ulotny): `pip install graphifyy` (oficjalne repo: github.com/Graphify-Labs/graphify).
- Odświeżenie grafu bez LLM: `graphify update . && graphify cluster-only . --no-label` (z katalogu repo; wykluczenia `.graphifyignore`).
- Zakres: `tools/*.py`, `esp32/`, **dekompilacja `docs/dekompilacja/FW2213TK_ghidra.c`** (graf wywołań firmware) i nagłówki `.md`. Ekstrakcja semantyczna dokumentów (LLM) **wyłączona** – wymagałaby wysłania danych do zewnętrznego API; zastępuje ją ten TOC.
- Zapytania: `graphify def NAZWA`, `callers NAZWA`, `callees NAZWA`, `chain A B`, `outline PLIK`, `query "pytanie"`, `god-nodes`; raport: `graphify-out/GRAPH_REPORT.md`.
- W repo: `graphify-out/graph.json`, `GRAPH_REPORT.md`, `manifest.json`; `graph.html` i cache – lokalnie (ignorowane).

