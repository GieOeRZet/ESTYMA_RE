"""Sweep kanalow TPDO z wlaczonym buforem+CWU+solar: baza 2500 na wszystkich, jeden word=300; diff parametrow (SDO) i RPDO vs baza."""
import sys,json,csv,struct,collections,time,multiprocessing as mp;sys.path.insert(0,'/home/user/estyma_re/tools')
NODES=[0x40,0x41,0x42,0x43,0x44,0x45,0x46,0x47,0x56,0x57]
CFG=[(0x2107,1),(0x2106,1),(0x2108,1),(0x2105,1)]
IDS=[int(r['id_hex'],16) if 'id_hex' in r else int(r['id']) for r in csv.DictReader(open('/home/user/estyma_re/docs/parametry.csv'))]
def job(a):
    node,cls,w=a
    from sched import Sim
    sm=Sim();sm.run_estyma(2000)
    for p,v in CFG: sm.sdo_write(p,v)
    sm.run_estyma(500)
    for step in range(8):
        for n in NODES:
            sm.inject(0x700+n,b'\x05',1)
            for c,base in enumerate((0x180,0x280,0x380,0x480)):
                v=[2500]*4
                if a!=(None,None,None) and n==node and c==cls: v[w]=300
                sm.inject(base+n,struct.pack('<4H',*v))
        sm.run_estyma(400)
    vals={hex(p):sm.sdo_read(p) for p in IDS}
    seq=collections.defaultdict(set)
    for t,i,dlc,d in sm.frames:
        if t>=2000 and 0x200<=i<0x600 and i!=0x584: seq[hex(i)].add(d.hex(' '))
    return a,vals,{k:sorted(v) for k,v in seq.items()}
if __name__=='__main__':
    jobs=[(None,None,None)]+[(n,c,w) for n in NODES for c in range(4) for w in range(4)]
    t=time.time();res=mp.Pool(4).map(job,jobs,chunksize=1)
    base=res[0];out=[]
    for a,vals,seq in res[1:]:
        dp={k:(base[1][k],v) for k,v in vals.items() if v!=base[1][k]}
        dr={k:s for k,s in seq.items() if set(s)!=set(base[2].get(k,[]))}
        out.append({'node':hex(a[0]),'tpdo':a[1]+1,'word':a[2],'params':dp,'rpdo':dr})
        print(hex(a[0]),'TPDO',a[1]+1,'w',a[2],'params',dp,'rpdo',list(dr))
    json.dump(out,open('/home/user/estyma_re/docs/chan_sweep_buf_raw.json','w'),indent=1)
    print('sec',time.time()-t)
