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
| `0x08074008` | Moduł Wi-Fi (węzeł 0x5B, „VIDE NET WIFI”): PDO1 = pola 7- i 2-bitowe, PDO2 = dwa pola 4-bitowe, liczba 32-bit i liczba 24-bit → `0x373C..0x3746`. Znaczenie pól [N] (parametry bez nazw). |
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
| `0x08063D0E` | Dolicza do liczników statystyk przyrost czasu pracy podajnika ([BO+0x1C]) i drugiego urządzenia ([BO+0x3C], którego [N]). `0x08020648`, `0x0802065A`: licznik + przyrost, wynik w godzinach (÷ 36000 tików 0,1 s). `0x0802089C`: licznik zdarzeń +1. |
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
| `0x080730D4`, `0x08073096`, `0x08027EEA`, `0x08070A5C` | Podświetlenie ekranu: rozjaśnianie, przygaszanie, pełna jasność (wartość 300) przez PWM [Ś: że to podświetlenie]. |
| `0x08028D32`, `0x08028D42` | Włączenie rejestru wstępnego PWM (bit OC2PE/OC4PE). |
| `0x08070518` | Sekwencja startowa SDRAM (zegar, PALL, 8 odświeżeń, tryb 0x230, licznik 0x56A); powtarzana też w pętli `0x08072C94` co 6000 obiegów. |
| `0x08072920`, `0x0802906E` | Data → czas uniksowy; liczba → BCD. |
| `0x080275E0`, `0x08026CB8`, `0x080268E0`, `0x08026912`, `0x08028814`, `0x080268B4`, `0x080287DC` | Sterta (malloc newlib/IAR) i zerowanie/wypełnianie pamięci. |
| `0x0801DD22`, `0x08024DD0`, `0x08024764`, `0x0801D92C`, `0x08027DC4`, `0x08027DB8` | Rejestr destruktorów i jednorazowa inicjalizacja obiektów C++. |
| `0x08067224`, `0x080677C2`, `0x080678A4`, `0x080678B0`, `0x08067952`, `0x0806796C`, `0x08067B10`, `0x08067B4E`, `0x08067BA6`, `0x08067BBC`, `0x08067C12`, `0x08067C78`, `0x08067D0A` | FreeRTOS: xQueueGenericSend, vTaskDelayUntil, vTaskSuspendAll, xTaskResumeAll, xTaskGetTickCount, xTaskIncrementTick, lista zdarzeń, limit czasu, lista opóźnień, dziedziczenie priorytetu [Ś]. |
| `0x08020A44`, `0x08020B6A`, `0x08026376`, `0x080696CA`, `0x080696CE`, `0x08072C78`, `0x080207E0`, `0x08024700`, `0x08024708`, `0x08024710`, `0x08024718`, `0x08024720`, `0x0801F1A6`, `0x080731A8`, `0x080A58D6` | Gettery, konstruktory wartości z typem i funkcje puste. |

## Biblioteka GUI bez wpływu na logikę
`0x080621D4` sortowanie krawędzi i `0x0806291A`, `0x080628A2` rysowanie odcinka (TouchGFX, wypełnianie kształtów) [Ś].
