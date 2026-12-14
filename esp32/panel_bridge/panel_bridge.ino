// Panel igneoTOUCH (FW2213TK) <-> ESP32 przez CAN (TWAI). Klient SDO wezla 4: odczyt/zapis parametrow.
// PROTOKOL ZWERYFIKOWANY W EMULATORZE FIRMWARE (docs/PROTOKOL_CAN.md), NIE NA SPRZECIE. Zacznij od TRYBU LISTEN_ONLY.
// Wymaga transceivera CAN (np. SN65HVD230 3,3 V). Predkosc 125 kbit/s (zgodna z dokumentacja producenta wg uzytkownika i z obliczeniem z firmware).
// Komendy z Serial (115200):  R <idx_hex>   |  W <idx_hex> <wartosc_dec>   |  L (przelacz listen-only)
#include "driver/twai.h"
#define CAN_TX GPIO_NUM_5
#define CAN_RX GPIO_NUM_4
static const uint16_t REQ_ID = 0x604, RSP_ID = 0x584;
static bool listenOnly = true;

bool canStart(bool lo) {
  twai_stop(); twai_driver_uninstall();
  twai_general_config_t g = TWAI_GENERAL_CONFIG_DEFAULT(CAN_TX, CAN_RX, lo ? TWAI_MODE_LISTEN_ONLY : TWAI_MODE_NORMAL);
  twai_timing_config_t t = TWAI_TIMING_CONFIG_125KBITS();
  twai_filter_config_t f = TWAI_FILTER_CONFIG_ACCEPT_ALL();
  if (twai_driver_install(&g, &t, &f) != ESP_OK) return false;
  return twai_start() == ESP_OK;
}
bool sendSdo(const uint8_t d[8]) {
  twai_message_t m = {}; m.identifier = REQ_ID; m.data_length_code = 8; memcpy(m.data, d, 8);
  return twai_transmit(&m, pdMS_TO_TICKS(50)) == ESP_OK;
}
// czeka na odpowiedz 0x584 dla indeksu; zwraca 0=ok(42/60), 1=abort(80), -1=timeout
int waitRsp(uint16_t idx, uint32_t* val) {
  uint32_t t0 = millis();
  while (millis() - t0 < 300) {
    twai_message_t r;
    if (twai_receive(&r, pdMS_TO_TICKS(20)) != ESP_OK) continue;
    if (r.identifier != RSP_ID || r.data_length_code < 8) continue;
    if (r.data[1] != (idx & 255) || r.data[2] != (idx >> 8)) continue;   // push innego parametru -> pomin
    if (r.data[0] == 0x80) return 1;
    if (val) *val = r.data[4] | (r.data[5] << 8) | (r.data[6] << 16) | ((uint32_t)r.data[7] << 24);
    return 0;
  }
  return -1;
}
void sdoRead(uint16_t idx) {
  uint8_t d[8] = {0x40, (uint8_t)idx, (uint8_t)(idx >> 8), 1, 0, 0, 0, 0}; uint32_t v = 0;
  if (!sendSdo(d)) { Serial.println("TX blad (listen-only?)"); return; }
  int s = waitRsp(idx, &v);
  if (s == 0) Serial.printf("0x%04X = %lu (s16: %d)\n", idx, (unsigned long)v, (int16_t)v);
  else Serial.println(s == 1 ? "abort (brak parametru)" : "timeout");
}
void sdoWrite(uint16_t idx, uint32_t val) {   // typ/zakres pilnuje panel; RO => abort 0x80 (kod w bajtach 4-7 niewiarygodny)
  uint8_t d[8] = {0x23, (uint8_t)idx, (uint8_t)(idx >> 8), 1, (uint8_t)val, (uint8_t)(val >> 8), (uint8_t)(val >> 16), (uint8_t)(val >> 24)};
  if (!sendSdo(d)) { Serial.println("TX blad (listen-only?)"); return; }
  int s = waitRsp(idx, nullptr);
  Serial.println(s == 0 ? "OK" : s == 1 ? "odmowa panelu (RO/zakres/typ)" : "timeout");
}
void setup() { Serial.begin(115200); Serial.println(canStart(true) ? "CAN listen-only OK" : "CAN init blad"); }
void loop() {
  // w trybie nasluchu wypisuj niezamawiane aktualizacje parametrow (0x584, cmd 0x42)
  twai_message_t r;
  if (!Serial.available() && twai_receive(&r, 0) == ESP_OK && r.identifier == RSP_ID && r.data[0] == 0x42)
    Serial.printf("push 0x%04X = %lu\n", r.data[1] | (r.data[2] << 8), (unsigned long)(r.data[4] | (r.data[5] << 8) | (r.data[6] << 16) | ((uint32_t)r.data[7] << 24)));
  if (Serial.available()) {
    String l = Serial.readStringUntil('\n'); l.trim();
    if (l.startsWith("R ")) sdoRead(strtoul(l.c_str() + 2, nullptr, 16));
    else if (l.startsWith("W ")) { char* e; uint16_t i = strtoul(l.c_str() + 2, &e, 16); sdoWrite(i, strtol(e, nullptr, 10)); }
    else if (l == "L") { listenOnly = !listenOnly; Serial.println(canStart(listenOnly) ? (listenOnly ? "listen-only" : "NORMAL (TX wlaczony)") : "blad"); }
  }
}
