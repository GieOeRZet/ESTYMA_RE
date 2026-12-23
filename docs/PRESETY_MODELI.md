# Typ kotła i presety modeli (23 zestawy) – dane od użytkownika (źródło: jego analiza tabeli 23)

Zachowanie [W wg źródła użytkownika, pomiar ze stanu SRAM po rozruchu emulatora; w surowym BIN rekordów nie ma].

## Typ kotła
- **`0x0004 Parameters set Number`** (u16) = numer zestawu = kod modelu (odczyt SDO). U właściciela: **180 = Draco Bio Compact FBII 18 kW**. (Moja wcześniejsza hipoteza „nikt nie czyta 0x0004 w kodzie” – nieaktualna: używa go okno PIN/tabela 23; sam kod nie sięga po literał.)
- Nazwy 23 modeli: ASCII w binarce, offsety pliku 0x1453E..0x146EC. Panel buduje w SRAM tablicę 23 rekordów (`0x20008C50`), rekord 16 B: +0 limity, +4 preset, +8 numer zestawu, +0xC nazwa. Preset = wpisy 12 B: PID u16, wartość u32, typ u32=5, koniec przy PID=0.
- Wpisanie w oknie PIN jednej z 23 wartości: `0x0004:=kod`, `0x0005:=1` (Default settings request); po ≈61 s powrót (0x0004 = poprzednia, 0x0005 = 0). 6666: tylko `0x0005:=1`; 1992: `0x3718 := czas+365 d`. (Mechanizmu nie ruszamy.)
- **Pellet/drewno (Burning type 0x299F) NIE jest w presetach** – ustawiane osobno.

## Modele (numer zestawu; nazwa; moc nominalna kW)
10 Bio Compact 10; 12 Draco Bio 12; 15 Draco Bio 15; 16 Draco Duo Eco 16; 18 Bio Compact 18; 25 Draco Bio 25; 30 Draco Duo Eco 30; 35 Draco Bio 35; 50 Draco Bio 50; 75 Draco Bio 75; 120 Draco Bio Compact FBII 12; 150 Draco Bio D 15; **180 Draco Bio Compact FBII 18**; 220 Draco Bio D 22; 230 Draco Bio Compact FII 23; 300 Draco Bio D 30; 500 Draco Bio D 50; 1220 Draco Bio Lux 22; 1300 Draco Bio Lux 30; 1550 Draco Bio Lux 15; 2000 Tytan Bio 20; 2500 Tytan Bio 25; 3000 Tytan Bio 30.

## Presety – pełna tabela
`docs/presety_modeli.csv` (separator `;`, puste pole = model nie nadpisuje tego PID i zostaje domyślna wartość z tabeli parametrów).

## Wnioski dla RE i zamiennika [Ś]
1. **Wartości domyślne z `parametry.csv` i wszystkie moje pomiary w emulatorze odpowiadają zestawowi 10 (Bio Compact 10 kW)**: Max Feeding 30, blower char 30/35/40/47/55, predose 15, blower fire-up 30. Dla kotła użytkownika (180) trzeba brać kolumnę 180.
2. **Zestaw 180 (Draco Bio Compact FBII 18 kW):** zadana ręczna 65 °C; Max Feeding **45 = 4,5 s** (jednostka 0,1 s; tabela producenta też podaje 4,5 s); blower char **50/55/60/67/75 %** (na poziomach mocy 20/40/60/80/100 %); Pellet predose 15 s; Feeder rate 130 dkg/h; Brightness threshold 20; Grate move in modulation 50 (×0,1 s); Blower power in incandescing 40 %; Nominal power 18 kW; Tank capacity 135 kg; pompa kotła dobieg 0; Boiler image selector 3; histerezy 10/0; Burner feeder % of stor. feeder 400; igniter preheat 30 s. Brak nadpisania: `0x2270` Min power (domyślne z tabeli parametrów), `0x2289` Blower power during fire up (domyślne 30 %), `0x2999` max czas pracy (domyślne 3 h), `0x300C` blower in burning off (domyślne 50 %). 
3. Dozowanie w modulacji wg moich wzorów (REGULATORY_PID.md): ON1 = moc·MaxFeeding/100, ON2 = ON1·0x370B/100 w cyklu `0x3700`; dla 180 przy mocy 100 % MaxFeeding=45 zamiast 30 – czyli ~1,5× więcej paliwa niż w moich pomiarach (jednostki cyklu do potwierdzenia [N]).
4. Preset zmienia głównie: moc/dozowanie (0x2256, 0x2257, 0x2272), dmuchawy (0x2261–65, 0x2289, 0x300C, 0x3704), czujnik płomienia (0x226A), ruszt (0x3003), ciśnienia, zbiornik, moc nominalną, obraz kotła (0x370A).
