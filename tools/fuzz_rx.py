"""Fuzz odbioru CAN w emulatorze: dla kazdego ID 11-bit wstrzykuje ramke do dyspozytora 0x08073b80
i raportuje zmiany RAM (mapowane na parametry) oraz ramki wyslane w odpowiedzi."""
import sys,csv,json;sys.path.insert(0,'/home/user/estyma_re/tools')
from canlog import *
DISP=0x08073b80
def snapshot(e):
    return e.rd(0x20000000,0x40000),e.uc.context_save(),e.rd(0x10000000,0x10000)
def restore(e,snap):
    e.wr(0x20000000,snap[0]);e.wr(0x10000000,snap[2]);e.uc.context_restore(snap[1])
def inject(e,fid,data,dlc=8,maxins=500000):
    fr=struct.pack('<HB',fid,dlc)+bytes(data).ljust(8,b'\0')+b'\0'
    w=struct.unpack('<3I',fr)
    try: e.call(DISP,w,maxins=maxins)
    except UcError as ex: return 'ERR %s'%ex
    return None
def diff(a,b,base=0x20000000):
    out=[];i=0;n=len(a)
    while i<n:
        if a[i]!=b[i]:
            j=i
            while j<n and j-i<8 and a[j]!=b[j] or (j<n and j-i<8 and j+1<n and a[j+1]!=b[j+1] and False): j+=1
            out.append((base+i,a[i:j+1] if j==i else a[i:j],b[i:j+1] if j==i else b[i:j]));i=j+1
        else:i+=1
    return out
def load_params():
    P={}
    for r in csv.DictReader(open('/home/user/estyma_re/docs/parametry_pelne.csv')):
        if r['ram_addr'].startswith('0x') and r['param_id']: P[int(r['ram_addr'],16)]=(int(r['param_id'],16),r['name'],r['type'])
    return P
if __name__=='__main__':
    e,_=boot();snap=snapshot(e);fr=[];attach(e,fr);P=load_params()
    ids=range(0,0x800) if len(sys.argv)<2 else [int(x,16) for x in sys.argv[1:]]
    pat=bytes([0x11,0x22,0x33,0x44,0x55,0x66,0x77,0x88])
    res={}
    for fid in ids:
        restore(e,snap);fr.clear()
        before=e.rd(0x20000000,0x40000)
        err=inject(e,fid,pat)
        after=e.rd(0x20000000,0x40000)
        d=[x for x in diff(before,after) if not (0x20013000<=x[0]<0x20014000)]
        if d or fr or err:
            res[fid]={'err':err,'diff':len(d),'tx':[fmt(f) for f in fr[:4]],'changes':[(hex(a),o.hex(),n.hex(),P.get(a&~0,None)) for a,o,n in d[:12]]}
    json.dump(res,open('/tmp/claude-0/s/997974345281/scratchpad/fuzz_rx.json','w'),indent=1)
    print(len(res),'ID z reakcja'); print(sorted(hex(k) for k in res)[:80])
