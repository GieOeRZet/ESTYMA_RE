# Ekrany GUI ↔ zasoby (bitmapy, teksty, parametry)

Generowane przez `tools/ekrany_zasoby.py` + `tools/ekrany_doc.py` z drzew menu `docs/menu_tree_*.json` (crawl w emulatorze, **12 konfiguracji**).
Metoda: ekran odtworzony ze ścieżki dotknięć; zbierane odczyty tablicy tekstów i tablicy `BitmapData` (0x08064450) w oknie rysowania. Pewność: **[W]** dla „bitmapa/tekst rysowane na ekranie”, **[Ś]** dla roli (wniosek z nazwy tekstu/wyglądu).
Ekrany zależne od konfiguracji/modułów, których emulator nie odtworzył, **nie są ujęte** (np. ekrany wymagające wykrytych modułów CAN, alarmów, historii).

**Ramka UI** (bitmapy obecne na ≥30% ekranów): #79, #80, #159, #160, #170.

## Ekrany (18 unikalnych)

### Ekran 1: Wyłączony / Poniedziałek

![](../zasoby/ekrany/ekran_01.png)

- Wystąpienia: 12 konfiguracji; ścieżka: `ekran główny`
- **Teksty** (ID: pl): 6: Wyłączony; 213: Poniedziałek
- **Bitmapy specyficzne** (27): #6 (134x37), #13 (82x145), #28 (68x28), #39 (30x18), #43 (29x38), #51 (34x29), #52 (34x29), #72 (10x14), #73 (68x75), #74 (68x75), #75 (68x75), #76 (68x75), #77 (30x26), #115 (41x40), #122 (35x37), #124 (35x37), #126 (35x37), #130 (35x37), #131 (35x37), #132 (35x37), #144 (41x36), #146 (43x36), #153 (32x23), #154 (32x23), #155 (32x23), #169 (52x36), #181 (38x21)  
  Bitmapy ramki UI: 

| dotknięcie | rodzaj | parametr |
|---|---|---|
| (200,225) | nawigacja → ekran 2 |  |
| (120,75) | nawigacja → ekran 4 |  |
| (120,125) | nawigacja → ekran 4 |  |
| (120,175) | nawigacja → ekran 4 |  |
| (120,225) | nawigacja → ekran 4 |  |
| (35,250) | nawigacja → ekran 5 |  |
| (105,250) | nawigacja → ekran 4 |  |
| (185,250) | nawigacja → ekran 2 |  |
| (245,250) | nawigacja → ekran 8 |  |
| (445,250) | direct | Boiler on/off `0x2005` (0…1) |
| (330,225) | nawigacja → ekran 18 |  |
| (310,250) | nawigacja → ekran 18 |  |

### Ekran 2: Wyłączony / EKRAN GŁ. / PALNIK

![](../zasoby/ekrany/ekran_02.png)

- Wystąpienia: 12 konfiguracji; ścieżka: `(200,225)`
- **Teksty** (ID: pl): 6: Wyłączony; 38: EKRAN GŁ.; 41: PALNIK; 336: jasność=; 338: T. palnika=; 343: moc[kW]=; 344: moc[%]=; 345: spalanie[kg/h]=
- **Bitmapy specyficzne** (20): #8 (34x27), #9 (34x27), #10 (34x27), #17 (149x99), #36 (34x27), #37 (34x27), #38 (34x27), #40 (34x27), #41 (34x27), #42 (34x27), #58 (34x27), #59 (34x27), #65 (34x27), #66 (34x27), #67 (34x27), #94 (39x23), #108 (20x7), #169 (52x36), #171 (1x47), #182 (41x30)  
  Bitmapy ramki UI: #79, #159, #160, #170

| dotknięcie | rodzaj | parametr |
|---|---|---|
| (330,225) | nawigacja → ekran 3 |  |
| (245,250) | nawigacja → ekran 3 |  |
| (310,250) | nawigacja → ekran 3 |  |
| (375,250) | nawigacja → ekran 3 |  |
| (445,250) | nawigacja → ekran 3 |  |
| (410,20) | nawigacja → ekran 1 |  |

### Ekran 3: Korekta powietrza [%] / Moc min [%] / Moc max [%]

![](../zasoby/ekrany/ekran_03.png)

- Wystąpienia: 12 konfiguracji; ścieżka: `(200,225) → (330,225)`
- **Teksty** (ID: pl): 143: Korekta powietrza [%]; 147: Moc min [%]; 148: Moc max [%]; 149: Ilość paliwa test [kg/h]; 150: Wartość opałowa [kWh/kg]
- **Bitmapy specyficzne** (0):   
  Bitmapy ramki UI: #80

| dotknięcie | rodzaj | parametr |
|---|---|---|
| (200,75) | nawigacja → ? |  |
| (200,125) | nawigacja → ? |  |
| (200,175) | nawigacja → ? |  |
| (200,225) | nawigacja → ? |  |
| (120,75) | nawigacja → ? |  |
| (120,125) | nawigacja → ? |  |
| (120,175) | nawigacja → ? |  |
| (120,225) | nawigacja → ? |  |
| (330,75) | nawigacja → ? |  |
| (330,125) | nawigacja → ? |  |
| (330,175) | nawigacja → ? |  |
| (330,225) | nawigacja → ? |  |
| (35,250) | nawigacja → ? |  |
| (105,250) | nawigacja → ? |  |
| (185,250) | nawigacja → ? |  |
| (245,250) | nawigacja → ? |  |
| (310,250) | nawigacja → ? |  |
| (375,250) | nawigacja → ? |  |
| (445,250) | nawigacja → ? |  |
| (410,20) | nawigacja → ? |  |
| (200,75) | nawigacja → ekran 3 |  |
| (200,125) | nawigacja → ekran 3 |  |
| (200,175) | nawigacja → ekran 3 |  |
| (200,225) | nawigacja → ekran 3 |  |
| (120,75) | nawigacja → ekran 3 |  |
| (120,125) | nawigacja → ekran 3 |  |
| (120,175) | nawigacja → ekran 3 |  |
| (120,225) | nawigacja → ekran 3 |  |
| (330,75) | nawigacja → ekran 3 |  |
| (330,125) | nawigacja → ekran 3 |  |
| (330,175) | nawigacja → ekran 3 |  |
| (330,225) | nawigacja → ekran 3 |  |
| (35,250) | nawigacja → ekran 3 |  |
| (105,250) | nawigacja → ekran 3 |  |
| (185,250) | nawigacja → ekran 3 |  |
| (245,250) | nawigacja → ekran 3 |  |
| (310,250) | nawigacja → ekran 3 |  |
| (375,250) | nawigacja → ekran 3 |  |
| (445,250) | nawigacja → ekran 3 |  |
| (410,20) | nawigacja → ekran 1 |  |

### Ekran 4: Paliwo / Poniedziałek / E

![](../zasoby/ekrany/ekran_04.png)

- Wystąpienia: 12 konfiguracji; ścieżka: `(120,75)`
- **Teksty** (ID: pl): 37: Paliwo; 213: Poniedziałek; 477: E
- **Bitmapy specyficzne** (28): #6 (134x37), #13 (82x145), #28 (68x28), #39 (30x18), #48 (29x155), #49 (29x155), #50 (57x43), #51 (34x29), #54 (118x209), #74 (68x75), #75 (68x75), #76 (68x75), #104 (52x36), #110 (52x36), #112 (10x242), #113 (10x242), #114 (10x242), #115 (41x40), #119 (52x36), #122 (35x37), #144 (41x36), #146 (43x36), #153 (32x23), #154 (32x23), #155 (32x23), #168 (52x36), #169 (52x36), #181 (38x21)  
  Bitmapy ramki UI: 

| dotknięcie | rodzaj | parametr |
|---|---|---|
| (245,250) | direct | Refueling need request `0x2266` (0…1) |
| (445,250) | nawigacja → ekran 1 |  |

### Ekran 5: MENU

![](../zasoby/ekrany/ekran_05.png)

- Wystąpienia: 12 konfiguracji; ścieżka: `(35,250)`
- **Teksty** (ID: pl): 39: MENU
- **Bitmapy specyficzne** (0):   
  Bitmapy ramki UI: #79

| dotknięcie | rodzaj | parametr |
|---|---|---|
| (200,75) | nawigacja → ekran 6 |  |
| (200,125) | nawigacja → ekran 7 |  |
| (200,175) | nawigacja → ekran 8 |  |
| (200,225) | nawigacja → ekran 9 |  |
| (120,75) | direct | Statistics - total energy produced [kWh] `0x3628` (0…4294967295) |
| (120,125) | nawigacja → ekran 7 |  |
| (120,175) | nawigacja → ekran 8 |  |
| (120,225) | nawigacja → ekran 9 |  |
| (330,75) | nawigacja → ekran 6 |  |
| (330,125) | nawigacja → ekran 7 |  |
| (330,175) | nawigacja → ekran 8 |  |
| (330,225) | nawigacja → ekran 9 |  |
| (35,250) | nawigacja → ekran 10 |  |
| (105,250) | nawigacja → ekran 10 |  |
| (185,250) | nawigacja → ekran 10 |  |
| (245,250) | nawigacja → ekran 10 |  |
| (310,250) | nawigacja → ekran 10 |  |
| (375,250) | nawigacja → ekran 10 |  |
| (445,250) | nawigacja → ekran 10 |  |
| (410,20) | nawigacja → ekran 1 |  |
| (120,75) | nawigacja → ekran 6 |  |
| (330,75) | direct | Statistics - total energy produced [kWh] `0x3628` (0…4294967295) |
| (200,225) | nawigacja → ekran 14 |  |
| (120,225) | nawigacja → ekran 14 |  |
| (330,225) | nawigacja → ekran 14 |  |
| (35,250) | nawigacja → ekran 16 |  |
| (105,250) | nawigacja → ekran 16 |  |
| (185,250) | nawigacja → ekran 16 |  |
| (245,250) | nawigacja → ekran 16 |  |
| (310,250) | nawigacja → ekran 16 |  |
| (375,250) | nawigacja → ekran 16 |  |
| (445,250) | nawigacja → ekran 16 |  |
| (35,250) | nawigacja → ekran 9 |  |
| (105,250) | nawigacja → ekran 9 |  |
| (185,250) | nawigacja → ekran 9 |  |
| (245,250) | nawigacja → ekran 9 |  |
| (310,250) | nawigacja → ekran 9 |  |
| (375,250) | nawigacja → ekran 9 |  |
| (445,250) | nawigacja → ekran 9 |  |
| (200,225) | nawigacja → ekran 16 |  |
| (120,225) | nawigacja → ekran 16 |  |
| (330,225) | nawigacja → ekran 16 |  |
| (200,225) | nawigacja → ekran 18 |  |
| (120,225) | nawigacja → ekran 18 |  |
| (330,225) | nawigacja → ekran 18 |  |
| (200,225) | nawigacja → ? |  |
| (120,225) | nawigacja → ? |  |
| (330,225) | nawigacja → ? |  |

### Ekran 6: KOCIOŁ

![](../zasoby/ekrany/ekran_06.png)

- Wystąpienia: 12 konfiguracji; ścieżka: `(35,250) → (200,75)`
- **Teksty** (ID: pl): 40: KOCIOŁ
- **Bitmapy specyficzne** (7): #6 (134x37), #13 (82x145), #34 (34x27), #35 (34x27), #122 (35x37), #138 (19x19), #171 (1x47)  
  Bitmapy ramki UI: #79, #159, #160, #170

| dotknięcie | rodzaj | parametr |
|---|---|---|
| (200,125) | direct | Statistics - total energy produced [kWh] `0x3628` (0…4294967295) |
| (200,175) | direct | Statistics - total energy produced [kWh] `0x3628` (0…4294967295) |
| (120,75) | direct | Statistics - total energy produced [kWh] `0x3628` (0…4294967295) |
| (120,125) | direct | Statistics - total energy produced [kWh] `0x3628` (0…4294967295) |
| (120,225) | direct | Statistics - total energy produced [kWh] `0x3628` (0…4294967295) |
| (330,75) | direct | Statistics - total energy produced [kWh] `0x3628` (0…4294967295) |
| (330,175) | direct | Statistics - total energy produced [kWh] `0x3628` (0…4294967295) |
| (330,225) | direct | Statistics - total energy produced [kWh] `0x3628` (0…4294967295) |
| (35,250) | direct | Statistics - total energy produced [kWh] `0x3628` (0…4294967295) |
| (185,250) | direct | Statistics - total energy produced [kWh] `0x3628` (0…4294967295) |
| (245,250) | nawigacja → ? |  |
| (310,250) | nawigacja → ? |  |
| (375,250) | nawigacja → ? |  |
| (445,250) | direct | Statistics - total energy produced [kWh] `0x3628` (0…4294967295) |
| (410,20) | direct | Statistics - total energy produced [kWh] `0x3628` (0…4294967295) |
| (200,225) | direct | Statistics - total energy produced [kWh] `0x3628` (0…4294967295) |
| (330,125) | direct | Statistics - total energy produced [kWh] `0x3628` (0…4294967295) |
| (245,250) | nawigacja → ekran 11 |  |
| (310,250) | nawigacja → ekran 11 |  |
| (375,250) | direct | Statistics - total energy produced [kWh] `0x3628` (0…4294967295) |
| (120,175) | direct | Statistics - total energy produced [kWh] `0x3628` (0…4294967295) |
| (330,225) | nawigacja → ekran 11 |  |
| (105,250) | direct | Statistics - total energy produced [kWh] `0x3628` (0…4294967295) |
| (245,250) | direct | Statistics - total energy produced [kWh] `0x3628` (0…4294967295) |
| (310,250) | direct | Statistics - total energy produced [kWh] `0x3628` (0…4294967295) |
| (445,250) | nawigacja → ekran 11 |  |
| (410,20) | nawigacja → ekran 1 |  |
| (375,250) | nawigacja → ekran 11 |  |

### Ekran 7: Wyłączony / MENU / PALNIK

![](../zasoby/ekrany/ekran_07.png)

- Wystąpienia: 12 konfiguracji; ścieżka: `(35,250) → (200,125)`
- **Teksty** (ID: pl): 6: Wyłączony; 39: MENU; 41: PALNIK; 336: jasność=; 338: T. palnika=; 343: moc[kW]=; 344: moc[%]=; 345: spalanie[kg/h]=; 436: <
- **Bitmapy specyficzne** (20): #8 (34x27), #9 (34x27), #10 (34x27), #17 (149x99), #36 (34x27), #37 (34x27), #38 (34x27), #40 (34x27), #41 (34x27), #42 (34x27), #58 (34x27), #59 (34x27), #65 (34x27), #66 (34x27), #67 (34x27), #94 (39x23), #108 (20x7), #169 (52x36), #171 (1x47), #182 (41x30)  
  Bitmapy ramki UI: #79, #159, #160, #170

| dotknięcie | rodzaj | parametr |
|---|---|---|
| (330,225) | nawigacja → ? |  |
| (245,250) | nawigacja → ? |  |
| (310,250) | nawigacja → ? |  |
| (375,250) | nawigacja → ? |  |
| (445,250) | nawigacja → ? |  |
| (410,20) | nawigacja → ? |  |
| (330,225) | nawigacja → ekran 3 |  |
| (245,250) | nawigacja → ekran 3 |  |
| (310,250) | nawigacja → ekran 3 |  |
| (375,250) | nawigacja → ekran 3 |  |
| (445,250) | nawigacja → ekran 3 |  |
| (410,20) | nawigacja → ekran 1 |  |

### Ekran 8: OGRZEWANIE 1

![](../zasoby/ekrany/ekran_08.png)

- Wystąpienia: 12 konfiguracji; ścieżka: `(35,250) → (200,175)`
- **Teksty** (ID: pl): 42: OGRZEWANIE 1
- **Bitmapy specyficzne** (8): #6 (134x37), #130 (35x37), #138 (19x19), #148 (31x89), #149 (12x89), #150 (5x89), #158 (98x16), #171 (1x47)  
  Bitmapy ramki UI: #79, #159, #160, #170

| dotknięcie | rodzaj | parametr |
|---|---|---|
| (330,225) | nawigacja → ? |  |
| (245,250) | nawigacja → ? |  |
| (310,250) | nawigacja → ? |  |
| (375,250) | nawigacja → ? |  |
| (445,250) | nawigacja → ? |  |
| (410,20) | nawigacja → ? |  |
| (330,225) | nawigacja → ekran 12 |  |
| (245,250) | nawigacja → ekran 12 |  |
| (310,250) | nawigacja → ekran 12 |  |
| (375,250) | nawigacja → ekran 12 |  |
| (445,250) | nawigacja → ekran 12 |  |
| (410,20) | nawigacja → ekran 1 |  |

### Ekran 9: MENU / HISTORIA ALARMÓW

![](../zasoby/ekrany/ekran_09.png)

- Wystąpienia: 10 konfiguracji; ścieżka: `(35,250) → (200,225)`
- **Teksty** (ID: pl): 39: MENU; 51: HISTORIA ALARMÓW
- **Bitmapy specyficzne** (2): #71 (367x1), #94 (39x23)  
  Bitmapy ramki UI: #79

| dotknięcie | rodzaj | parametr |
|---|---|---|
| (410,20) | nawigacja → ? |  |
| (410,20) | nawigacja → ekran 1 |  |

### Ekran 10: INFO

![](../zasoby/ekrany/ekran_10.png)

- Wystąpienia: 7 konfiguracji; ścieżka: `(35,250) → (35,250)`
- **Teksty** (ID: pl): 52: INFO
- **Bitmapy specyficzne** (0):   
  Bitmapy ramki UI: #79

| dotknięcie | rodzaj | parametr |
|---|---|---|
| (410,20) | nawigacja → ? |  |
| (410,20) | nawigacja → ekran 1 |  |

### Ekran 11: Temperatura zadana  [°C] / Histereza załączenia [°C] / Histereza wyłączenia [°C]

![](../zasoby/ekrany/ekran_11.png)

- Wystąpienia: 11 konfiguracji; ścieżka: `(35,250) → (200,75) → (245,250)`
- **Teksty** (ID: pl): 35: Temperatura zadana  [°C]; 98: Histereza załączenia [°C]; 99: Histereza wyłączenia [°C]
- **Bitmapy specyficzne** (0):   
  Bitmapy ramki UI: #80

| dotknięcie | rodzaj | parametr |
|---|---|---|
| (200,75) | nawigacja → ekran 11 |  |
| (200,125) | nawigacja → ekran 11 |  |
| (200,175) | nawigacja → ekran 11 |  |
| (120,75) | nawigacja → ekran 11 |  |
| (120,125) | nawigacja → ekran 11 |  |
| (120,175) | nawigacja → ekran 11 |  |
| (330,75) | nawigacja → ekran 11 |  |
| (330,125) | nawigacja → ekran 11 |  |
| (330,175) | nawigacja → ekran 11 |  |
| (410,20) | nawigacja → ekran 1 |  |
| (200,75) | nawigacja → ? |  |
| (200,125) | nawigacja → ? |  |
| (200,175) | nawigacja → ? |  |
| (120,75) | nawigacja → ? |  |
| (120,125) | nawigacja → ? |  |
| (120,175) | nawigacja → ? |  |
| (330,75) | nawigacja → ? |  |
| (330,125) | nawigacja → ? |  |
| (330,175) | nawigacja → ? |  |
| (410,20) | nawigacja → ? |  |

### Ekran 12: Temperatura komfortowa [°C] / Temperatura ekonomiczna [°C] / Histereza [°C]

![](../zasoby/ekrany/ekran_12.png)

- Wystąpienia: 11 konfiguracji; ścieżka: `(35,250) → (200,175) → (330,225)`
- **Teksty** (ID: pl): 93: Temperatura komfortowa [°C]; 94: Temperatura ekonomiczna [°C]; 97: Histereza [°C]; 107: Tryb pracy; 109: Kalibracja czujnika pok. [°C]; 172: ręczny
- **Bitmapy specyficzne** (0):   
  Bitmapy ramki UI: #80

| dotknięcie | rodzaj | parametr |
|---|---|---|
| (200,75) | nawigacja → ekran 12 |  |
| (200,125) | nawigacja → ekran 12 |  |
| (200,175) | nawigacja → ekran 12 |  |
| (200,225) | nawigacja → ekran 12 |  |
| (120,75) | nawigacja → ekran 12 |  |
| (120,125) | nawigacja → ekran 12 |  |
| (120,175) | nawigacja → ekran 12 |  |
| (120,225) | nawigacja → ekran 12 |  |
| (330,75) | nawigacja → ekran 12 |  |
| (330,125) | nawigacja → ekran 12 |  |
| (330,175) | nawigacja → ekran 12 |  |
| (330,225) | nawigacja → ekran 12 |  |
| (35,250) | nawigacja → ekran 13 |  |
| (105,250) | nawigacja → ekran 13 |  |
| (185,250) | nawigacja → ekran 13 |  |
| (245,250) | nawigacja → ekran 13 |  |
| (310,250) | nawigacja → ekran 13 |  |
| (375,250) | nawigacja → ekran 13 |  |
| (445,250) | nawigacja → ekran 13 |  |
| (410,20) | nawigacja → ekran 1 |  |
| (200,75) | nawigacja → ? |  |
| (200,125) | nawigacja → ? |  |
| (200,175) | nawigacja → ? |  |
| (200,225) | nawigacja → ? |  |
| (120,75) | nawigacja → ? |  |
| (120,125) | nawigacja → ? |  |
| (120,175) | nawigacja → ? |  |
| (120,225) | nawigacja → ? |  |
| (330,75) | nawigacja → ? |  |
| (330,125) | nawigacja → ? |  |
| (330,175) | nawigacja → ? |  |
| (330,225) | nawigacja → ? |  |
| (35,250) | nawigacja → ? |  |
| (105,250) | nawigacja → ? |  |
| (185,250) | nawigacja → ? |  |
| (245,250) | nawigacja → ? |  |
| (310,250) | nawigacja → ? |  |
| (375,250) | nawigacja → ? |  |
| (445,250) | nawigacja → ? |  |
| (410,20) | nawigacja → ? |  |

### Ekran 13: Temperatura komfortowa [°C] / Temperatura ekonomiczna [°C] / Histereza [°C]

![](../zasoby/ekrany/ekran_13.png)

- Wystąpienia: 6 konfiguracji; ścieżka: `(35,250) → (200,175) → (330,225) → (35,250)`
- **Teksty** (ID: pl): 93: Temperatura komfortowa [°C]; 94: Temperatura ekonomiczna [°C]; 97: Histereza [°C]; 107: Tryb pracy; 109: Kalibracja czujnika pok. [°C]; 172: ręczny; 173: pogodowy
- **Bitmapy specyficzne** (6): #110 (52x36), #112 (10x242), #113 (10x242), #114 (10x242), #151 (30x31), #152 (30x31)  
  Bitmapy ramki UI: #80

| dotknięcie | rodzaj | parametr |
|---|---|---|
| (445,250) | nawigacja → ekran 12 |  |
| (445,250) | nawigacja → ? |  |
| (445,250) | nawigacja → ? |  |

### Ekran 14: BUFOR

![](../zasoby/ekrany/ekran_14.png)

- Wystąpienia: 2 konfiguracji; ścieżka: `(35,250) → (200,225)`
- **Teksty** (ID: pl): 47: BUFOR
- **Bitmapy specyficzne** (3): #15 (21x126), #138 (19x19), #179 (67x151)  
  Bitmapy ramki UI: #79, #160

| dotknięcie | rodzaj | parametr |
|---|---|---|
| (330,225) | nawigacja → ekran 15 |  |
| (245,250) | nawigacja → ekran 15 |  |
| (310,250) | nawigacja → ekran 15 |  |
| (375,250) | nawigacja → ekran 15 |  |
| (445,250) | nawigacja → ekran 15 |  |
| (410,20) | nawigacja → ekran 1 |  |

### Ekran 15: Temp. minimalna (góra) [°C] / Temp. maksymalna (dół) [°C]

![](../zasoby/ekrany/ekran_15.png)

- Wystąpienia: 2 konfiguracji; ścieżka: `(35,250) → (200,225) → (330,225)`
- **Teksty** (ID: pl): 138: Temp. minimalna (góra) [°C]; 139: Temp. maksymalna (dół) [°C]
- **Bitmapy specyficzne** (0):   
  Bitmapy ramki UI: #80

| dotknięcie | rodzaj | parametr |
|---|---|---|
| (200,75) | nawigacja → ? |  |
| (200,125) | nawigacja → ? |  |
| (120,75) | nawigacja → ? |  |
| (120,125) | nawigacja → ? |  |
| (330,75) | nawigacja → ? |  |
| (330,125) | nawigacja → ? |  |
| (410,20) | nawigacja → ? |  |

### Ekran 16: KASKADA / Stopień mocy 

![](../zasoby/ekrany/ekran_16.png)

- Wystąpienia: 2 konfiguracji; ścieżka: `(35,250) → (35,250)`
- **Teksty** (ID: pl): 58: KASKADA; 348: Stopień mocy 
- **Bitmapy specyficzne** (2): #14 (54x100), #25 (10x9)  
  Bitmapy ramki UI: #79, #159, #160, #170

| dotknięcie | rodzaj | parametr |
|---|---|---|
| (330,225) | nawigacja → ekran 17 |  |
| (245,250) | nawigacja → ekran 17 |  |
| (310,250) | nawigacja → ekran 17 |  |
| (375,250) | nawigacja → ekran 17 |  |
| (445,250) | nawigacja → ekran 17 |  |
| (410,20) | nawigacja → ekran 1 |  |

### Ekran 17: Master stopień mocy / Slave 1 stopień mocy / Slave 2 stopień mocy

![](../zasoby/ekrany/ekran_17.png)

- Wystąpienia: 2 konfiguracji; ścieżka: `(35,250) → (35,250) → (330,225)`
- **Teksty** (ID: pl): 392: Master stopień mocy; 393: Slave 1 stopień mocy; 394: Slave 2 stopień mocy; 395: Slave 3 stopień mocy; 403: Liczba kotłów slave
- **Bitmapy specyficzne** (0):   
  Bitmapy ramki UI: #80

| dotknięcie | rodzaj | parametr |
|---|---|---|
| (200,75) | nawigacja → ? |  |
| (200,125) | nawigacja → ? |  |
| (200,175) | nawigacja → ? |  |
| (200,225) | nawigacja → ? |  |
| (120,75) | nawigacja → ? |  |
| (120,125) | nawigacja → ? |  |
| (120,175) | nawigacja → ? |  |
| (120,225) | nawigacja → ? |  |
| (330,75) | nawigacja → ? |  |
| (330,125) | nawigacja → ? |  |
| (330,175) | nawigacja → ? |  |
| (330,225) | nawigacja → ? |  |
| (35,250) | nawigacja → ? |  |
| (105,250) | nawigacja → ? |  |
| (185,250) | nawigacja → ? |  |
| (245,250) | nawigacja → ? |  |
| (310,250) | nawigacja → ? |  |
| (375,250) | nawigacja → ? |  |
| (445,250) | nawigacja → ? |  |
| (410,20) | nawigacja → ? |  |

### Ekran 18: OGRZEWANIE 2

![](../zasoby/ekrany/ekran_18.png)

- Wystąpienia: 1 konfiguracji; ścieżka: `(330,225)`
- **Teksty** (ID: pl): 43: OGRZEWANIE 2
- **Bitmapy specyficzne** (8): #6 (134x37), #130 (35x37), #138 (19x19), #148 (31x89), #149 (12x89), #150 (5x89), #158 (98x16), #171 (1x47)  
  Bitmapy ramki UI: #79, #159, #160, #170

| dotknięcie | rodzaj | parametr |
|---|---|---|
| (330,225) | nawigacja → ekran 12 |  |
| (245,250) | nawigacja → ekran 12 |  |
| (310,250) | nawigacja → ekran 12 |  |
| (375,250) | nawigacja → ekran 12 |  |
| (445,250) | nawigacja → ekran 12 |  |
| (410,20) | nawigacja → ekran 1 |  |

## Bitmapa → ekrany

| # | rozmiar | alfa | ekrany |
|---|---|---|---|
| 0 | 270x124 | - | — (nie zaobserwowana w odtworzonych ekranach) |
| 1 | 34x27 | - | — (nie zaobserwowana w odtworzonych ekranach) |
| 2 | 27x27 | A8 | — (nie zaobserwowana w odtworzonych ekranach) |
| 3 | 18x12 | A8 | — (nie zaobserwowana w odtworzonych ekranach) |
| 4 | 12x18 | A8 | — (nie zaobserwowana w odtworzonych ekranach) |
| 5 | 18x12 | A8 | — (nie zaobserwowana w odtworzonych ekranach) |
| 6 | 134x37 | A8 | 1, 4, 6, 8, 18 |
| 7 | 134x37 | A8 | — (nie zaobserwowana w odtworzonych ekranach) |
| 8 | 34x27 | - | 2, 7 |
| 9 | 34x27 | - | 2, 7 |
| 10 | 34x27 | - | 2, 7 |
| 11 | 105x126 | A8 | — (nie zaobserwowana w odtworzonych ekranach) |
| 12 | 108x141 | A8 | — (nie zaobserwowana w odtworzonych ekranach) |
| 13 | 82x145 | A8 | 1, 4, 6 |
| 14 | 54x100 | - | 16 |
| 15 | 21x126 | - | 14 |
| 16 | 20x34 | A8 | — (nie zaobserwowana w odtworzonych ekranach) |
| 17 | 149x99 | - | 2, 7 |
| 18 | 30x30 | A8 | — (nie zaobserwowana w odtworzonych ekranach) |
| 19 | 30x31 | A8 | — (nie zaobserwowana w odtworzonych ekranach) |
| 20 | 30x31 | A8 | — (nie zaobserwowana w odtworzonych ekranach) |
| 21 | 279x61 | A8 | — (nie zaobserwowana w odtworzonych ekranach) |
| 22 | 284x35 | A8 | — (nie zaobserwowana w odtworzonych ekranach) |
| 23 | 8x158 | - | — (nie zaobserwowana w odtworzonych ekranach) |
| 24 | 279x61 | A8 | — (nie zaobserwowana w odtworzonych ekranach) |
| 25 | 10x9 | - | 16 |
| 26 | 18x21 | A8 | — (nie zaobserwowana w odtworzonych ekranach) |
| 27 | 68x28 | A8 | — (nie zaobserwowana w odtworzonych ekranach) |
| 28 | 68x28 | A8 | 1, 4 |
| 29 | 11x21 | A8 | — (nie zaobserwowana w odtworzonych ekranach) |
| 30 | 11x21 | A8 | — (nie zaobserwowana w odtworzonych ekranach) |
| 31 | 68x28 | A8 | — (nie zaobserwowana w odtworzonych ekranach) |
| 32 | 68x28 | A8 | — (nie zaobserwowana w odtworzonych ekranach) |
| 33 | 30x30 | - | — (nie zaobserwowana w odtworzonych ekranach) |
| 34 | 34x27 | - | 6 |
| 35 | 34x27 | - | 6 |
| 36 | 34x27 | - | 2, 7 |
| 37 | 34x27 | - | 2, 7 |
| 38 | 34x27 | - | 2, 7 |
| 39 | 30x18 | A8 | 1, 4 |
| 40 | 34x27 | - | 2, 7 |
| 41 | 34x27 | - | 2, 7 |
| 42 | 34x27 | - | 2, 7 |
| 43 | 29x38 | A8 | 1 |
| 44 | 25x33 | A8 | — (nie zaobserwowana w odtworzonych ekranach) |
| 45 | 29x38 | A8 | — (nie zaobserwowana w odtworzonych ekranach) |
| 46 | 34x19 | A8 | — (nie zaobserwowana w odtworzonych ekranach) |
| 47 | 9x21 | A8 | — (nie zaobserwowana w odtworzonych ekranach) |
| 48 | 29x155 | - | 4 |
| 49 | 29x155 | - | 4 |
| 50 | 57x43 | A8 | 4 |
| 51 | 34x29 | A8 | 1, 4 |
| 52 | 34x29 | A8 | 1 |
| 53 | 34x29 | A8 | — (nie zaobserwowana w odtworzonych ekranach) |
| 54 | 118x209 | - | 4 |
| 55 | 35x37 | A8 | — (nie zaobserwowana w odtworzonych ekranach) |
| 56 | 20x20 | A8 | — (nie zaobserwowana w odtworzonych ekranach) |
| 57 | 20x20 | A8 | — (nie zaobserwowana w odtworzonych ekranach) |
| 58 | 34x27 | - | 2, 7 |
| 59 | 34x27 | - | 2, 7 |
| 60 | 34x27 | - | — (nie zaobserwowana w odtworzonych ekranach) |
| 61 | 34x27 | - | — (nie zaobserwowana w odtworzonych ekranach) |
| 62 | 38x56 | - | — (nie zaobserwowana w odtworzonych ekranach) |
| 63 | 17x31 | A8 | — (nie zaobserwowana w odtworzonych ekranach) |
| 64 | 10x24 | A8 | — (nie zaobserwowana w odtworzonych ekranach) |
| 65 | 34x27 | - | 2, 7 |
| 66 | 34x27 | - | 2, 7 |
| 67 | 34x27 | - | 2, 7 |
| 68 | 10x9 | - | — (nie zaobserwowana w odtworzonych ekranach) |
| 69 | 46x46 | A8 | — (nie zaobserwowana w odtworzonych ekranach) |
| 70 | 33x33 | A8 | — (nie zaobserwowana w odtworzonych ekranach) |
| 71 | 367x1 | A8 | 9 |
| 72 | 10x14 | A8 | 1 |
| 73 | 68x75 | - | 1 |
| 74 | 68x75 | - | 1, 4 |
| 75 | 68x75 | - | 1, 4 |
| 76 | 68x75 | - | 1, 4 |
| 77 | 30x26 | A8 | 1 |
| 78 | 39x50 | - | — (nie zaobserwowana w odtworzonych ekranach) |
| 79 | 480x45 | - | 2, 5, 6, 7, 8, 9, 10, 14, 16, 18 |
| 80 | 440x1 | - | 3, 11, 12, 13, 15, 17 |
| 81 | 440x50 | - | — (nie zaobserwowana w odtworzonych ekranach) |
| 82 | 39x50 | - | — (nie zaobserwowana w odtworzonych ekranach) |
| 83 | 39x50 | - | — (nie zaobserwowana w odtworzonych ekranach) |
| 84 | 39x50 | - | — (nie zaobserwowana w odtworzonych ekranach) |
| 85 | 39x50 | - | — (nie zaobserwowana w odtworzonych ekranach) |
| 86 | 39x50 | - | — (nie zaobserwowana w odtworzonych ekranach) |
| 87 | 39x50 | - | — (nie zaobserwowana w odtworzonych ekranach) |
| 88 | 39x50 | - | — (nie zaobserwowana w odtworzonych ekranach) |
| 89 | 39x50 | - | — (nie zaobserwowana w odtworzonych ekranach) |
| 90 | 39x50 | - | — (nie zaobserwowana w odtworzonych ekranach) |
| 91 | 39x23 | A8 | — (nie zaobserwowana w odtworzonych ekranach) |
| 92 | 39x23 | A8 | — (nie zaobserwowana w odtworzonych ekranach) |
| 93 | 39x23 | A8 | — (nie zaobserwowana w odtworzonych ekranach) |
| 94 | 39x23 | A8 | 2, 7, 9 |
| 95 | 39x50 | - | — (nie zaobserwowana w odtworzonych ekranach) |
| 96 | 39x50 | - | — (nie zaobserwowana w odtworzonych ekranach) |
| 97 | 39x50 | - | — (nie zaobserwowana w odtworzonych ekranach) |
| 98 | 39x50 | - | — (nie zaobserwowana w odtworzonych ekranach) |
| 99 | 39x50 | - | — (nie zaobserwowana w odtworzonych ekranach) |
| 100 | 39x50 | A8 | — (nie zaobserwowana w odtworzonych ekranach) |
| 101 | 39x50 | - | — (nie zaobserwowana w odtworzonych ekranach) |
| 102 | 155x38 | A8 | — (nie zaobserwowana w odtworzonych ekranach) |
| 103 | 155x38 | A8 | — (nie zaobserwowana w odtworzonych ekranach) |
| 104 | 52x36 | A8 | 4 |
| 105 | 34x27 | - | — (nie zaobserwowana w odtworzonych ekranach) |
| 106 | 15x4 | A8 | — (nie zaobserwowana w odtworzonych ekranach) |
| 107 | 15x4 | A8 | — (nie zaobserwowana w odtworzonych ekranach) |
| 108 | 20x7 | A8 | 2, 7 |
| 109 | 20x7 | A8 | — (nie zaobserwowana w odtworzonych ekranach) |
| 110 | 52x36 | A8 | 4, 13 |
| 111 | 52x36 | A8 | — (nie zaobserwowana w odtworzonych ekranach) |
| 112 | 10x242 | A8 | 4, 13 |
| 113 | 10x242 | A8 | 4, 13 |
| 114 | 10x242 | A8 | 4, 13 |
| 115 | 41x40 | A8 | 1, 4 |
| 116 | 20x35 | A8 | — (nie zaobserwowana w odtworzonych ekranach) |
| 117 | 155x38 | A8 | — (nie zaobserwowana w odtworzonych ekranach) |
| 118 | 155x38 | A8 | — (nie zaobserwowana w odtworzonych ekranach) |
| 119 | 52x36 | A8 | 4 |
| 120 | 35x37 | A8 | — (nie zaobserwowana w odtworzonych ekranach) |
| 121 | 35x37 | A8 | — (nie zaobserwowana w odtworzonych ekranach) |
| 122 | 35x37 | A8 | 1, 4, 6 |
| 123 | 35x37 | A8 | — (nie zaobserwowana w odtworzonych ekranach) |
| 124 | 35x37 | A8 | 1 |
| 125 | 35x37 | A8 | — (nie zaobserwowana w odtworzonych ekranach) |
| 126 | 35x37 | A8 | 1 |
| 127 | 35x37 | A8 | — (nie zaobserwowana w odtworzonych ekranach) |
| 128 | 35x37 | A8 | — (nie zaobserwowana w odtworzonych ekranach) |
| 129 | 35x37 | A8 | — (nie zaobserwowana w odtworzonych ekranach) |
| 130 | 35x37 | A8 | 1, 8, 18 |
| 131 | 35x37 | A8 | 1 |
| 132 | 35x37 | A8 | 1 |
| 133 | 35x37 | A8 | — (nie zaobserwowana w odtworzonych ekranach) |
| 134 | 35x37 | A8 | — (nie zaobserwowana w odtworzonych ekranach) |
| 135 | 35x37 | A8 | — (nie zaobserwowana w odtworzonych ekranach) |
| 136 | 35x37 | A8 | — (nie zaobserwowana w odtworzonych ekranach) |
| 137 | 35x37 | A8 | — (nie zaobserwowana w odtworzonych ekranach) |
| 138 | 19x19 | A8 | 6, 8, 14, 18 |
| 139 | 19x19 | A8 | — (nie zaobserwowana w odtworzonych ekranach) |
| 140 | 19x19 | A8 | — (nie zaobserwowana w odtworzonych ekranach) |
| 141 | 19x19 | A8 | — (nie zaobserwowana w odtworzonych ekranach) |
| 142 | 19x19 | A8 | — (nie zaobserwowana w odtworzonych ekranach) |
| 143 | 19x19 | A8 | — (nie zaobserwowana w odtworzonych ekranach) |
| 144 | 41x36 | A8 | 1, 4 |
| 145 | 41x36 | A8 | — (nie zaobserwowana w odtworzonych ekranach) |
| 146 | 43x36 | A8 | 1, 4 |
| 147 | 43x36 | A8 | — (nie zaobserwowana w odtworzonych ekranach) |
| 148 | 31x89 | - | 8, 18 |
| 149 | 12x89 | - | 8, 18 |
| 150 | 5x89 | - | 8, 18 |
| 151 | 30x31 | A8 | 13 |
| 152 | 30x31 | A8 | 13 |
| 153 | 32x23 | A8 | 1, 4 |
| 154 | 32x23 | A8 | 1, 4 |
| 155 | 32x23 | A8 | 1, 4 |
| 156 | 27x27 | A8 | — (nie zaobserwowana w odtworzonych ekranach) |
| 157 | 370x24 | A8 | — (nie zaobserwowana w odtworzonych ekranach) |
| 158 | 98x16 | A8 | 8, 18 |
| 159 | 31x49 | A8 | 2, 6, 7, 8, 16, 18 |
| 160 | 241x49 | - | 2, 6, 7, 8, 14, 16, 18 |
| 161 | 241x49 | - | — (nie zaobserwowana w odtworzonych ekranach) |
| 162 | 23x21 | A8 | — (nie zaobserwowana w odtworzonych ekranach) |
| 163 | 301x16 | A8 | — (nie zaobserwowana w odtworzonych ekranach) |
| 164 | 6x166 | A8 | — (nie zaobserwowana w odtworzonych ekranach) |
| 165 | 301x16 | A8 | — (nie zaobserwowana w odtworzonych ekranach) |
| 166 | 6x166 | A8 | — (nie zaobserwowana w odtworzonych ekranach) |
| 167 | 301x16 | A8 | — (nie zaobserwowana w odtworzonych ekranach) |
| 168 | 52x36 | A8 | 4 |
| 169 | 52x36 | A8 | 1, 2, 4, 7 |
| 170 | 241x1 | - | 2, 6, 7, 8, 16, 18 |
| 171 | 1x47 | - | 2, 6, 7, 8, 18 |
| 172 | 83x96 | - | — (nie zaobserwowana w odtworzonych ekranach) |
| 173 | 27x34 | A8 | — (nie zaobserwowana w odtworzonych ekranach) |
| 174 | 38x40 | A8 | — (nie zaobserwowana w odtworzonych ekranach) |
| 175 | 37x40 | - | — (nie zaobserwowana w odtworzonych ekranach) |
| 176 | 38x40 | A8 | — (nie zaobserwowana w odtworzonych ekranach) |
| 177 | 60x22 | - | — (nie zaobserwowana w odtworzonych ekranach) |
| 178 | 60x22 | - | — (nie zaobserwowana w odtworzonych ekranach) |
| 179 | 67x151 | - | 14 |
| 180 | 38x21 | A8 | — (nie zaobserwowana w odtworzonych ekranach) |
| 181 | 38x21 | A8 | 1, 4 |
| 182 | 41x30 | A8 | 2, 7 |
| 183 | 41x30 | A8 | — (nie zaobserwowana w odtworzonych ekranach) |
| 184 | 45x20 | A8 | — (nie zaobserwowana w odtworzonych ekranach) |
| 185 | 45x20 | A8 | — (nie zaobserwowana w odtworzonych ekranach) |
| 186 | 181x11 | A8 | — (nie zaobserwowana w odtworzonych ekranach) |
| 187 | 181x11 | A8 | — (nie zaobserwowana w odtworzonych ekranach) |

Bitmap niezaobserwowanych na żadnym odtworzonym ekranie: **112 z 188** (ekrany zależne od modułów/alarmów/stanu kotła, animacje, stany przycisków).
