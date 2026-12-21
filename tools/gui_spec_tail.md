
## 6. Gotowy prompt dla Gemini (wklej wraz z załączonymi zrzutami `ekran_01/02/05/06/08.png` jako referencją układu)

```
Design a complete touchscreen UI kit for a pellet boiler control panel, 480x272 px landscape, capacitive touch, used in a dim boiler room.
Style: modern, dark (#1B1B1F background, #26262B panels), condensed sans-serif font (DIN / Roboto Condensed), large tabular numerals, thin-line icon family, brand accent red #E3231B (boiler color), cyan #2EC4F1 for navigation, green = OK, orange = warning, pulsing red = alarm. No heavy 3D gradients.
Fixed layout: top bar 36 px (left: "< MENU" or "EKRAN GŁ.", center: screen title, right: user icon + home icon); bottom bar 40 px (fan, feeder, status icons, settings gear button); content area 196 px. Touch targets >= 44x44 px.
Hero element: a clean illustration of a red pellet boiler with burner on the left and hopper on the right (see reference screenshots).
All labels in Polish (ąćęłńóśźż). Produce one PNG per screen, 480x272 (and 960x544 @2x):
1 Główny (boiler temp big number, state "Wyłączony/Praca/Alarm", day of week, 0-24h schedule strip, clock, outdoor temp, fuel kg, circuit tiles, MENU, on/off)
2 MENU (list with icons and ">" chevrons: Kocioł, Palnik, Ogrzewanie obwód 1, CWU, Bufor, Solary, Magazyn paliwa, Kaskada, Historia alarmów, Informacje, Internet)
3 KOCIOŁ (boiler illustration, set/actual temp, pressure bar, return temp, energy, AUTO/manual, mini schedule, hysteresis)
4 PALNIK (flame brightness, fan rpm, burner temp, power kW and %, feed kg/h) + service sub-screen (air correction, min/max power, fuel test, calorific value)
5 Paliwo (hopper level graphic, kg, "Uzupełniono" button)
6 OGRZEWANIE n (radiator, comfort/eco setpoints, manual/weather mode, hysteresis, room sensor calibration, weekly schedule, on/off)
7 CWU, 8 BUFOR (top/bottom temps, min/max), 9 SOLARY, 10 MAGAZYN PALIWA, 11 KASKADA (MASTER + SLAVE 1-3), 12 HISTORIA ALARMÓW (list), 13 INFO, 14 INTERNET, 15 TEST WYJŚĆ (output toggles grid), 16 PROGRAM (7x24 schedule grid), 17 parameter edit modal (stepper -/+, range, unit, Anuluj/Zapisz).
Also provide states: normal, pressed, disabled, error; and an alarm banner overlay.
Keep consistent spacing (8 px grid), export an icon sheet and a color/typography sheet.
```

Uwaga: wartości PID i zakresy z §5 służą jako dane zastępcze (placeholdery) w mockupach; nie wpisywać danych wrażliwych.
