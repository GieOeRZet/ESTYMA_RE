"""Szukanie zrodla 'Burner brightness' (0x2250): skan slow TPDO1-4 modulow CAN IO (0x40,0x41,0x56) wartosciami testowymi."""
import sys,json,struct,multiprocessing as mp;sys.path.insert(0,'/home/user/estyma_re/tools')
VALS=[0,1,50,100,1000,4095,65535]
def job(a):
    node,cls=a
    from sched import Sim
    sm=Sim();sm.run_estyma(2500);res={}
    base=[2500]*4
    for w in range(4):
        for v in VALS:
            d=list(base);d[w]=v
            for _ in range(3):
                sm.inject(0x700+node,b'\x05',1);sm.inject((0x180,0x280,0x380,0x480)[cls]+node,struct.pack('<4H',*d));sm.run_estyma(100)
            res[(w,v)]=sm.sdo_read(0x2250)
    return a,res
if __name__=='__main__':
    jobs=[(n,c) for n in (0x56,0x40,0x41,0x57) for c in range(4)]
    out=mp.Pool(4).map(job,jobs,chunksize=1)
    for a,res in out:
        vs={k:v for k,v in res.items()}
        if len(set(vs.values()))>1: print(hex(a[0]),'TPDO',a[1]+1,{k:v for k,v in vs.items()})
    json.dump([[list(a),{str(k):v for k,v in r.items()}] for a,r in out],open('/home/user/estyma_re/docs/bright_sweep_raw.json','w'))
    print('done')
