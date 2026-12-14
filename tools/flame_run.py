"""Rozpalanie z jasnoscia plomienia (Burner brightness 0x2250 vs Brightness threshold 0x226a, debounce 51 probek, detektor @0x08020924).
Wymusza jasnosc (poke RAM) i temperatury; loguje stany palnika, wyjscia i RPDO. 4 procesy."""
import sys,json,csv,struct,multiprocessing as mp;sys.path.insert(0,'/home/user/estyma_re/tools')
P={int(r['id']):r for r in csv.DictReader(open('/home/user/estyma_re/docs/parametry.csv'))}
cal=json.load(open('/home/user/estyma_re/docs/ntc_cal.json'));pts=sorted((int(k),v) for k,v in cal.items() if 768<=int(k)<=3968)
raw=lambda dc:min(pts,key=lambda p:abs(p[1]-dc))[0]
BO=0x20020c4c;W=[0x2007,0x2250,0x2251,0x2252,0x2253,0x2254,0x4005,0x4007]
RP=(0x250,0x256,0x356,0x456,0x556,0x445,0x546,0x201,0x240,0x340,0x440,0x540,0x245,0x27d)
def job(a):
    name,bright,boiler,ticks=a
    from sched import Sim
    sm=Sim();sm.run_estyma(2500);last={};ev=[];prev=None
    ba=int(P[0x2250]['ram'],16)
    base=[(0xf2,3),(0x1c4,1),(0x1c5,1),(0x1cb,0)]
    for step in range(ticks//250):
        sm.inject(0x756,b'\x05',1);sm.inject(0x2d6,struct.pack('<4H',raw(boiler),0,0,raw(100)));sm.inject(0x3d6,struct.pack('<4H',raw(400),0,raw(250),0))
        for o,v in base: sm.e.uc.mem_write(BO+o,bytes([v]))
        if bright is not None: sm.e.uc.mem_write(ba,struct.pack('<H',bright))
        n=len(sm.frames);sm.run_estyma(250)
        for t,i,dlc,d in sm.frames[n:]:
            if i in RP and last.get(i)!=d: last[i]=d;ev.append((t,hex(i),d.hex(' ')))
        v=tuple(sm.sdo_read(p) for p in W)
        if v!=prev: prev=v;ev.append((sm.t,'PAR',dict(zip(map(hex,W),v))))
    return name,ev
if __name__=='__main__':
    jobs=[('bright100_cold',100,150,60000),('bright100_warm',100,400,60000),('bright0_cold',0,150,60000),('bright50_cold',50,150,60000)]
    res=dict(mp.Pool(4).map(job,jobs,chunksize=1))
    json.dump(res,open('/home/user/estyma_re/docs/flame_run_raw.json','w'),indent=1)
    for n,ev in res.items():
        print('==',n)
        for e in ev:
            if e[0]>5400 or e[1]=='PAR': print(*e)
