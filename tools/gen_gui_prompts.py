#!/usr/bin/env python3
"""Generuje docs/PROMPTY_GUI_PER_EKRAN.md – osobny prompt (EN, etykiety PL) na każdy ekran."""
STYLE=("Pellet boiler touchscreen UI, 480x272 px landscape, dark theme (#1B1B1F bg, #26262B panels), condensed sans-serif (DIN/Roboto Condensed), "
"large tabular numerals, thin-line icons, accent red #E3231B, cyan #2EC4F1 for navigation, green OK, orange warning, red alarm. "
"Top bar 36 px (left '< MENU' cyan, centered title, right user icon + home icon), bottom bar 40 px (fan, feeder, status icons, gear button), content area 196 px. "
"Touch targets >= 44 px, 8 px grid, Polish labels, no heavy 3D gradients. Keep exactly the same style as the previous screens. Output one PNG 480x272.")
S=[
("01_glowny","Główny","Home screen titled 'EKRAN GŁ.'. Large boiler temperature '62.4 °C' (huge numerals), state label 'Praca' (green), clean red pellet boiler illustration (burner left, hopper right), weekday 'Poniedziałek', 24 h schedule strip 0-24 with red bars for heating periods, clock '14:32', outdoor temp '-3 °C', fuel '180 kg', two circuit tiles 'Ogrzewanie 1' / 'CWU', MENU button bottom-left, round on/off button bottom-right. Variant B: state 'Wyłączony' (grey)."),
("02_menu","MENU","List screen titled 'MENU' with icon, label and '>' chevron per row: Kocioł, Palnik, Ogrzewanie obwód 1, CWU, Bufor, Solary, Dodatkowy magazyn paliwa, Kaskada, Historia alarmów, Informacje o programie, Internet. Scrollable, pressed state on one row. Variant: shorter menu without Bufor/Solary/Kaskada."),
("03_kociol","KOCIOŁ","Screen 'KOCIÓŁ': boiler illustration on left; right: set temp '65 °C' and actual '62 °C' tiles, pressure '1.4 bar', return temp '48 °C', energy '12.5 kWh', mode chip 'AUTO'/'RĘCZNY', mini 0-24 schedule, buttons for hysteresis ON/OFF. Gear button bottom-right."),
("04_palnik","PALNIK","Screen 'PALNIK': stylized flame gauge 'jasność' 0-100, fan rpm gauge, readouts 'T. palnika 480 °C', 'moc 18.2 kW', 'moc 72 %', 'spalanie 3.9 kg/h', burner state 'Praca'. Back chevron '<'."),
("05_palnik_serwis","PALNIK – serwis","Service sub-screen of burner: four steppers 'Korekta powietrza [%]', 'Moc min [%]', 'Moc max [%]', 'Ilość paliwa test [kg/h]' plus 'Wartość opałowa' row; each with large value and -/+ buttons; 'Zapisz' button."),
("06_paliwo","Paliwo","Screen 'Paliwo': tall hopper graphic with fill level 65 %, '180 kg', 'czas pracy podajnika 00:42', big button 'Uzupełniono', warning chip 'Rezerwa' variant (orange)."),
("07_ogrzewanie","OGRZEWANIE 1","Screen 'OGRZEWANIE 1': cast-iron radiator illustration, set temp '21.5 °C' comfort / '18 °C' eco toggle, mode switch 'Ręczny | Pogodowy', hysteresis, room sensor calibration row, mini weekly schedule bar 0-24, on/off power button. Variant for circuits 2-4 with title 'OGRZEWANIE 2'."),
("08_cwu","CWU","Screen 'CWU': tap/water-tank illustration, tank temp '48 °C', set temp '50 °C', program chip, on/off, mini schedule."),
("09_bufor","BUFOR","Screen 'BUFOR': vertical buffer tank graphic with temperature gradient (top 72 °C, bottom 41 °C), sliders/steppers 'Temp. min (góra)' and 'Temp. max (dół)'."),
("10_solary","SOLARY","Screen 'SOLARY': collector icon with sun, collector temp '78 °C', tank temp, solar pump indicator (spinning when on), status 'Praca pompy'."),
("11_magazyn","MAGAZYN PALIWA","Screen 'DODATKOWY MAGAZYN PALIWA': storage graphic with level bar, kg, mode selector, refill button."),
("12_kaskada","KASKADA","Screen 'KASKADA': 4 stacked rows MASTER, SLAVE 1, SLAVE 2, SLAVE 3, each with boiler icon, temp, power stage bar 0-100 %, status dot (green/grey/red). Empty-slot variant greyed out."),
("13_alarmy","HISTORIA ALARMÓW","Screen 'HISTORIA ALARMÓW': scrollable list, each row: code, Polish description, date/time, active (red dot) or cleared (grey); two large scroll buttons (up / down) on the right; empty-state 'Brak alarmów'."),
("14_info","INFORMACJE O PROGRAMIE","Info screen: key-value list - 'Wersja programu v2.213', 'Model kotła Bio Compact 10 kW', 'Sterownik Estyma'. No PIN or access codes."),
("15_internet","INTERNET","Screen 'INTERNET': connection status card (connected/disconnected), toggle 'Zmiany zdalne', cloud status icon, signal bars. No credentials shown."),
("16_test","TEST WYJŚĆ","Service screen 'TEST WYJŚĆ': grid of large toggle tiles: Dmuchawa, Podajnik, Podajnik zasobnika, Pompa kotła, Pompa CO 1, Pompa CWU, Zapalarka, Zawory/Mieszacze; on state highlighted red; warning banner 'Tryb serwisowy'."),
("17_program","PROGRAM","Weekly schedule editor: rows Pn..Nd, 24 hourly cells each, tap cells toggle (red = heating); 'Kopiuj dzień' and 'Zapisz' buttons."),
("18_edycja","Edycja parametru (modal)","Modal over dimmed screen: parameter name, huge value '65 °C', -/+ round buttons, range hint 'zakres 60…90 °C', buttons 'Anuluj' and 'Zapisz'."),
("19_alarm","Baner alarmu","Overlay banner over home screen: red pulsing bar 'ALARM 51: Brak paliwa' with 'Potwierdź' button; also warning (orange) variant."),
("20_arkusz","Arkusz ikon i kolorów","Icon sheet: fan, feeder, flame, radiator, tap, tank, solar, pump, alarm, wifi, user, home, gear, on/off, chevrons in the same thin-line family, plus color and typography swatches. Output 960x544."),
]
o=["# Prompty GUI per ekran (Gemini)\n",
"Kolejność: najpierw 20 (arkusz stylu), potem 01, następnie reszta – w tej samej rozmowie, żeby zachować spójność. Dołącz zrzuty referencyjne `zasoby/ekrany/ekran_01/02/05/06/08.png`. Treść i warunki ekranów: `SPEC_GUI_DLA_GEMINI.md`. Wszystkie wartości to placeholdery.\n",
"## Wspólny wstęp (wklej przed każdym promptem)\n","```\n"+STYLE+"\n```\n"]
for k,t,p in S:
    o+= [f"## {k} – {t}\n","```\n"+p+"\n```\n"]
open('docs/PROMPTY_GUI_PER_EKRAN.md','w',encoding='utf-8').write('\n'.join(o))
