#include "can_bus.h"
#include "config.h"
#include "driver/twai.h"
namespace canbus {
static Seen g_seen[0x800]; static bool g_lo = true, g_run = false; static uint32_t g_rx = 0, g_tx = 0, g_err = 0;
static LogEntry g_log[128]; static volatile uint32_t g_logHead = 0; static portMUX_TYPE g_mux = portMUX_INITIALIZER_UNLOCKED;
static void (*g_hook)(const sdo::Frame&) = nullptr; static TaskHandle_t g_task = nullptr;
static void logPush(uint16_t id, uint8_t dlc, const uint8_t* d, bool tx) {
  portENTER_CRITICAL(&g_mux); LogEntry& e = g_log[g_logHead++ % 128]; e.ms = millis(); e.id = id; e.dlc = dlc; memcpy(e.d, d, 8); e.tx = tx; portEXIT_CRITICAL(&g_mux); }
static void rxTask(void*) {
  for (;;) {
    twai_message_t m; if (!g_run) { vTaskDelay(pdMS_TO_TICKS(50)); continue; }
    if (twai_receive(&m, pdMS_TO_TICKS(100)) != ESP_OK) {
      twai_status_info_t s; if (twai_get_status_info(&s) == ESP_OK && s.state == TWAI_STATE_BUS_OFF && !g_lo) { twai_initiate_recovery(); g_err++; }
      continue; }
    if (m.extd || m.rtr) continue;
    g_rx++; uint8_t d[8] = {0}; memcpy(d, m.data, m.data_length_code > 8 ? 8 : m.data_length_code);
    if (m.identifier < 0x800) { Seen& s = g_seen[m.identifier]; memcpy(s.d, d, 8); s.dlc = m.data_length_code; s.ms = millis(); s.count++; }
    logPush(m.identifier, m.data_length_code, d, false);
    if (g_hook) { sdo::Frame f{(uint16_t)m.identifier, m.data_length_code, {}}; memcpy(f.d, d, 8); g_hook(f); }
  }
}
bool begin(bool lo) {
  if (g_run) { twai_stop(); twai_driver_uninstall(); g_run = false; }
  g_lo = lo;
  twai_general_config_t g = TWAI_GENERAL_CONFIG_DEFAULT(PIN_CAN_TX, PIN_CAN_RX, lo ? TWAI_MODE_LISTEN_ONLY : TWAI_MODE_NORMAL);
  g.rx_queue_len = 64; g.tx_queue_len = 16;
  twai_timing_config_t t = TWAI_TIMING_CONFIG_125KBITS(); twai_filter_config_t f = TWAI_FILTER_CONFIG_ACCEPT_ALL();
  if (twai_driver_install(&g, &t, &f) != ESP_OK) return false;
  if (twai_start() != ESP_OK) return false;
  g_run = true;
  if (!g_task) xTaskCreatePinnedToCore(rxTask, "canrx", 4096, nullptr, 6, &g_task, 1);
  return true; }
bool send(const sdo::Frame& f) {
  if (!g_run || g_lo) return false;
  twai_message_t m = {}; m.identifier = f.id; m.data_length_code = f.dlc; memcpy(m.data, f.d, 8);
  if (twai_transmit(&m, pdMS_TO_TICKS(30)) != ESP_OK) { g_err++; return false; }
  g_tx++; logPush(f.id, f.dlc, f.d, true); return true; }
bool listenOnly() { return g_lo; } bool running() { return g_run; }
const Seen* seen(uint16_t id) { return id < 0x800 && g_seen[id].count ? &g_seen[id] : nullptr; }
uint32_t rxCount() { return g_rx; } uint32_t txCount() { return g_tx; } uint32_t errCount() { return g_err; }
size_t logCopy(LogEntry* out, size_t max) {
  portENTER_CRITICAL(&g_mux); uint32_t h = g_logHead; size_t n = h < 128 ? h : 128; if (n > max) n = max;
  for (size_t i = 0; i < n; i++) out[i] = g_log[(h - n + i) % 128]; portEXIT_CRITICAL(&g_mux); return n; }
void setRxHook(void (*cb)(const sdo::Frame&)) { g_hook = cb; }
}
