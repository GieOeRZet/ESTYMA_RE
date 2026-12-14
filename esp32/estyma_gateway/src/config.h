#pragma once
#include <Arduino.h>
#include <Preferences.h>
// Piny transceivera CAN (np. SN65HVD230 / TJA1051T/3). Zmien wg swojej plytki.
#ifndef PIN_CAN_TX
#define PIN_CAN_TX GPIO_NUM_5
#endif
#ifndef PIN_CAN_RX
#define PIN_CAN_RX GPIO_NUM_4
#endif
struct Config {
  String wifiSsid, wifiPass, mqttHost, mqttUser, mqttPass, name = "estyma", apiToken;
  uint16_t mqttPort = 1883;
  bool listenOnly = true;     // BEZPIECZNIE: domyslnie tylko nasluch, nic nie wysyla na magistrale
  bool writeEnable = false;   // zapis parametrow wymaga jawnego wlaczenia
  bool haDiscovery = true;
  bool pollAll = true;        // po starcie odczytaj caly rejestr (powoli) - poza trybem listen-only
  void load(){Preferences p;p.begin("estyma",true);wifiSsid=p.getString("ssid");wifiPass=p.getString("wpass");mqttHost=p.getString("mhost");mqttUser=p.getString("muser");mqttPass=p.getString("mpass");name=p.getString("name","estyma");apiToken=p.getString("token");mqttPort=p.getUShort("mport",1883);listenOnly=p.getBool("lo",true);writeEnable=p.getBool("we",false);haDiscovery=p.getBool("ha",true);pollAll=p.getBool("poll",true);p.end();}
  void save(){Preferences p;p.begin("estyma",false);p.putString("ssid",wifiSsid);p.putString("wpass",wifiPass);p.putString("mhost",mqttHost);p.putString("muser",mqttUser);p.putString("mpass",mqttPass);p.putString("name",name);p.putString("token",apiToken);p.putUShort("mport",mqttPort);p.putBool("lo",listenOnly);p.putBool("we",writeEnable);p.putBool("ha",haDiscovery);p.putBool("poll",pollAll);p.end();}
};
extern Config cfg;
