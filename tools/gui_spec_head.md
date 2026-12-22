# Specyfikacja GUI panelu kotła – brief dla Gemini (model obrazów „banana”)

Cel: zaprojektować nowy, nowoczesny interfejs dotykowy panelu kotła pelletowego (zamiennik igneoTOUCH). Niniejszy plik opisuje **co** ma być na każdym ekranie; **jak ma wyglądać** – wolność projektowa w granicach §2. Źródła: `KATALOG_EKRANOW.md`, `DRZEWO_USTAWIEN.md`, `EKRANY_ZASOBY.md`, zrzuty oryginału `zasoby/ekrany/ekran_NN.png`. Pominięto dane wrażliwe (Wi-Fi, PIN, kody dostępu).

## 1. Parametry sprzętowe
- Ekran 480×272 px (16:9 ≈ 1,76:1), pojemnościowy dotyk, brak klawiatury; kciuk/palec – cele dotykowe ≥ 44×44 px.
- Odległość odczytu 0,5–1,5 m, kotłownia (słabe światło, kurz) → duży kontrast, duże liczby.
- Eksport: PNG 480×272 na ekran (oraz wersja ×2 960×544), bez alfa dla tła.

## 2. Wytyczne wizualne
- Ciemny motyw (tło ~#1B1B1F, panele #26262B), tekst biały/jasnoszary, akcent marki czerwony (#E3231B – kolor kotła Tekla), akcent aktywności turkus/cyjan (#2EC4F1 – nawigacja „< MENU”, ikona domu), zieleń = praca OK, pomarańcz = ostrzeżenie, czerwony pulsujący = alarm.
- Czcionka bezszeryfowa, wąska (styl DIN/Roboto Condensed), liczby tabelaryczne; wielkość: wartości główne 48–64 px, etykiety 14–16 px.
- Układ stały: **górny pasek 36 px** (lewo: „< MENU”/„EKRAN GŁ.”, środek: tytuł, prawo: ikona użytkownika/serwis + dom), **dolny pasek 40 px** (skróty: wentylator, podajnik, ikony stanu, przycisk ustawień z zębatką), środek 196 px na treść.
- Ikony liniowe, jedna rodzina; ilustracja kotła (czerwony kocioł pelletowy z palnikiem po lewej i zasobnikiem) jako element główny ekranu startowego i KOCIOŁ; grzejnik żeberkowy na OGRZEWANIE.
- Stany: normalny / wciśnięty / nieaktywny (szary) / błąd. Bez gradientów 3D; subtelne cienie dopuszczalne.
- Polskie etykiety (UTF‑8: ąćęłńóśźż). Jednostki: °C, %, kW, kg/h, kg, bar, s, min.

## 3. Nawigacja (graf)
Ekran główny ⇄ MENU. MENU → Kocioł, Palnik, Ogrzewanie obwód 1 (2…4 gdy skonfigurowane), CWU, Bufor, Solary, Dodatkowy magazyn paliwa, Kaskada, Historia alarmów, Informacje o programie, Internet/Sieć. Z każdego ekranu: „dom” → ekran główny, „<” → poziom wyżej. Ekran główny: dotknięcie ilustracji kotła → PALNIK; kafel paliwa/zasobnika → Paliwo (uzupełnianie); kafel obwodu → OGRZEWANIE n; przycisk on/off kotła w dolnym pasku; ikona zębatki → ustawienia bieżącego ekranu. Pełne drzewo: `KATALOG_EKRANOW.md` (crawl).

## 4. Ekrany – opis widgetów i warunków
Warunki widoczności pochodzą z emulacji oryginału. Lista widgetów łączy oryginał z propozycjami projektowymi; tylko wiersze 12 i 13 porównano ze zrzutami, więc obecność danego widgetu w oryginale sprawdzaj w `zasoby/ekrany/`.
| # | Ekran | Widgety | Warunek widoczności |
|---|---|---|---|
| 1 | Główny | duża wartość temp. kotła (°C, z `Boiler temp`), napis stanu („Wyłączony”/„Praca”/„Alarm”) , ilustracja kotła, dzień tygodnia, harmonogram dobowy 0–24 h (czerwone pasy = grzanie), zegar, temp. zewn., zapas paliwa (kg), kafle obwodów, przycisk MENU, on/off | kafel CWU gdy `Hot water configuration`=1; kafle obwodów wg `Heating configuration` (1–4); temp. zewn. gdy czujnik skonfigurowany |
| 2 | MENU | lista pozycji z ikoną i strzałką „>” | Bufor gdy `Buffer configuration`=1; Solary gdy `Solar configuration`=1; Dodatkowy magazyn gdy `Additional fuel storage`=1; Kaskada gdy kaskada włączona; obwody wg `Heating configuration` |
| 3 | KOCIOŁ | ilustracja kotła, temp. zadana/aktualna, ciśnienie (bar), temp. powrotu, energia, przycisk programu AUTO/ręczny, mini‑harmonogram, histereza załącz./wyłącz. | ciśnienie gdy czujnik obecny |
| 4 | PALNIK | jasność płomienia, obroty dmuchawy, temp. palnika, moc [kW]/[%], spalanie [kg/h], stan; podekran: korekta powietrza, moc min/max, test ilości paliwa, wartość opałowa | podekran serwisowy za ikoną użytkownika |
| 5 | Paliwo | zasobnik (graficzny poziom), kg, przycisk „Uzupełniono”, czas pracy podajnika | zawsze |
| 6 | OGRZEWANIE n | grzejnik, temp. zadana (komfort/eko), tryb ręczny/pogodowy, histereza, kalibracja czujnika pokojowego, harmonogram Pn–Nd (24 pasy godzinowe), przycisk on/off | obwód 2–4 tylko gdy skonfigurowany; krzywa pogodowa tylko w trybie pogodowym |
| 7 | CWU | temp. zadana, temp. zasobnika, program, on/off | `Hot water configuration`=1 |
| 8 | BUFOR | schemat zbiornika, temp. góra/dół, progi min/max | `Buffer configuration`=1; czujniki tylko gdy odczyt > −30 °C |
| 9 | SOLARY | temp. kolektora, pompa solarna, status | `Solar configuration`=1 |
| 10 | MAGAZYN PALIWA | poziom dodatkowego magazynu, tryb | `Additional fuel storage`=1 |
| 11 | KASKADA | MASTER + SLAVE 1…3: stopień mocy, status | kaskada aktywna; liczba slave wg ustawienia |
| 12 | HISTORIA ALARMÓW | oryginał: lista + dwa przyciski przewijania (góra/dół). *Propozycja:* kod, opis, data/godz., znacznik aktywny/skasowany | zawsze |
| 13 | INFO | oryginał: wersja programu, model kotła, producent sterownika, kod modułu pokojowego (**nie pokazywać w mockupach**) | zawsze |
| 14 | INTERNET/SIEĆ | status połączenia, zdalne zmiany (on/off), stan chmury | dane logowania Wi‑Fi: nie wyświetlać w specyfikacji |
| 15 | TEST WYJŚĆ (serwis) | siatka przełączników wyjść: dmuchawa, podajnik, pompy, zawory, zapalarka | tylko tryb serwisowy |
| 16 | PROGRAM | siatka 7 dni × 24 h, tap = zmiana pasa, kopiuj dzień | z ekranów ogrzewania/kotła |
| 17 | Nastawy / histereza | stepper −/+ z dużą wartością, Zapisz/Anuluj | edycja parametru RW |

Wzorzec edycji parametru: dotknięcie wartości → modal ze stepperem (−/+, przytrzymanie = autorepeat), pokazuje zakres min…max i jednostkę, przyciski „Anuluj”/„Zapisz”.
