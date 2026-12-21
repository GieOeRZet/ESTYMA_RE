"""Kto wysyla jaka ramke: hook na CanSend -> LR -> funkcja wywolujaca (+ 2. poziom: LR z ramki stosu nie jest dostepny, wiec tylko bezposredni wywolujacy).
Scenariusz jak tx_profile2 (moduly obecne). Wynik: docs/flow/tx_callers.json  {cob: {caller_fn: liczba}}"""
import sys,struct,collections,json,bisect,os;sys.path.insert(0,'/home/user/estyma_re/tools')
from sched import *
N=int(sys.argv[1]) if len(sys.argv)>1 else 30000
NODES=[0x40,0x41,0x42,0x43,0x44,0x45,0x46,0x47,0x48,0x49,0x4a,0x4b,0x4c,0x50,0x54,0x55,0x56,0x57,0x5b,0x64,0x65,0x66,0x67,0x6f,0x70,0x71,0x78,0x7a,0x7b,0x7c,0x7d,0x7e,0x7f]
F=sorted(int(l.split('\t')[0],16) for l in open('/home/user/estyma_re/docs/klasyfikacja_funkcji_v4.tsv').read().splitlines()[1:])
def fn(a):
    i=bisect.bisect_right(F,a&~1)-1; return F[i] if i>=0 else 0
sm=Sim(); cur=[]
def isret(uc,w):
    if not (w&1) or not (0x08010000<=w<0x08080000): return False
    a=w-1
    try: hw=struct.unpack('<2H',bytes(uc.mem_read(a-4,4)))
    except Exception: return False
    return (hw[0]&0xF800)==0xF000 and (hw[1]&0xD000)==0xD000   # bl imm
def h(uc,addr,size,ud):
    sp=uc.reg_read(UC_ARM_REG_SP); ch=[]
    st=struct.unpack('<128I',bytes(uc.mem_read(sp,512)))
    for w in st:
        if isret(uc,w): ch.append(w)
    cur.append((uc.reg_read(UC_ARM_REG_LR),ch))
sm.e.uc.hook_add(UC_HOOK_CODE,h,begin=SEND,end=SEND+1)
# hook dodany po send_hook: sprawdzamy zgodnosc liczby ramek
sm.run_estyma(2000)
for step in range(N//400):
    for n in NODES:
        sm.inject(0x700+n,bytes([5]),1)
        for base in (0x180,0x280,0x380,0x480): sm.inject(base+n,struct.pack('<4H',500,500,500,500))
    sm.run_estyma(400)
print('frames',len(sm.frames),'lr',len(cur))
out=collections.defaultdict(collections.Counter)
chains=collections.defaultdict(collections.Counter)
for (t,i,dlc,d),(lr,ch) in zip(sm.frames,cur):
    out[f'0x{i:03x}'][f'0x{fn(lr):08x}']+=1
    for w in ch[:10]: chains[f'0x{i:03x}'][f'0x{fn(w):08x}']+=1
os.makedirs('/home/user/estyma_re/docs/flow',exist_ok=True)
json.dump({k:dict(v) for k,v in sorted(out.items())},open('/home/user/estyma_re/docs/flow/tx_callers.json','w'),indent=1)
json.dump({k:dict(v) for k,v in sorted(chains.items())},open('/home/user/estyma_re/docs/flow/tx_chains.json','w'),indent=1)
print({k:len(v) for k,v in list(chains.items())[:8]})
