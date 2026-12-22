"""Wspolna baza skryptow testowych (runda 83) - zamiast kopiowania tego samego kodu w kazdym *_probe.py.

Uzycie:
    from probe_base import *
    p=Probe(cfg={0x2106:1,0x2105:1}, mods=(0x56,0x45))   # start + konfiguracja SDO (z fallbackiem do RAM dla RO)
    p.set(boiler=60.0, cwu=45.0, solar_t1=50.0)            # temperatury w degC, wlasciwa skala NTC dla kanalu
    for k in range(100):
        p.step()                                           # heartbeat + TPDO + 1000 tikow (~1 s)
        p.log(k, p.rd(0x2110), p.out(0x256,0,0x10))        # logowanie tylko zmian
    print(p.alarms)                                        # [(t,'+'/'-',kod)]

Skale czujnikow [W]:
  - NTC (jedna krzywa, r.96; ntc_cal.json = ntc2_cal.json): kociol 0x2D6 w0, podajnik 0x3D6 w2  -> raw_b()
  - druga krzywa NTC (docs/ntc2_cal.json, ntc2_cal.py): CWU, bufor, solar, zasilanie CO1/CO2 -> raw2()
  Filtr czujnikow: stala czasowa ~8 s, ustalenie ~40 s (runda 83) - po zmianie temperatury odczekaj >= 40 krokow.
Zmienne srodowiska emulatora: EMU_EE_FF (1), EMU_COUNT (0), EMU_MMIO (0), EMU_TIMEOUT_S (600) - patrz tools/README.md."""
import sys,struct,json,csv;sys.path.insert(0,'/home/user/estyma_re/tools')
from burner_full_cycle import Sim,raw as raw_b_near,BO
from unicorn import UC_HOOK_CODE
from unicorn.arm_const import UC_ARM_REG_R1

_c1=sorted((int(k),v) for k,v in json.load(open('/home/user/estyma_re/docs/ntc_cal.json')).items())
try: _c2=sorted((int(k),v) for k,v in json.load(open('/home/user/estyma_re/docs/ntc2_cal.json')).items() if 128<=int(k)<=3968)  # >=4032 = blad czujnika (0), <=128 nasycenie 150 C
except FileNotFoundError: _c2=[]

def _inv(cal,dc):
    """odwrotna interpolacja liniowa dC -> raw (krzywa malejaca)"""
    pts=[(r,v) for r,v in cal if v is not None]
    for (r0,v0),(r1,v1) in zip(pts,pts[1:]):
        if min(v0,v1)<=dc<=max(v0,v1) and v0!=v1: return int(round(r0+(dc-v0)*(r1-r0)/(v1-v0)))
    return min(pts,key=lambda p:abs(p[1]-dc))[0]
def raw_b(c): return _inv([p for p in _c1 if 128<=p[0]<=3968],int(round(c*10)))
def raw2(c): return _inv(_c2,int(round(c*10)))

# kanal -> (id ramki TPDO, slowo, skala)   [PROTOKOL_CAN.md 9b, LOGIKA rundy 76/77/81]
CH={'boiler':(0x2D6,0,'b'),'co1':(0x2D6,1,'2'),'outdoor_raw':(0x2D6,3,'r'),
    'cwu':(0x3D6,0,'2'),'feeder':(0x3D6,2,'b'),'co2':(0x3D6,3,'2'),
    'flame_raw':(0x4D6,3,'r'),
    'buf_t1':(0x2C5,0,'2'),'buf_top':(0x2C5,1,'2'),'buf_bottom':(0x2C5,2,'2'),
    'buf_t2':(0x3C5,0,'2'),'solar_t1':(0x3C5,1,'2'),'solar_t2':(0x3C5,2,'2'),'solar_t3':(0x3C5,3,'2'),
    'solar_t4':(0x4C5,0,'2'),'buf_t3':(0x4C5,1,'2')}
DEFAULT={'boiler':60.0,'feeder':25.0,'cwu':45.0,'outdoor_raw':raw_b_near(100),'flame_raw':3000}

class Probe:
    def __init__(s,cfg=None,mods=(0x56,),preset=(2,65),unlock=True,boot_ticks=2500,hooks_alarm=True):
        s.sm=Sim();s.u=s.sm.e.uc;s.alarms=[];s.k=0;s._prev={}
        if hooks_alarm:
            def ha(uc,a,sz,d): s.alarms.append((s.sm.t,'+' if a==0x08025198 else '-',uc.reg_read(UC_ARM_REG_R1)))
            s.u.hook_add(UC_HOOK_CODE,ha,begin=0x08025198,end=0x08025198)
            s.u.hook_add(UC_HOOK_CODE,ha,begin=0x08025104,end=0x08025104)
        if unlock: s.u.mem_write(0x20020f5b,bytes([1]))
        s.sm.run_estyma(boot_ticks)
        s.mods=tuple(mods);s.val=dict(DEFAULT)
        if preset: s.cfg({8194:preset[0],8195:preset[1]})
        if cfg: s.cfg(cfg)
    # --- parametry ---
    _ram=None
    def cfg(s,d):
        """zapis SDO; gdy parametr RO (odczyt != zapis) -> zapis do RAM (kolumna ram w parametry.csv)"""
        if Probe._ram is None:
            Probe._ram={int(r['id']):(r['ram'],r['type']) for r in csv.DictReader(open('/home/user/estyma_re/docs/parametry.csv'))}
        for p,v in d.items():
            s.sm.sdo_write(p,v)
            if s.rd(p)!=v and p in Probe._ram and Probe._ram[p][0].startswith('0x'):
                a=int(Probe._ram[p][0],16);t=Probe._ram[p][1]
                n=1 if t in ('u8','s8') else 2 if t in ('u16','s16') else 4
                s.u.mem_write(a,(v&((1<<(8*n))-1)).to_bytes(n,'little'))
    def rd(s,p,signed=False):
        v=s.sm.sdo_read(p)
        if signed and v is not None and v>32767 and v<65536: v-=65536
        return v
    def mem(s,a,n=1): return bytes(s.u.mem_read(a,n))
    # --- czujniki / CAN ---
    def set(s,**kw): s.val.update(kw)
    def _word(s,name):
        fid,w,sc=CH[name];v=s.val[name]
        if v is None: return 0                      # 0 = zwarcie
        if isinstance(v,tuple): return v[1]         # ('r',raw) = surowa wartosc
        return v if sc=='r' else raw_b(v) if sc=='b' else raw2(v)
    def inject_all(s):
        for n in s.mods: s.sm.inject(0x700+n,b'\x05',1)
        frames={}
        for name in s.val:
            if name not in CH: continue
            fid,w,sc=CH[name]
            if (fid&0x7F) not in s.mods: continue
            frames.setdefault(fid,[2500,2500,2500,2500] if (fid&0x7F)!=0x56 else [0,0,0,0])[w]=s._word(name)
        for fid,ws in frames.items(): s.sm.inject(fid,struct.pack('<4H',*ws))
    def step(s,ticks=1000):
        s.inject_all();s._n0=len(s.sm.frames);s.sm.run_estyma(ticks);s.k+=1
    # --- wyjscia ---
    def out(s,fid,byte,mask):
        """stan bitu w ostatniej znanej ramce fid (moduly nie nadaja RPDO w kazdym kroku; None = nigdy nie bylo)"""
        for f in reversed(s.sm.frames):
            if f[1]==fid: return int(bool(f[3][byte]&mask))
        return None
    def last(s,fid):
        fr=[f for f in s.sm.frames if f[1]==fid]
        return fr[-1][3] if fr else None
    # --- log zmian ---
    def log(s,key,*vals,every=None):
        """drukuje wiersz tylko gdy vals sie zmienily (albo co `every` krokow)"""
        if s._prev.get('_')!=vals or (every and s.k%every==0):
            print(key,*vals,flush=True);s._prev['_']=vals
    def trim(s,keep=5000):
        """ogranicza liste ramek (dlugie przebiegi)"""
        if len(s.sm.frames)>keep: del s.sm.frames[:-keep]
