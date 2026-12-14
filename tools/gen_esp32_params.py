"""Generuje esp32/estyma_gateway/src/params_gen.h z docs/parametry.csv (655 parametrow z rejestru firmware)."""
import csv,re,sys
R=list(csv.DictReader(open('/home/user/estyma_re/docs/parametry.csv')))
TY={'u8':(1,0,255),'u16':(2,0,65535),'u32':(3,0,4294967295),'s16':(4,-32768,32767),'s32':(5,-2147483648,2147483647)}
def unit_scale(n):
    m=re.search(r'\[([^\]]*)\]',n)
    if not m: return '',1
    u=m.group(1).strip()
    if u=='dC': return 'C',10
    if u=='dS': return 's',10
    if u=='dkW': return 'kW',10
    if u=='d%': return '%',10
    if u.startswith('*'): return '',1
    if u=='0.1bar': return 'bar',10
    return u,1
DANGER=re.compile(r'test|reset|password|calib|factory|service|erase|delete',re.I)
HA_RO=re.compile(r'temp|state|power|pressure|RPM',re.I)
HA_RW=re.compile(r'set|on/off|program|schedule off',re.I)
out=['// GENEROWANE przez tools/gen_esp32_params.py z docs/parametry.csv - NIE EDYTUJ RECZNIE','#pragma once','#include <stdint.h>',
'struct ParamInfo{uint16_t id;uint8_t type;uint8_t rw;uint8_t danger;uint8_t ha;int32_t mn;int32_t mx;int32_t def;uint8_t scale;const char*unit;const char*name;};',
'enum{T_U8=1,T_U16=2,T_U32=3,T_S16=4,T_S32=5};','static const ParamInfo PARAMS[]={']
rows=[];bad=0
for r in sorted(R,key=lambda r:int(r['id'])):
    t,lo,hi=TY[r['type']];mn=int(r['min']);mx=int(r['max']);df=int(r['default'])
    if r['type'] in('u8','u16','u32') and mn>hi: mn=lo
    if mn<lo or mn>hi: mn=lo;bad+=1
    if mx<lo or mx>hi or mx<mn: mx=hi;bad+=1
    n=r['name'] or 'param_%04x'%int(r['id']);u,sc=unit_scale(n)
    rw=int(r['writable']);dg=1 if DANGER.search(n) else 0
    ha=1 if (not dg and ((not rw and HA_RO.search(n)) or (rw and HA_RW.search(n) and r['type'] in('u8','u16','s16')))) else 0
    n=n.replace('\\','\\\\').replace('"','\\"')
    if mx>2147483647: mx=2147483647
    if mn>2147483647: mn=0
    out.append('{0x%04x,%d,%d,%d,%d,%dL,%dL,%dL,%d,"%s","%s"},'%(int(r['id']),t,rw,dg,ha,mn,mx,min(df,2147483647),sc,u,n))
out.append('};');out.append('static const unsigned NPARAMS=sizeof(PARAMS)/sizeof(PARAMS[0]);')
open('/home/user/estyma_re/esp32/estyma_gateway/src/params_gen.h','w').write('\n'.join(out)+'\n')
print(len(R),'params; sanitized',bad,'ha',sum(1 for l in out if l.startswith('{') and l.split(',')[4]=='1'),'danger',sum(1 for l in out if l.startswith('{') and l.split(',')[3]=='1'))
