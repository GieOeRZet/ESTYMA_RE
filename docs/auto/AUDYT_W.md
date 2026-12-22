# Audyt oznaczeń [W] (automat)

Sprawdzono 457 par (wiersz z [W], parametr) w SPEC i PSEUDOKOD. Z dostępem w kodzie zgodnym z opisem: **455**. Do sprawdzenia: inna funkcja: **2**.

„inna funkcja” = parametr jest używany, ale nie w podanej funkcji ani jej otoczeniu (zły adres, skrót myślowy albo ślepa plamka automatu). „tylko emulacja” = dostęp niewidoczny w statyce, parametr występuje w wynikach emulacji. Audyt sprawdza **dostęp**, nie treść zdania.

| wynik | dokument:linia | parametr | podana funkcja |
|---|---|---|---|
| inna funkcja | PSEUDOKOD_STEROWNIKA:347 | `0x299E` Boiler pump work mode | `0x080264F4` buffer_tick |
| inna funkcja | PSEUDOKOD_STEROWNIKA:348 | `0x299E` Boiler pump work mode | `0x080264F4` buffer_tick |

## Potwierdzone ręcznie (automat ich nie widzi)

- `0x4010` Alarm register: rekord 0 tablicy alarmow, petla w 0x08024E6C
- `0x3629` Energy meter type: odczyt w konstruktorze 0x08010E38 (0x08010F76, 0x08010FAC), poza analiza
- `0x3664` soft. version: stala wersji, odczytana z kotla uzytkownika
