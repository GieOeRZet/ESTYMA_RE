// Estyma igneoTOUCH <-> ESP32: brama CAN (SDO wezel 4). Konsola szeregowa + prosty HTTP. Bez MQTT/HA (nie bylo wymagane).
#include <Arduino.h>
#include <WiFi.h>
#include <WebServer.h>
#include "config.h"
#include "can_bus.h"
#include "sdo_client.h"
Config cfg; static WebServer web(80);
static String fmtVal(const ParamInfo& p, int32_t v) { if (p.scale > 1) return String(v / (float)p.scale, 1); return String(v); }
static int resolve(const String& s) { // id hex (0x2003 / 2003) lub fragment nazwy -> pierwszy indeks
  String t = s; t.trim(); if (!t.length()) return -1;
  char* e; long id = strtol(t.c_str(), &e, 16); if (*e == 0 && t.length() >= 3) { int i = sdo::indexOf((uint16_t)id); if (i >= 0) return i; }
  String lt = t; lt.toLowerCase(); for (unsigned i = 0; i < NPARAMS; i++) { String n = PARAMS[i].name; n.toLowerCase(); if (n == lt) return i; }
  for (unsigned i = 0; i < NPARAMS; i++) { String n = PARAMS[i].name; n.toLowerCase(); if (n.indexOf(lt) >= 0) return i; } return -1; }
static String line(int i) { const ParamInfo& p = PARAMS[i]; int32_t v; uint32_t age; String s = String("0x") + String(p.id, HEX) + " " + p.name + (p.rw ? " [RW]" : " [RO]") + (p.danger ? " [!]" : "") + " = ";
  s += sdoc::cachedAt(i, &v, &age) ? fmtVal(p, v) + p.unit + " (" + String(age / 1000) + "s)" : String("?"); if (p.rw) s += String("  zakres ") + p.mn + ".." + p.mx; return s; }
static String jsonParam(int i) { const ParamInfo& p = PARAMS[i]; int32_t v; uint32_t age; bool h = sdoc::cachedAt(i, &v, &age); String n = p.name; n.replace("\"", "'");
  String s = String("{\"id\":") + p.id + ",\"name\":\"" + n + "\",\"rw\":" + (p.rw ? "true" : "false") + ",\"danger\":" + (p.danger ? "true" : "false") + ",\"min\":" + p.mn + ",\"max\":" + p.mx + ",\"scale\":" + p.scale + ",\"unit\":\"" + p.unit + "\",\"value\":";
  s += h ? String(v) : String("null"); s += String(",\"age_ms\":") + (h ? age : 0) + "}"; return s; }
static String status() { return String("{\"listen_only\":") + (canbus::listenOnly() ? "true" : "false") + ",\"write_enable\":" + (cfg.writeEnable ? "true" : "false") + ",\"bus_running\":" + (canbus::running() ? "true" : "false") + ",\"rx\":" + canbus::rxCount() + ",\"tx\":" + canbus::txCount() + ",\"err\":" + canbus::errCount() + ",\"sdo_ok\":" + sdoc::okCount() + ",\"sdo_fail\":" + sdoc::failCount() + ",\"uptime_s\":" + millis() / 1000 + "}"; }
static bool authed() { if (!cfg.apiToken.length()) return true; return web.header("X-Token") == cfg.apiToken || web.arg("token") == cfg.apiToken; }
static void setupWeb() {
  web.on("/api/status", [] { web.send(200, "application/json", status()); });
  web.on("/api/params", [] { String f = web.arg("q"); f.toLowerCase(); bool onlyRw = web.arg("rw") == "1"; String o = "["; bool first = true;
    for (unsigned i = 0; i < NPARAMS; i++) { if (onlyRw && !PARAMS[i].rw) continue; if (f.length()) { String n = PARAMS[i].name; n.toLowerCase(); if (n.indexOf(f) < 0) continue; } if (!first) o += ","; first = false; o += jsonParam(i); } o += "]"; web.send(200, "application/json", o); });
  web.on("/api/get", [] { int i = resolve(web.arg("id")); if (i < 0) { web.send(404, "application/json", "{\"error\":\"nieznany parametr\"}"); return; } int32_t v; sdo::Result r = sdoc::read(PARAMS[i].id, &v); if (r != sdo::OK && !sdoc::cachedAt(i, &v, nullptr)) { web.send(502, "application/json", String("{\"error\":\"") + sdo::resultName(r) + "\"}"); return; } web.send(200, "application/json", jsonParam(i)); });
  web.on("/api/set", HTTP_POST, [] { if (!authed()) { web.send(401, "application/json", "{\"error\":\"token\"}"); return; } int i = resolve(web.arg("id")); if (i < 0) { web.send(404, "application/json", "{\"error\":\"nieznany parametr\"}"); return; }
    double d = web.arg("v").toDouble(); int64_t raw = web.arg("raw") == "1" ? (int64_t)d : (int64_t)lround(d * PARAMS[i].scale);
    sdo::Result r = sdoc::write(PARAMS[i].id, raw, web.arg("force") == "1", "http"); web.send(r == sdo::OK ? 200 : 409, "application/json", String("{\"result\":\"") + sdo::resultName(r) + "\"}"); });
  web.on("/api/bus", [] { static canbus::LogEntry e[128]; size_t n = canbus::logCopy(e, 128); String o = "["; for (size_t i = 0; i < n; i++) { char b[96]; snprintf(b, sizeof b, "%s{\"t\":%u,\"id\":\"%03X\",\"dir\":\"%s\",\"d\":\"%02X%02X%02X%02X%02X%02X%02X%02X\"}", i ? "," : "", e[i].ms, e[i].id, e[i].tx ? "tx" : "rx", e[i].d[0], e[i].d[1], e[i].d[2], e[i].d[3], e[i].d[4], e[i].d[5], e[i].d[6], e[i].d[7]); o += b; } o += "]"; web.send(200, "application/json", o); });
  web.on("/", [] { web.send(200, "text/html", "<meta charset=utf-8><title>Estyma GW</title><pre id=s></pre><script>fetch('/api/status').then(r=>r.json()).then(j=>s.textContent=JSON.stringify(j,null,1))</script><p>API: /api/status /api/params?q=temp&rw=1 /api/get?id=2003 /api/bus ; POST /api/set?id=2003&v=70[&force=1&token=..]"); });
  web.begin(); }
static void cli(String c) {
  c.trim(); if (!c.length()) return; int sp = c.indexOf(' '); String cmd = sp < 0 ? c : c.substring(0, sp), arg = sp < 0 ? "" : c.substring(sp + 1); arg.trim();
  if (cmd == "help") Serial.println("status | list [fragment] | get <id|nazwa> | set <id|nazwa> <wartosc> [force] | raw <id> <int> | mode listen|normal | write on|off | poll on|off | bus | dump | wifi <ssid> <haslo> | token <t> | name <n> | save | reboot");
  else if (cmd == "status") Serial.println(status());
  else if (cmd == "list") { int n = 0; for (unsigned i = 0; i < NPARAMS; i++) { String nm = PARAMS[i].name; nm.toLowerCase(); String f = arg; f.toLowerCase(); if (f.length() && nm.indexOf(f) < 0) continue; Serial.println(line(i)); n++; } Serial.printf("(%d)\n", n); }
  else if (cmd == "dump") { for (unsigned i = 0; i < NPARAMS; i++) if (sdoc::cachedAt(i, nullptr, nullptr)) Serial.println(line(i)); }
  else if (cmd == "get") { int i = resolve(arg); if (i < 0) { Serial.println("nieznany"); return; } int32_t v; sdo::Result r = sdoc::read(PARAMS[i].id, &v); Serial.println(line(i) + (r == sdo::OK ? "" : String("  [") + sdo::resultName(r) + "]")); }
  else if (cmd == "set" || cmd == "raw") { int s2 = arg.lastIndexOf(' '); bool force = arg.endsWith(" force"); if (force) { arg = arg.substring(0, arg.length() - 6); s2 = arg.lastIndexOf(' '); } if (s2 < 0) { Serial.println("uzycie: set <id> <wartosc> [force]"); return; }
    int i = resolve(arg.substring(0, s2)); if (i < 0) { Serial.println("nieznany"); return; } double d = arg.substring(s2 + 1).toDouble(); int64_t raw = cmd == "raw" ? (int64_t)d : (int64_t)lround(d * PARAMS[i].scale);
    sdo::Result r = sdoc::write(PARAMS[i].id, raw, force, "cli"); Serial.printf("%s -> %s\n", PARAMS[i].name, sdo::resultName(r)); }
  else if (cmd == "mode") { bool lo = arg != "normal"; cfg.listenOnly = lo; Serial.println(canbus::begin(lo) ? (lo ? "listen-only" : "NORMAL (wysyla na magistrale!)") : "blad startu CAN"); }
  else if (cmd == "write") { cfg.writeEnable = arg == "on"; Serial.println(cfg.writeEnable ? "zapis WLACZONY" : "zapis wylaczony"); }
  else if (cmd == "poll") { cfg.pollAll = arg == "on"; sdoc::setPolling(cfg.pollAll); Serial.println(cfg.pollAll ? "polling on" : "polling off"); }
  else if (cmd == "bus") { static canbus::LogEntry e[128]; size_t n = canbus::logCopy(e, 128); for (size_t i = 0; i < n; i++) Serial.printf("%8u %s %03X [%u] %02X %02X %02X %02X %02X %02X %02X %02X\n", e[i].ms, e[i].tx ? "TX" : "RX", e[i].id, e[i].dlc, e[i].d[0], e[i].d[1], e[i].d[2], e[i].d[3], e[i].d[4], e[i].d[5], e[i].d[6], e[i].d[7]); }
  else if (cmd == "wifi") { int s2 = arg.indexOf(' '); cfg.wifiSsid = s2 < 0 ? arg : arg.substring(0, s2); cfg.wifiPass = s2 < 0 ? "" : arg.substring(s2 + 1); Serial.println("ustawiono; 'save' + 'reboot'"); }
  else if (cmd == "token") { cfg.apiToken = arg; Serial.println("ok (save)"); } else if (cmd == "name") { cfg.name = arg; Serial.println("ok (save)"); }
  else if (cmd == "save") { cfg.save(); Serial.println("zapisano"); } else if (cmd == "reboot") ESP.restart(); else Serial.println("? help"); }
void setup() {
  Serial.begin(115200); delay(200); cfg.load();
  Serial.printf("\nEstyma GW | %u parametrow | tryb: %s\n", NPARAMS, cfg.listenOnly ? "LISTEN-ONLY" : "NORMAL");
  sdoc::begin(); canbus::setRxHook(sdoc::onFrame); sdoc::setPolling(cfg.pollAll);
  if (!canbus::begin(cfg.listenOnly)) Serial.println("BLAD: start TWAI");
  if (cfg.wifiSsid.length()) { WiFi.mode(WIFI_STA); WiFi.setHostname(cfg.name.c_str()); WiFi.begin(cfg.wifiSsid.c_str(), cfg.wifiPass.c_str()); uint32_t t = millis(); while (WiFi.status() != WL_CONNECTED && millis() - t < 15000) delay(200); }
  if (WiFi.status() != WL_CONNECTED) { WiFi.mode(WIFI_AP); WiFi.softAP((cfg.name + "-gw").c_str()); }
  Serial.println(WiFi.getMode() == WIFI_AP ? "AP: " + WiFi.softAPIP().toString() : "IP: " + WiFi.localIP().toString()); setupWeb(); Serial.println("help = lista komend"); }
void loop() { web.handleClient(); static String buf; while (Serial.available()) { char ch = Serial.read(); if (ch == '\n' || ch == '\r') { cli(buf); buf = ""; } else if (buf.length() < 120) buf += ch; } delay(2); }
