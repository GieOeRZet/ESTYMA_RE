"""Jeden przebieg: ktore parametry czyta logika (hook odczytu na 6 zakresach RAM parametrow, filtr: pomijamy czytnik tabeli 0x08021600-0x08021700).
argv: scenariusz kroki ; env: BT (Burning type), CFG="id=val,...", PRESET. Wynik: docs/param_reads/<scen>.json {PID: [PC...]}"""
import sys,os,struct,csv,json,time;sys.path.insert(0,'/home/user/estyma_re/tools')
from burner_full_cycle import *
from unicorn import UC_HOOK_MEM_READ
from unicorn.arm_const import *
SC=sys.argv[1];N=int(sys.argv[2])
P={};RAM={}
SZ={'u8':1,'s8':1,'u16':2,'s16':2}
for r in csv.DictReader(open('/home/user/estyma_re/docs/parametry.csv')):
    a=int(r['ram'],16)
    if not 0x20000000<=a<0x20030000: continue
    for k in range(SZ.get(r['type'],4)): RAM[a+k]=r['id_hex']
CL=[(0x20008cd8,0x20008d50),(0x20010b64,0x20010c60),(0x200114d8,0x200114f0),(0x20014432,0x20014494),(0x200208f4,0x2002232a),(0x20023f6a,0x200246ca)]
# Adresy czytane w blokach IT (Unicorn psuje IT-blok przy hooku pamieci -> UC_ERR_INSN_INVALID) - wylaczone z hooka, odczyt zapisany statycznie
EXC={0x20020f80:('0x2006','0x8069136'),0x200210f6:('0x216b','0x8068c4a'),0x20021fa9:('0x3501','0x8028238')}
def split(a,b):
    out=[];s0=a
    for e in sorted(EXC):
        if a<=e<=b: 
            if s0<e: out.append((s0,e-1))
            s0=e+1
    if s0<=b: out.append((s0,b))
    return out
CL=[r for a,b in CL for r in split(a,b) if a<0x20023000]
sm=Sim();u=sm.e.uc
LAST=[None];CC={}
R={v[0]:{int(v[1],16)} for v in EXC.values()}
def hk(uc,acc,ad,sz,v,ud):
    i=RAM.get(ad)
    if i is None: return
    pc=uc.reg_read(UC_ARM_REG_PC)
    LAST[0]=(hex(pc),hex(ad))
    c=CC.get(pc)
    if c is None:
        from fwlib import dis
        m=dis(pc,1)[0].split(': ',1)[1].split()[0].split('.')[0]
        c=CC[pc]=m.startswith('ldr') and m[-2:] in ('eq','ne','lt','gt','le','ge','lo','hs','hi','ls','mi','pl','cs','cc')
        if c: print('IT-ODCZYT',hex(pc),hex(ad),i,m,flush=True)
    if 0x8021600<=pc<=0x8021700: return
    s=R.get(i)
    if s is None: R[i]={pc}
    elif len(s)<8: s.add(pc)
u.mem_write(0x20020f5b,bytes([1]));sm.run_estyma(2500)
print([(hex(a),hex(b)) for a,b in CL]);HR=os.environ.get("HR")
if HR is not None: CL=[CL[int(x)] for x in HR.split(":")]
if os.environ.get('RANGES'): CL=[tuple(int(v,16) for v in r.split('-')) for r in os.environ['RANGES'].split(':')]  # np. 20024362-2002437d
for a,b in CL: u.hook_add(UC_HOOK_MEM_READ,hk,begin=a,end=b)
sm.sdo_write(8194,3);sm.sdo_write(8453,1);sm.sdo_write(8292,3);sm.sdo_write(8195,65)
if os.environ.get('PRESET'):
    rows=list(csv.reader(open('/home/user/estyma_re/docs/presety_modeli.csv'),delimiter=';'));col=rows[0].index(os.environ['PRESET'])
    for r in rows[1:]:
        if r[col]!='':
            try: sm.sdo_write(int(r[0],16),int(r[col]))
            except Exception: pass
for kv in filter(None,os.environ.get('CFG','').split(',')):
    k,v=kv.split('=');sm.sdo_write(int(k,0),int(v))
    if sm.sdo_read(int(k,0))!=int(v):  # parametr RO -> zapis bezposrednio do RAM (adres z parametry.csv)
        ad=[int(l.split(',')[9],16) for l in open('/home/user/estyma_re/docs/parametry.csv') if l.split(',')[0]==k.lower()][0]
        u.mem_write(ad,bytes([int(v)]));print('RAM-zapis',k,v,flush=True)
def tk(T=30,fl=1):
    sm.inject(0x756,b'\x05',1)
    sm.inject(0x2d6,struct.pack('<4H',raw(int(T*10)),0,0,raw(100)))
    sm.inject(0x3d6,struct.pack('<4H',raw(300),0,raw(250),0))
    sm.inject(0x4d6,struct.pack('<4H',0,0,0,3000 if fl else 4500))
    if os.environ.get('MODS'):  # wszystkie znane moduly: heartbeat + TPDO1-4 wartosc bazowa 2500 (bez 0x45/0x56/0x57)
        for n in [0x40,0x41,0x42,0x43,0x44,0x46,0x47,0x48,0x49,0x4a,0x4b,0x4c,0x54,0x55,0x5b,0x64,0x65,0x66,0x67,0x6f,0x70,0x71,0x78,0x7f]:
            sm.inject(0x700+n,b'\x05',1)
            for c in (0x180,0x280,0x380,0x480): sm.inject(c+n,struct.pack('<4H',2500,2500,2500,2500))
    if os.environ.get('MOD50'):  # modul lambda 0x50: tlen 8 %
        sm.inject(0x750,b'\x05',1)
        for c in (0x180,0x280,0x380,0x480): sm.inject(c+0x50,struct.pack('<4H',800,800,800,800))
    if os.environ.get('MOD57'):  # wezel 0x57: rezerwa 1, cisnienie 1500 mbar, obroty 2000
        sm.inject(0x757,b'\x05',1)
        sm.inject(0x1d7,struct.pack('<4H',0,0,1,1500))
        sm.inject(0x2d7,struct.pack('<4H',2000,0,0,0))
    if os.environ.get('MOD45') or os.environ.get('MODS'):  # modul bufor/solar: gora 40, dol 30 -> ladowanie
        sm.inject(0x745,b'\x05',1)
        sm.inject(0x2c5,struct.pack('<4H',raw(400),raw(400),raw(300),2500))
        sm.inject(0x3c5,struct.pack('<4H',raw(350),raw(600),2500,2500))
        sm.inject(0x4c5,struct.pack('<4H',2500,raw(300),2500,2500))
    sm.run_estyma(1000,maxins=4_000_000_000)
for _ in range(5): tk(30,0)
u.mem_write(BO+0x1cb,bytes([0]));u.mem_write(BO+0x11c,bytes([0]))
bt=int(os.environ.get('BT','0'))
if bt: sm.sdo_write(10655,bt)
t0=time.time();os.makedirs('/home/user/estyma_re/docs/param_reads',exist_ok=True)
out='/home/user/estyma_re/docs/param_reads/%s.json'%SC
for t in range(N):
    T=30+min(60,max(0,t-700)*0.2) if N>800 else 30
    tk(T,450<=t<1150)
    if t%100==99:
        json.dump({k:sorted(hex(x) for x in v) for k,v in sorted(R.items())},open(out,'w'))
        print(t+1,'krokow','stan',u.mem_read(BO+0x11c,1)[0],LAST[0],len(R),'param.',int(time.time()-t0),'s',flush=True)
json.dump({k:sorted(hex(x) for x in v) for k,v in sorted(R.items())},open(out,'w'))
print('KONIEC',SC,len(R),flush=True)
