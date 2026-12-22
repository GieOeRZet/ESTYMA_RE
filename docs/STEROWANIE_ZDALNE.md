# Sterowanie zdalne / zastąpienie panelu — specyfikacja dla ESP32 (z RE FW2213TK)

Pewność: **[W]** emulacja/kod, **[Ś]** poszlaki, **[N]** hipoteza. **Wszystko pochodzi z emulacji i dezasemblacji — nic nie zmierzono na magistrali.** Szczegóły i metody: `PROTOKOL_CAN.md` (numery § w nawiasach).

## 0. Dwa tryby użycia
| Tryb | ESP32 robi | Panel | Ryzyko |
|---|---|---|---|
| **A. Nakładka (zalecany start)** | klient SDO węzła 4: czyta/zapisuje parametry, nasłuchuje zmian | działa normalnie, steruje kotłem | niskie |
| **B. Zastąpienie panelu** | cała logika sterowania + wszystkie RPDO do modułów | wyłączony/uszkodzony | wysokie: odpowiedzialność za bezpieczeństwo (palnik, alarmy) |

## 1. Warstwa fizyczna [W/Ś]
CAN2, 11-bit, **125 kbit/s** (wyliczone z firmware przy HSE=8 MHz; potwierdzić sniffem), ESP32 TWAI + transceiver. Bez NMT/SYNC (panel ich nie wysyła, §6a-bis). Heartbeat panelu: `0x704`, 1 bajt `05`, co 1 s (§5b).

## 2. Tryb A — SDO do panelu (węzeł 4) [W] (§2)
- Żądanie **0x604**, odpowiedź **0x584**, DLC 8. Indeks = ID parametru z `docs/parametry.csv` (655 pozycji, 403 zapisywalne), subindeks **1**.
- Odczyt: `40 iL iH 01 00 00 00 00` → `42 iL iH 01 v0 v1 v2 v3` (LE). Zapis: `23 iL iH 01 v0 v1 v2 v3` → `60 …` OK; `80 …` = błąd (0x06090031 za wysoka, 0x06090032 za niska; inne = odmowa).
- Typy: 1=u8, 2=u16, 3=u32, 4=s16, 5=s32; temperatury w 0,1 °C (np. `0x2001` temp. kotła).
- Panel sam wysyła zmiany jako niezamawiane `0x584/0x42` (max 6 na tick) i robi pełny resync — **wystarczy słuchać**, nie trzeba odpytywać.
- Skutek zapisu zależy od logiki panelu (np. `0x2003` zadana ręczna 60–80 °C).
- Wymuszenia wyjść (parametry `… test`, 22 szt.): **0 = auto, 1 = wymuś WYŁ, 2 = wymuś ZAŁ**; podajniki kasują się po ~1 s (ponawiać co 100 ms) (§7b, §7c). Uwaga: ręczne wymuszenia omijają blokady — używać świadomie.

## 3. Tryb B — co panel nadaje do modułów [W/Ś]
Okresowe RPDO (§5b/§5c, `tx_profile2.md`): `0x240–0x247` (CAN IO 0–7, DLC 4, 5 s), `0x250` lambda (200 ms), `0x254/0x255` (1 s), `0x256` BIG (DLC 4, 2–5 s), `0x26F–0x271` SLAVE (1 s), `0x278–0x27F` (5 s), `0x340–0x347`, `0x356`, `0x440–0x447`, `0x456`, `0x540…`, `0x201` (blower, 1 s). Zmiana bitu wysyłana natychmiast.

### 3.1 Mapa wyjść (RPDO → fizyczne) [W, §7c]
| Wyjście | Ramka | Bit |
|---|---|---|
| Pompa CO1 / kotła / CWU1 / CO2 | 0x256 | B0 0x02 / B0 0x20 / B0 0x10 / B1 0x04 |
| Mieszacz CO1 (otwórz/zamknij) | 0x256 | B0 0x04 / 0x08 |
| Mieszacz CO2 | 0x256 | B0 0x40 |
| Ruszt / zapalarka | 0x256 | B1 0x10 / B1 0x20 |
| Dmuchawa | **0x201** (węzeł 1) | B2–3 = moc[%]×36 (LE); dodatkowo 0x356 B0 0x01 |
| Wentylator spalin | 0x456 | B2–3 u16 LE |
| Podajnik palnika / zasobnika | 0x356 B2 0x01 / 0x456 B0 0x01 | [Ś] |
| Mieszacz CO3 / CO4 | 0x240 | B0 0x08 / B0 0x20 |
| Pompa CO3 / CO4 | 0x340 B2 0x01 / 0x440 B0 0x01 | |
| Mieszacz powrotu | 0x245 i 0x27D | B0 0x02 / 0x04 |
| Czyszczenie wymiennika / cyrkulacja CWU1 | 0x27E | B0 0x02 / 0x04 |
| Silniki magazynu paliwa 1 / 2 | 0x27F | B0 0x02 / 0x04 |
| Pompa solarna | 0x445 | B2 0x01 + B6 0x01 |
Stan bazowy `0x256` = `22 08 20` (pompy ZAŁ w bezczynności emulatora; polaryzację zweryfikować na sprzęcie).

### 3.2 Wejścia (TPDO → panel) [W/Ś] (§3, §9)
| Źródło | ID | Dane |
|---|---|---|
| CAN IO BIG 0x56 | 0x2D6 | w0 = temp. kotła, w3 = temp. zewn. |
| CAN IO BIG | 0x3D6 | w0 = CWU1, w2 = temp. podajnika palnika |
| CAN IO 0/1 (0x40/0x41) | 0x1C0/0x1C1 | w0 = temp. wewn. (surowy ADC NTC, **skala nieliniowa**, `docs/ntc_cal.json`), w3 = wersja |
| Lambda 0x50 | 0x1D0/0x2D0 | tlen = u16/10 [%] |
| Airflowmeter 0x54/0x55 | 0x1D4/0x1D5 | w3 = przepływ powietrza |
| Radio gateway (węzeł 8) / czujniki 0x48–0x4C | 0x1C8–0x1CC | w1/w2 bateria [mV], w3 wersja |
| VideRoom 0x64–0x67 | 0x1E4–0x1E7 | `data[0..1]` u16 BE (temp.), `data[2..3]` u16 BE, `data[5]` wersja, `data[6]` b0 tryb baterii (§3f) |
| SLAVE 0x6F/0x70/0x71 | 0x1EF–0x1F1 | w0 = temp. kotła zdalnego 1/2/3 |
| CAN IO Mini 0x78 | 0x1F8/0x2F8 | temp. wewn. = u16 LE − 0x111 (§3f) |
| Magazyn paliwa 0x7F | 0x2FF | w1 = poziom |
| Heartbeat modułów | 0x701–0x77F | ustawia „węzeł żyje" (timeout → alarm) |

## 4. Czego brakuje / ryzyka
1. **Brak pomiaru na magistrali** — pierwszym krokiem jest pasywny sniff (ESP32 w trybie listen-only) i porównanie z tą specyfikacją, zwłaszcza prędkość 125 kbit/s i polaryzacja pomp.
2. Tryb B wymaga odtworzenia **całej logiki** (krzywe, palnik, alarmy, kaskada) — `LOGIKA_PALNIKA.md`, `MAPA_SYSTEMU.md`. Bramka TX panelu: nadaje tylko gdy tryb nie jest „podrzędny" (§1).
3. Niezlokalizowane: konsument `data[2..3]` VideRoom, źródło przepływu solara, historia alarmów (§ANALIZA_FUNKCJI), semantyka węzła 0x57.
4. Skala NTC → °C dla kanałów CAN IO: tylko kalibracja punktowa (`ntc_cal.json`).
5. Bezpieczeństwo: ESP32 zapisujące parametry/wymuszenia może wyłączyć zabezpieczenia; zalecany whitelist indeksów i limity zakresów (rejestr panelu sam odrzuca poza min/max).
