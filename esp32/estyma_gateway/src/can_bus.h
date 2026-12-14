#pragma once
#include <Arduino.h>
#include "sdo_proto.h"
// Warstwa TWAI: start/stop (listen-only/normal), zadanie RX z cache'em ramek, TX z kontrola trybu.
namespace canbus {
struct Seen { uint8_t d[8]; uint8_t dlc; uint32_t ms; uint32_t count; };
bool begin(bool listenOnly);          // (re)start sterownika z 125 kbit/s
bool send(const sdo::Frame& f);       // false gdy listen-only / blad
bool listenOnly();
bool running();
const Seen* seen(uint16_t id);        // ostatnia ramka dla ID (0..0x7FF)
uint32_t rxCount(); uint32_t txCount(); uint32_t errCount();
// pierscien ostatnich ramek do podgladu na stronie
struct LogEntry { uint32_t ms; uint16_t id; uint8_t dlc; uint8_t d[8]; bool tx; };
size_t logCopy(LogEntry* out, size_t max);  // od najstarszej
void setRxHook(void (*cb)(const sdo::Frame&));
}
