"""Wstrzykiwanie symulowanych TPDO/heartbeat modulow i obserwacja RPDO (4 procesy)."""
import sys,json,collections,struct,multiprocessing as mp;sys.path.insert(0,'/home/user/estyma_re/tools')
NODES=list(range(0x40,0x58))
def feed(sm,mode,val):
    if mode>=1:
        for n in NODES: sm.inject(0x700+n,b'\x05',1)
    if mode>=2:
        for n in NODES:
            for base in (0x180,0x280,0x380,0x480):
                sm.inject(base+n,struct.pack('<4H',val,val,val,val))
def job(a):
    mode,val=a
    from sched import Sim
    sm=Sim();sm.run_estyma(3000)
    seq=collections.defaultdict(list);n0=0
    for step in range(30):
        feed(sm,mode,val);sm.run_estyma(500)
    for t,i,dlc,d in sm.frames:
        if t>=3000 and 0x200<=i<0x600 and i!=0x584:
            h=d.hex(' ')
            if h not in seq[i]: seq[i].append(h)
    st={hex(p):sm.sdo_read(p) for p in (0x2002,0x2005,0x2000,0x2001,0x2003)}
    return a,{hex(k):v for k,v in seq.items()},st
if __name__=='__main__':
    jobs=[(0,0),(1,0),(2,2500),(2,300)]
    res=mp.Pool(4).map(job,jobs,chunksize=1)
    json.dump([[list(a),s,st] for a,s,st in res],open('docs/tpdo_inject_raw.json','w'),indent=1)
    base=res[0][1]
    for a,s,st in res:
        print(a,st)
        for k in sorted(set(s)|set(base)):
            if set(s.get(k,[]))!=set(base.get(k,[])): print('  ',k,base.get(k),'->',s.get(k))
