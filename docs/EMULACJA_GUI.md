# Emulacja interfejsu (TouchGFX) w Unicorn

Pewność: W dla samego mechanizmu (zweryfikowane zrzutami ekranu identycznymi z wyglądem oryginalnego panelu), S dla przypisania konkretnych parametrów do widżetów (wymaga ręcznej analizy dla każdego ekranu).

## Zasada działania
Obraz GUI jest rysowany przez TouchGFX na bufor w pamięci "LCD" (`0xC0000000`/`0xC003FC00`, dwa bufory przy 480×272×16bpp, adres bieżącego bufora w rejestrze LTDC `CFBAR` @ `0x400168AC`). Silnik GUI nie woła sprzętowego DMA2D naprawdę w emulatorze (peryferia są mapowane jako zwykła pamięć), więc warstwa HLE (`tools/guisim.py`) przechwytuje:
- kolejkę operacji blit/fill wysyłaną do "DMA" (funkcja `0x08066DF0`, struktura 25 B: opcode, src, dst, liczba pikseli, liczba linii, stride src/dst, kolor, alpha) i wykonuje ją ręcznie (kopiowanie/wypełnianie bufora w RAM emulatora),
- rejestr dotykowy I2C kontrolera dotyku (funkcja odczytu `0x08072280`, wywoływana z `0x08072114/0x080723D2`) – zwraca współrzędne dotyku podane programowo (`Gui.tap`/`Gui.swipe`),
- kolejki FreeRTOS (`xQueueGenericReceive 0x080673B4`) są "oszukane" (zwracają natychmiast dane), żeby GUITask nie czekał w prawdziwym RTOS schedulerze.

Po starcie (2000 ticków EstymaTask) i uruchomieniu GUITask od `0x08072C8B`, renderowanie ekranu głównego zbiega się w ~10–20 ciągach po 20M instrukcji (kilka–kilkanaście s czasu rzeczywistego na rdzeń).

## Co to daje
- **Zrzuty ekranu 1:1** z prawdziwym UI (zweryfikowano wizualnie: ekran główny, menu, "KOCIOŁ", "PALNIK", "OGRZEWANIE 1", edycja histerezy itd. – identyczne z tym, co prezentuje fizyczny panel wg zrzutów producenta).
- **Mapę tekstów UI** (`docs/TEKSTY_UI.tsv`, 495 fraz × 8 języków: cs,es,et,en,lt,pl,ro,sk) przez przechwycenie adresów napisów czytanych podczas rysowania (tablica wskaźników `0x080697B8`).
- Podstawę pod automatyczny crawler menu (`tools/menucrawl.py`): DFS po ekranach z klasyfikacją każdego dotykalnego miejsca jako nawigacja / edycja parametru / brak efektu, przez porównanie zrzutu RAM parametrów (`tools/paramram.py`, `docs/parametry.csv`) przed/po.

## Narzędzia
- `tools/guisim.py` – `Gui` (obiekt symulacji), `tap/swipe/settle2/shot/snap/restore`.
- `tools/tekstyUI.py` – generuje `docs/TEKSTY_UI.tsv`.
- `tools/paramram.py` – odczyt wszystkich 655 parametrów z RAM emulatora na podstawie `docs/parametry.csv`.
- `tools/menucrawl.py` – crawler menu, zapisuje drzewo ekranów + zrzuty do `docs/menu_shots/` i JSON z mapą (ekran → lista: pozycja dotyku → {nawigacja do ekranu X | edycja parametru Y (z wykrytym ID po diffie RAM) | brak}).

## Ograniczenia
- Крawler nie zna z góry etykiety przycisku – identyfikuje efekt (zmiana RAM / nowy zestaw tekstów), nie samą nazwę przycisku; nazwę dobiera się potem z tekstów obecnych na ekranie.
- Konfiguracja startowa to układ domyślny z flash (bez podłączonych modułów CAN) – ekrany zależne od wykrytych modułów (CAN IO, Lambda, VideRoom, kaskada) wymagają wstrzyknięcia odpowiednich param. "wykryty" (np. Heating configuration 0x2105, Main/CH expansion module type 0x3500/0x3502) przed uruchomieniem crawlera – obsługiwane przez plik `cfg.json` (argument `menucrawl.py`).
