"""Strona wyjsc grafu (wersja 2): skazenie roznicowe wejscie -> ramki TX w scenariuszu PRACUJACEGO kotla pellet (stan 5, plomien), nie w jalowym.
Rozgrzewka (jak pellet_cycle.py) az do stanu 5, potem fork(): dziecko stosuje jedno zaburzenie (slowo TPDO wezla 0x56 / zapis SDO parametru) i pracuje T tikow;
zwraca ladunki TX per COB-ID. Roznica wzgledem bazy = wyjscie zalezne od zaburzenia. Wynik docs/flow/tx_taint2.json.
Uzycie: python3 tools/tx_taint2.py [tpdo|sdo|all]"""
import sys,os,struct,json,csv,collections;sys.path.insert(0,'/home/user/estyma_re/tools')
from burner_full_cycle import *
T=int(os.environ.get('TT','6000')); MAXPAR=3
PARS=list(csv.DictReader(open('/home/user/estyma_re/docs/parametry.csv')))
BASE={0x2d6:[raw(600),0,0,raw(100)],0x3d6:[raw(300),0,raw(250),0],0x4d6:[0,0,0,3000]}
SCEN=os.environ.get('SCEN','')
if SCEN=='bufor': BASE.update({0x2c5:[raw(350),raw(400),raw(300),0],0x3c5:[raw(330),0,0,0],0x4c5:[0,raw(310),0,0]})
if SCEN=='co4': BASE.update({0x2c0:[raw(300),raw(300),raw(300),0],0x3c0:[raw(300),raw(300),raw(300),raw(300)],0x4c0:[raw(300),raw(300),0,0]}); BASE[0x2d6][1]=raw(300); BASE[0x3d6][3]=raw(300)
def feed(sm,over=None):
    sm.inject(0x756,b'\x05',1)
    if SCEN=='bufor': sm.inject(0x745,b'\x05',1)
    if SCEN=='co4': sm.inject(0x740,b'\x05',1)
    for cob,w in BASE.items():
        w=list(w)
        if over and over[0]==cob: w[over[1]]=over[2]
        sm.inject(cob,struct.pack('<4H',*w))
    sm.run_estyma(1000,maxins=4_000_000_000)
def child(sm,spec):
    over=None
    if spec[0]=='sdo': sm.sdo_write(spec[1],spec[2])
    if spec[0]=='tpdo': over=(spec[1],spec[2],spec[3])
    n0=len(sm.frames); res=collections.defaultdict(set)
    for _ in range(T//1000): feed(sm,over)
    for t,i,dl,d in sm.frames[n0:]:
        if i not in (0x584,0x704) and i<0x600: res[i].add(d.hex())
    return {f'0x{i:03x}':sorted(v) for i,v in res.items()}
def spawn(spec):
    r,w=os.pipe(); pid=os.fork()
    if pid==0:
        os.close(r)
        try: res=child(SM,spec)
        except Exception as e: res={'ERR':str(e)}
        os.write(w,json.dumps(res).encode()); os._exit(0)
    os.close(w); return pid,r
def collect(r):
    data=b''
    while True:
        b=os.read(r,1<<20)
        if not b: break
        data+=b
    os.close(r); return json.loads(data)
def pool(specs):
    out={}; act={}; q=list(specs)
    while q or act:
        while q and len(act)<MAXPAR:
            sp=q.pop(0); pid,r=spawn(sp); act[pid]=(sp,r)
        pid,_=os.wait(); sp,r=act.pop(pid); out[sp]=collect(r)
    return out
def diff(b,t):
    d={}
    for cob in set(b)|set(t):
        x=b.get(cob,[]); y=t.get(cob,[])
        if set(x)==set(y): continue
        ax=[bytes.fromhex(h) for h in x]; ay=[bytes.fromhex(h) for h in y]
        L=max([len(a) for a in ax+ay] or [0]); idx=[k for k in range(L) if {a[k] for a in ax if len(a)>k}!={a[k] for a in ay if len(a)>k}]
        d[cob]={'bajty':idx,'baza':x[:3],'test':y[:3]}
    return d
if __name__=='__main__':
    mode=sys.argv[1] if len(sys.argv)>1 else 'all'
    SM=Sim(); sm=SM; u=sm.e.uc
    u.mem_write(0x20020f5b,bytes([1])); sm.run_estyma(2500)
    sm.sdo_write(8194,3); sm.sdo_write(8453,1); sm.sdo_write(8292,3); sm.sdo_write(8195,65)
    if SCEN=='bufor': print('0x2107 ->',sm.sdo_write(0x2107,1),flush=True)
    if SCEN=='co4':
        for i,v in ((0x2105,4),(0x3502,1),(0x2064,3),(0x2065,3),(0x2066,3),(0x2067,3)): print(hex(i),'->',sm.sdo_write(i,v),flush=True)
    for _ in range(5): feed(sm)
    u.mem_write(BO+0x1cb,bytes([0])); u.mem_write(BO+0x11c,bytes([0]))
    t1=None; st=-1
    for t in range(1500):
        BASE[0x4d6][3]=4500
        if t1 is not None and t>=t1+120: BASE[0x4d6][3]=3000   # plomien 120 s po wejsciu w stan 1
        BASE[0x2d6][0]=raw((30+min(35,max(0,(t-(t1 or t))/4.0)))*10) if t1 else raw(300)
        feed(sm); s=u.mem_read(BO+0x11c,1)[0]
        if s==1 and t1 is None: t1=t
        if s!=st: print('t',t,'stan',s,flush=True); st=s
        if s==5 and t>(t1 or 0)+130: break
    print('rozgrzewka: stan',s,'t',t,flush=True)
    BASE[0x2d6][0]=raw(650); BASE[0x4d6][3]=3000
    if SCEN=='bufor': print('bufor: T1/gora/dol/energia',[sm.sdo_read(p) for p in (0x3171,0x2112,0x2113,0x3174)],flush=True)
    if os.environ.get('PROBE'):
        for _ in range(5): feed(sm)
        for p in (0x2105,0x3502,0x2022,0x22ad,0x22f5,0x22f6,0x22f7,0x22f8,0x2107,0x2108,0x2106,0x2105,0x2211,0x2280,0x2281,0x2282,0x3174,0x3171,0x2112,0x2113,0x2007,0x2004,0x2299,0x2122,0x3011,0x2115):
            print(hex(p),sm.sdo_read(p))
        sys.exit()
    base=pool([('base',)])[('base',)]; print('baza COB',len(base),sorted(base),flush=True)
    specs=[]
    if mode in ('tpdo','all'):
        for cob in ((0x2d6,0x3d6,0x4d6)+((0x2c5,0x3c5,0x4c5) if SCEN=='bufor' else ())+((0x2c0,0x3c0,0x4c0) if SCEN=='co4' else ())):
            for w in range(4):
                for v in (raw(200),raw(900),0,4000): specs.append(('tpdo',cob,w,v))
    if mode in ('sdo','all'):
        for p in PARS:
            if p['writable']!='1': continue
            try: idx=int(p['id']); mn=int(p['min']); mx=int(p['max'])
            except: continue
            for v in sorted({mn&0xffff if mn<0 else mn, mx}): specs.append(('sdo',idx,v))
    print(len(specs),'zaburzen',flush=True)
    res=pool(specs); out={}
    for sp,r in res.items():
        if 'ERR' in r: continue
        d=diff(base,r)
        if d: out[':'.join(f'{x:#x}' if isinstance(x,int) else str(x) for x in sp)]=d
    json.dump({'baza':base,'zaburzenia':out},open(f'/home/user/estyma_re/docs/flow/tx_taint2_{SCEN+'_' if SCEN else ''}{mode}.json','w'),indent=1)
    print(len(out),'zaburzen zmienia TX')
