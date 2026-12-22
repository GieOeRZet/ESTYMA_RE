"""Kaskada (master): wejscia bufora/energia -> poziom 0x3519 -> komendy do slave (ramki TX). fork z rozgrzanego kotla.
Wynik docs/flow/cascade.json. Uzycie: python3 tools/cascade.py"""
import os,sys,json,struct
os.environ['SCEN']='bufor'
sys.path.insert(0,'/home/user/estyma_re/tools')
import tx_taint2 as X
from tx_taint2 import *
BASE=X.BASE
BASE.update({0x2c5:[raw(350),raw(400),raw(300),0],0x3c5:[raw(330),0,0,0],0x4c5:[0,raw(310),0,0]})
NODES=(0x56,0x45,0x6f,0x70,0x71)
def feed2(sm,B):
    for n in NODES: sm.inject(0x700+n,b'\x05',1)
    for cob,w in B.items(): sm.inject(cob,struct.pack('<4H',*w))
    sm.run_estyma(1000,maxins=4_000_000_000)
PROBE_T=(0x3519,0x351b,0x351c,0x3174,0x2112,0x2280)
def run(sm,B,secs,sched=None,trace=None):
    rows=[]
    for s in range(secs):
        for at,fn in (sched or ()):
            if at==s: fn(sm,B)
        if trace is not None and s%5==0: trace.append([s]+[sm.sdo_read(p) for p in PROBE_T])
        n0=len(sm.frames); feed2(sm,B); last={}
        for t,i,dl,d in sm.frames[n0:]:
            if i in(0x584,0x704): continue
            last.setdefault(i,[]); 
            if d.hex() not in last[i]: last[i].append(d.hex())
        rows.append((s,last))
    return rows
def summ(rows):
    r={}
    for s,l in rows:
        for i,ds in l.items():
            c=r.setdefault(hex(i),[])
            for d in ds:
                if not c or c[-1][1]!=d: c.append([s,d])
    return r
def exp(name,sdos,mods,secs,probe,sched=None):
    r,w=os.pipe(); pid=os.fork()
    if pid==0:
        os.close(r)
        try:
            for i,v in sdos: sm.sdo_write(i,v)
            B={k:list(v) for k,v in BASE.items()}
            for (cob,wd),v in mods.items(): B.setdefault(cob,[0,0,0,0])[wd]=v
            tr=[]; rows=run(sm,B,secs,sched,tr)
            res={'ramki':summ(rows),'przebieg_kolumny':['s']+[hex(p) for p in PROBE_T],'przebieg':tr}
        except Exception as e: res={'ERR':repr(e)}
        # sonda po przebiegu
        try: res['sonda']={hex(p):sm.sdo_read(p) for p in probe}
        except Exception as e: res['sonda']={'ERR':repr(e)}
        os.write(w,json.dumps(res).encode()); os._exit(0)
    os.close(w); d=b''
    while True:
        b=os.read(r,1<<20)
        if not b: break
        d+=b
    os.wait(); return name,json.loads(d)
if __name__=='__main__':
    sm=X.SM=Sim(); u=sm.e.uc
    u.mem_write(0x20020f5b,bytes([1])); sm.run_estyma(2500)
    sm.sdo_write(8194,3); sm.sdo_write(8453,1); sm.sdo_write(8292,3); sm.sdo_write(8195,65)
    sm.sdo_write(0x2107,1)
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
    PR=(0x350c,0x351a,0x3517,0x3518,0x3515,0x3516,0x3519,0x351b,0x351c,0x3174,0x2112,0x2113,0x2211,0x200a,0x200b,0x200c,0x3511,0x3512,0x3513,0x3514)
    KAS=[(0x350c,1),(0x351a,3),(0x3517,1),(0x3518,1)]
    cold={(0x2c5,1):raw(300),(0x2c5,2):raw(300),(0x2c5,0):raw(300),(0x4c5,1):raw(300)}   # bufor zimny -> energia niska
    hot={(0x2c5,1):raw(800),(0x2c5,2):raw(750),(0x2c5,0):raw(800),(0x4c5,1):raw(750)}
    SL=lambda n,dc:(lambda sm,B: sm.inject(0x584+n,bytes([0x4b,0x01,0x20,0x01])+struct.pack('<i',dc)))
    def many(n,dc,a,b): return [(t,SL(n,dc)) for t in range(a,b)]
    def setb(m):
        def f(sm,B):
            for (cob,wd),v in m.items(): B[cob][wd]=v
        return f
    EX=[('bez_kaskady',[],{},30,PR),
        ('kaskada_bufor_zimny',KAS,cold,200,PR),
        ('kaskada_bufor_goracy',KAS,hot,300,PR),
        # w dol: zimny 140 s (stopien rosnie), potem goracy, prog energii max 0x3516 obnizony do 55 %
        ('kaskada_w_dol',KAS+[(0x3515,20),(0x3516,55)],cold,420,PR,[(140,setb(hot))]),
        # sciezka zwrotna: slave1 SDO 0x585, slave2 TPDO1 0x1F0, slave3 milczy
        ('slave_SDO_i_TPDO',KAS,{**cold,(0x1f0,0):raw(550)},40,PR,many(1,612,3,40)),
        # slave1 odpowiada do s 10, potem milknie
        ('slave_cisza',KAS,cold,40,PR,many(1,612,3,10))]
    OUT={}
    for e in EX:
        n,r=exp(*e); OUT[n]=r; print(n,json.dumps(r)[:500],flush=True)
    json.dump(OUT,open('/home/user/estyma_re/docs/flow/cascade.json','w'),indent=1)
