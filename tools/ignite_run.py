"""Pelny przebieg rozpalania w emulatorze z symulowanym plomieniem (CAN IO BIG 0x4D6 w3: jasnosc = clamp((4420-raw)/10,0..100)).
Scenariusze: plomien po T ticks / nigdy / od razu / zgasniecie. Wymusza tylko tryb/zadanie palnika (BO+0xF2=3,+0x1C4=1,+0x1C5=1,+0x1CB=0)."""
import sys,json,struct,multiprocessing as mp;sys.path.insert(0,'/home/user/estyma_re/tools')
cal=json.load(open('/home/user/estyma_re/docs/ntc_cal.json'));pts=sorted((int(k),v) for k,v in cal.items() if 768<=int(k)<=3968)
raw=lambda dc:min(pts,key=lambda p:abs(p[1]-dc))[0]
BO=0x20020c4c;W=[0x2007,0x2250,0x2251,0x2252,0x2253,0x2254,0x4005,0x4007,0x2001,0x226c,0x2d]
RP=(0x250,0x256,0x356,0x456,0x556,0x445,0x546,0x201,0x240,0x340,0x440,0x540,0x245,0x27d)
W=W[:-1]
def job(a):
    name,on,off,ticks=a
    from sched import Sim
    sm=Sim();sm.run_estyma(2500);last={};ev=[];prev=None
    base=[(0xf2,3),(0x1c4,1),(0x1c5,1),(0x1cb,0)]
    for step in range(ticks//250):
        t=sm.t;flame=on is not None and t>=on and (off is None or t<off)
        rb=3000 if flame else 4500
        sm.inject(0x756,b'\x05',1);sm.inject(0x2d6,struct.pack('<4H',raw(150),0,0,raw(100)));sm.inject(0x3d6,struct.pack('<4H',raw(400),0,raw(250),0))
        sm.inject(0x4d6,struct.pack('<4H',0,0,0,rb))
        for o,v in base: sm.e.uc.mem_write(BO+o,bytes([v]))
        n=len(sm.frames);sm.run_estyma(250)
        for tt,i,dlc,d in sm.frames[n:]:
            if i in RP and last.get(i)!=d: last[i]=d;ev.append((tt,hex(i),d.hex(' ')))
        v=tuple(sm.sdo_read(p) for p in W)
        if v!=prev: prev=v;ev.append((sm.t,'PAR',dict(zip(map(hex,W),v))))
    return name,ev
if __name__=='__main__':
    jobs=[('flame_at_9000',9000,None,60000),('flame_never',None,None,60000),('flame_immediately',0,None,60000),('flame_9000_off_30000',9000,30000,60000)]
    res=dict(mp.Pool(4).map(job,jobs,chunksize=1))
    json.dump(res,open('/home/user/estyma_re/docs/ignite_run_raw.json','w'),indent=1)
    for n,ev in res.items():
        print('==',n)
        for e in ev:
            if e[0]>5400 or e[1]=='PAR': print(*e)
