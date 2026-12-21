"""Dynamiczny slad RX, faza 2: kto CZYTA adresy RAM zapisane przez handlery RX (docs/flow/rx_writes.json).
Hook odczytu RAM przy normalnej pracy (EstymaTask + moduly obecne) przez N tikow; wynik docs/flow/rx_readers.json {adres: {fn: n}}."""
import sys,struct,json,bisect,collections;sys.path.insert(0,'/home/user/estyma_re/tools')
from sched import *
from unicorn import UC_HOOK_MEM_READ
N=int(sys.argv[1]) if len(sys.argv)>1 else 6000
W=json.load(open('/home/user/estyma_re/docs/flow/rx_writes.json'))
ADDR=set()
for c,v in W.items():
    for a,e in v.items():
        a=int(a,16)
        if a>=0x20014000:
            for k in range(e['size']): ADDR.add(a+k)
F=sorted(int(l.split('\t')[0],16) for l in open('/home/user/estyma_re/docs/klasyfikacja_funkcji_v4.tsv').read().splitlines()[1:])
def fn(a):
    i=bisect.bisect_right(F,a&~1)-1; return F[i] if i>=0 else 0
NODES=[0x40,0x41,0x42,0x43,0x44,0x45,0x46,0x47,0x48,0x49,0x4a,0x4b,0x4c,0x50,0x54,0x55,0x56,0x57,0x5b,0x64,0x65,0x66,0x67,0x6f,0x70,0x71,0x78,0x7a,0x7b,0x7c,0x7d,0x7e,0x7f]
sm=Sim(); sm.run_estyma(1500)
res=collections.defaultdict(collections.Counter); on=[False]
def rh(uc,acc,addr,size,val,ud):
    if on[0] and addr in ADDR: res[addr][fn(uc.reg_read(UC_ARM_REG_PC))]+=1
sm.e.uc.hook_add(UC_HOOK_MEM_READ,rh,begin=0x20014000,end=0x20030000)
print('adresy',len(ADDR))
on[0]=True
for step in range(N//400):
    for n in NODES:
        sm.inject(0x700+n,bytes([5]),1)
        for base in (0x180,0x280,0x380,0x480): sm.inject(base+n,struct.pack('<4H',500,500,500,500))
    sm.run_estyma(400)
out={f'0x{a:08x}':{f'0x{f:08x}':n for f,n in c.items()} for a,c in sorted(res.items())}
json.dump(out,open('/home/user/estyma_re/docs/flow/rx_readers.json','w'),indent=1)
print(len(out),'adresow z odczytami')
