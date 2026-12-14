"""Odczyt wartosci parametrow z RAM emulatora wg docs/parametry.csv"""
import csv,struct
P=[]
for r in csv.DictReader(open('/home/user/estyma_re/docs/parametry.csv')):
    P.append((int(r['id']),r['name'],r['type'],int(r['ram'],16)))
SZ={'u8':1,'s8':1,'u16':2,'s16':2,'u32':4,'s32':4}
def read_all(uc):
    out={}
    for i,n,t,a in P:
        sz=SZ.get(t,4)
        try: b=bytes(uc.mem_read(a,sz))
        except Exception: continue
        out[i]=int.from_bytes(b,'little',signed=t.startswith('s'))
    return out
