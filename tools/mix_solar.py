"""Mieszacze CO1-4 i solar: dynamika wyjsc TX przy zmianie temperatur (fork z rozgrzanego kotla pellet, stan 5).
Wynik: docs/flow/mix_solar.json. Uzycie: python3 tools/mix_solar.py"""
import os,sys,json,struct,collections
os.environ['SCEN']='co4'; os.environ['TT']='1000'
sys.path.insert(0,'/home/user/estyma_re/tools')
import tx_taint2 as X
from tx_taint2 import *
BASE=X.BASE
BASE.update({0x3c5:[raw(330),raw(900),raw(400),raw(300)],0x2c5:[raw(350),raw(400),raw(300),0],0x4c5:[raw(300),raw(310),0,0]})
def feed2(sm,B):
    sm.inject(0x756,b'\x05',1)
    for n in (0x740,0x745): sm.inject(n,b'\x05',1)
    for cob,w in B.items(): sm.inject(cob,struct.pack('<4H',*w))
    sm.run_estyma(1000,maxins=4_000_000_000)
WATCH=(0x256,0x240,0x340,0x440,0x445,0x245,0x27d,0x27e)
def run(sm,B,secs):
    n0=len(sm.frames); rows=[]
    for s in range(secs):
        feed2(sm,B)
        last={}
        for t,i,dl,d in sm.frames[n0:]:
            if i in WATCH: last[i]=d.hex()
        n0=len(sm.frames)
        rows.append((s,dict(last)))
    return rows
def summ(rows):
    out={}
    for s,l in rows:
        for i,d in l.items(): out.setdefault(hex(i),[]).append((s,d))
    # kompresja: tylko zmiany
    r={}
    for k,v in out.items():
        c=[];p=None
        for s,d in v:
            if d!=p: c.append([s,d]);p=d
        r[k]=c
    return r
def exp(name,sdos,mods,secs,probe=()):
    r,w=os.pipe()
    pid=os.fork()
    if pid==0:
        os.close(r)
        try:
            for i,v in sdos: sm.sdo_write(i,v)
            B={k:list(v) for k,v in BASE.items()}
            for (cob,wd),v in mods.items(): B[cob][wd]=v
            res={'ramki':summ(run(sm,B,secs)),'sonda':{hex(p):sm.sdo_read(p) for p in probe}}
        except Exception as e: res={'ERR':repr(e)}
        os.write(w,json.dumps(res).encode()); os._exit(0)
    os.close(w); d=b''
    while True:
        b=os.read(r,1<<20)
        if not b: break
        d+=b
    os.wait(); return name,json.loads(d)
if __name__=='__main__':
    sm=X.SM=Sim(); u=sm.e.uc; SM=sm
    u.mem_write(0x20020f5b,bytes([1])); sm.run_estyma(2500)
    sm.sdo_write(8194,3); sm.sdo_write(8453,1); sm.sdo_write(8292,3); sm.sdo_write(8195,65)
    for i,v in ((0x2105,4),(0x3502,1),(0x2064,3),(0x2065,3),(0x2066,3),(0x2067,3),(0x2107,1),(0x2108,1),(0x22a5,1),(0x22a6,1),(0x22a7,1),(0x22a8,1)): print(hex(i),sm.sdo_write(i,v),flush=True)
    for _ in range(5): feed2(sm,BASE)
    u.mem_write(BO+0x1cb,bytes([0])); u.mem_write(BO+0x11c,bytes([0]))
    t1=None;st=-1
    for t in range(1500):
        BASE[0x4d6][3]=4500
        if t1 is not None and t>=t1+120: BASE[0x4d6][3]=3000
        BASE[0x2d6][0]=raw((30+min(35,max(0,(t-(t1 or t))/4.0)))*10) if t1 else raw(300)
        feed2(sm,BASE); s=u.mem_read(BO+0x11c,1)[0]
        if s==1 and t1 is None: t1=t
        if s!=st: print('t',t,'stan',s,flush=True); st=s
        if s==5 and t>(t1 or 0)+130: break
    BASE[0x2d6][0]=raw(650); BASE[0x4d6][3]=3000
    PR=(0x4001,0x4002,0x4003,0x4004,0x22f5,0x22f6,0x22f7,0x22f8,0x2109,0x2102,0x2103,0x311f,0x3120,0x2101,0x214a,0x214b,0x214c,0x214d)
    OUT={}
    EXPS=[('baza',[],{},60,PR)]
    # mieszacze: temperatura zasilania zimna / goraca (slowa nodow 0x40 oraz BIG)
    cold={(0x2c0,0):raw(250),(0x2c0,1):raw(250),(0x2c0,2):raw(250),(0x3c0,0):raw(250),(0x3c0,1):raw(250),(0x3c0,2):raw(250),(0x3c0,3):raw(250),(0x4c0,0):raw(250),(0x4c0,1):raw(250),(0x2d6,1):raw(250),(0x3d6,3):raw(250)}
    hot={k:raw(750) for k in cold}
    EXPS+= [('zasilanie_zimne',[],cold,90,PR),('zasilanie_gorace',[],hot,90,PR)]
    # solar: kolektor T1 wyzszy / nizszy od zasobnika T2, przegrzanie zasobnika, mroz
    sol=lambda t1,t2,t3=300:{(0x3c5,1):raw(t1),(0x3c5,2):raw(t2),(0x3c5,3):raw(t3)}
    EXPS+=[('solar_T1>T2',[],sol(900,400),60,PR),('solar_T1<T2',[],sol(300,500),60,PR),('solar_zasobnik>70',[],sol(900,750),60,PR),('solar_zasobnik>80_T1<T2',[],sol(700,820),60,PR),('solar_mroz',[],sol(-300,400),60,PR),('solar_przegrzanie_kolektora',[],sol(950,500),60,PR)]
    for e in EXPS:
        n,r=exp(*e); OUT[n]=r; print(n,json.dumps(r)[:400],flush=True)
    json.dump(OUT,open('/home/user/estyma_re/docs/flow/mix_solar.json','w'),indent=1)
