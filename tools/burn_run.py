"""Dlugi przebieg z realistycznymi temperaturami: os czasu zmian RPDO i stanu palnika 0x2007."""
import sys,json,struct,collections,multiprocessing as mp;sys.path.insert(0,'/home/user/estyma_re/tools')
cal=json.load(open('/home/user/estyma_re/docs/ntc_cal.json'))
pts=sorted((int(k),v) for k,v in cal.items() if 768<=int(k)<=3968)
def raw_for(dc):
    best=min(pts,key=lambda p:abs(p[1]-dc));return best[0]
def job(a):
    name,boiler,feeder,hw,out,prm,secs=a
    from sched import Sim
    sm=Sim();sm.run_estyma(2000)
    for p,v in prm: sm.sdo_write(p,v)
    last={};tl=[];state=None
    for step in range(secs*100//200):
        sm.inject(0x756,b'\x05',1)
        sm.inject(0x2d6,struct.pack('<4H',raw_for(boiler),0,0,raw_for(out)))
        sm.inject(0x3d6,struct.pack('<4H',raw_for(hw),0,raw_for(feeder),0))
        n=len(sm.frames);sm.run_estyma(200)
        for t,i,dlc,d in sm.frames[n:]:
            if 0x200<=i<0x600 and i not in(0x584,) and last.get(i)!=d:
                last[i]=d;tl.append((t,hex(i),d.hex(' ')))
        if step%25==0:
            s=sm.sdo_read(0x2007)
            if s!=state: state=s;tl.append((sm.t,'STATE0x2007',s))
    return name,tl
if __name__=='__main__':
    # boiler dC, feeder dC, hw dC, outside dC, params
    jobs=[('cold300',300,250,400,100,[],240),('cold150',150,150,400,50,[],240),('warm600',600,300,400,100,[],240),('hot850',850,500,500,100,[],240)]
    res=dict(mp.Pool(4).map(job,jobs,chunksize=1))
    json.dump(res,open('docs/burn_run_raw.json','w'),indent=1)
    for n,tl in res.items():
        print('==',n,len(tl))
        for e in tl[:70]: print(*e)
