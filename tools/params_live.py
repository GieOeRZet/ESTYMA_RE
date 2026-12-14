"""Rejestr parametrow z zywego RAM po rozruchu w emulatorze (rejestr @0x20008d84, 0x294 wpisow x 0x2c B, start +8).
Uklad wpisu (11 slow LE): id, ptr_zmiennej, typ(1=u8,2=u16,3=u32,4=s16,5=s32), min, tag_min, max, tag_max, default, tag_def, flagi, ptr_nazwy."""
import sys,csv,struct;sys.path.insert(0,'/home/user/estyma_re/tools')
from boot import *
REG=0x20008d84;N=0x294
TN={1:'u8',2:'u16',3:'u32',4:'s16',5:'s32'}
def sg(v,t):
    if t==4 and v&0x8000: return v-0x10000 if v<0x10000 else v-(1<<32) if v&0x80000000 else v
    if t==5 and v&0x80000000: return v-(1<<32)
    return v
def rows(e):
    raw=e.rd(REG+8,0x2c*N);out=[]
    for i in range(N):
        w=struct.unpack('<11I',raw[i*0x2c:(i+1)*0x2c])
        if w[0]==0: continue
        t=w[2];ptr=w[1]
        try:
            n={1:1,2:2,3:4,4:2,5:4}[t];cur=int.from_bytes(e.rd(ptr,n),'little',signed=(t in(4,5)))
        except Exception: cur=None
        nm=''
        if 0x08010000<=w[10]<0x08200000: nm=cstr(w[10],120)
        out.append(dict(slot=i,id=w[0],name=nm,type=TN.get(t,t),min=sg(w[3],t),max=sg(w[5],t),default=sg(w[7],t),flags=w[9],rw=bool(w[9]&1),ram=hex(ptr),cur=cur))
    return out
if __name__=='__main__':
    e,_=boot();R=rows(e)
    with open('/home/user/estyma_re/docs/parametry.csv','w',newline='') as f:
        w=csv.writer(f);w.writerow(['id_hex','id','name','type','min','max','default','flags','writable','ram','value_after_init'])
        for r in sorted(R,key=lambda r:r['id']): w.writerow([f"0x{r['id']:04x}",r['id'],r['name'],r['type'],r['min'],r['max'],r['default'],r['flags'],int(r['rw']),r['ram'],r['cur']])
    print(len(R),sum(1 for r in R if r['rw']),sum(1 for r in R if not r['name']))
