"""Trace stanu palnika: co 500 ticków odczyt parametrow wyjsc/stanu + zmiany RPDO. 4 scenariusze rownolegle."""
import sys,json,struct,multiprocessing as mp;sys.path.insert(0,'/home/user/estyma_re/tools')
cal=json.load(open('/home/user/estyma_re/docs/ntc_cal.json'))
pts=sorted((int(k),v) for k,v in cal.items() if 768<=int(k)<=3968)
raw=lambda dc:min(pts,key=lambda p:abs(p[1]-dc))[0]
WATCH=[0x2001,0x2004,0x2006,0x2007,0x2251,0x2252,0x2253,0x2254,0x226c,0x4005,0x2277,0x299c]
def job(a):
    name,b,f,hw,out,prm,ticks=a
    from sched import Sim
    sm=Sim();sm.run_estyma(2000)
    for p,v in prm: sm.sdo_write(p,v)
    last={};ev=[];prev=None
    for step in range(ticks//500):
        for _ in range(2):
            sm.inject(0x756,b'\x05',1)
            sm.inject(0x2d6,struct.pack('<4H',raw(b),0,0,raw(out)))
            sm.inject(0x3d6,struct.pack('<4H',raw(hw),0,raw(f),0))
            n=len(sm.frames);sm.run_estyma(250)
            for t,i,dlc,d in sm.frames[n:]:
                if 0x200<=i<0x600 and i!=0x584 and last.get(i)!=d and i in (0x250,0x256,0x356,0x456,0x556,0x445,0x546,0x201,0x240,0x340,0x440,0x540):
                    last[i]=d;ev.append((t,hex(i),d.hex(' ')))
        v=tuple(sm.sdo_read(p) for p in WATCH)
        if v!=prev: prev=v;ev.append((sm.t,'PAR',dict(zip(map(hex,WATCH),v))))
    return name,ev
if __name__=='__main__':
    jobs=[('cold',300,250,400,100,[],60000),('cold_prog1',300,250,400,100,[(0x2002,1)],60000),('cold_prog3',300,250,400,100,[(0x2002,3)],60000),('hot',800,500,500,100,[],60000)]
    res=dict(mp.Pool(4).map(job,jobs,chunksize=1))
    json.dump(res,open('docs/burn_trace_raw.json','w'),indent=1)
    for n,ev in res.items():
        print('==',n)
        for e in ev:
            if e[1]=='PAR' or e[0]>3000: print(*e)
