"""Wymuszenie pol obiektu palnika (lista poke: offset->wartosc), 4 procesy. Obserwacja stanu 0x11c + parametrow + RPDO."""
import sys,json,struct,multiprocessing as mp;sys.path.insert(0,'/home/user/estyma_re/tools')
cal=json.load(open('/home/user/estyma_re/docs/ntc_cal.json'))
pts=sorted((int(k),v) for k,v in cal.items() if 768<=int(k)<=3968)
raw=lambda dc:min(pts,key=lambda p:abs(p[1]-dc))[0]
BO=0x20020c4c
WATCH=[0x2007,0x2251,0x2252,0x2253,0x2254,0x4005]
RP=(0x250,0x256,0x356,0x456,0x556,0x445,0x546,0x201,0x240,0x340,0x440,0x540,0x245,0x27d)
def job(a):
    name,pokes,b,ticks=a
    from sched import Sim
    sm=Sim();sm.run_estyma(2500);last={};ev=[];prev=None;st=None
    for step in range(ticks//250):
        sm.inject(0x756,b'\x05',1)
        sm.inject(0x2d6,struct.pack('<4H',raw(b),0,0,raw(100)))
        sm.inject(0x3d6,struct.pack('<4H',raw(400),0,raw(250),0))
        for off,v in pokes: sm.e.uc.mem_write(BO+off,bytes([v]))
        n=len(sm.frames);sm.run_estyma(250)
        for t,i,dlc,d in sm.frames[n:]:
            if i in RP and last.get(i)!=d: last[i]=d;ev.append((t,hex(i),d.hex(' ')))
        s=bytes(sm.e.uc.mem_read(BO+0x11c,1))[0]
        v=(s,)+tuple(sm.sdo_read(p) for p in WATCH)
        if v!=prev: prev=v;ev.append((sm.t,'ST',v))
    return name,ev
if __name__=='__main__':
    P=lambda **k:list(k.items())
    base=[(0xf2,3),(0x1c4,1),(0x1c5,1),(0x1cb,0)]
    base=[(0xf2,3),(0x1c4,1),(0x1c5,1),(0x1cb,0)]
    jobs=[('T100',base,100,120000),('T150',base,150,120000),('T200',base,200,120000),('T150+mode2',[(0xf2,2)]+base[1:],150,120000)]
    res=dict(mp.Pool(4).map(job,jobs,chunksize=1))
    json.dump(res,open('docs/burn_force2_raw.json','w'),indent=1)
    for n,ev in res.items():
        print('==',n)
        for e in ev:
            if e[0]>5400: print(*e)
