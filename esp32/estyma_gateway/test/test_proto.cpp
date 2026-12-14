// Test hostowy: g++ -std=c++17 -I../src test_proto.cpp && ./a.out ; wektory zgodne z klientem Pythona (tools/sdo_client.py) zwalidowanym na emulatorze
#include <cstdio>
#include "sdo_proto.h"
static int fails=0;
#define CHECK(c) do{if(!(c)){printf("FAIL line %d: %s\n",__LINE__,#c);fails++;}}while(0)
int main(){
  using namespace sdo;
  auto r=makeRead(0x2003); CHECK(r.id==0x604&&r.d[0]==0x40&&r.d[1]==0x03&&r.d[2]==0x20&&r.d[3]==1);
  auto w=makeWrite(0x2003,70); CHECK(w.d[0]==0x23&&w.d[4]==70&&w.d[5]==0);
  Frame rsp{0x584,8,{0x42,0x03,0x20,1,65,0,0,0}}; uint16_t i;uint32_t v;
  CHECK(parse(rsp,i,v)==1&&i==0x2003&&v==65);
  Frame ack{0x584,8,{0x60,0x03,0x20,1,0,0,0,0}}; CHECK(parse(ack,i,v)==2);
  Frame ab{0x584,8,{0x80,0x03,0x20,1,0,0,0,0}}; CHECK(parse(ab,i,v)==3);
  Frame other{0x585,8,{0x42,0,0,1,0,0,0,0}}; CHECK(parse(other,i,v)==0);
  for(unsigned k=1;k<NPARAMS;k++) CHECK(PARAMS[k-1].id<PARAMS[k].id); // posortowana tablica (wyszukiwanie binarne)
  const ParamInfo*p=find(0x2003); CHECK(p&&p->rw&&p->mn==60&&p->mx==80);
  CHECK(checkWrite(*p,70,false)==OK); CHECK(checkWrite(*p,81,false)==RANGE); CHECK(checkWrite(*p,59,false)==RANGE);
  const ParamInfo*ro=find(0x2001); CHECK(ro&&!ro->rw&&checkWrite(*ro,10,true)==RO);
  CHECK(find(0x9999)==nullptr);
  const ParamInfo*s=find(0x2001); CHECK(toSigned(*s,0xFFFFFFF6)==-10); // s16
  int rw=0,dg=0,ha=0;for(unsigned k=0;k<NPARAMS;k++){rw+=PARAMS[k].rw;dg+=PARAMS[k].danger;ha+=PARAMS[k].ha;}
  printf("params=%u rw=%d danger=%d ha=%d\n",NPARAMS,rw,dg,ha); CHECK(NPARAMS==655&&rw==403);
  printf(fails?"FAILED %d\n":"ALL OK\n",fails);return fails!=0;}
