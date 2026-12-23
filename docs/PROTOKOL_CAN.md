# Protokół CAN panelu igneoTOUCH (FW2213TK) — wyniki RE

Pewność: **[W]** zweryfikowane w emulatorze/kodzie, **[Ś]** spójne poszlaki, **[N]** hipoteza/niedomknięte.
Metoda: statyczna analiza + emulacja Unicorn (`tools/emu.py`, `boot.py`): firmware uruchamiany od Reset do startu schedulera (RAM zainicjalizowany), ramki wstrzykiwane do dyspozytora odbioru `0x08073B80`, wysyłane przechwytywane na `CanSend 0x0807E59C`.

## 1. Warstwa fizyczna / łącza
- Jedyny kontroler CAN w użyciu: **CAN2** (0x40006800), ramki **11-bit (StdId)**, DLC do 8. Filtry CAN2: banki 14, 15–27 [W]. CAN1 nie jest inicjalizowany [Ś]. Brak użycia USART/UART w kodzie (literały baz peryferiów nie występują) [Ś] — cała komunikacja (moduły, WiFi/GSM „VIDE NET”, radio) idzie po CAN.
- Prędkość: **125 kbit/s** (prescaler 36, BS1=5tq, BS2=4tq, 10 tq/bit, przy APB1=45 MHz). Zgodne z dokumentacją producenta wg użytkownika (z pamięci) oraz z obliczeniem z firmware (które zakłada HSE=8 MHz) [W — dwa niezależne źródła; zalecane i tak potwierdzenie podsłuchem przed pierwszym nadawaniem].
- RX: ISR `CAN2_RX0` (0x0807F9F8) → kolejka FreeRTOS 100×20 B → `CanRxTask` (0x0807E94C) → dyspozytor `0x08073B80` (ramka przekazywana wartością: `{u16 id; u8 dlc; u8 data[8]}`) wywołuje po kolei 35 handlerów obiektów-urządzeń [W].
- TX: `CanSend 0x0807E59C` → kolejka → `CanTxTask` (0x080754A8) → `CAN_Transmit`, retry gdy brak skrzynki [W]. Bramka: wysyła tylko gdy `[obj 0x2002466C+9]==0 && [+0xA]==1` albo gdy ID==0x604 [W] (tryb „panel zdalny/podrzędny” blokuje własny TX).

## 2. Panel jako serwer SDO (węzeł 4) — **kluczowe dla ESP32** [W]
Panel ma rejestr 660-pozycyjny (0x294) parametrów, dostępny jak słownik obiektów CANopen. Obiekt serwera: `0x200114C0`, node-ID = 4.

Żądanie: ID **0x604**, DLC 8. Odpowiedź: ID **0x584**.

| Operacja | Żądanie (data0..7) | Odpowiedź |
|---|---|---|
| Odczyt | `40 idxL idxH 01 00 00 00 00` | `42 idxL idxH 01 v0 v1 v2 v3` (wartość LE, zawsze 4 B „expedited”, także dla u8/u16) |
| Odczyt nieistn. ID | j.w. | `80 idxL idxH 01 00 00 02 06` (abort 0x06020000) |
| Zapis | `2B/23/2F idxL idxH 01 v0 v1 v2 v3` (rozmiar ignorowany; liczy się typ z rejestru) | `60 idxL idxH 01 ..` = OK |
| Zapis odrzucony | j.w. | `80 idx.. + kod`: wartość za wysoka `0x06090031`, za niska `0x06090032`; inne odmowy (RO, zły typ, nieznany ID) → cmd `80` z nieokreślonymi bajtami 4–7 (śmieci ze stosu) — **traktować każde `80` jako błąd** |
| Subindeks ≠1 | | abort `0x06010002` (sub<7) lub `0x06090011` |

- **Indeks = ID parametru** (`docs/parametry.csv`, `docs/PARAMETRY.md`): np. `0x2001` temp. kotła [0,1 °C, s16, RO], `0x2003` zadana ręczna [°C, 60–80], `0x2005` kocioł on/off [0/1], `0x2207` min. temp. pompy.
- **Prawa zapisu:** słowo flag wpisu: bit0=1 → zapis przez sieć dozwolony (403 z 655 parametrów), 0 → tylko odczyt [W].
- **Typy** (słowo typu wpisu): 1=u8, 2=u16, 3=u32, 4=s16, 5=s32. Walidacja zakresu min/max z rejestru przy zapisie [W]. Typ 6 (np. tekst/blob) w odczycie jest pomijany [Ś].
- Wszystkie 655 odczytów w emulatorze zwróciły `42` (OK) – wynik w `docs/sdo_scan.csv`.
- **Publikacja zmian (push):** panel sam wysyła zmienione parametry jako niezamawiane `0x584` z cmd `0x42` (do 6 ramek na tick; cache poprzedniej wartości; pierwszy pełny przebieg tylko buduje cache); okresowo pełny resync przez `0x212A6` [Ś]. Pomijane są ID 0x2165, 0x3726, 0x2311–0x2314 (znaczniki czasu/„time since last rec.”).
- Panel odbiera też własne żądania do węzłów podrzędnych: SLAVE n odpytywani ID `0x604+n` (odczyt `0x2001`, zapis zadanej `0x3004`, §4).

## 3. Ramki odbierane przez panel (fuzz 0x000–0x7FF, `docs/rx_fuzz.json`) [W: reakcja; Ś: znaczenie]
Schemat: moduł → panel „TPDO” `0x180/0x280/0x380/0x480 + node`, panel → moduł „RPDO” `0x200/0x300/0x400/0x500 + node`.

| Klasa (handler) | Node (hex) | COB-ID odbierane | Uwagi |
|---|---|---|---|
| CAN IO 0–7 (`0x801E2D2`) | 0x40–0x47 | 0x1C0..0x1C7 (TPDO1), 0x2C0.., 0x3C0.., 0x4C0.. | TPDO1: bit0→stan, bajt 4→ temp (przel. NTC), bajty 9–10→wersja SW; TPDO2–4: 4×u16 wejść analogowych |
| Czujniki radiowe temp. (`0x801F0D0`) | 0x48 (zewn.), 0x49–0x4C (pokój CH1–4) | 0x1C8..0x1CC | **B1–2 = temperatura 0,1 °C (ważna, gdy B7 = 0), B3–4 = bateria [mV], B5 = siła sygnału (s8) [Ś], B6 = wersja (młodsze/starsze 4 bity)** [W emulacja r.98]. **Poprawione** (dawniej błędnie „CAN IO MINI”) — patrz §3c [W] |
| Moduł lambda (`0x8073E10`) | 0x50 | 0x1D0, 0x2D0 | tlen %: u16/10 |
| Airflowmeter 1/2 (`0x8073F30`) | 0x54, 0x55 | 0x1D4/0x2D4, 0x1D5/0x2D5 | przepływ powietrza spalania: w3 → 0x371A / 0x371E; 0x54 w0 → wersja SW — §3d [W] |
| CAN IO BIG (`0x801E2D2`) | 0x56 (+0x57) | 0x1D6/0x2D6/0x3D6/0x4D6, 0x1D7/0x2D7 | **0x1D6 B0 bit 0 = wejście STB: 1 → alarm 5** [W emulacja r.98]; czy 1 to styk rozwarty, czy zwarty: [N], próba E2 |
| **Moduł Wi-Fi VIDE NET WIFI** (`0x8074008`) | 0x5B | 0x1DB, 0x2DB | stan modułu → `0x373C..0x3746`: 0x1DB: B0 (7 bitów) → 0x373C, B1 po 2 bity → 0x373D, 0x3746, 0x3744, 0x3745; 0x2DB: B0 po 4 bity → 0x3742, 0x3743, B1–4 → 0x373F, B5–7 → 0x3740; po 30 s ciszy zerowane poza 0x3742/0x3743 [W emulacja r.99]. Logika kotła ich nie czyta, nazw brak: znaczenie zna tylko moduł. Wcześniej błędnie „Radio gateway” (runda 94) |
| Radio gateway (`0x8073FBA`, `0x801F0D0`) | 8 | 0x188, 0x288 | wersja programu bramki → `0x366A`/`0x366B`; 0x288 = bajt stanu czujnika radiowego o węźle z bajtu 1 |
| VIDE ROOM 1–4 (`0x801FEB4`) | 0x64–0x67 | 0x1E4..0x1E7 | 6 B: stan pokoju |
| SLAVE 1–3 (`0x807369E`) | 0x6F, 0x70, 0x71 | 0x1EF, 0x1F0, 0x1F1 | w0 = surowy NTC → 0x200A/0x200B/0x200C, tylko zapasowo; główne źródło to SDO 0x585–0x587 — §4 [W emulacja r.98] |
| Handler `0x801DFC6` (dawniej „CAN GATEWAY”) | 0x78, 0x7A–0x7F | 0x1F8, 0x1FA–0x1FF, 0x2F8, 0x2FA–0x2FF | 0x78 = **CAN IO Mini 0** (w0 → Inside temp 0x3640, w3 → wersja); 0x7F TPDO2 w1 → **External fuel storage level sens.** 0x3524; 0x7A–0x7E brak reakcji — §3c [W/N] |
| Heartbeat / obecność | 1..0x7F | 0x701..0x77F (data ignorowane) i 0x581..0x5FF | ustawia flagę „węzeł żyje” w tablicy @0x2001121C [W] |
| Obecność panelu głównego | 0x40–0x57 | 0x240..0x257 | ustawia flagę @0x20024675 [W] |

## 4. Ramki wysyłane przez panel – pełna lista (runda 98) [W emulacja]
Kompletność: jedyna funkcja nadawcza `0x0807E59C` jest wskazana w jednej tablicy metod (obiekt `0x20008D60`); a kolejka nadawcza `0x200244EC` ma w kodzie tylko tego jednego nadawcę. Wszystkie obiekty trzymające wskaźnik do nadajnika wyliczono z RAM: odpowiadają wierszom poniżej, a dwa trzymają go bez użycia w pomiarze 40 s: moduł Wi-Fi (`0x20024528`) i kaskada (`0x080204A4`, nie czyta tego pola; rozkazy idą przez obiekty podrzędnych). Pomiar: `tools/verify_dyn3.py` (testy `ramki_*`, `ramka_zmiana_*`, `bramka_nadawania`, `slave_ramki`).

**Bramka nadawania** (`0x0807E5E2`, obiekt `0x2002466C`):
- po włączeniu panel milczy ok. 3 s (33 tiki), potem nadaje;
- gdy usłyszy **jakąkolwiek ramkę o ID 0x240–0x257** (czyli rozkazy innego panelu), przestaje nadawać wszystko poza ID `0x604` i wraca po **10 s** od ostatniej takiej ramki. Wynika z tego, że zamiennik i oryginalny panel nie mogą sterować jednocześnie: panel ustąpi. Potwierdzone wykonaniem prawdziwego kodu `CanSend` w emulatorze: po ramce 0x240 przez 9 s nic nie trafia do kolejki, nadawanie wraca po 10 s [W emulacja r.99]; próba na magistrali: E1.

**Tryb nadawania:** ramki wyjść idą okresowo, a przy zmianie zawartości natychmiast (w następnym tiku 100 ms); zmiana zeruje licznik okresu. Zestaw ID nie zależy od konfiguracji ani od obecności modułów: panel nadaje także do modułów, których nie ma.

| COB-ID | Adresat | DLC | Okres | Przy zmianie | Zawartość |
|---|---|---|---|---|---|
| 0x240–0x247 | CAN IO 0–7, RPDO1 | 4 | 5,0 s | tak | wyjścia cyfrowe, bity w §7c |
| 0x340–0x347 | CAN IO 0–7, RPDO2 | 8 | 5,1 s | tak | §7c (0x340 B2 0x01 pompa CO3) |
| 0x440–0x447 | CAN IO 0–7, RPDO3 | 8 | 5,2 s | tak | §7c; **0x445 B6 = 0x01 stale od 3. sekundy** (drugi bit kanału pompy solarnej, znaczenie [N]) |
| 0x540–0x547 | CAN IO 0–7, RPDO4 | 8 | 5,3 s | tak | zera; wyjątek **0x546 B0–1 = `21 42` stale** (typy wejść modułu 6: B0 0x20/0x21, B1 0x42; `0x0801EA64`) |
| 0x256 | CAN IO BIG, RPDO1 | 4 | 5,0 s | tak | B0, B1 wyjścia (§7c); **B2 0x20 = 1 stale od 3. sekundy** (drugi bit kanału pompy kotła, ustawia `0x08068A68`; znaczenie [N], zamiennik ma go wysyłać; bezwarunkowo, także przy STB, przegrzaniu, wyłączonym kotle i teście pompy) |
| 0x356 | CAN IO BIG, RPDO2 | 8 | 5,1 s | tak | B0–1 triak dmuchawy, B2 0x01 podajnik palnika |
| 0x456 | CAN IO BIG, RPDO3 | 8 | 5,2 s | tak | B0 0x01 podajnik zasobnika, B2–3 wentylator spalin |
| 0x556 | CAN IO BIG, RPDO4 | 8 | 5,3 s | tak | B0–1 PWM dmuchawy %·1024/100 |
| 0x278, 0x27A–0x27F | CAN IO Mini 0, 2–7, RPDO1 | 8 | 5,0 s | tak | §7c (czyszczenie, cyrkulacja, magazyn, mieszacz powrotu) |
| 0x378, 0x37A–0x37F | CAN IO Mini 0, 2–7, RPDO2 | 8 | 5,1 s | tak | zera |
| 0x201 | węzeł 1, sterownik wentylatora | 8 | 1,0 s | tak | B2–3 = moc dmuchawy %·36 (§5d) |
| 0x250 | moduł lambda | 8 | 0,2 s | nie | B0 bit 0 = sonda potrzebna: 1 w stanach palnika 1, 2, 5, 6, 7, 8; wraca do 0 po 3600 tikach poza nimi (`0x0802649C`) [W kod] |
| 0x254, 0x255 | przepływomierze 1, 2 | 8 | 1,0 s | nie | B0 = 01 stale |
| 0x26F–0x271 | podrzędne 1–3 | 8 | 1,0 s | nie | B0 = 1 „grzej”: ON gdy T podrzędnego < zadana − 5 °C, OFF gdy ≥ zadana; brak danych lub komenda 7 → 0 |
| 0x605–0x607 | podrzędne 1–3, SDO | 8 | 1,0 s | nie | odczyt `40 01 20 01` (temperatura 0x2001), 0,2 s wcześniej zapis `20 04 30 01 ZZ 00 00 00` (0x3004 = zadana °C, 7 = stop) |
| 0x601–0x67F | skaner węzłów, SDO | 8 | 1 ramka na tik, każdy węzeł co 12,8 s | nie | `40 18 10 02` (odczyt 0x1018:02); start ok. 25 s po włączeniu |
| 0x604 | inny panel, SDO | 8 | tylko w trybie odtwarzania ustawień | – | `40 idxL idxH 01`: kopiowanie parametrów z drugiego panelu (`0x080729FC`) [W kod] |
| 0x584 | wszyscy | 8 | zmienione parametry od razu, reszta po kolei; ok. 4 ramki/s w spoczynku | tak | `42 idxL idxH 01 v0..v3` (§2) |
| 0x584 | pytający | 8 | tylko na zapytanie SDO `0x604` | – | odpowiedzi serwera SDO (obiekt `0x200114C0`, wysyłka `0x080200C0`), format w §2 |
| 0x704 | wszyscy | 1 | 1,0 s | nie | heartbeat `05` |

NMT ani SYNC panel nie wysyła (§6a-bis). Ramek konfiguracyjnych przy pojawieniu się modułu nie ma.

**Panel jako kocioł podrzędny** [W emulacja r.98]: węzeł i ramki się nie zmieniają (dalej węzeł 4). Rozkaz to zapis `0x3004`: wartość ≥ 8 = zadana w °C (obcinana do 60–80), działa 30 s od ostatniego zapisu; **zapis 7 nie zatrzymuje od razu**, kocioł staje dopiero po tych 30 s. Zadana trafia do kotła jak zwykły odbiornik, więc działa w programie 2, a w 0 tylko w godzinach harmonogramu kotła (w ręcznym 1 i 3 nie). Jak adresy 5–7 podrzędnych mają się do stałego węzła 4: [N], do sprawdzenia przy realnej kaskadzie.

**Temperatura podrzędnego w masterze:** odpowiedź 0x585–0x587 na odczyt 0x2001 (0,1 °C); zapasowo po 10 s bez SDO 0x1EF–0x1F1 w0 = **surowy odczyt NTC**, a gdy i jego nie było, `0x200A` = 19990.

## 5. Wnioski dla zdalnego sterowania (ESP32)
1. Dołączyć ESP32 (TWAI + transceiver) do magistrali CAN2 panelu, 125 kbit/s [W].
2. Działać jako klient SDO wobec węzła 4: odczyt `40…`, zapis `23…` (patrz §2) — lista parametrów w `docs/PARAMETRY.md`. Nasłuchiwać niezamawianych `0x584/0x42` jako powiadomień zmian.
3. Zapis wpływa na rejestr panelu (zweryfikowane w emulatorze: np. 0x2003 0x41→0x46); skutek fizyczny zależy od logiki panelu.
4. **Nie wysyłać** ramek z ID zajętymi przez moduły (0x240–0x257, 0x600+).

## 5b. Okresowe TX panelu
Pierwszy pomiar (`docs/tx_profile.md`, `docs/tx_profile2.md`) zastąpiony pełną tabelą w §4. Sprostowanie: podrzędne odpytywane są co 1,0 s, nie co 0,8 s.

## 6. Do zrobienia (otwarte)
- ~~Układ dla innych modułów (`0x3500`, `0x3502`, `0x350B`)~~ – zamknięte: `WARIANTY_MODULOW.md` (runda 99).
- ~~Okresowe TX panelu~~ – zamknięte, §4 (runda 98).
- ~~Pełne mapowanie bajtów TPDO → parametry~~ – zamknięte: §3e, §9b, `WARIANTY_MODULOW.md`.
- Weryfikacja na prawdziwej magistrali (sniffer) — **wszystko wyżej pochodzi z emulacji i kodu, nie z pomiaru na sprzęcie**.

## 6a. Rozstrzygnięcie: logika sterowania jest w panelu, CAN IO BIG to "dumb I/O" [Ś]

Odpowiedź na pytanie z §6 ("czy logika sterowania kotłem jest w panelu, czy w CAN IO BIG") —
wynika już wprost z §7/§8: gdy panel ustawia **test wyjścia** przez SDO (np. `Boiler pump test`
0x2286, `CH mixer test` 0x214A), zmienia się **natychmiast i bezpośrednio** konkretny bit w
RPDO `0x256` wysyłanym DO modułu CAN IO BIG — moduł nie podejmuje żadnej decyzji, tylko
odwzorowuje bit z ramki na przekaźnik/wyjście fizyczne. Podobnie w §8: realne dane z TPDO
(temperatury) powodują, że **panel** przelicza logikę (krzywa grzewcza, histereza, stan palnika
w `boiler_main_tick`/`ch_circuit_control`, wszystko już opisane w tym repozytorium) i dopiero
**wynik** tej logiki wysyła jako bity RPDO do modułu. CAN IO BIG nigdy nie inicjuje zmiany stanu
sam z siebie w żadnym z przechwyconych przebiegów.

**Wniosek dla zastąpienia panelu**: to nie jest "tylko master CAN" — cała logika sterowania
(krzywe grzewcze, histerezy, stan palnika, harmonogramy, alarmy, kaskada) **musi** zostać
odtworzona w zastępczym urządzeniu; CAN IO BIG/CAN IO/VideRoom pozostają czystymi modułami I/O
i można je zostawić bez zmian, komunikując się z nimi dokładnie tymi samymi RPDO/TPDO co panel
(opisanymi w §3/§4/§7/§8/§9). To jest spójne z resztą tego repo (`docs/LOGIKA_PALNIKA.md`,
`docs/MAPA_SYSTEMU.md`) — wszystkie opisane tam automaty stanów i regulatory działają **w
obrazie panelu**, nie w modułach zewnętrznych.

## 7. Mapa wyjść CAN IO BIG (eksperyment emulacyjny, pewność: NISKA–ŚREDNIA)

Metoda: `tools/io_map_par.py` (4 procesy) – po bootcie emulatora i 8000 tickach EstymaTask zapis parametru testowego przez SDO (0x604), potem 12000 ticków; porównanie zbiorów payloadów RPDO z przebiegiem kontrolnym. Surowe dane: `docs/io_map_raw.json`.

| Test (param) | RPDO | Zmiana (kontrola → test) |
|---|---|---|
| Boiler pump test (0x2286) | 0x256 | `22 08 20` → `02 08 20` (bit 0x20 bajt0 zgaszony) |
| CH pump test (0x229D) | 0x256 | `22 08 20` → `20 08 20` (bit 0x02 zgaszony) |
| CH mixer test (0x214A) | 0x256 | `22 08 20` → `2a 08 20` (bit 0x08 ustawiony) |
| Boiler return mixer test (0x216D) | 0x245 i 0x27D | bajt0 `00` → `04` |

Wnioski: bajt0 RPDO 0x256 niesie wyjścia przekaźnikowe (pompy/mieszacz), polaryzacja pomp odwrotna (stan bazowy 0x22 = pompy „włączone" w idle emulatora – do weryfikacji na sprzęcie). Pozostałe testy (zapalarka, dmuchawa, podajniki, wentylator spalin, ruszt, itd.) nie zmieniły żadnego RPDO w warunkach emulacji bez modułów/czujników – wymagają stanu kotła (temperatury z TPDO). Wszystko wyłącznie z emulacji, niezweryfikowane na sprzęcie.

## 8. Wstrzykiwanie symulowanych TPDO (`tools/tpdo_inject.py`, surowe: `docs/tpdo_inject_raw.json`) [emulacja, pewność niska–średnia]
4 przebiegi równolegle: (0) bez wejść, (1) tylko heartbeat 0x740–0x757, (2) heartbeat + TPDO1–4 (0x180/280/380/480+node, 4×u16 = wartość) dla węzłów 0x40–0x57.
- Sam heartbeat nie zmienia żadnych RPDO – panel potrzebuje danych TPDO.
- Wartości 2500 w TPDO: parametr 0x2001 (temp. kotła?) = 281; wartości 300: 0x2001 = 1150 → odwrotna zależność (typowa dla przeliczenia NTC z surowego ADC) [Ś]. Zmieniają się: 0x201 (`00 00 10 0e` → `00 00 08 07`), 0x245/0x27D bajt0 = 02, 0x250 = 01, 0x256 bajt0 gaśnie, 0x356/0x456 niosą u16 LE (`cf 02`=719, `d9 02`=729 – wyjścia analogowe/PWM?), 0x556 bajt1 04→02.
- Przy wartości 300: 0x256 bajt1 `08`→`0c`, 0x340 bajt2 = 01, 0x440 bajt0 = 01, 0x445 bajt2 = 01 – kolejne wyjścia załączone.
- Wniosek: logika sterowania reaguje na wejścia TPDO; kolejnym krokiem jest ustalenie, który kanał TPDO to która sonda (sweep pojedynczych kanałów).

## 9. Mapa wejść TPDO → parametry (`tools/chan_sweep.py`, `docs/chan_sweep_raw.json`) [emulacja, pewność ŚREDNIA]
Metoda: baza wszystkich słów TPDO = 2500, jedno słowo = 300; diff 655 parametrów (SDO) i RPDO. Ramka 8 B = 4×u16 LE (słowa w0..w3).

| Źródło | Słowo | Parametr |
|---|---|---|
| CAN IO 0 (0x40) TPDO1 (0x1C0) | w0 | 0x3627 Inside temp CAN IO 0 |
| CAN IO 0 (0x40) TPDO1 | w3 | wersja SW: 0x3630 przed kropką / 0x3638 po kropce (196→44 i 9→1: w3 = wersja zakodowana) |
| CAN IO 1 (0x41) TPDO1 (0x1C1) | w0 | 0x3626 Inside temp CAN IO 1 (uwaga: odwrotna numeracja) |
| CAN IO 1 TPDO1 | w3 | wersja SW 0x3631/0x3639 |
| CAN IO BIG (0x56) TPDO1 (0x1D6) | w3 | wersja SW 0x3658/0x3659 |
| CAN IO BIG TPDO2 (0x2D6) | w0 | **0x2001 Boiler temp [dC]** (+ stan palnika 0x2007, pompy 0x2277/0x2299, CH 0x22FD – efekty pochodne) |
| CAN IO BIG TPDO2 | w3 | **0x215F / 0x3721 Outside temperature** |
| CAN IO BIG TPDO3 (0x3D6) | w0 | **0x2110 Hot water 1 measured temperature** |
| CAN IO BIG TPDO3 | w2 | **0x226C Burner feeder temperature [dC]** (zmienia też RPDO 0x250) |
Skalowanie: 2500 → 281, 300 → 1150 (malejące; przeliczenie NTC z surowego ADC, nie liniowe) [Ś]. CAN IO BIG TPDO2 w1/w2, TPDO3 w1/w3, TPDO4 i CAN IO TPDO2–4 – brak reakcji w tym teście (inne kanały lub wartości poza zakresem NTC).

## 9a. Dodatek – niezmapowane słowa TPDO CAN IO/BIG (CAN IO 0/1 TPDO2–4, BIG TPDO1 w0–w2/TPDO4)

Sprawdzono, czy "CH sensor use" (0x22A5...) koduje indeks kanału CAN IO (hipoteza wyjaśniająca
niezmapowane słowa z §9) — **nie**: to zwykła flaga 0/1 ("użyj/nie użyj"), nie indeks. Wiązanie
czujnika pokojowego z konkretnym modułem CAN (VideRoom czy CAN IO) odbywa się przez osobny,
jeszcze nieznaleziony mechanizm (prawdopodobnie przez numer węzła/kanału ustawiany gdzie indziej,
albo sztywno 1:1 per obieg — CH1→VideRoom1 itd., skoro VideRoom ma własne węzły 0x64-0x67 osobne
od CAN IO 0x40+). Pozostałe niezmapowane słowa TPDO (CAN IO 0/1 kanały analogowe 2-4, CAN IO BIG
w0-w2 TPDO1, TPDO4) mogą być zwyczajnie nieużywane przez logikę tego FW (rezerwa/inne warianty
produktu) – test wartością 300 nie dał żadnej reakcji w żadnym z nich. Wątek otwarty, ale niskiego
priorytetu (nie blokuje zastąpienia panelu wg wniosku z §6a – liczy się to, co panel faktycznie
czyta, a to już zmapowane w §9).

## 9b. Dodatek – jak obieg CO wybiera źródło temperatury pokojowej (pewność: Ś)

Rozbiór `ch_circuit_control 0x0806E3C4` w miejscu obsługi `Room temp sensor type` (typ 1/2/5 =
moduł CAN/VideRoom, typ 3 = radiowy, typ 4 = styk termostatu): pole `r8+0x14` (osobne dla
każdego obiegu) to **struktura ze wskaźnikami do kilku możliwych źródeł** – `[r8+0x14+4]` dla
typu 1/2/5 (wywołanie wirtualne, odczyt temp. przez interfejs generyczny), `[r8+0x14+0xc]` dla
typu 3 (radiowy, przez `FUN_0801FF24`), `[r8+0x14+0x10]` dla typu 4 (styk termostatu, odczyt
bitu). **Wniosek**: który fizyczny moduł/węzeł CAN faktycznie karmi dany obieg, jest ustalane
**raz, przy wiązaniu/konfiguracji obiegu** (wypełnienie tych wskaźników), nie przez dodatkowy
parametr wybierany w locie – stąd `CH sensor use` to tylko flaga włącz/wyłącz, a nie indeks
kanału. To wyjaśnia (pośrednio) **dlaczego dodatkowe słowa analogowe TPDO modułów CAN IO (poza
już zmapowanymi w §9) nie reagowały w teście z §9a**: logika obiegu CO czyta temperaturę
pokojową wyłącznie przez ten generyczny wskaźnikowy interfejs (najpewniej spięty z modułem
VideRoom, który ma własne, osobne węzły CAN 0x64-0x67), a nie bezpośrednio z surowych słów
analogowych modułu CAN IO. Miejsce, gdzie te wskaźniki są faktycznie wypełniane (prawdopodobnie
jednorazowo przy starcie/wykryciu modułów), pozostaje niezlokalizowane – kolejny krok, jeśli
temat wiązania modułów okaże się istotny dla ESP32.

## 5c. Dodatek – pełny profil okresowych TX przy obecności symulowanych modułów (`docs/tx_profile2.md`)

Powtórzono profilowanie z §5b, ale tym razem z symulowanym heartbeatem i TPDO1-4 ze **wszystkich**
znanych węzłów (CAN IO 0-7, MINI, Lambda, przepływomierze, BIG, radio gateway, VideRoom 1-4,
SLAVE 1-3, CAN GATEWAY) przez 62 s symulacji. Wynik: `docs/tx_profile2.md` — pełna lista ID z
liczbą wystąpień/okresem/DLC. Potwierdza i uzupełnia §5b o ramki, które wcześniej (bez modułów)
mogły być niewidoczne (np. RPDO do CAN GATEWAY `0x340-0x47f`, `0x578-0x67f`), choć treść tych
ramek jest tu mniej wiarygodna (TPDO ustawione na stałą wartość 500, nie realistyczne profile
fizyczne).

## 7a. Dodatek – ponowny test wyjść fizycznych PRZY OBECNOŚCI realistycznych modułów: negatyw potwierdzony, mocniej

Powtórzono test wyjść testowych (igniter/blower/grate/burner_feeder, §7) z nową zmienną: tym
razem z symulowanym heartbeatem+TPDO ze wszystkich węzłów (nie "pustą" magistralą jak poprzednio)
— sprawdzając hipotezę, że moduł potrzebuje realnych danych wejściowych, by zareagować na
polecenie testu. **Pierwszy przebieg** (cały czas symulacji) pokazał pozorną różnicę dla
`blower` (inny zestaw payloadów `0x356` niż `none`/`igniter`) — ale **drugi przebieg**, patrząc
tylko na stan ustabilizowany (druga połowa przebiegu, po okresie rozruchu), pokazuje **dokładnie
ten sam, pojedynczy payload** dla `0x256`/`0x356`/`0x456` we wszystkich 4 wariantach (none/
blower/grate/burner_feeder) — różnica z pierwszego przebiegu była **szumem startowym**, nie
realnym efektem. **Wniosek: negatyw z §7 jest potwierdzony również przy obecności modułów na
magistrali** — fizyczne wyjścia testowe igniter/blower/grate/podajniki nie zmieniają żadnego
RPDO w tej emulacji w żadnym ze sprawdzonych scenariuszy (puste/pełne moduły, stan pracy/bezczynny,
pełny zakres peryferiów). Wątek pozostaje otwarty wyłącznie jako wymagający Ghidry/sprzętu.

## 3a. Dodatek – potwierdzone numery węzłów SLAVE 1-3 (kaskada) [W]

Dynamicznie potwierdzono (wstrzyknięcie TPDO1 z wartością testową 777 na kolejnych węzłach,
odczyt pełnego rejestru SDO i porównanie): **węzeł 0x6f → `Remote boiler 1 temp` (0x200A/8202)**,
**0x70 → `Remote boiler 2 temp` (0x200B/8203)**, **0x71 → `Remote boiler 3 temp` (0x200C/8204)**.
Zamyka wcześniejszy `[N]` z §3 ("numery węzłów" niepewne) — teraz **[W]**.

## 6a-bis. NMT/SYNC: panel ich nie wysyła [Ś]

W 62 s symulacji (`tx_profile2.md`, z i bez modułów) **najniższy wysłany COB-ID to 0x201** —
panel nigdy nie wysłał ramki z ID < 0x200, czyli ani NMT (0x000), ani SYNC (0x080). Statyczna
próba potwierdzenia (skan `bl`/`blx` do `CanSend 0x0807E59C` z literalnym ID w r1) nie dała
wyniku — prawdopodobnie ID ramki jest budowane w strukturze na stosie dalej niż 8 instrukcji
wstecz od wywołania, poza zasięgiem prostego skanu. Wniosek empiryczny: **ESP32 jako master
CAN nie musi wysyłać NMT/SYNC — panel i moduły działają bez nich** (brak odpowiedzi na ich
nieobecność w całym zaobserwowanym oknie), ale to obserwacja czasowo ograniczona (62 s), nie
dowód negatywny na zawsze.

## 3b. Dodatek – VideRoom: mapowanie bajtów TPDO1 (0x1E4-0x1E7) nieudane, wymaga parowania PIN

Próba zmapowania bajtów 0-4 ramki TPDO1 VideRoom ("6B: stan pokoju") na parametry rejestru:
testowano wartości (200 i bit=1) na każdym bajcie, zarówno bez konfiguracji, jak i po ustawieniu
`Room temp sensor type` (8865/8866/8867/8868, wartości 1/2/5) + `CH sensor use` (8869) dla obiegu
CH1 — **zero reakcji** w żadnym wariancie (poza bajtem 5 = wersja SW, już znana). Również ramki
na COB-ID TPDO2/3 domniemanych (0x2E4/0x3E4) nie wywołały żadnej reakcji (moduł VideRoom
prawdopodobnie wysyła tylko TPDO1, 6 B). Hipoteza: powiązanie konkretnego modułu VideRoom z
obiegiem CO **nie** jest realizowane prostym `Room temp sensor type`=CAN, tylko przez osobny
mechanizm parowania z użyciem `VideRoom PIN` (0x2170/8560, istniejący parametr RO) — moduł i
panel muszą się "sparować" (PIN) zanim dane TPDO zaczną być konsumowane; sama obecność ramki na
właściwym COB-ID nie wystarcza w tej emulacji. Wątek pozostaje otwarty — wymaga znalezienia
funkcji obsługującej parowanie PIN (prawdopodobnie w kodzie ekranu GUI "videROOM", `docs/TEKSTY_UI.tsv`
wpis 179), nie dalszego zgadywania wartości bajtów.

## 3c. Sprostowanie: węzły 0x48-0x4C i 0x78,0x7F to NIE "CAN IO MINI"/"CAN GATEWAY" — to czujniki radiowe i magazyn paliwa [W]

Pełny sweep TPDO1 (4 słowa, test 300 vs baza 2500) dla węzłów z §3 oznaczonych jako "CAN IO MINI"
(0x48-0x4C) i "CAN GATEWAY" (0x78, 0x7A-0x7F) ujawnił, że oryginalne przypisanie nazw handlerów
(z `rx_fuzz.json` — sama reakcja na ID, bez analizy semantycznej) było mylące:

| Węzeł | Rzeczywista funkcja (potwierdzone dynamicznie, w1/w2=napięcie baterii mV, w3=wersja SW) |
|---|---|
| 0x48 | **Outside temp. radio sensor** (czujnik radiowy temp. zewnętrznej) – 0x3724/14116 (napięcie baterii), 0x372B/0x372C (wersja SW) |
| 0x49 | **Room temp. radio sensor CH1** – 0x2309/8969 (napięcie baterii) |
| 0x4A | **Room temp. radio sensor CH2** – 0x230A/8970 |
| 0x4B | **Room temp. radio sensor CH3** – 0x230B/8971 |
| 0x4C | **Room temp. radio sensor CH4** – 0x230C/8972 |
| 0x78 | **CAN IO Mini 0** (zgodne z pierwotną nazwą sekcji, ale pod złym numerem węzła w starej wersji §3) – 0x3640/13888 (Inside temp), 0x3648/0x3650 (wersja SW) |
| 0x7F | **External fuel storage level sens. state** (0x3524/13604) – magazyn paliwa zewnętrznego (dodatkowy, `Additional fuel storage` 0x3525/13605), nie "gateway" |
| 0x7A-0x7E | brak reakcji w teście (puste/nieużywane w tej wersji FW, lub wymagają innej semantyki słów) |

*Sprostowanie r.98: bateria i wersja nie leżą w całych słowach w1–w3; dokładny układ bajtów w §3.*

Te węzły radiowe (0x48-0x4C) komunikują się z gatewayem radiowym `0x8073FBA` (węzeł **8**, runda 94 z §3
— to on fizycznie odbiera radiowo i re-publikuje na CAN pod tymi wirtualnymi ID czujników), co
tłumaczy wcześniejszy kod `ch_circuit_control`: typ czujnika pokojowego **3 = radiowy** woła
`FUN_0801FF24` – teraz wiadomo, że odpowiada to właśnie węzłom 0x49-0x4C (po jednym na obieg CO).
**Tabela w §3 wymaga korekty nazw** (zachowano tu jako dodatek zamiast nadpisywać, żeby było
widać poprzedni błąd) — przyszła rewizja powinna scalić tę poprawkę bezpośrednio w §3.

## 3d. Potwierdzenie: węzły 0x54/0x55 to Airflowmeter 1/2 (przepływomierz powietrza spalania) [W]

Sweep TPDO1: `0x54`→ w0 wersja SW (`Airflowmeter 1 sw. ver.` 0x3666/0x3667), w3 = `Airflowmeter 1
flow` (0x371A/14106); `0x55`→ w3 = `Airflowmeter 2 flow` (0x371E/14110). Potwierdza i precyzuje
wpis "Przepływomierze" z §3 – to mierniki przepływu **powietrza spalania** (nie przepływu solaru,
który najwyraźniej idzie inną ścieżką, niezlokalizowaną w tej rundzie).

## 3e. Węzeł 0x57 = druga połowa CAN IO BIG [W emulacja r.99]
| Ramka | Pole | Znaczenie |
|---|---|---|
| 0x1D7 | w2 | czujnik rezerwy paliwa `0x3607`: raw 100 → 1, 4000 → 0 (zmiana przyjęta po ok. 15 s) |
| 0x1D7 | w3 | ciśnienie `0x3333` |
| 0x1D7 | w0, w1 | w0 kanał bez odbiorcy, w1 nieczytane |
| 0x2D7 | w0 | obroty dmuchawy `0x299C` |
| 0x2D7 | B2 bit 1 | blokada zewnętrzna: 1 → `0x2006` = 0 |
| 0x2D7 | reszta | bez odbiorcy lub nieczytana |

0x3D7 i 0x4D7 panel ignoruje (`0x0801E2D2`). Wcześniejsze „złożone efekty” brały się z zaniku modułu w trakcie próby. `0x3606` „IN17” = 1: czujnik steruje stanem paliwa (1 → zapas = `0x3600`, powrót na 0 → obcięcie do `0x3603`); 0 i 2 bez wpływu.

## 5d. Ramka `0x201` = moc dmuchawy dla węzła 1 (RPDO) [W]

Rozwiązuje `[N]` z §5b („0x201 co 1 s, zawartość `00 00 10 0e`, znaczenie nieznane”).
Łańcuch (dynamicznie: hook na `CanSend` → LR → wywołujący):
- Funkcja rampy dmuchawy `0x080258D8` (znana z `LOGIKA_PALNIKA.md`) wylicza moc dmuchawy w % i
  rozsyła ją do trzech ujść: `[+0x14+8]` → PWM TIM2 (lokalnie, znane), **`[+0x14+0xC]` → obiekt
  `0x200111E0`**, `[+0x14+0x10]` → wartość %·100.
- Obiekt `0x200111E0` ma generyczny setter `0x080280AC` (`+6` = wartość) i wzorzec 3-stanowy
  `0x08028D68` (`+8`: 1 → 0, 2 → 1, inaczej wartość z `+6`), potem metoda wirtualna `+8` =
  `0x0801F246(obj, v)`, która zapisuje **`v·36`** jako u16 LE do bajtów 2–3 ramki i wysyła ją przy
  zmianie; `0x0801F224` dosyła ją co 10 cykli.
- **Ramka `0x201` (DLC 8): bajty 2–3 = moc dmuchawy [%] × 36** (100 % → `10 0E` = 3600,
  50 % → `08 07` = 1800), reszta zera. Węzeł 1 to najpewniej zewnętrzny sterownik wentylatora
  (EC) — panel steruje dmuchawą **równolegle** lokalnym PWM i po CAN.
- Weryfikacja: `Blower test` (0x2283) = 2 → `0x201` stale `00 00 10 0e`, `Burner blower` = 100 %;
  = 1 → stale `00 00 00 00`.

## 7b. Przyczyna wcześniejszych negatywów testów wyjść: wartość 1 = „wymuś WYŁ”, nie „ZAŁ” [W]

Wszystkie 22 parametry `… test` (`parametry.csv`) mają zakres 0–2 i działają w tym samym 3-stanowym
wzorcu co sterowniki pomp/mieszaczy (`0x0806967C`/`0x08069428`) i obiekt dmuchawy powyżej:
**0 = automatyka, 1 = wymuszone WYŁĄCZENIE, 2 = wymuszone ZAŁĄCZENIE**. Skrypty
`outtest_working.py`/`outtest_idle.py`/`outtest_gpio.py`/`outtest_withmods` zapisywały **1**, czyli
wymuszały wyłączenie wyjścia, które w spoczynku i tak było wyłączone — stąd zerowe różnice.
Dodatkowo nie monitorowały ramki `0x201`. Negatywy z §7/§7a i z `ANALIZA_FUNKCJI.md` są więc
**artefaktem metody, nie cechą firmware** — powtórka z wartością 2: `tools/outtest_force_on.py`.

## 7c. MAPA WYJŚĆ FIZYCZNYCH → bity RPDO (test = 2, wymuszone ZAŁ) [W, emulacja]
Mapa dotyczy układu fabrycznego (`0x3500`/`0x3502`/`0x350B` = 0/0/2). Przy innych wartościach pompy, mieszacze i czujniki przechodzą na inne moduły: `WARIANTY_MODULOW.md`.


`tools/outtest_force_on.py`, surowe: `docs/outtest_force_on_raw.json`. Porównanie wszystkich ID TX
w stanie ustalonym z przebiegiem bazowym. Bazowe `0x256` (CAN IO BIG, węzeł 0x56) = `22 08 20`.
Uzupełnione o wcześniejsze testy z wartością 1 (wymuszone WYŁ) z §7.

| Wyjście (param testu) | Ramka (węzeł) | Bajt.bit | Uwagi |
|---|---|---|---|
| Pompa CO1 (0x229D) | 0x256 (BIG) | B0 0x02 | w bazie ZAŁ; test=1 gasi (§7) |
| Mieszacz CO1 (0x214A) | 0x256 | B0 0x04 (=2) / 0x08 (=1) | dwa kierunki: otwieraj/zamykaj |
| Pompa CWU1 (0x2296) | 0x256 | B0 0x10 | |
| Pompa kotła (0x2286) | 0x256 | B0 0x20 | w bazie ZAŁ; test=1 gasi (§7) |
| Mieszacz CO2 (0x214B) | 0x256 | B0 0x40 | (drugi kierunek nie testowany) |
| Pompa CO2 (0x229E) | 0x256 | B1 0x04 | |
| Ruszt (0x2279) | 0x256 | B1 0x10 | jednocześnie gaśnie B1 0x08 |
| Zapalarka (0x2284) | 0x256 | B1 0x20 | |
| Dmuchawa (0x2283) | **0x201** (węzeł 1) + 0x356 B0 0x01 | B2–3 = %·36 | patrz §5d; plus lokalny PWM TIM2 |
| Wentylator spalin (0x2293) | 0x456 | B2–3 u16 LE | analog: 0x02C0 = 704 przy ZAŁ |
| Mieszacz CO3 (0x214C) | 0x240 (CAN IO 0) | B0 0x08 | |
| Mieszacz CO4 (0x214D) | 0x240 | B0 0x20 | |
| Pompa CO3 (0x229F) | 0x340 (CAN IO 0) | B2 0x01 | |
| Pompa CO4 (0x22A0) | 0x440 (CAN IO 0) | B0 0x01 | |
| Mieszacz powrotu (0x216D) | 0x245 i 0x27D | B0 0x02 (=2) / 0x04 (=1) | wysyłane do dwóch węzłów |
| Czyszczenie wymiennika (0x2285) | 0x27E | B0 0x02 | |
| Pompa cyrkulacji CWU1 (0x374A) | 0x27E | B0 0x04 | |
| Silnik magazynu paliwa 1 (0x351E) | 0x27F | B0 0x02 | |
| Silnik magazynu paliwa 2 (0x351F) | 0x27F | B0 0x04 | |
| Pompa solarna (0x311F) | 0x445 (CAN IO 5) | B2 0x01 + B6 0x01 | |
| Podajnik palnika (0x2295) | 0x356 (BIG) | B2 0x01 | [Ś] widoczne tylko przy podtrzymywaniu testu=2 (zapis co 100 ms) |
| Podajnik zasobnika (0x2259) | 0x456 (BIG) | B0 0x01 | [Ś] test jednorazowy: `0x08063F88` kasuje go do 0 po ~1 s – trzeba ponawiać |

Wnioski: (1) większość wyjść kotła/palnika siedzi w CAN IO BIG `0x256` (B0/B1); obiegi CO3/4 i
mieszacze 3/4 – w CAN IO 0 (`0x240/0x340/0x440`); osprzęt dodatkowy (czyszczenie, cyrkulacja,
magazyn paliwa, mieszacz powrotu) – w ramkach `0x27x` (handler „gateway” = moduły rozszerzeń).
(2) Testy podajników są impulsowe (autokasowanie ~1 s w `0x08063F88`) – stąd brak efektu w oknie stanu ustalonego; przy ponawianiu zapisu widać bity. Komplet: 22/22 wyjść zmapowane.
(3) Zamyka wątek „fizyczne wyjścia testowe” z `MAPA_SYSTEMU.md` §12 (wcześniejsze negatywy = błąd
metody, §7b).

## 3f. VideRoom (0x64–0x67) i CAN IO Mini (0x78…): układ ramek z kodu [Ś, statycznie]

Dyspozytor przekazuje ramkę jako `{u16 id; u8 dlc; u8 data[8]}`. Dezasemblacja handlerów:

**VideRoom `0x0801FEB4`** — akceptuje ID = `0x180 + węzeł` (TPDO1), czyta bajty do `data[6]` (DLC ≥ 7):
| bajty | znaczenie |
|---|---|
| `data[0..1]` | u16 **big-endian** → wartość główna (najpewniej temperatura pokoju), zapisywana też pod wskaźnik odbiorcy `[obj+0x14]` |
| `data[2..3]` | u16 **big-endian** → druga wartość (obj+0xA; konsument nie zlokalizowany) |
| `data[4]` | nieużywany |
| `data[5]` | wersja: `wartość/100` i `wartość%100` (np. 213 → 2.13) |
| `data[6]` bit0 | próg timeoutu: 0 → 600, 1 → 36000 jednostek licznika (tryb oszczędzania baterii) |
Funkcja `0x0801FF24` zwraca „ważny" tylko gdy licznik od ostatniej ramki (obj+0xE) < próg (obj+0x10); każda ramka zeruje licznik. Poprzedni negatyw (§3b: „bajty 0–4 bez reakcji") wynika stąd, że wartość trafia do odbiorcy (obwodu CO) dopiero po powiązaniu obiektu z obiegiem (§9b), a zapisywaliśmy ją **jako little-endian**. VideRoom odpowiada też jako węzeł SDO (`0x600+węzeł`, cmd>>5 = 1/2) [Ś].

**CAN IO Mini `0x0801DFC6`** (węzeł z pola obiektu) — TPDO1 `0x180+n`: `u16 LE(data[0..1]) − 0x111` → temperatura (obj+0x14), `data[6]`,`data[7]` → bajty stanu, `data[5]` bit0 → flaga; TPDO2 `0x280+n`: `w0,w1,w2,w3` z `data[0..7]` → pola obj+0x1E/0x2A/0x36. Ta sama klasa obsługuje węzły 0x7A–0x7E (nie reagowały w sweepie, bo nie ma dla nich skonfigurowanych kanałów) [Ś].

## 7d. Weryfikacja mapy wyjść w NORMALNYM cyklu pellet (runda 59) [W emulacja]
`tools/out_cycle.py 700` – dekodowanie ostatnich RPDO 0x201/0x256/0x356/0x456 co 1 s w cyklu 7→1→2→5 i porównanie ze stanem logiki:
| wyjście | bit RPDO | zgodny z | obserwacja |
|---|---|---|---|
| Zapalarka | 0x256 B1 0x20 | 8787 (1:1) | ON w stanie 1 (383–459 s), OFF w 2 |
| **Podajnik palnika** | 0x356 B2 0x01 | **8786** (1:1) | w modulacji ~6–7 s na cykl 20 s (ON2) |
| **Podajnik zasobnika** | 0x456 B0 0x01 | **8785** (1:1) | w modulacji ~1,5–2 s na cykl 20 s (ON1) |
| Ruszt | 0x256 B1 0x10 | – | ON 112–232 s w stanie 7 (Czyszczenie, 0x228B=120 s) |
| Dmuchawa | 0x201 B2–3 = %·36 | 0x4007 (1:1) | 100 % w 7, 30 % w 1, 40 % w 2, 32–34 % w 5 |
| Pompa kotła | 0x256 B0 0x20 | – | OFF przy T=30 °C (poniżej Tmin−10) |
**Korekta nazw:** 8785 = podajnik **zasobnika** (ON1 = moc·MaxFeeding/100), 8786 = podajnik **palnika** (ON2 = ON1·0x370B/100 = 4× dłużej). Cykl modulacji: oba startują razem, zasobnik pracuje krócej, palnik 4× dłużej (podajnik palnika przepycha więcej niż dostaje – brak zapchania).

## 9b. Mapa wejść z włączonym buforem/CWU/solarem, węzły 0x40–0x47, 0x56, 0x57 (runda 60) [W emulacja]
`tools/chan_sweep_buf.py` (konfiguracja 0x2105=1, 0x2106=1, 0x2107=1, 0x2108=1; baza 2500, jedno słowo 300; surowe: `docs/chan_sweep_buf_raw.json`):
| węzeł | TPDO | słowo | parametr |
|---|---|---|---|
| 0x40–0x47 (CAN IO 0–7) | 1 | w0 | temp. wewnętrzna modułu (0x3627..0x3620, odwrotna numeracja) |
| 0x40–0x47 | 1 | w3 | wersja SW modułu (0x3630../0x3638..) |
| **0x45 (CAN IO 5 = moduł bufor/solar)** | 2 | w0 | **0x3171 Buffer T1** |
| 0x45 | 2 | w1 | **0x2112 Buffer top** (→ 0x2211 Buffer needed temp, 0x2004 zadana kotła!) |
| 0x45 | 2 | w2 | **0x2113 Buffer bottom** |
| 0x45 | 3 | w0 | **0x3172 Buffer T2** |
| 0x45 | 3 | w1 | **0x2109 Solar temperature 1** (kolektor; uruchamia pompę solarną, RPDO 0x445) |
| 0x45 | 3 | w2 | 0x2102 Solar temperature 2 (też pompa solarna) |
| 0x45 | 3 | w3 | 0x2103 Solar temperature 3 |
| 0x45 | 4 | w0 | 0x2104 Solar temperature 4 |
| 0x45 | 4 | w1 | **0x3173 Buffer T3** |
| 0x56 (IO BIG) | 2 | w0 / w3 | temp. kotła 0x2001 / temp. zewn. 0x215F |
| 0x56 | 3 | w0 / w2 | CWU 0x2110 / temp. podajnika 0x226C (alarm, wygaszenie) |
| **0x57 (IO BIG 2. węzeł)** | 1 | w2 | 0x3607 Reserve sensor state (czujnik rezerwy paliwa) |
| 0x57 | 1 | w3 | **0x3333 Boiler pressure [mbar]** (surowo) |
| 0x57 | 2 | w0 | **0x299C Burner blower RPM** |
Energia bufora 0x3174 liczona z T1–T3/top/bottom. Zimny bufor (top) podnosi „Buffer needed temp” do 85 °C i zadaną kotła 0x2004 do 80 °C.

- Uzupełnienie §7c (runda 61): **0x256 B1 0x08 = ruszt w drugim kierunku** (B1 0x10 = kierunek 1); w Czyszczeniu ruch 0x10 → 0x08 po 0x228B (120 s) każdy, zgodnie z 0x2276 Grate move indicator = 1/2.


## 7e. Uzupełnienie (runda 69): testy palnika z obecnym modułem IO BIG [W]
Testy 0x2284/0x2283/0x2259/0x2295/0x2279 zmieniają RPDO, gdy węzeł 0x56 nadaje heartbeat (wcześniej testowano bez niego). Dodatkowo: **0x556 B0–1 = moc dmuchawy ·1024/100 (PWM)**, **0x356 B0–1 = opóźnienie zapłonu triaka dmuchawy AC** (100 % → 1, 50 % → 719, ok. 35 % → 740) [Ś]. Szczegóły: LOGIKA_PALNIKA.md runda 69.


## 7f. Mapa wyjść z obecnymi wszystkimi modułami (runda 71) [W]
CO3: pompa 0x340 B2 0x01, mieszacz 0x240 B0 0x08; CO4: pompa 0x440 B0 0x01, mieszacz 0x240 B0 0x20; solar 0x445 B2 0x01; cyrkulacja CWU 0x27E B0 0x04; czyszczenie wymiennika 0x27E B0 0x02; magazyn zewn. silnik 1 0x27F B0 0x02; wentylator spalin 0x456 B2–3 = opóźnienie triaka (tabela typ 1). Bit 0x256 B0 0x10 = pompa CWU, a bez CWU = pompa bufora (runda 72). Pełna tabela: LOGIKA_PALNIKA.md runda 71.


## 9c. Dodatkowy magazyn paliwa (runda 86) [W]
Wejście: **węzeł 0x7F TPDO2 (0x2FF): w1 < 2000 = zasobnik pełny (0x3524 = 1), w2 < 2000 = stan czujnika rezerwy 0x352A = 1, w2 ≥ 2000 → alarm 151** [W emulacja r.98; wcześniejsze „0x1FF w0” było błędem: ramka 0x1FF tylko uobecniała moduł, a brak 0x2FF daje w1 = 0, czyli „pełny”]. Wyjścia: **0x27F B0 0x02 = silnik 1 (transporter), B0 0x04 = silnik 2 (podajnik magazynu)**. Logika: LOGIKA_PALNIKA.md runda 86.

## 10. CAN IO BIG (0x56) z prawdziwego kotła: konfiguracja PDO (skan SDO v1, TeklaPelletCANv2) [W]
RPDO1 `0x256` → `0x6200:01` (8 bit, wyjścia cyfrowe); RPDO2 `0x356` → `0x6411:01` (16 bit, wyjście analogowe); RPDO3/4 `0x456`/`0x556`. TPDO1 `0x1D6` ← `0x6000:01` (8 bit, wejścia cyfrowe); TPDO2 `0x2D6` ← `0x6401:01` (16 bit, wejście analogowe 1 = temperatura kotła); TPDO3/4 `0x3D6`/`0x4D6`. Product code `0x00010002`. Zgadza się z §7–§9 (emulacja). Szczegóły i rozbieżność kodowania u8 (`256 + v` w skanie v1, zrobionym na firmware 2118, a bajt 5 = 0 w kodzie FW2213): `docs/kociol_real/ZRODLA_TEKLAPELLET.md`.


## Nazwy węzłów wg producenta (`0x0801F9B2`, runda 94) [W]

| Węzeł | Nazwa | Węzeł | Nazwa |
|---|---|---|---|
| 5, 6, 7 | SLAVE 1–3 (kaskada) | 0x5A | VIDE GSM |
| 8 | RADIO GATEWAY | 0x5B | VIDE NET WIFI |
| 0x40–0x47 | CAN IO 0–7 | 0x5C | VIDE NET |
| 0x50 | MODUL LAMBDA | 0x64–0x67 | VIDE ROOM 1–4 |
| 0x51 | IO BOARD PRO | 0x6E–0x75 | CAN GATEWAY 0–7 |
| 0x54, 0x55 | FLOWMETER 1, 2 | 0x78–0x7F | CAN IO MINI 0–7 |
| 0x56, 0x57 | CAN IO BIG | | |

Panel sam ma węzeł 4. Funkcja nie wykonała się w emulacji; nazwy służą zapewne do listy modułów w GUI [Ś].
