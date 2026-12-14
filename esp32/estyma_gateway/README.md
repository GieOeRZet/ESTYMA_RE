# Estyma gateway (ESP32) – brama CAN do panelu igneoTOUCH
**Status: kod napisany na podstawie RE firmware, NIE przetestowany na sprzęcie i nie kompilowany w tym środowisku (brak toolchaina). `test/test_proto.cpp` (logika protokołu + tabela parametrów) przechodzi na hoście.**

- CAN/TWAI 125 kbit/s, ID 0x604 (zapytanie) / 0x584 (odpowiedź), węzeł 4 – patrz `docs/PROTOKOL_CAN.md`.
- Tabela 655 parametrów (`src/params_gen.h`, generowana: `python3 tools/gen_esp32_params.py`) – nazwy, typy, zakresy, flaga RW z rejestru firmware.
- **Bezpieczeństwo:** start w trybie LISTEN-ONLY (nic nie wysyła), zapis wymaga `mode normal` + `write on`, kontrola RW/zakresu, parametry „niebezpieczne” (testy wyjść itp.) tylko z `force`.
- Konsola szeregowa 115200 (`help`) i prosty HTTP (`/api/status`, `/api/params`, `/api/get?id=2003`, `POST /api/set?id=2003&v=70`, `/api/bus`). MQTT/HA celowo pominięte.
- Transceiver CAN 3,3 V (SN65HVD230/TJA1051T/3), piny w `src/config.h`. Zacznij od podsłuchu na żywej magistrali.
