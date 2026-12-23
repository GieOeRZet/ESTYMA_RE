# Dane przejęte z GieOeRZet/TeklaPelletCANv2 (commit 4335420, 2026-12-16)

Kopia jednorazowa, do odczytu. Projekt źródłowy nie jest dalej śledzony. Kody PIN poziomów dostępu są zredagowane.

| Katalog | Zawartość | Do czego u nas |
|---|---|---|
| `ui_model/` | model UI panelu FW2213TK zrobiony przez innego agenta (emulator): `menu_tree` (21 wierszy MENU, poziomy, warunki konfiguracji, przejścia), `presenter_widget_map`, `real_panel_screens`, `screens_config`, `levels_widget_deltas.csv`, listy i etykiety, dialogi, `alarms`, `live_sources`, `outputs_test`, `siec_modules`, `vendor_sdo_scada.json` (dokument SDO producenta), `device_model.json` (655 PID ze skalami wyświetlania) | co gdzie się wyświetla; skale jednostek (`docs/kociol_real/skale_wyswietlania.csv`) |
| `rejestry_v1/` | pełny skan SDO prawdziwego kotła (węzeł 4) i modułu CAN IO BIG (węzeł 86) z paźdz.–list. 2026, wartości przykładowe, kody alarmów | konfiguracja PDO BIG (`docs/PROTOKOL_CAN.md` §10, `docs/kociol_real/ZRODLA_TEKLAPELLET.md`) |
| `re_docs/` | ich dokumenty RE: warunki alarmów, uzupełnienia (edytory, progi, kaskada, magazyn, info, bufor), parametry CAN panelu (zegar, bitrate, filtry, serwer SDO) | porównanie z naszymi wynikami |
| `tabele_producenta/` | tabele nastaw kotłów Tekla serii BIO 02/2025 (26 modeli: czas podawania wg wydajności, powietrze, moc, próg foto, dawka startowa); przejęte w r.100 z commitu 1b0e62a | dobór dawki, sprawdzenie skal `0x2257`/`0x2272` |

**Uwaga:** `rejestry_v1/` pochodzi z panelu z firmware **2118**, nie 2213.

Etykiety dowodów źródła: MEASURED / STRONG / INFERENCE / OPEN / REJECTED. Przy sprzeczności rozstrzyga nasza analiza binarki.
