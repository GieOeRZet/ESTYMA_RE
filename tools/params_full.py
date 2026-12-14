"""Pelna ekstrakcja rejestru parametrow: dla kazdego bl AddParam(0x0802143c) odczyt id, adresu RAM, typu, min, max, nazwy."""
import sys,csv,collections;sys.path.insert(0,'/home/user/estyma_re/tools')
from fwlib import *
import symexec as X, cg
ADD=0x0802143c
calls=sorted(a for a,s,m,o in cg.INS if m=='bl' and o=='#0x802143c')
starts=sorted({s for s in (func_start(a,0x6000) for a in calls) if s})
print(len(calls),[hex(s) for s in starts])
seen={};
for s in starts:
    for a,R,S in X.run(s,ADD,maxn=20000):
        seen.setdefault(a,(R,S))
TYPES={1:'u8',2:'u16',3:'u32',4:'s16',5:'s32'}
def sval(S,off,signed=None):
    v=S.get(off);return v[0] if v else None
rows=[]
for a in calls:
    if a not in seen: rows.append((a,)+(None,)*7);continue
    R,S=seen[a]
    t=sval(S,4);name=sval(S,0x10)
    nm=cstr(name,100) if isinstance(name,int) and 0x08010000<=name<0x08200000 else ''
    def sg(v,tt):
        if not isinstance(v,int): return v
        if tt==4 and v>0x7fff: return v-0x10000 if v<0x10000 else v-(1<<32)
        if tt==5 and v>0x7fffffff: return v-(1<<32)
        if tt==4 and v>=0xffff8000: return v-(1<<32)
        return v
    rows.append((a,R.get('r1'),R.get('r2'),t,sg(sval(S,0x20),t),sg(sval(S,0x28),t),sg(sval(S,0x18),t),nm))
with open('/home/user/estyma_re/docs/parametry_pelne.csv','w',newline='') as f:
    w=csv.writer(f);w.writerow(['call_addr','param_id','ram_addr','type','min','max','def_or_aux','name'])
    for a,i,r2,t,mn,mx,d,nm in rows:
        w.writerow([hex(a),hex(i) if isinstance(i,int) else '',hex(r2) if isinstance(r2,int) else (r2 or ''),TYPES.get(t,t) if t is not None else '',mn,mx,d,nm])
print(sum(1 for r in rows if isinstance(r[1],int)),'ID',sum(1 for r in rows if r[7]),'nazw')
