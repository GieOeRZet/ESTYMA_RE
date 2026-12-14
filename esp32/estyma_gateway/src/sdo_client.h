#pragma once
#include <Arduino.h>
#include "sdo_proto.h"
// Klient SDO (wezel 4 panelu): kolejka zlecen, ponowienia, cache wartosci (z odpowiedzi ORAZ z "push-ow" 0x584 panelu).
namespace sdoc {
void begin();
// blokujace API (z dowolnego zadania). timeoutMs na jedno podejscie; 2 ponowienia.
sdo::Result read(uint16_t idx, int32_t* out, uint32_t timeoutMs = 300);
sdo::Result write(uint16_t idx, int64_t value, bool force = false, const char* src = "api");
// cache
bool cached(uint16_t idx, int32_t* out, uint32_t* ageMs = nullptr);
bool cachedAt(int pidx, int32_t* out, uint32_t* ageMs);
// polling: ustawia odczyt calego rejestru w tle (powoli) + czesciej parametry "ha"
void setPolling(bool on);
void onFrame(const sdo::Frame& f); // podpiete do canbus::setRxHook
struct WriteLog { uint32_t ms; uint16_t id; int64_t val; uint8_t res; char src[8]; };
size_t writeLog(WriteLog* out, size_t max);
uint32_t okCount(); uint32_t failCount();
void setChangeHook(void (*cb)(int pidx, int32_t val)); // wywolywane przy zmianie wartosci (push/odczyt)
}
