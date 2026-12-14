// Czysta logika protokolu SDO panelu igneoTOUCH (wezel 4) - bez zaleznosci od Arduino/ESP-IDF, testowalna na hoscie.
// Zrodlo: docs/PROTOKOL_CAN.md (weryfikacja w emulatorze firmware; NIE na sprzecie).
#pragma once
#include <stdint.h>
#include <string.h>
#include "params_gen.h"
namespace sdo {
static const uint16_t ID_REQ = 0x604, ID_RSP = 0x584;
enum Result : uint8_t { OK = 0, ABORT = 1, TIMEOUT = 2, BAD_PARAM = 3, RO = 4, RANGE = 5, DANGER_BLOCKED = 6, NO_BUS = 7, LISTEN_ONLY = 8 };
inline const char* resultName(uint8_t r){static const char*n[]={"ok","abort","timeout","bad_param","read_only","out_of_range","danger_blocked","no_bus","listen_only"};return r<9?n[r]:"?";}
struct Frame { uint16_t id; uint8_t dlc; uint8_t d[8]; };
inline const ParamInfo* find(uint16_t id){ // tablica posortowana rosnaco -> wyszukiwanie binarne
  unsigned lo=0,hi=NPARAMS; while(lo<hi){unsigned m=(lo+hi)/2; if(PARAMS[m].id<id)lo=m+1; else hi=m;}
  return (lo<NPARAMS&&PARAMS[lo].id==id)?&PARAMS[lo]:nullptr; }
inline int indexOf(uint16_t id){const ParamInfo*p=find(id);return p?int(p-PARAMS):-1;}
inline Frame makeRead(uint16_t idx){Frame f{ID_REQ,8,{0x40,uint8_t(idx),uint8_t(idx>>8),1,0,0,0,0}};return f;}
inline Frame makeWrite(uint16_t idx,uint32_t v){Frame f{ID_REQ,8,{0x23,uint8_t(idx),uint8_t(idx>>8),1,uint8_t(v),uint8_t(v>>8),uint8_t(v>>16),uint8_t(v>>24)}};return f;}
// czy ramka jest odpowiedzia/pushem panelu; zwraca typ: 0 brak, 1 wartosc(0x42), 2 ack zapisu(0x60), 3 abort(0x80)
inline int parse(const Frame&f,uint16_t&idx,uint32_t&v){
  if(f.id!=ID_RSP||f.dlc<8||f.d[3]!=1) return 0;
  idx=f.d[1]|(f.d[2]<<8); v=f.d[4]|(f.d[5]<<8)|(f.d[6]<<16)|((uint32_t)f.d[7]<<24);
  switch(f.d[0]){case 0x42:case 0x43:case 0x4B:case 0x4F:return 1;case 0x60:return 2;case 0x80:return 3;}
  return 0; }
// konwersja surowej wartosci (LE 32 bit) na liczbe ze znakiem wg typu parametru
inline int32_t toSigned(const ParamInfo&p,uint32_t raw){
  switch(p.type){case T_S16:return (int16_t)raw;case T_S32:return (int32_t)raw;case T_U8:return raw&0xFF;case T_U16:return raw&0xFFFF;default:return (int32_t)raw;}}
inline bool inRange(const ParamInfo&p,int64_t v){return v>=p.mn&&v<=p.mx;}
// kontrola przed zapisem: tylko parametry RW (flaga bit0 z rejestru), zakres z rejestru, blokada "niebezpiecznych" bez force
inline Result checkWrite(const ParamInfo&p,int64_t v,bool force){
  if(!p.rw) return RO; if(!inRange(p,v)) return RANGE; if(p.danger&&!force) return DANGER_BLOCKED; return OK; }
}
