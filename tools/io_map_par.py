"""Rownolegle (4 procesy) mapowanie wyjsc: dla kazdego testu osobny emulator; porownanie zbiorow payloadow RPDO z przebiegiem kontrolnym."""
import sys,json,collections,multiprocessing as mp;sys.path.insert(0,'/home/user/estyma_re/tools')
TESTS=[(0x2284,'Igniter test'),(0x2283,'Blower test'),(0x2259,'Burner storage feeder test'),(0x2295,'Burner feeder test'),(0x2286,'Boiler pump test'),(0x2293,'Exhaust fan test'),(0x2285,'Exchanger cleaner test'),(0x2279,'Burner grate test'),(0x229d,'CH pump test'),(0x229e,'CH pump test 2'),(0x2296,'HW1 pump test'),(0x311f,'Solar pump test'),(0x216d,'Boiler return mixer test'),(0x214a,'CH mixer test'),(0x374a,'HW1 circular pump test'),(0x351e,'Ext fuel motor1 test'),(0x351f,'Ext fuel motor2 test'),(0x2005,'Boiler on/off=0'),(0x2002,'Boiler program')]
def job(a):
    idx,val=a
    from sched import Sim
    sm=Sim();sm.run_estyma(8000)
    if idx is not None: sm.sdo_write(idx,val)
    t0=sm.t;sm.run_estyma(12000)
    seq=collections.defaultdict(list)
    for t,i,dlc,d in sm.frames:
        if t>=t0 and (0x200<=i<0x600 or i in(0x201,)) and i!=0x584:
            h=d.hex(' ')
            if not seq[i] or seq[i][-1]!=h: seq[i].append(h)
    return (idx,val),{hex(k):v for k,v in seq.items()}
if __name__=='__main__':
    jobs=[(None,0)]+[(i,1) for i,_ in TESTS if i!=0x2005]+[(0x2005,0)]+[(0x2002,0)]
    with mp.Pool(4) as p: res=dict(p.map(job,jobs,chunksize=1))
    ctrl=res[(None,0)]
    names={i:n for i,n in TESTS}
    out={}
    for k,v in res.items():
        if k[0] is None: continue
        d={}
        for cid in set(v)|set(ctrl):
            a=set(v.get(cid,[]));b=set(ctrl.get(cid,[]))
            if a!=b: d[cid]={'test':v.get(cid),'ctrl':ctrl.get(cid)}
        out[hex(k[0])+'='+str(k[1])]={'name':names.get(k[0]),'diff':d}
        print(hex(k[0]),k[1],names.get(k[0]),{c:(x['ctrl'],x['test']) for c,x in d.items()})
    json.dump({'ctrl':ctrl,'tests':out},open('/home/user/estyma_re/docs/io_map_raw.json','w'),indent=1)
