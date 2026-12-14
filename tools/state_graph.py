"""Graf przejsc maszyny stanow palnika: dla kazdego stanu S (0..10) i flagi k (obj+0x1c6..0x1f0) wymusza stan S + flage=1,
obserwuje stany/wyjscia (blower 0x2254, power 0x4005, igniter 0x2253, feeders 0x2251/0x2252). 4 procesy. Wynik: docs/state_graph_raw.json"""
import sys,json,struct,multiprocessing as mp;sys.path.insert(0,'/home/user/estyma_re/tools')
cal=json.load(open('/home/user/estyma_re/docs/ntc_cal.json'));pts=sorted((int(k),v) for k,v in cal.items() if 768<=int(k)<=3968)
raw=lambda dc:min(pts,key=lambda p:abs(p[1]-dc))[0]
BO=0x20020c4c;W=[0x2251,0x2252,0x2253,0x2254,0x4005]
def job(a):
    S,k=a
    from sched import Sim
    sm=Sim();sm.run_estyma(2500);seq=[];prev=None
    base=[(0xf2,3),(0x1c4,1),(0x1c5,1),(0x1cb,0)]
    if k is not None: base.append((k,1))
    sm.e.uc.mem_write(BO+0x11c,bytes([S]))
    for step in range(24):
        sm.inject(0x756,b'\x05',1);sm.inject(0x2d6,struct.pack('<4H',raw(150),0,0,raw(100)));sm.inject(0x3d6,struct.pack('<4H',raw(400),0,raw(250),0))
        for o,v in base: sm.e.uc.mem_write(BO+o,bytes([v]))
        sm.run_estyma(250)
        s=sm.e.uc.mem_read(BO+0x11c,1)[0];v=(s,)+tuple(sm.sdo_read(p) for p in W)
        if v!=prev: prev=v;seq.append(v)
    return a,seq
if __name__=='__main__':
    jobs=[(S,k) for S in range(11) for k in [None]+list(range(0x1c6,0x1f1))]
    res=mp.Pool(4).map(job,jobs,chunksize=2)
    json.dump([[list(a),s] for a,s in res],open('/home/user/estyma_re/docs/state_graph_raw.json','w'))
    ctrl={a[0]:s for a,s in res if a[1] is None}
    for S in range(11): print('S',S,'ctrl',ctrl[S])
    for a,s in res:
        if a[1] is not None and s!=ctrl[a[0]]: print('S',a[0],'flag',hex(a[1]),s)
