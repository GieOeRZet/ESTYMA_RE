# Opis funkcji z kolejki automatu (runda 94)

Funkcje, które `tools/re_auto.py` wskazał jako żywe, a które nie miały opisu. Treść odczytana z pseudokodu C lub z asemblera [W kod], chyba że przy wpisie stoi inny znacznik. Nazwy funkcji FreeRTOS/ST rozpoznane po budowie [Ś].

## Wejścia modułów CAN
| Funkcja | Co robi |
|---|---|
| `0x0801E2D2` | Odbiór PDO modułu we/wy o węźle [+8] (i drugim [+9]): 0x180/0x280/0x380/0x480+węzeł. Bajt 1 bit 0 = wejście cyfrowe (0 albo 0xFFF przez filtr `0x08025328`); bajt 2 → rezystancja `raw·5600/(255−raw)` → tablica NTC. Węzeł 0x56 ma tę pozycję pominiętą (−1). Każda ramka zeruje licznik nadzoru [+0x168]. |
| `0x08025328` | Filtr: średnia krocząca z 8 próbek. |
| `0x08025374` | Interpolacja w tablicy (x, y) rosnącej lub malejącej, z obcięciem na końcach. `0x0802536A` = tablica 23 punktów (`0x0802564C`), `0x08025358` = tablica 36 punktów (`0x0802552C`). |
| `0x0801E042`, `0x0801E4CC`, `0x0801E58A`, `0x0801E5C2` | Odczyt surowej wartości kanału o podanym numerze z tablicy 19 kanałów (co 12 B od [+0x1C]); 0, gdy moduł nieobecny ([+0xA] = 1). |
| `0x0801E508`, `0x0801E07A` | Jak wyżej, z przeliczeniem na rezystancję: `raw·5600/(4092−raw)`; `0x0801E508` dla kanału 0x0B węzłów 0x46/0x56 używa 1000 zamiast 5600 (inny rezystor, czyli inny typ czujnika [Ś]). |
| `0x0801EBA0`, `0x0801EBB2`, `0x0801EF3E` | Pobranie wartości, średniej, ciśnienia z kanału do parametru; brak modułu → parametr bez zmian, status 3 (`0x0801EBA0`, `0x0801EBB2`). Lista par: `auto/WSTECZ.md`. |
| `0x0801F0D0` | Radiowy czujnik pokojowy (PDO 0x180+węzeł): temperatura, napięcie baterii [mV] (`0x2309`…), siła sygnału ze znakiem, dwa pola 4-bitowe; ramka 0x288 niesie dodatkowy bajt dla węzła z bajtu 1. |
| `0x08073F30` | Przepływomierz powietrza (węzły 0x54, 0x55): PDO1 = przepływ/10, druga wielkość 16-bit, wersja programu (`0x3666`/`0x3667`); PDO2 = bity stanu. |
| `0x08073FBA` | Bramka radiowa (węzeł 8): wersja programu (`0x366A`/`0x366B`). |
| `0x0801F9B2` | Nazwa węzła CAN po numerze (tabela w PROTOKOL_CAN). |
| `0x0801E1E8` | Konstruktor obiektu CAN IO: numer węzła, COB RPDO1–4 = 0x200/0x300/0x400/0x500 + n (DLC 4/8/8/8), limit ciszy 300 tików, 19 kanałów wejść. |
| `0x08074008` | Moduł Wi-Fi (węzeł 0x5B, „VIDE NET WIFI”): PDO1 = pola 7- i 2-bitowe, PDO2 = dwa pola 4-bitowe, liczba 32-bit i liczba 24-bit → `0x373C..0x3746`. Układ pól: PROTOKOL_CAN §3; znaczenie zna tylko moduł (parametry bez nazw, logika ich nie czyta). |
| `0x0801F868`, `0x0801F894`, `0x0801F8CA` | Skaner węzłów: co tik odczyt SDO `0x1018:02` kolejnego węzła 1..0x7F; heartbeat 0x701..0x77F lub odpowiedź 0x581..0x5FF oznacza węzeł jako obecny i zapisuje czas. |

## Wyjścia modułów CAN
| Funkcja | Co robi |
|---|---|
| `0x0801E178`, `0x0801E152`, `0x0801E5FC` | Ustawienie bitu lub słowa w buforze ramki wyjściowej; numery 0x20–0x29 = wyjścia analogowe (0x28/0x29 skalowane). Zmiana bufora względem ostatnio wysłanego uruchamia wysyłkę. |
| `0x0801DF82`, `0x0801DF64`, `0x0801E85A` | Porównanie bufora z ostatnio wysłanym; przy różnicy: wyślij, skopiuj, wyzeruj licznik powtórzeń. |
| `0x0801E7B0`, `0x0801E7D0` | Zamiana numeru wyjścia na numer bitu/kanału modułu. |
| `0x0801F184`, `0x0801F1A8` | Sterownik wyjścia: zapis wartości i stanu przez metody modułu. |
| `0x08073F9E` | Wysyłka ramki do przepływomierza (0 lub 1). |
| `0x08028148` | Silnik rusztu: test `0x2279` = 1/2 wymusza jeden z dwóch przekaźników kierunku, 0 = sterowanie z logiki ([+6], [+7]); wynik w [+0x19]. Oba przekaźniki przy teście wykluczają się. |
| `0x0802813C`, `0x08028140`, `0x08028138`, `0x080281E0` | Ruch rusztu w kierunku 1 / 2 na podany czas; odczyt trybu i stanu. |

## Palnik i kocioł
| Funkcja | Co robi |
|---|---|
| `0x08063E5C` | Krzywa dmuchawy, 5 punktów (`0x2261..0x2265`) przy mocy 20/40/60/80/100 %, między nimi interpolacja; poniżej 20 % stała = punkt 1. |
| `0x08063D0E` | Dolicza do liczników statystyk przyrost czasu pracy podajnika ([BO+0x1C]) (zasobnik, `0x3611`) i podajnika palnika ([BO+0x3C], `0x3612`). `0x08020648`, `0x0802065A`: licznik + przyrost, wynik w godzinach (÷ 36000 tików 0,1 s). `0x0802089C`: licznik zdarzeń +1. |
| `0x0802075E`, `0x0802078C` | Średnia moc: średnia z 3600 próbek trafia do pierścienia 50 wartości, wynik = średnia z wypełnionych (0xFF = puste). |
| `0x08020A48`, `0x08020A9A` | Historia 10 próbek temperatury kotła; `0x08020A9A` zwraca 1, gdy między kolejnymi próbkami jest wzrost większy od progu (rozpoznanie płomienia po temperaturze). |
| `0x0802649C` | Zasilanie sondy lambda: włączone w stanach 1, 2, 5, 6, 7, 8; poza nimi wyłączane po 3600 tikach. |
| `0x08020E44`, `0x08020EAA`, `0x08020E7C`, `0x08020E54`, `0x08020D50`, `0x08020DEC`, `0x08020F30` | Lista odbiorników ciepła (kocioł lub bufor): czy ktoś żąda ciepła, dobieg pompy `0x3708` min po zniknięciu ostatniego żądania (zrzut do odbiornika wskazanego w [+0x58]), rozesłanie flag do wszystkich odbiorników. |
| `0x0801F3DC`, `0x0801F424`, `0x0801F556`, `0x0801F5E2`, `0x0801F648`, `0x0801F738`, `0x0801F7F8`, `0x0801F7BE`, `0x0801F7DA`, `0x0801F78E`, `0x080263F8`, `0x0802640A` | **Drugi automat palnika** (obiekt `0x2002110C`, stany 1/2/5/8 jak drewno, regulacja lambda, alarm 140). Działa tylko przy [+0xEC] ≠ 0. W zrzucie RAM = 0, żaden parametr nie wskazuje na ten obiekt i nie znalazłem kodu ustawiającego flagę: **nieużywany w FW2213TK** [Ś]. Drewno (`0x299F`) obsługuje zwykły palnik. |

## Obiegi, CWU, kaskada, pogoda
| Funkcja | Co robi |
|---|---|
| `0x0807369E` | Kaskada: temperatury kotłów slave → `0x200A..0x200C` (SDO 0x585..0x587, zapasowo TPDO 0x1EF..0x1F1); szczegóły FLOW_GRAF §7c. |
| `0x0806EA24` | Kod stanu obiegu CO (`0x22FD..`) z flag; późniejszy warunek nadpisuje: 1 / 4 / 7 → 2 → 8 → 5 → 6. |
| `0x08071DD4` | Czujnik CWU: brak CWU (`0x2106` = 0) → skasuj alarm 30; status 0 → alarm 30 i [+0x68] = 1; status 1 lub 2 → kasuj alarm. |
| `0x08071E30` | Temperatura zadana CWU wg programu: 0 → 7 °C, 1 → ekonomiczna, 2 → harmonogram, 3 → komfort. „Grzej teraz” (`0x2210`) wymusza komfort; antylegionella (flaga [+0x5A]) nadpisuje ostatnia wartością `0x201C`. |
| `0x08071E76` | Zapotrzebowanie CWU: start poniżej zadanej − histereza, stop od zadanej; do źródła idzie zadana + `0x2216`. Antylegionella grzeje do `0x201C` i po jej osiągnięciu sama się kasuje. |
| `0x0806EAC8` | Lato `0x3729`: 1, gdy średnia zewnętrzna ≥ `0x372A`; 0, gdy ≤ `0x372A` − 2 °C; pomiędzy bez zmian. |
| `0x08025704` | Średnia zewnętrzna z `0x3720` godzin (próbka co 1 s); 0 = bez uśredniania; skrócenie okresu przelicza sumę. |
| `0x08020604` | Kaskada: najwyższy poziom załączania spośród mastera i używanych slave → [+0x1C]. `0x08073726`: zapis zadanej dla slave. |
| `0x08026836`, `0x080281E4`, `0x080281E8` | Odczyt: energia bufora, konfiguracja bufora `0x2107`, konfiguracja czujnika zewnętrznego `0x3505`. |
| `0x080756C0`, `0x080756D4`, `0x08075630`, `0x0807572C` | Cykl silnika magazynu: start, przerwanie, cztery odcinki czasu ([+0x1C], [+0x1E], [+0x20], [+0x22], s) ze stanem 3, 4, 5 (silnik włączony) i 1 (wyłączony), koniec = 6. |
| `0x0807439C`, `0x080743C2`, `0x08074386` | Zegar praca/pauza podajnika magazynu z `0x3527` i `0x3528` (s × 10 tików) i jego zerowanie. |

## Parametry i pamięć nieulotna
| Funkcja | Co robi |
|---|---|
| `0x08024BBA`, `0x08024C14`, `0x08024C58`, `0x08024CC0` | Emulacja EEPROM z biblioteki ST: odczyt, zapis, dopisanie z kontrolą strony, przeniesienie strony (0xEEEE). Strony 0x08008000 i 0x0800C000 po 16 kB. |
| `0x0801DB30`, `0x0801DB78` | Odczyt/zapis parametru: dwie komórki 16-bit pod adresami wirtualnymi 2·indeks i 2·indeks+1; typy u8/u16/s16 zajmują tylko pierwszą. |
| `0x08021368` | Zapis w tle: na wywołanie przegląda do 11 pozycji tablicy parametrów (indeksy 0–659), porównuje RAM z EEPROM i zapisuje różnicę. Skutek: zmiana trafia do pamięci z opóźnieniem. |
| `0x08011A64`, `0x08020F4A` | Porównanie bieżącej konfiguracji sprzętowej (źródła obiegów, typy czujników, moduły) z kopią ze startu; różnica → [konfiguracja+8] = 1, czyli „potrzebny restart” [Ś znaczenie flagi]. |
| `0x080212A6` | Rozgłaszanie parametrów: co wywołanie jedna pozycja tablicy (indeksy 0–660, w kółko) jako ramka 0x584, cs 0x42, podindeks 1, wartość 32-bit. Pominięte: `0x2165`, `0x3726`, `0x2311..0x2314`. |
| `0x08020FC2` | Zwraca typ wartości. |
| `0x080200D0`, `0x0801FF50`, `0x0801FF70` | Serwer SDO panelu: 0x600+węzeł, cs 1 = zapis, cs 2 = odczyt; podindeks 1 = wartość, 2 = typ, dalsze = granice (`0x0802167A`, `0x080216E6`). |
| `0x08072A90`, `0x08072B22`, `0x08072AE4` | Klient SDO do węzła 4 (0x604): odczyt parametru z drugiego sterownika i zapis u siebie wg typu; `0x3722` i `0x3723` pominięte, `0x3723` liczy odebrane. To funkcja „Copy settings from other controller” [Ś]. |

## Panel i system
| Funkcja | Co robi |
|---|---|
| `0x08072F18`, `0x0807306C`, `0x0807307C`, `0x08070AC4`, `0x08028042` | Trzy kanały LED: tryb 0 stały, 1 rozjaśnianie 0–100 %, 2 miganie; wyjście PWM. |
| `0x080731AA` | Wybór trybu LED: 0 = kocioł wyłączony (`0x2005`), 1 = stan palnika `0x2007` (0/9/10 osobno), 2 = alarmy. |
| `0x080730D4`, `0x08073096`, `0x08027EEA`, `0x08070A5C` | Podświetlenie ekranu: rozjaśnianie, przygaszanie, pełna jasność (wartość 300) przez PWM (TIM12_CH2, PB15) [Ś: że to podświetlenie]. |
| `0x08028D32`, `0x08028D42` | Włączenie rejestru wstępnego PWM (bit OC2PE/OC4PE). |
| `0x08070518` | Sekwencja startowa SDRAM (zegar, PALL, 8 odświeżeń, tryb 0x230, licznik 0x56A); powtarzana też w pętli `0x08072C94` co 6000 obiegów. |
| `0x08072920`, `0x0802906E` | Data → czas uniksowy; liczba → BCD. |
| `0x080275E0`, `0x08026CB8`, `0x080268E0`, `0x08026912`, `0x08028814`, `0x080268B4`, `0x080287DC` | Sterta (malloc newlib/IAR) i zerowanie/wypełnianie pamięci. |
| `0x0801DD22`, `0x08024DD0`, `0x08024764`, `0x0801D92C`, `0x08027DC4`, `0x08027DB8` | Rejestr destruktorów i jednorazowa inicjalizacja obiektów C++. |
| `0x08067224`, `0x080677C2`, `0x080678A4`, `0x080678B0`, `0x08067952`, `0x0806796C`, `0x08067B10`, `0x08067B4E`, `0x08067BA6`, `0x08067BBC`, `0x08067C12`, `0x08067C78`, `0x08067D0A` | FreeRTOS: xQueueGenericSend, vTaskDelayUntil, vTaskSuspendAll, xTaskResumeAll, xTaskGetTickCount, xTaskIncrementTick, lista zdarzeń, limit czasu, lista opóźnień, dziedziczenie priorytetu [Ś]. |
| `0x08020A44`, `0x08020B6A`, `0x08026376`, `0x080696CA`, `0x080696CE`, `0x08072C78`, `0x080207E0`, `0x08024700`, `0x08024708`, `0x08024710`, `0x08024718`, `0x08024720`, `0x0801F1A6`, `0x080731A8`, `0x080A58D6` | Gettery, konstruktory wartości z typem i funkcje puste. |

## Biblioteka GUI bez wpływu na logikę
`0x080621D4` sortowanie krawędzi i `0x0806291A`, `0x080628A2` rysowanie odcinka (TouchGFX, wypełnianie kształtów) [Ś].

# Część 2: kod startowy i funkcje bez dowodu użycia (runda 95)

Osiągalne tylko przy starcie albo niewykonane w żadnym scenariuszu. [W kod], chyba że stoi inny znacznik. „Bez dowodu użycia” nie znaczy „martwe”: część wołają przerwania i GUI, których emulacja nie uruchamia.

## Konstruktory obiektów
Każdy obiekt cykliczny woła konstruktor bazowy `0x08024824`, który ustawia okres [+4] = 1 oraz licznik [+5] i dopisuje obiekt do listy planisty (`0x0802478C`). Funkcja cykliczna to pierwsza metoda tablicy; jej rola jest w PSEUDOKOD §0a.

| Konstruktor | Ile obiektów (`0x080101AC`) | Licznik startowy | Tablica metod | Funkcja cykliczna |
|---|---|---|---|---|
| `0x0801D9AC` | 1 | 30 | `0x080A4424` | `0x0801D9EE` |
| `0x0801DC44` | 1 | 1 | `0x080A4430` | `0x0801DC6C` |
| `0x0801DC9C` | 1 | 1 | `0x080A1D2C` | `0x08075630` |
| `0x0801DD2C` | 1 | 1 | `0x080A43B8` | `0x0807423C` |
| `0x0801DD4C` | 1 | 1 | `0x080A43C4` | `0x0807DE58` |
| `0x0801DD6C` | 1 | 30 | `0x080A4580` | `0x080281EC` |
| `0x0801DD98` | 1 | 30 | `0x080A43DC` | `0x08024E6C` |
| `0x0801DDC0` | 1 | 1 | `0x080A44F0` | `0x08020FCE` |
| `0x0801DDE4` | 7 | 1 | `0x0808B810` | `0x0801DE44` |
| `0x0801EAB8` | 1 | 1 | `0x080A44C0` | `0x08073D38` |
| `0x0801EB04` | 2 | 1 | `0x080A43D0` | `0x08073ECC` |
| `0x0801EB48` | 1 | 1 | `0x080A4598` | `0x08073FD0` |
| `0x0801EB68` | 48 | 30 | `0x080A1BD8` | `0x0801EBC4` |
| `0x0801EC90` | 16 | 30 | `0x080A43F4` | `0x0801ECB8` |
| `0x0801ECE4` | 4 | 30 | `0x080A4448` | `0x0801ED10` |
| `0x0801EDA8` | 2 | 30 | `0x080A3140` | `0x0801EDE0` |
| `0x0801EE34` | 2 | 30 | `0x080A45C8` | `0x0801EE60` |
| `0x0801EE9C` | 2 | 30 | `0x080A455C` | `0x0801EEC8` |
| `0x0801EF04` | 1 | 1 | `0x080A31C0` | `0x0801EF4E` |
| `0x0801EFE0` | 5 | 30 | `0x080A1C00` | `0x0801F06A` |
| `0x0801F150` | 61 | 1 | `0x080A1CA0` | `0x0801DABA` |
| `0x0801F1DC` | 1 | 1 | `0x080A1C78` | `0x0801F224` |
| `0x0801F288` | 1 | 30 | `0x080A440C` | `0x08068A68` |
| `0x0801F36C` | 1 | 1 | `0x080A43AC` | `0x08026384` |
| `0x0801F848` | 1 | 254 | `0x080A443C` | `0x0801F868` |
| `0x0801FD78` | 1 | 30 | `0x080A4574` | `0x08073798` |
| `0x0801FD98` | 1 | 30 | `0x080A44B4` | `0x08071D38` |
| `0x0801FDC8` | 1 | 1 | `0x080A45B0` | `0x0801DBD2` |
| `0x0801FDE8` | 1 | 30 | `0x080A4418` | `0x080264F4` |
| `0x0801FE10` | 1 | 30 | `0x080A44E4` | `0x0806EA62` |
| `0x0801FE2C` | 1 | 30 | `0x080A1C14` | `0x08075D50` |
| `0x0801FE50` | 1 | 30 | `0x080A44A8` | `0x08064104` |
| `0x0801FE68` | 4 | 1 | `0x080A45A4` | `0x0801FEA4` |
| `0x080203EC` | 1 | 30 | `0x080A4568` | `0x080729FC` |
| `0x0802044C` | 1 | 1 | `0x080A446C` | `0x08072638` |
| `0x08020468` | 1 | 1 | `0x080A4454` | `0x080204A4` |
| `0x080208E8` | 2 | 1 | `0x080A1C3C` | `0x08020924` |
| `0x08020974` | 1 | 1 | `0x080A1C28` | `0x080209BE` |
| `0x08020ADC` | 1 | 1 | `0x080A1C64` | `0x08020B10` |
| `0x08020B74` | 2 | 1 | `0x080A4484` | `0x08020B9C` |
| `0x08020BD4` | 1 | 1 | `0x080A4478` | `0x08020BFC` |
| `0x08024D9C` | wewnątrz innego obiektu | 30 | `0x080A44D8` | `0x080756EE` |
| `0x08024E4C` | wewnątrz innego obiektu | 1 | `0x080A4538` | `0x080A58D6` |
| `0x080257A0` | wewnątrz innego obiektu | 30 | `0x080A4508` | `0x0806967C` |
| `0x080257B8` | wewnątrz innego obiektu | 30 | `0x080A44CC` | `0x08069428` |
| `0x080257D8` | wewnątrz innego obiektu | 30 | `0x080A44FC` | `0x0806926C` |
| `0x08025820` | wewnątrz innego obiektu | 1 | `0x080A4400` | `0x080258D8` |
| `0x08028094` | wewnątrz innego obiektu | 1 | `0x080A449C` | `0x08064010` |
| `0x080280C4` | wewnątrz innego obiektu | 1 | `0x080A3150` | `0x0806426C` |
| `0x08028D94` | wewnątrz innego obiektu | 1 | `0x080A43A0` | `0x080280FC` |

| Pozostałe | Co robi |
|---|---|
| `0x08010E34` | Skok do konstruktora głównego `0x08010E38` (łączy obiekty, wejścia i wyjścia). |
| `0x08020418` | Kaskada: obiekt kotła slave (3 sztuki, dwie tablice metod: zapis zadanej i odbiór odpowiedzi). |
| `0x0801FF44` | Serwer SDO: numer węzła panelu = 4. |
| `0x080208C4`, `0x08027DCE`, `0x08027DD8`, `0x08027DE8`, `0x08027DF6`, `0x08028840` | operator new oraz wektor C++ (rozmiar, pojemność, kopiowanie, dopisanie, powiększenie ×1,5). |
| `0x08024DB8` | Wywołanie konstruktorów statycznych z tablicy startowej. |
| `0x0801EE7E`, `0x080264E0`, `0x0802578A`, `0x0802637C`, `0x0801F27C`, `0x08020FCC` | Zerowanie pól i metody puste. `0x080264E0`: wartości startowe odbiornika ciepła (zadana 7, ograniczenie 100). `0x0802578A`: dobieg pompy [min] → tiki (×600). |
| `0x0802625C` | Współczynniki regulatora PID: A0 = P+I+D, A1 = −P−2D, A2 = D (postać przyrostowa jak w CMSIS); dwa ograniczenia wyjścia. |
| `0x0802066C`, `0x08020690` | Statystyki palnika w RAM podtrzymywanym: gdy znacznik ≠ 0x154, wyczyść i ustaw znacznik; zawsze licznik startów +1. |

## Parametry i modele kotłów
| Funkcja | Co robi |
|---|---|
| `0x08011AE4`, `0x08011C00`, `0x0802143C` | Rejestracja parametru: numer, adres RAM, typ, granice, nazwa; tablica po 44 B na parametr. |
| `0x0802417C`, `0x08024534` | Tablica 23 modeli kotłów: numer zestawu → wspólna lista granic, lista wartości modelu, nazwa. Lista: PRESETY_MODELI. |
| `0x0802446C`, `0x080243DE`, `0x08024416`, `0x08021748`, `0x080217B4` | Start: dla zestawu z `0x0004` nadaje parametrom granice i wartości domyślne modelu. |
| `0x08024494`, `0x0802443E` | Wgranie wartości modelu do parametrów (przywrócenie ustawień). |
| `0x0802100C`, `0x0802113A`, `0x0802155A`, `0x080215BC` | Start: wyszukuje parametry poza granicami i wpisuje im wartość domyślną; `0x080215BC` wpisuje domyślne we wszystkich 660 pozycjach. |
| `0x08021A1A` | Zerowanie pola pomocniczego parametru. |
| `0x08024A70`, `0x08024C2E` | Emulacja EEPROM: sprawdzenie i naprawa stron przy starcie, formatowanie obu stron. |
| `0x080732D4` | Liczba 4-cyfrowa wyliczana z identyfikatora procesora i argumentu. Nie analizowana dalej (temat kodów dostępu wyłączony). |

## Moduły CAN: metody
| Funkcja | Co robi |
|---|---|
| `0x0801E0D0`, `0x0801E11A` | Odczyt surowej wartości kanału (jak `0x0801E042`, inne typy modułu). |
| `0x0801E1B6`, `0x0801E1C4` | Zamiana numeru wyjścia analogowego i cyfrowego na numer kanału modułu z dwoma wyjściami (0x20→0x24, 0/1→0x10/0x11). |
| `0x0801EC6E`, `0x0801ED86`, `0x0801EE12` | Zapis wyjścia przez moduł, tylko gdy moduł istnieje i zgłasza obecność. |
| `0x0801EEEE` | Odczyt wejścia bez znacznika statusu. |
| `0x0801F042`, `0x0801F04E`, `0x0801F056` | Wartość / średnia czujnika radiowego; brak ważnych danych ([+0x2C] ≠ 0) → status 3. |
| `0x0801F1CA`, `0x0801F958` | Wyszukanie modułu; lista obecnych węzłów (do 20) z nazwami dla GUI (`0x0801F9B2`). |
| `0x0801F7B0`, `0x0801F83E` | Drugi automat palnika (nieużywany): przejście do rozpalania; adres elementu tablicy co 88 B. |
| `0x0801D93A` | Układ list w GUI: przesuwa elementy za wskazanym i liczy największy wymiar [Ś]. |
| `0x08020AD6`, `0x08020B6E`, `0x08020BCE`, `0x08026842` | Stała 42732, ustawienie flagi, getter, przekazanie wywołania. |
| `0x08020B9C`, `0x08020B74` | Licznik impulsów: gdy odczyt wejścia wzrósł dokładnie o 1, zlicza zdarzenie. |
| `0x08069256`, `0x0807399E` | Funkcje puste. `0x0806781E`: przełączenie zadania FreeRTOS, gdy argument = 0 [Ś]. |

## Uruchomienie sprzętu
| Funkcja | Co robi |
|---|---|
| `0x08074518` | SystemInit: zegary. |
| `0x0806FD78` | Inicjalizacja płytki: SDRAM, dotyk, SPI, liczniki PWM, zegar RTC, CAN 125 kbit/s, ADC (kanał 18), na końcu **watchdog IWDG**: dzielnik 64, licznik 4000 = ok. 8 s przy 32 kHz. |
| `0x080702CC` | Zewnętrzna pamięć SDRAM: czasy i tryb FMC. |
| `0x08070A60`, `0x08027E94`, `0x08028D24`, `0x08028D52` | PWM trzech wyjść (LED) i podświetlenia: wyprowadzenia, okres, start. `0x08027E28` i skok `0x08024850`: TIM2 dla brzęczyka. |
| `0x08070AFC` | RTC: podtrzymanie, źródło zegara, dzielniki 128 × 256; po pierwszym starcie znacznik 0x32F2 w rejestrze zapasowym. |
| `0x08070CB0`, `0x08070CCA`, `0x08070D26` | ADC: reset, konfiguracja, włączenie. |
| `0x08071584`, `0x08071662`, `0x08071714`, `0x08071734`, `0x080717DC` | CAN: inicjalizacja, filtry, wartości domyślne, wysłanie, odbiór (biblioteka ST). |
| `0x08067D70`, `0x08067DE2`, `0x08067DE6`, `0x08067DEA`, `0x08067DF4` | GPIO: konfiguracja, ustaw, wyzeruj, zapis bitu, funkcja alternatywna (biblioteka ST). |
| `0x08070960`, `0x080712BC`, `0x080712D0`, `0x0807144A`, `0x08071454` | Przerwanie DMA czytania zewnętrznej pamięci przez SPI5: kolejne porcje po 65535 elementów (do 32) prosto do SDRAM, potem zwolnienie układu [Ś: że to grafika]. |
| `0x08072EE8`, `0x0807318A` | Stan startowy LED i wybudzenie podświetlenia (dotyk → pełna jasność). |

## GUI i system
| Funkcja | Co robi |
|---|---|
| `0x0806FB68`, `0x0806FD2A`, `0x0806FF78`, `0x0806FFBC`, `0x0806FFBE`, `0x0806FFC8`, `0x0807024C`, `0x08070FD4`, `0x08071014`, `0x08071020`, `0x08071874`, `0x08071896`, `0x08071898`, `0x080718A0`, `0x08071930`, `0x08071942` | Start TouchGFX: ekran 480 × 272, bufory w SDRAM (0xC0000000), 16 bitów na piksel, obiekty ekranu i dotyku. |
| `0x08070174` | Rysowanie czcionek i bitmap przez DMA2D. |
| `0x08064444`, `0x0806444A` | Tablica bitmap i ich liczba (188). |
| `0x080666EE`, `0x08066896`, `0x08066A04`, `0x08066A3A`, `0x08066A48`, `0x08066EA2`, `0x08066EEC`, `0x08066F8C`, `0x08066FD2`, `0x08066FD4`, `0x0807499A`, `0x080749EA` | Warstwa sprzętowa TouchGFX: przełączanie buforów ekranu, semafor bufora, sygnał odświeżenia, przerwania LTDC i DMA2D. |
| `0x08061518`, `0x080617FE`, `0x08061E78`, `0x08062674` | Widok GUI: dodanie elementów na ekran i sprzątanie. |
| `0x08061C68`, `0x08061C98`, `0x08061D58`, `0x08061D88`, `0x08061DB8`, `0x08061E18`, `0x08061E48` | Wybór bitmapy 91–94 wg wariantu 0–3; 94 to ikona użytkownika w pasku, więc zapewne poziom dostępu [Ś]. |
| `0x0806212E`, `0x0806216A`, `0x080623D4`, `0x080628D2`, `0x08062A86` | Wypełnianie kształtów z wygładzaniem (TouchGFX). `0x080670A4`: krok interpolacji rysowania odcinka [Ś]. |
| `0x0802789A`, `0x080268BA`, `0x08066ACE` | free, przerwanie programu (abort), pętla bez końca po braku pamięci (kończy ją watchdog [Ś]). |
| `0x08029106`, `0x08029120`, `0x08029194`, `0x080291BC`, `0x080291C0`, `0x0802926E`, `0x0802927A`, `0x080292EC`, `0x080293B4`, `0x080293B6`, `0x080293C4`, `0x080293EC`, `0x08029442`, `0x0802944E`, `0x08029462`, `0x080290C4`, `0x080290E4`, `0x080290FC` | Obsługa błędów C++ (wyjątek „za długi wektor”, napisy) [Ś]. |
| `0x080287D4`, `0x080671A4`, `0x0806732A`, `0x080673B4`, `0x08067630`, `0x0806785A`, `0x08067CAA`, `0x08067CB0`, `0x08067E1C`, `0x08067ECC`, `0x08067F08`, `0x08068088`, `0x080680A2` | memset oraz FreeRTOS: kolejki, tworzenie zadań, start planisty, dziedziczenie priorytetu, sterta 20 kB (0x4E18), listy [Ś nazwy]. |

## To nie są funkcje
Stałe i adresy za kodem, które Ghidra wzięła za instrukcje: `0x08011AD2`, `0x08011C28`, `0x0806367A`, `0x08063F6C`, `0x08066FD6` (napisy), `0x08067D48`, `0x080697A0`, `0x08070228`, `0x080702B4`, `0x0807372C`, `0x08073CA6`.

Krótkie metody złożone razem przez Ghidrę: `0x0801D9CE` (brzęczyk: polecenie 4, 5 lub 0 zeruje licznik podtrzymania danego trybu [+0xC], [+0xD], [+0xE]; tryb gaśnie po 10 przebiegach bez polecenia), `0x08074372` (magazyn: ustaw żądanie [+7]; zeruj żądanie i zegar).
