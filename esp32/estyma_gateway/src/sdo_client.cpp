#include "sdo_client.h"
#include "can_bus.h"
#include "config.h"
namespace sdoc {
static int32_t g_val[NPARAMS]; static uint32_t g_ts[NPARAMS]; static bool g_has[NPARAMS];
static SemaphoreHandle_t g_lock, g_done; static QueueHandle_t g_q;
struct Req { uint8_t op; uint16_t idx; uint32_t val; }; // op 0 read, 1 write
static volatile bool g_pend = false; static volatile uint16_t g_pidx; static volatile uint8_t g_pkind; static volatile uint32_t g_pval; static volatile int g_pgot; // 0 brak,1 val,2 ack,3 abort
static SemaphoreHandle_t g_mtx; // jedno zlecenie naraz
static uint32_t g_ok, g_fail; static WriteLog g_wl[32]; static uint32_t g_wlHead; static bool g_poll = false;
static void (*g_chg)(int, int32_t) = nullptr;
void setChangeHook(void (*cb)(int, int32_t)) { g_chg = cb; }
static void store(int pi, uint32_t raw) {
  int32_t v = sdo::toSigned(PARAMS[pi], raw); bool ch = !g_has[pi] || g_val[pi] != v; g_val[pi] = v; g_ts[pi] = millis(); g_has[pi] = true; if (ch && g_chg) g_chg(pi, v); }
void onFrame(const sdo::Frame& f) {
  uint16_t idx; uint32_t v; int k = sdo::parse(f, idx, v); if (!k) return;
  if (k == 1) { int pi = sdo::indexOf(idx); if (pi >= 0) store(pi, v); }
  if (g_pend && idx == g_pidx && ((k == 1 && g_pkind == 0) || (k == 2 && g_pkind == 1) || k == 3)) { g_pval = v; g_pgot = k; xSemaphoreGive(g_done); }
}
static sdo::Result transact(const sdo::Frame& f, uint8_t kind, uint16_t idx, uint32_t* v, uint32_t tmo) {
  if (!canbus::running()) return sdo::NO_BUS; if (canbus::listenOnly()) return sdo::LISTEN_ONLY;
  xSemaphoreTake(g_mtx, portMAX_DELAY); sdo::Result r = sdo::TIMEOUT;
  for (int a = 0; a < 3; a++) {
    g_pidx = idx; g_pkind = kind; g_pgot = 0; xSemaphoreTake(g_done, 0); g_pend = true;
    if (!canbus::send(f)) { g_pend = false; r = sdo::NO_BUS; vTaskDelay(pdMS_TO_TICKS(20)); continue; }
    if (xSemaphoreTake(g_done, pdMS_TO_TICKS(tmo)) == pdTRUE) { g_pend = false;
      if (g_pgot == 3) { r = sdo::ABORT; break; } if (v) *v = g_pval; r = sdo::OK; break; }
    g_pend = false; r = sdo::TIMEOUT; }
  xSemaphoreGive(g_mtx); vTaskDelay(pdMS_TO_TICKS(8)); // odstep miedzy zleceniami - panel obsluguje SDO w tyknieciu zadania
  if (r == sdo::OK) g_ok++; else g_fail++; return r; }
sdo::Result read(uint16_t idx, int32_t* out, uint32_t tmo) {
  int pi = sdo::indexOf(idx); if (pi < 0) return sdo::BAD_PARAM; uint32_t raw = 0;
  sdo::Result r = transact(sdo::makeRead(idx), 0, idx, &raw, tmo); if (r == sdo::OK) { store(pi, raw); if (out) *out = g_val[pi]; } return r; }
sdo::Result write(uint16_t idx, int64_t value, bool force, const char* src) {
  const ParamInfo* p = sdo::find(idx); sdo::Result r;
  if (!p) r = sdo::BAD_PARAM; else if (!cfg.writeEnable) r = sdo::LISTEN_ONLY; // zapis wylaczony konfiguracja
  else { r = sdo::checkWrite(*p, value, force);
    if (r == sdo::OK) { uint32_t raw = (uint32_t)(int32_t)value; r = transact(sdo::makeWrite(idx, raw), 1, idx, nullptr, 400);
      if (r == sdo::OK) { int32_t rb; read(idx, &rb, 300); } } } // odczyt zwrotny aktualizuje cache (potwierdzenie)
  WriteLog& w = g_wl[g_wlHead++ % 32]; w.ms = millis(); w.id = idx; w.val = value; w.res = r; strncpy(w.src, src, 7); w.src[7] = 0; return r; }
bool cachedAt(int pi, int32_t* out, uint32_t* age) { if (pi < 0 || pi >= (int)NPARAMS || !g_has[pi]) return false; if (out) *out = g_val[pi]; if (age) *age = millis() - g_ts[pi]; return true; }
bool cached(uint16_t idx, int32_t* out, uint32_t* age) { return cachedAt(sdo::indexOf(idx), out, age); }
size_t writeLog(WriteLog* out, size_t max) { uint32_t h = g_wlHead; size_t n = h < 32 ? h : 32; if (n > max) n = max; for (size_t i = 0; i < n; i++) out[i] = g_wl[(h - n + i) % 32]; return n; }
uint32_t okCount() { return g_ok; } uint32_t failCount() { return g_fail; }
void setPolling(bool on) { g_poll = on; }
static void pollTask(void*) {
  unsigned full = 0; uint32_t lastFast = 0;
  for (;;) {
    vTaskDelay(pdMS_TO_TICKS(30));
    if (!g_poll || !canbus::running() || canbus::listenOnly()) continue;
    if (millis() - lastFast > 5000) { lastFast = millis(); // szybki obieg: parametry "ha" (temperatury, stany)
      for (unsigned i = 0; i < NPARAMS && g_poll; i++) if (PARAMS[i].ha) { read(PARAMS[i].id, nullptr, 250); vTaskDelay(pdMS_TO_TICKS(10)); } }
    if (cfg.pollAll) { read(PARAMS[full % NPARAMS].id, nullptr, 250); full++; } } }
void begin() {
  g_mtx = xSemaphoreCreateMutex(); g_done = xSemaphoreCreateBinary(); g_lock = xSemaphoreCreateMutex();
  xTaskCreatePinnedToCore(pollTask, "sdopoll", 4096, nullptr, 3, nullptr, 1); }
}
