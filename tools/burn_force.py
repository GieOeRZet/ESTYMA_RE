"""Wymuszenie trybu palnika (obj 0x20020c4c +0x1c4 = 0x20020e10) i obserwacja maszyny stanow + RPDO. 4 procesy."""
import sys,json,struct,multiprocessing as mp;sys.path.insert(0,'/home/user/estyma_re/tools')
cal=json.load(open('/home/user/estyma_re/docs/ntc_cal.json'))
pts=sorted((int(k),v) for k,v in cal.items() if 768<=int(k)<=3968)
raw=lambda dc:min(pts,key=lambda p:abs(p[1]-dc))[0]
WATCH=[0x2001,0x2007,0x2251,0x2252,0x2253,0x2254,0x226c,0x4005,0x2277,0x299c]
RP=(0x250,0x256,0x356,0x456,0x556,0x445,0x546,0x201,0x240,0x340,0x440,0x540,0x245,0x27d)
def job(a):
    name,mode,b,f,ticks=a
    from sched import Sim
    sm=Sim();sm.run_estyma(2000);last={};ev=[];prev=None
    for step in range(ticks//250):
        sm.inject(0x756,b'\x05',1)
        sm.inject(0x2d6,struct.pack('<4H',raw(b),0,0,raw(100)))
        sm.inject(0x3d6,struct.pack('<4H',raw(400),0,raw(f),0))
        sm.e.uc.mem_write(0x20020e10,bytes([mode]))
        if step==8: sm.e.uc.mem_write(0x20020d68,b'\x00')
        n=len(sm.frames);sm.run_estyma(250)
        for t,i,dlc,d in sm.frames[n:]:
            if i in RP and last.get(i)!=d: last[i]=d;ev.append((t,hex(i),d.hex(' ')))
        if step%2==0:
            v=tuple(sm.sdo_read(p) for p in WATCH)
            if v!=prev: prev=v;ev.append((sm.t,'PAR',dict(zip(map(hex,WATCH),v))))
    return name,ev
if __name__=='__main__':
    jobs=[('mode1_cold',1,300,250,40000),('mode2_cold',2,300,250,40000),('mode1_warm',1,500,300,40000),('mode1_hot',1,800,500,40000)]
    res=dict(mp.Pool(4).map(job,jobs,chunksize=1))
    json.dump(res,open('docs/burn_force_raw.json','w'),indent=1)
    for n,ev in res.items():
        print('==',n)
        for e in ev:
            if e[0]>5400 or e[1]=='PAR': print(*e)
