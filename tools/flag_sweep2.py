"""Sweep flag bloku zdarzen palnika obj+0x1c7..0x1f0: wymusza po kolei kazda =1 (scenariusz zimny kociol), notuje stany/wyjscia. 4 procesy."""
import sys,json,struct,multiprocessing as mp;sys.path.insert(0,'/home/user/estyma_re/tools')
cal=json.load(open('/home/user/estyma_re/docs/ntc_cal.json'));pts=sorted((int(k),v) for k,v in cal.items() if 768<=int(k)<=3968)
raw=lambda dc:min(pts,key=lambda p:abs(p[1]-dc))[0]
BO=0x20020c4c
W=[0x2251,0x2252,0x2253,0x2254,0x4005]
def job(off):
    from sched import Sim
    sm=Sim();sm.run_estyma(2500);seq=[];prev=None
    base=[(0xf2,3),(0x1c4,1),(0x1c5,1),(0x1cb,0),(0x1da,1)]
    if off is not None: base.append((off,1))
    for step in range(160):
        sm.inject(0x756,b'\x05',1);sm.inject(0x2d6,struct.pack('<4H',raw(150),0,0,raw(100)));sm.inject(0x3d6,struct.pack('<4H',raw(400),0,raw(250),0))
        for o,v in base: sm.e.uc.mem_write(BO+o,bytes([v]))
        sm.run_estyma(250)
        s=sm.e.uc.mem_read(BO+0x11c,1)[0]
        v=(s,)+tuple(sm.sdo_read(p) for p in W)
        if v!=prev: prev=v;seq.append((sm.t,)+v)
    return off,seq
if __name__=='__main__':
    offs=[None]+list(range(0x1c7,0x1f1))
    res=mp.Pool(4).map(job,offs,chunksize=1)
    json.dump(res,open('/home/user/estyma_re/docs/flag_sweep2_raw.json','w'))
    ctrl=[tuple(x[1:]) for x in res[0][1]]
    print('control:',ctrl)
    for off,seq in res[1:]:
        s=[tuple(x[1:]) for x in seq]
        if s!=ctrl: print(hex(off),s)
