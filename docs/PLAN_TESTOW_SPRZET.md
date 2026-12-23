# Plan testów na sprzęcie (realny kocioł + moduły CAN)

Cel: zamknąć wszystko, czego nie rozstrzygnęły kod i emulacja (`MACIERZ_POKRYCIA.md` §5, oznaczenia [Ś]/[N] w `PSEUDOKOD_STEROWNIKA.md`, `PROTOKOL_CAN.md`, `FLOW_GRAF.md`). Zasada stała: **najpierw wyłącznie podsłuch, dopiero potem jakakolwiek ramka TX; żadnych zapisów do pracującego kotła bez zgody** (HA/TeklaPellet = tylko odczyt). Ten plik to dokumentacja – nie budujemy softu zamiennika.

## 0. Wymagania i decyzje (do ustalenia z Tobą)

| # | Pozycja | Uwagi |
|---|---|---|
| D1 | **Adapter CAN** z trybem *listen-only* i zapisem znaczników czasu (µs), 125 kbit/s, ramki 11-bit | USB-CAN (np. klasy CANable/Innomaker), alternatywnie ESP32 w trybie *listen-only*. **Odpowiedź potrzebna: który masz/kupujesz.** Bez adaptera zostają tylko testy z HA (odczyt parametrów). |
| D2 | Miejsce wpięcia | równolegle do magistrali panel↔moduły (złącze panelu lub dowolny moduł); **bez dodatkowej terminacji 120 Ω**, o ile podsłuch nie jest na końcu linii |
| D3 | Izolacja galwaniczna adaptera | zalecana (kocioł ma zasilanie sieciowe, pompy, mieszacze) |
| D4 | Oscyloskop / analizator logiczny (opcjonalnie) | tylko dla pozycji z oznaczeniem **[GPIO]** (PWM dmuchawy, Hall) |
| D5 | Dziennik | każdy przebieg: plik `.log` z adaptera + opis (czas, stan palnika, config) → `docs/podsluch/` (bez sekretów) |

**Bezpieczeństwo:** ogranicznik STB/termostat bezpieczeństwa i oryginalny panel pozostają w układzie. Na magistrali może być tylko **jeden master węzła 4**: nigdy nie wysyłać ramek z ID panelu (`0x704`, `0x2xx..0x5xx` RPDO, `0x6xx` SDO), dopóki oryginalny panel jest podłączony. Testy aktywne (faza C) – tylko na stole albo z odłączonym oryginałem i kotłem w stanie 0.

## Faza A – podsłuch pasywny (oryginalny panel steruje, my tylko słuchamy)

| ID | Cel / pytanie | Procedura | Oczekiwane (wg dokumentacji) | Zamyka |
|---|---|---|---|---|
| A1 | Pełna lista ramek i okresów | 30 min nagrania w stanie 0, potem pełny cykl pellet | lista COB-ID zgodna z `PROTOKOL_CAN.md` §5/§9; heartbeat `0x704` co 1 s; łącznie ok. 125 ramek/s (pomiar modułu 12.2026); RPDO do 0x40–0x47 co ~5 s, 0x56 co 2–5 s, lambda `0x250` co ~200 ms | PROTOKOL §5 [N] („pełna lista okresowych ramek”) |
| A2 | Start systemu | nagrać zimny start panelu (zasilanie panelu OFF→ON) | skan SDO `0x601..0x67F` (`40 18 10 02`), potem odczyty `0x2001`; kolejność i odstępy jak w `docs/flow/cascade.json` / `tx_profile*` | kolejność startu [Ś] |
| A3 | **Które sterowanie dmuchawy jest fizycznie użyte** | cykl 7→1→2→5, zapis 0x201 (B2–3 = %·36), 0x556 (PWM·1024/100), 0x356 B0–1 (opóźnienie triaka) | wszystkie trzy obecne w ramkach; **[GPIO]** pomiar PWM/triaka na wyjściu modułu BIG wskaże, które steruje silnikiem | MACIERZ §5 (0x201/0x556/0x356) |
| A4 | Czasy stanów 1/2/7, moc %, dmuchawa | cykl od zimnego startu z podsłuchem + równoległy odczyt parametrów z HA | stan 1: min `0x370C`·60 s; stan 2: `0x2290`·600 tików; stan 7: przy `0x3003` ≠ 0 (kocioł użytkownika: 200) ok. 10 s, przy `0x3003` = 0 ok. 280–380 s z ruchami rusztu (AUDYT A11); dmuchawa 100/30/40/32–34 % (PROTOKOL §9) | przebiegi czasowe vs model |
| A5 | Znaczenie niezmapowanych słów PDO IO BIG (0x56/0x57) | nagrać TPDO 0x2D6/0x3D6/0x4D6/0x1D7… przy zmianach: temperatura kotła, CWU, zewn., podajnik, ciśnienie; skorelować z odczytem z HA | w0 0x2D6 = T kotła, w3 = T zewn., 0x3D6 w0 = CWU, w2 = T podajnika (`FLOW_GRAF` §5c); pozostałe słowa – do opisania | PROTOKOL §3e [N] |
| A6 | Skalowanie NTC (surowe → °C) | zapisać pary (słowo TPDO, odczyt z HA) w zakresie 0–95 °C | zgodne z tablicą firmware (emulator: `raw()`); odchyłki = kalibracja | tabela kalibracji |
| A7 | Bit B6 0x01 w ramce solara `0x445` | nagrać 0x445 przy pracy/postoju solara | stały 1 w emulacji [N] | FLOW §7b |
| A8 | Kierunki mieszaczy A/B (otwieraj/zamykaj) | nagrać mieszacz CO1 przy zimnym/gorącym zasilaniu | A = `0x256 B0 0x04` gdy za zimno, B = `0x08` gdy za gorąco; impuls co 31 s | FLOW §7b (kierunki z emulacji) |
| A9 | Kaskada – ścieżka zwrotna slave | jeśli dostępna kaskada: nagrać SDO `0x600+n` zapisy `0x3004:01` (0x55 / 0x07) i odpowiedzi `0x580+n`, TPDO 0x6F–0x71 | zapisy co 1 s; temperatura slave w `0x200A–0x200C`; licznik `0x351B` start (5678?) | potwierdzenie FLOW §7c (5) na sprzęcie |
| A10 | Zmiana stopnia kaskady w dół | j.w., energia bufora > `0x3516` | stopień −1 po 60·`0x3518` s, gdy także góra bufora > `0x2280` | potwierdzenie FLOW §7c (3) na sprzęcie |

## Faza B – odczyt aktywny przez magistralę (po A, tylko SDO *read*, tylko na kotle w stanie 0 lub przy zgodzie)

| ID | Cel | Procedura | Kryterium | Zamyka |
|---|---|---|---|---|
| B1 | **Rozbieżność odczytu u8 przez SDO** (256+v vs 0..255) | wyjaśnienie wstępne [Ś]: `256+v` było w firmware 2118, kocioł ma teraz 2213; odczytać SDO po kolei kilkanaście parametrów u8 (znanych z HA) i porównać z wartością rzeczywistą | wynik zgodny z HA → emulator ma błąd; niezgodny → cecha firmware | MACIERZ §5 |
| B2 | Zawartość parametrów inicjalizowanych „5678” (liczniki 0x351B/0x351C itd.) | odczyt po zimnym starcie panelu | wartość inna niż 5678 → artefakt emulatora | FLOW §7c (4) [N] |
| B3 | Parametry konfiguracji realnego kotła | skan odczytami SDO parametrów z `parametry.csv`, **z pominięciem `0x3730–0x373B` (Wi-Fi) i `0x2170` (PIN)**; surowy log przed zapisem do repo sprawdzić pod kątem tych indeksów | zgodność z `docs/kociol_real/` | weryfikacja zrzutu |

## Faza C – stół z zamiennikiem (dopiero po A/B; bez oryginalnego panelu; kocioł w stanie 0 lub same moduły na stole)

| ID | Cel | Procedura | Kryterium |
|---|---|---|---|
| C1 | **Heartbeat i obecność panelu** | zamiennik nadaje `0x704` (05) co 1 s; moduł 0x40–0x57 bez heartbeatu panelu? | moduły przechodzą w pracę; alarm 110/115 nie występuje |
| C2 | **Utrata modułu na żywym obiegu** | odłączyć jeden moduł (np. 0x45) na stole z włączonymi wyjściami | alarm 110 po czasie z `ALARMY.md`; wyjścia fail-safe |
| C3 | Zachowanie wyjść po zaniku RPDO | przerwać nadawanie RPDO w trakcie | wyjścia gasną po timeoutach modułu (zmierzyć czas) |
| C4 | Wzorcowe wyjścia z testów | wysłać RPDO z `PROTOKOL_CAN.md` §9 (jedna ramka, jedno wyjście), obserwować przekaźniki | zgodność mapy bit→wyjście fizyczne (pompy, mieszacze, ruszt, zapalarka) |
| C5 | Dmuchawa: który kanał rzeczywiście steruje | wysłać 0x201 / 0x556 / 0x356 oddzielnie | zgodnie z wynikiem A3 |
| C6 | Lambda (0x250 / węzeł lambda) | podsłuch + test protokołu sondy | `0x371F` (0,1 % O2) odczytywane poprawnie |
| C7 | Krzywa NTC (r.96: jedna dla wszystkich czujników) | wzorcowy rezystor lub termometr w 3 punktach na wejściu kotła i CWU | `0x2001` i `0x2110` zgodne z `ntc2_cal.json` ±1 °C |
| C8 | Potwierdzanie alarmów | wywołać i usunąć alarm 2 (symulator czujnika), potem potwierdzić na panelu | kocioł stoi do potwierdzenia, potem wraca |
| C9 | Pompa kotła przy buforze | `0x299E` = 2, bufor zimny, kocioł rozgrzewać od 40 °C | pompa kotła rusza dopiero od 45 °C i dołu + 5 °C; bit 0x10 bez zmian; powtórzyć przy `0x299E` = 0 z wyłączonym palnikiem |
| C10 | Drewno: start i wypalenie | typ 1, żądanie ciepła, potem `0x3001` | bez `0x3001` nic; po nim stan 1; ponowne `0x3001` zatrzymuje |

## Próba osobna – ustępowanie oryginalnego panelu (E1)
**Świadomy wyjątek od zakazu nadawania ID panelu. Tylko na stole: oryginalny panel z zasilaczem i adapterem CAN, bez kotła i bez modułów wykonawczych na magistrali.**

| ID | Cel | Procedura | Oczekiwane | Zamyka |
|---|---|---|---|---|
| E1 | Milknięcie oryginalnego panelu | nadać raz 0x240 (same zera, DLC 4) i nasłuchiwać | panel przestaje nadawać 0x2xx–0x5xx, 0x584, 0x704 i wraca po 10 s | PROTOKOL_CAN §4 (bramka) |
| E2 | Styk STB | zewrzeć i rozewrzeć wejście STB modułu IO BIG, podsłuchać 0x1D6 | bit 0 bajtu 0 = 1 w stanie awaryjnym (rozwarcie czy zwarcie: do ustalenia) | PROTOKOL_CAN §3 [N] |

## Faza D – pełny cykl zamknięty (po C, nadzór człowieka, STB sprawny)

| ID | Cel | Kryterium |
|---|---|---|
| D1 | Zimny start pellet → modulacja z regulatorem zgodnym z `SPECYFIKACJA_ZAMIENNIKA.md` | czasy stanów zgodne z A4 ±10 % |
| D2 | Regulator lambda (`0x3605`) | cel O2 wg krzywej 12→8 %, korekta ±15 w granicach |
| D3 | Ucieczka płomienia / brak paliwa / alarmy 4, 6, 7, 140, 201 | alarm i przejście do 10/6 zgodne z `ALARMY.md` |
| D4 | Mieszacze i solar, kaskada na realnym układzie | zgodnie z FLOW §7b/§7c |

## Kolejność i kryteria przejścia
A (min. A1–A5) → B → C → D. Przejście dalej tylko po zapisaniu wyników w dokumentacji (zmiana [Ś]/[N] → [W kocioł]) i zgodzie użytkownika. Najpierw wszystkie testy, które **nie wymagają zapisu** (A, B); C i D dopiero na wyraźne polecenie.

## Co mogę zrobić bez sprzętu przed testami (przygotowanie)
1. Gotowe szablony logów i tabel porównawczych (pliki `docs/podsluch/*.md` do wypełnienia).
2. Wzorcowe przebiegi z emulacji do porównania z nagraniem (okresy ramek, kolejność startu).
3. Skrypt porównawczy log CAN ↔ emulacja (narzędzie analityczne, **nie** soft zamiennika) – tylko jeśli się zgodzisz.
